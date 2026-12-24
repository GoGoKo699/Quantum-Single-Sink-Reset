# Related work

## Inverse Jacobi matrices and closed-chain transfer

Arlinskii and Tsekanovskii’s Theorem 5.1 reconstructs a finite Jacobi matrix with a rank-one imaginary part from prescribed nonreal eigenvalues. The [static design](../science/static-design.md) uses this inverse spectral construction. Its choice of commensurate real parts makes the propagator scalar at a target time. The converse shows that a static rank-one sink can give equal singular attenuations only through such a revival. The minimum coherent norm follows by comparing the real pole locations over the admissible grids. [Arlinskii and Tsekanovskii, *Non-self-adjoint Jacobi matrices with a rank-one imaginary part*](https://arxiv.org/abs/math/0602033)

Christandl and coauthors engineer exchange couplings by controlling the spectrum of a closed spin network to transfer a state. Here the prescribed eigenvalues belong to the dissipative one-particle generator. The target is uniform attenuation at a given deadline. [Christandl et al., *Perfect state transfer in quantum spin networks*](https://arxiv.org/abs/quant-ph/0309131)

## Boundary relaxation and cutoff

Žnidarič studies boundary-driven many-body relaxation, including the usual inverse-cubic gap for integrable examples and the possible inverse-length gap. A gap constrains the slowest exponential decay. Complete reset additionally depends on the collective survival of occupied modes and on reference correlations. [Žnidarič, *Relaxation times of dissipative many-body quantum systems*](https://arxiv.org/abs/1507.07773)

Zhan and coauthors connect the non-Hermitian spectrum of quasi-free generators to trace-distance mixing, with a bound that involves the eigenbasis condition number. Their boundary Ising example exhibits approximately cubic scaling for observable mixing. At the designed revival in this project the propagator is scalar, so the reference-aware reset argument can use its singular values directly. [Zhan et al., *Rapid quantum ground state preparation via dissipative dynamics*](https://arxiv.org/abs/2503.15827v3)

Vernier analyzes cutoff in open quadratic fermion chains with dissipators in the bulk. The [cutoff here](../science/cutoff.md) is a complete-channel optimization at fixed action of one continuously active endpoint sink. Its lower bound uses an explicit reference purifying occupation statistics in singular modes. [Vernier, *Mixing times and cutoffs in open quadratic fermionic systems*](https://arxiv.org/abs/2004.11788)

## Damped exchange and switching

[Zhou et al., *Rapid and unconditional parametric reset protocol for tunable superconducting qubits*](https://doi.org/10.1038/s41467-021-26205-y) analyze and implement tunable qubit–resonator exchange. Their two-mode dynamics give the boundary at coupling $`\kappa/4`$ for resonator population decay rate $`\kappa`$. The sustained pair has an envelope rate that saturates at $`\kappa/2`$. They also use the first population minimum of the underdamped exchange. These features of a single pulse underlie the [switched protocol](../science/switched-reset.md#above-threshold).

Here all modes including the port may initially be occupied and entangled with a reference. One must account for what survives **in the port** from every earlier pulse. A path of disjoint exchange layers moves the other modes during port decay. Accounting for all intervals gives a whole-register rate of $`\kappa`$ above threshold. A separate bound on the rotation of the damped direction explains why even deterministic nonlocal control has at most half that rate at equality, with an additional [critical delay](../science/critical-delay.md). This comparison uses an ideal continuously damped spin endpoint and calibrated hopping. It makes no error prediction for a particular transmon device.

## Strong loss and resonance widths

Celardo and Kaplan study resonance-width redistribution and transmission through one-dimensional potential barriers using a non-Hermitian Hamiltonian. The separation into broad and long-lived modes is inherited physics. In the [weak-coupling reset](../science/weak-coupling-reset.md) result, the coherent operator-norm cap limits the total width available to the narrow modes. The new quantity is the exact effective rate for whole-register, reference-aware reset optimized over all static Hamiltonians under a fixed single-sink norm cap. [Celardo and Kaplan, *Superradiance transition in one-dimensional nanostructures*](https://arxiv.org/abs/0901.0305)

## Noise-assisted reset

**Noise-Assisted Fermionic Reset** attains the same elapsed-time order with one boundary sink, uniform hopping and weak distributed dephasing. It also obtains a cubic lower bound at fixed error for that specific uniform chain when the dephasing is removed. The present work uses its filled-state determinant bound. The mechanism for reaching the bound here is static nonuniform hopping. The extra conclusions are the optimal time coefficient and cutoff against deterministic passive controls and the exact coherent norm for a scalar revival. [Noise-Assisted Fermionic Reset](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset/tree/966a4024b1bee9a8583c98aa501cdf62b9e8389a)

## Fermionic reset

**Fermionic Reset Complexity** optimizes loss action with fast global control, including particle-number-changing Gaussian operations and input-independent randomization. Its Gaussian optimum uses parity twirling and equal exposure. Interacting control can change the order of the required loss action. Those resources are distinct from deterministic passive propagation on the register used here. [Fermionic Reset Complexity](https://github.com/GoGoKo699/Fermionic-Reset-Complexity/tree/6fbc469231d083ecb2c17afd408a81f813f019ab)

## Channel distinguishability

Watrous develops the channel-dilation and distinguishability framework used for the half-diamond bounds. The [learning bridge](../learning/WATROUS_BRIDGE.md) identifies the relevant parts and connects them to the reset test. [Watrous, *The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/)

See the [bibliography](references.bib) for structured citations.
