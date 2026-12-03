# Quantum Single-Sink Reset

**How fast can one lossy endpoint reset a whole quantum register?** A static nearest-neighbor XX chain can reach the optimal time by distributing loss equally across its modes. Run the engineered chain with one continuously active vacuum sink. At a chosen deadline the amplitude propagator is a scalar times the identity, so every mode has the same survival probability.

Let $`\kappa`$ be the endpoint occupation-decay rate. At fixed half-diamond error $`0\lt\epsilon\lt1`$, the optimal reset time for $`N`$ spins is

```math
t_N^*(\epsilon)=\frac{N}{\kappa}
\left[\ln N-\ln\bigl(-\ln(1-\epsilon^2)\bigr)\right]
+o(N/\kappa).
```

The lower bound allows deterministic time-dependent number-conserving quadratic controls with the same single sink. Static couplings on a path achieve it with a fixed one-particle norm cap $`W\gt\kappa/\pi`$. The half-diamond error includes inputs entangled with an external reference.

| Result | What determines it |
|---|---|
| [Optimal reset cutoff](science/cutoff.md) | At time $`N\ln(N/\lambda)/\kappa`$ for fixed $`\lambda\gt0`$, the optimal error tends to $`\sqrt{1-e^{-\lambda}}`$. A number-conserving reference witness gives the matching lower bound. |
| [Exact norm for equal attenuation](science/static-design.md) | The minimum one-particle Hamiltonian norm at a given exact attenuation time is attained by a real, zero-field path with equally spaced real parts of the dissipative eigenvalues. |
| [Coupling precision](science/precision.md) | For a fixed norm-to-loss ratio, coherent errors of norm $`o(\kappa/N)`$ preserve the leading time. Errors of norm $`o(\kappa/(N\ln N))`$ preserve the cutoff for the repeated-revival design. |

The [noise-assisted chain](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset) reaches the same leading order through weak dephasing at every site. Here the engineered exchange couplings alone spread the loss. The [related-work account](references/RELATED_WORK.md) separates the inherited inverse spectral and determinant arguments from the reset construction and its converse.

## Read the science

Start with the [model and resources](science/model.md). Follow the [science overview](science/README.md) for the construction, full spin channel, converse, and perturbation limits. The [reading guide](llms.txt) maps specific questions to the corresponding proofs.

## Learn the project

The educational anchor is John Watrous’s *The Theory of Quantum Information* (2018). The [Watrous bridge](learning/WATROUS_BRIDGE.md) connects singular values, channel dilations, and quantum distinguishability to the reset problem. The [30-milestone map](learning/MILESTONES.md) follows those ideas through the static design and cutoff proof.

## Reproduce the finite checks

From the repository root, run

```bash
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/check.py
```

The [verification guide](verification/README.md) describes the spectral, full spin, reference, and perturbation checks and their finite-size coverage.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
