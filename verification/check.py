"""Independent finite checks of the single-sink reset results."""

from itertools import combinations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.stats import binom


def inverse_jacobi(energies, kappa, widths=None):
    """Recover a real Jacobi matrix from damped poles with the given total loss."""
    size = len(energies)
    total_width = kappa / 2
    if widths is None:
        widths = np.full(size, total_width / size)

    def phase(position):
        return np.arctan2(widths, position - energies).sum()

    limit = np.max(np.abs(energies)) + 2 * total_width
    poles = np.array([
        brentq(lambda position: phase(position) - np.pi * (index + 0.5), -limit, limit, xtol=5e-16)
        for index in range(size - 1, -1, -1)
    ])
    differences = poles[:, None] - energies
    slope = (widths / (widths**2 + differences**2)).sum(axis=1)
    weights = 1 / (total_width * slope)
    np.testing.assert_allclose(weights.sum(), 1, atol=1e-10)

    # Two-pass reorthogonalization avoids forming monomial-based polynomials.
    basis = []
    diagonal = []
    bonds = []
    vector = np.sqrt(weights / weights.sum())
    for index in range(size):
        basis.append(vector)
        advanced = poles * vector
        diagonal.append(np.dot(vector, advanced))
        if index == size - 1:
            break
        for _ in range(2):
            for column in basis:
                advanced -= np.dot(column, advanced) * column
        bonds.append(np.linalg.norm(advanced))
        vector = advanced / bonds[-1]
    return np.diag(diagonal) + np.diag(bonds, 1) + np.diag(bonds, -1)


def one_particle_generator(hamiltonian, kappa):
    generator = -1j * hamiltonian
    generator[0, 0] -= kappa / 2
    return generator


def spin_generator(hamiltonian, kappa):
    """Construct the ordinary spin density-matrix generator, including odd coherences."""
    size = len(hamiltonian)
    lowering = np.array([[0, 1], [0, 0]])
    parity = np.diag([1, -1])
    modes = []
    for index in range(size):
        factors = [parity] * index + [lowering] + [np.eye(2)] * (size - index - 1)
        mode = np.ones((1, 1))
        for factor in factors:
            mode = np.kron(mode, factor)
        modes.append(mode)

    # An idle interval still has a matrix-valued zero Hamiltonian.
    many_body = np.zeros((2**size, 2**size), dtype=complex)
    for row, column in zip(*np.nonzero(hamiltonian)):
        many_body += hamiltonian[row, column] * modes[row].T @ modes[column]
    jump = np.sqrt(kappa) * modes[0]
    rate = jump.T @ jump
    identity = np.eye(2**size)
    commutator = np.kron(identity, many_body) - np.kron(many_body.T, identity)
    anticommutator = np.kron(identity, rate) + np.kron(rate.T, identity)
    return -1j * commutator + np.kron(jump.conj(), jump) - 0.5 * anticommutator


def subsets(size):
    """List occupied sites in ordinary binary occupation-basis order."""
    return [
        tuple(site for site in range(size) if index & (1 << (size - 1 - site)))
        for index in range(2**size)
    ]


def fock_loss_kraus(propagator):
    """Lift an environment-first passive one-particle isometry into Fock space."""
    size = len(propagator)
    gram = np.eye(size) - propagator.conj().T @ propagator
    values, vectors = np.linalg.eigh(gram)
    assert values.min() > -1e-12
    environment = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.conj().T
    isometry = np.vstack([environment, propagator])

    states = subsets(size)
    basis_index = {occupied: index for index, occupied in enumerate(states)}
    kraus = np.zeros((len(states), len(states), len(states)), dtype=complex)
    for input_index, occupied in enumerate(states):
        for output_sites in combinations(range(2 * size), len(occupied)):
            lost = tuple(site for site in output_sites if site < size)
            kept = tuple(site - size for site in output_sites if site >= size)
            submatrix = isometry[np.ix_(output_sites, occupied)]
            kraus[basis_index[lost], basis_index[kept], input_index] = np.linalg.det(submatrix)
    return kraus


def superoperator(kraus):
    return sum(np.kron(operator.conj(), operator) for operator in kraus)


def spin_propagate(matrix, channel):
    vector = channel @ matrix.ravel(order="F")
    return vector.reshape(matrix.shape, order="F")


def product_weights(occupations):
    weights = np.ones(1)
    for probability in occupations:
        weights = np.kron(weights, [1 - probability, probability])
    return weights


