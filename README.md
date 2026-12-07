# Quantum Single-Sink Reset

**How fast can one lossy endpoint reset a whole quantum register?** An engineered nearest-neighbor XX chain reaches the optimal reset time with one continuously active vacuum sink. Above a threshold in coherent coupling strength it gives every mode the same attenuation. Below the threshold, one mode takes a finite share of the available decay and the other modes attenuate together at a slower rate.

Let $`\kappa`$ be the endpoint occupation-decay rate. With sufficient coherent strength, at fixed half-diamond error $`0\lt\epsilon\lt1`$, the optimal reset time for $`N`$ spins is

```math
t_N^*(\epsilon)=\frac{N}{\kappa}
\left[\ln N-\ln\bigl(-\ln(1-\epsilon^2)\bigr)\right]
+o(N/\kappa).
```

The lower bound allows deterministic time-dependent number-conserving quadratic controls with the same single sink. Static couplings on a path achieve it with a fixed one-particle norm cap $`W\gt\kappa/\pi`$. The half-diamond error includes inputs entangled with an external reference.

For a fixed weaker cap $`0\lt W\lt\kappa/\pi`$, the same sharp cutoff holds among static Hamiltonians with $`\kappa`$ in the time formula replaced by the effective rate $`2c`$, where

```math
\frac{c}{W}+\arctan\frac{\kappa/2-c}{W}=\frac{\pi}{2},
\qquad 0\lt c\lt\kappa/2.
```

In the strong-loss limit the effective rate is asymptotic to $`4W^2/\kappa`$. Increasing the sink strength at fixed weak hopping slows complete reset. The limiting error profile remains $`\sqrt{1-e^{-\lambda}}`$ at time $`N\ln(N/\lambda)/(2c)`$.

| Result | What determines it |
|---|---|
| [Optimal reset cutoff](science/cutoff.md) | At time $`N\ln(N/\lambda)/\kappa`$ for fixed $`\lambda\gt0`$, the optimal error tends to $`\sqrt{1-e^{-\lambda}}`$. A number-conserving reference witness gives the matching lower bound. |
| [Cutoff with weaker coherent coupling](science/weak-coupling-reset.md) | An engineered broad mode and a narrow revival recover the sharp reference-aware profile below the equal-attenuation norm threshold. |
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