def reference_block_distance(loss_weights, input_weights, vacuum_factors):
    """Add the trace distances of the two-rank loss-set blocks."""
    difference = loss_weights - input_weights
    excess = np.maximum(loss_weights - vacuum_factors * input_weights, 0)
    return 0.5 * np.sqrt(difference**2 + 4 * input_weights * excess).sum()


def reference_witness(survivals, occupations):
    input_weights = product_weights(occupations)
    lost_weights = product_weights(occupations * (1 - survivals))
    vacuum_factors = np.array([
        np.prod(1 - survivals[list(state)]) for state in subsets(len(survivals))
    ])
    return reference_block_distance(lost_weights, input_weights, vacuum_factors)


def explicit_reference_distance(kraus, occupations):
    """Compute the output distance directly using a fixed-total-number purification."""
    weights = product_weights(occupations)
    dimension = len(weights)
    reference_labels = np.arange(dimension - 1, -1, -1)
    amplitudes = np.zeros((dimension, dimension))
    amplitudes[np.arange(dimension), reference_labels] = np.sqrt(weights)

    output = np.zeros((dimension**2, dimension**2), dtype=complex)
    for operator in kraus:
        conditional = (operator @ amplitudes).ravel()
        output += np.outer(conditional, conditional.conj())
    output[:dimension, :dimension] -= np.diag(weights[::-1])
    return 0.5 * np.abs(np.linalg.eigvalsh(output)).sum()


def check_static_design():
    largest_error = 0.0
    for size in [2, 3, 4, 8, 16, 32, 64, 128]:
        for kappa in [0.4, 1.6, 2.6]:
            energies = (2 * np.arange(size) - size + 1) / size
            hamiltonian = inverse_jacobi(energies, kappa)
            np.testing.assert_allclose(np.diag(hamiltonian), 0, atol=1e-10)
            width = kappa / (2 * size)
            predicted_norm = brentq(
                lambda edge: np.arctan2(width, edge - energies).sum() - np.pi / 2,
                energies[-1], 1 + kappa / np.pi + 1e-10,
            )
            np.testing.assert_allclose(np.linalg.norm(hamiltonian, ord=2), predicted_norm)

            generator = one_particle_generator(hamiltonian, kappa)
            eigenvalues = np.linalg.eigvals(generator)
            np.testing.assert_allclose(np.sort(-eigenvalues.imag), energies, atol=1e-9)
            np.testing.assert_allclose(eigenvalues.real, -width, atol=1e-9)
            time = np.pi * size
            propagator = expm(time * generator)
            target = (-1)**(size - 1) * np.exp(-width * time) * np.eye(size)
            error = np.linalg.norm(propagator - target, ord=2)
            largest_error = max(largest_error, error)
            assert error < 1e-9

            survival = np.linalg.svd(propagator, compute_uv=False)**2
            exact_vacuum = (-np.expm1(-2 * width * time))**size
            np.testing.assert_allclose(np.prod(1 - survival), exact_vacuum, atol=1e-10)
            if size <= 4:
                dimension = 2**size
                filled = np.zeros((dimension, dimension))
                filled[-1, -1] = 1
                channel = expm(time * spin_generator(hamiltonian, kappa))
                output = spin_propagate(filled, channel)
                np.testing.assert_allclose(output[0, 0], exact_vacuum, atol=2e-10)

    print(f"24 inverse designs through N=128, largest revival error {largest_error:.2e}")
    print("9 direct full-spin filled-input checks agree with the scalar revival law")


def check_norm_and_perturbations():
    random = np.random.default_rng(20261203)
    for size in [3, 6, 12]:
        for kappa in [0.2, 0.6, 1.0]:
            spacing = 2 / size
            mesh = spacing * (np.arange(size) - (size - 1) / 2)
            optimum = np.linalg.norm(inverse_jacobi(mesh, kappa), ord=2)
            floor = kappa / (2 * size * np.tan(np.pi / (2 * size)))
            assert optimum > floor
            for _ in range(5):
                gaps = random.integers(1, 4, size - 1)
                alternative = spacing * np.r_[0, np.cumsum(gaps)] + random.uniform(-1, 1)
                poles = np.linalg.eigvalsh(inverse_jacobi(alternative, kappa))
                centered_norm = (poles[-1] - poles[0]) / 2
                assert centered_norm >= optimum - 1e-10

            hamiltonian = inverse_jacobi(mesh, kappa)
            offsets = random.normal(size=size)
            bonds = random.normal(size=size - 1)
            defect = np.diag(offsets) + np.diag(bonds, 1) + np.diag(bonds, -1)
            defect *= 1e-2 / (size * np.linalg.norm(defect, ord=2))
            defect_norm = np.linalg.norm(defect, ord=2)
            revival = np.pi * size
            width = kappa / (2 * size)
            prefactor = np.exp(width * revival)
            perturbed = one_particle_generator(hamiltonian + defect, kappa)
            for time in revival * np.array([0.3, 1.0, 2.3]):
                bound = prefactor * np.exp((-width + prefactor * defect_norm) * time)
                assert np.linalg.norm(expm(time * perturbed), ord=2) <= bound + 1e-10

    print("45 alternative commensurate grids and 27 perturbation checks passed")


def check_full_channels_and_references():
    for size in [1, 2, 3]:
        bonds = 0.6 + 0.1j * np.arange(1, size)
        first = np.diag(np.linspace(-0.2, 0.3, size)) + np.diag(bonds, 1) + np.diag(bonds.conj(), -1)
        second = -0.7 * first.conj() + np.diag(np.linspace(0.05, 0.4, size))
        kappa = 0.9
        first_propagator = expm(0.7 * one_particle_generator(first, kappa))
        second_propagator = expm(1.1 * one_particle_generator(second, kappa))
        first_channel = expm(0.7 * spin_generator(first, kappa))
        second_channel = expm(1.1 * spin_generator(second, kappa))
        for propagator, channel in [
            (first_propagator, first_channel),
            (second_propagator @ first_propagator, second_channel @ first_channel),
        ]:
            np.testing.assert_allclose(superoperator(fock_loss_kraus(propagator)), channel, atol=2e-10)

    for size in [1, 2, 3, 4]:
        occupations = np.linspace(0.62, 0.85, size)
        for survivals in [np.full(size, 0.18), np.linspace(0.07, 0.45, size)]:
            kraus = fock_loss_kraus(np.diag(np.sqrt(survivals)))
            exact = explicit_reference_distance(kraus, occupations)
            np.testing.assert_allclose(reference_witness(survivals, occupations), exact, atol=2e-11)

    print("6 full superoperator comparisons and 8 direct reference-witness comparisons passed")


def check_cutoff_witness():
    final_gap = 0.0
    for parameter in [0.3, 1.0, 2.5]:
        limit = np.sqrt(-np.expm1(-parameter))
        for size in [32, 256, 2048, 32768]:
            survival = parameter / size
            occupation = 1 - size**(-1 / 3)
            counts = np.arange(size + 1)
            original = binom.pmf(counts, size, occupation)
            lost = binom.pmf(counts, size, occupation * (1 - survival))
            factors = np.exp(counts * np.log1p(-survival))
            witness = reference_block_distance(lost, original, factors)
            upper = np.sqrt(-np.expm1(size * np.log1p(-survival)))
            assert witness <= upper + 1e-10
        final_gap = max(final_gap, abs(witness - limit))
    assert final_gap < 0.02
    print(f"12 cutoff witnesses through N=32768, largest final profile gap {final_gap:.3f}")


def check_subthreshold_design():
    kappa = 1.0
    gamma = kappa / 2
    largest_error = 0.0
    for cap, parameter in [(0.08, 0.7), (0.12, 1.0), (0.18, 1.1)]:
        effective = brentq(
            lambda width: width / cap + np.arctan((gamma - width) / cap) - np.pi / 2,
            0,
            gamma,
        )
        for size in [8, 16, 64, 128]:
            deadline = size * np.log(size / parameter) / (2 * effective)
            narrow_energies = 2 * np.pi / deadline * (np.arange(size - 1) - (size - 2) / 2)
            assert np.max(np.abs(narrow_energies)) < cap

            def edge_phase(narrow_total):
                broad_phase = np.arctan((gamma - narrow_total) / cap)
                narrow_phases = np.arctan((narrow_total / (size - 1)) / (cap - narrow_energies))
                return broad_phase + narrow_phases.sum()

            narrow_total = brentq(lambda width: edge_phase(width) - np.pi / 2, 0, gamma)
            narrow_width = narrow_total / (size - 1)
            broad_width = gamma - narrow_total
            widths = np.r_[np.full(size - 1, narrow_width), broad_width]
            hamiltonian = inverse_jacobi(np.r_[narrow_energies, 0], kappa, widths)
            np.testing.assert_allclose(np.diag(hamiltonian), 0, atol=2e-11)
            np.testing.assert_allclose(np.linalg.norm(hamiltonian, ord=2), cap, atol=2e-11, rtol=0)

            port = np.eye(size)[:, 0]
            broad_vector = np.linalg.solve(-1j * broad_width * np.eye(size) - hamiltonian, port)
            projection = np.outer(broad_vector, broad_vector) / np.dot(broad_vector, broad_vector)
            numerator = narrow_energies**2 + (broad_width + narrow_width)**2
            denominator = narrow_energies**2 + (broad_width - narrow_width)**2
            projection_norm = np.exp(0.5 * np.log(numerator / denominator).sum())
            np.testing.assert_allclose(np.linalg.norm(projection, ord=2), projection_norm, atol=2e-10)

            propagator = expm(deadline * one_particle_generator(hamiltonian, kappa))
            revival = np.exp((-1j * narrow_energies[0] - narrow_width) * deadline)
            expected = revival * (np.eye(size) - projection) + np.exp(-broad_width * deadline) * projection
            error = np.linalg.norm(propagator - expected, ord=2)
            largest_error = max(largest_error, error)
            assert error < 5e-10

            probabilities = np.linalg.svd(propagator, compute_uv=False)**2
            np.testing.assert_allclose(probabilities[1:-1], abs(revival)**2, atol=2e-10, rtol=0)

    print(f"12 unequal-width inverse designs through N=128, largest revival error {largest_error:.2e}")


def routed_path(size, kappa, cap, pulse, gap, outside):
    """Evolve the actual path, including sink loss during the two swap layers."""
    identity = np.eye(size)
    idle = np.zeros((size, size))
    pair = idle.copy()
    pair[0, 1] = pair[1, 0] = cap
    layer_time = np.pi / (2 * cap)
    assert gap >= 2 * layer_time
    layers = []
    for first in (1, 2):
        layer = idle.copy()
        for site in range(first, size - 1, 2):
            layer[site, site + 1] = layer[site + 1, site] = cap
        layers.append((layer, layer_time))
    stages = [(idle, outside)]
    for j in range(size - 1):
        stages.append((pair, pulse))
        if j < size - 2:
            stages.extend(layers)
            stages.append((idle, gap - 2 * layer_time))
    stages.append((idle, outside))

    propagator = identity
    channel = np.eye(4**size) if size == 3 else None
    for h, time in stages:
        assert np.linalg.norm(h, 2) <= cap + 2e-12
        propagator = expm(time * one_particle_generator(h, kappa)) @ propagator
        if channel is not None:
            channel = expm(time * spin_generator(h, kappa)) @ channel
    if channel is not None:
        lifted = superoperator(fock_loss_kraus(propagator))
        np.testing.assert_allclose(lifted, channel, atol=2e-9, rtol=0)
    return propagator, sum(time for _, time in stages)


def check_switched_path():
    for size in (3, 6, 9, 16, 31, 32):
        for gamma in (0.7, 1.3):
            cap = 4 * gamma
            nu = np.sqrt(cap**2 - gamma**2 / 4)
            pulse = (np.pi - np.arctan(2 * nu / gamma)) / nu
            deadline = size * np.log(size / 0.1) / (2 * gamma)
            dwell = (deadline - (size - 1) * pulse) / size
            K, elapsed = routed_path(size, 2 * gamma, cap, pulse, dwell, dwell)
            np.testing.assert_allclose(elapsed, deadline, atol=2e-11, rtol=0)

            # Scalar row recurrence uses no route simulation or matrix exponential.
            beta = np.exp(-gamma * pulse)
            alpha = beta * (gamma / cap)**2
            z2 = np.exp(-2 * gamma * dwell)
            q = z2
            outgoing = []
            for _ in range(size - 1):
                outgoing.append(beta * q)
                q = z2 * (alpha * q + beta)
            rows = np.sum(abs(K)**2, axis=1)
            np.testing.assert_allclose(rows[0], q, atol=2e-11, rtol=0)
            np.testing.assert_allclose(sorted(rows[1:]), sorted(outgoing), atol=2e-11, rtol=0)

        for cap in (0.4, 0.5):
            pulse = 7.0
            gap = np.pi / cap
            K, elapsed = routed_path(size, 2, cap, pulse, gap, 0.0)
            duration = (size - 1) * pulse + (size - 2) * gap
            np.testing.assert_allclose(elapsed, duration, atol=2e-11, rtol=0)
            pair = np.array([[-1, -1j * cap], [-1j * cap, 0]])
            pair_norm = np.linalg.norm(expm(pulse * pair), 2)
            assert np.linalg.norm(K, 2) <= pair_norm + 2e-11
    print("24 switched XX paths through N=32 and 4 routed spin channels passed")


def check_moving_subspace():
    # Integrate the normal in the lab frame, without inverting the propagator.
    rng = np.random.default_rng(3794)
    nodes, weights = np.polynomial.legendre.leggauss(12)
    size = 5
    port = np.eye(size)[:, 0]
    gamma = 1.0
    for cap in (0.4, 0.5):
        c = (gamma - np.sqrt(gamma**2 - 4 * cap**2)) / 2
        for _ in range(8):
            K = np.eye(size)
            normal = port
            integral = 0.0
            for _ in range(6):
                raw = rng.normal(size=K.shape) + 1j * rng.normal(size=K.shape)
                h = raw + raw.conj().T
                h *= cap / np.linalg.norm(h, 2)
                generator = one_particle_generator(h, 2 * gamma)
                inverse_gen = -generator.conj().T
                step = 0.65
                for node, weight in zip(nodes, weights):
                    v = expm(inverse_gen * (1 + node) * step / 2) @ normal
                    rate = gamma * np.linalg.norm(v[1:])**2 / np.linalg.norm(v)**2
                    assert rate <= c + 2e-11
                    integral += weight * rate * step / 2
                K = expm(generator * step) @ K
                normal = expm(inverse_gen * step) @ normal
            loss = -np.log(np.linalg.svd(K[:, 1:], compute_uv=False)).sum()
            np.testing.assert_allclose(loss, integral, atol=2e-10, rtol=0)

    # At the double root the isolated pair saturates the angle growth bound.
    pair = np.array([[-2, -1j], [-1j, 0]])
    for t in (0.1, 1, 3, 5):
        second = expm(t * pair)[:, 1]
        x, y = abs(second)
        cot_delta = (y + x) / (y - x)
        deficit = t + np.log(np.linalg.norm(second))
        np.testing.assert_allclose(cot_delta, 1 + 2 * t, atol=2e-11, rtol=0)
        expected = 0.5 * np.log(((1 + 2 * t)**2 + 1) / 2)
        np.testing.assert_allclose(deficit, expected, atol=2e-11, rtol=0)
    print("16 moving-subspace volume identities and 4 critical pair checks passed")


def check_critical_inequalities():
    # Test the restricted equation directly for a slowly rotating direction.
    omega, rate, time = 0.02, 0.9, 5

    def equation(t, flat):
        q = np.array([np.cos(omega * t), np.sin(omega * t)])
        return (-rate * np.outer(q, q) @ flat.reshape(2, 2)).ravel()

    result = solve_ivp(equation, (0, time), np.eye(2).ravel(), rtol=1e-12, atol=1e-14)
    assert result.success
    X = result.y[:, -1].reshape(2, 2)
    losses = -np.log(np.linalg.svd(X, compute_uv=False))
    np.testing.assert_allclose(losses.sum(), rate * time, atol=2e-10, rtol=0)
    assert losses[0] <= np.pi**2 * omega**2 * time + 2e-10

    def truncated(matrix, cutoff):
        singular = np.linalg.svd(matrix, compute_uv=False)
        return np.minimum(-np.log(singular), cutoff).sum()

    rng = np.random.default_rng(2870)
    for size in (3, 6, 9):
        for cutoff in (0.6, 1.5, 2.5):
            for _ in range(8):
                product = np.eye(size)
                budget = 0.0
                for j in range(3):
                    basis, _ = np.linalg.qr(rng.normal(size=(size, size)))
                    exponents = rng.uniform(0.02, 0.18, size)
                    exponents[0] = 3 + j / 4
                    factor = (basis * np.exp(-exponents)) @ basis.T
                    budget += truncated(factor, cutoff)
                    product = factor @ product
                assert truncated(product, cutoff) <= budget + 2e-11
    print("Rotating projected loss and 72 truncated product inequalities passed")


def main():
    check_static_design()
    check_norm_and_perturbations()
    check_full_channels_and_references()
    check_cutoff_witness()
    check_subthreshold_design()
    check_switched_path()
    check_moving_subspace()
    check_critical_inequalities()


if __name__ == "__main__":
    main()
