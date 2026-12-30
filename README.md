# Quantum Single-Sink Reset

**How fast can one lossy endpoint empty an entire spin chain?** Switching the exchange couplings lets a nearest-neighbor XX path reach the speed limit for any deterministic passive quadratic controller, even one with long-range hopping. The leading reset rate doubles as the available coupling crosses a sharp threshold.

Keep the endpoint occupation-loss rate $`\kappa\gt0`$, the one-particle operator-norm cap $`W\gt0`$ and the target error $`0\lt\epsilon\lt1`$ fixed as the number $`N`$ of spins grows. Reset sends every input to vacuum and preserves the state of any external reference. Error is half the diamond distance to that ideal channel.

## What switching buys

The [optimal time with switching](science/switched-reset.md) depends on whether a damped exchange pulse can transfer the entire surviving amplitude of an incoming mode to the endpoint. Write $`R=\lim_{N\to\infty}N\ln N/T^*(\epsilon)`$ for the asymptotic rate.

| Coupling cap | Leading rate R | Optimal time at fixed error |
|---|---|---|
| $`W\lt\kappa/4`$ | $`\kappa/2-\sqrt{\kappa^2/4-4W^2}`$ | $`(N/R)\ln N+O(N)`$ |
| $`W=\kappa/4`$ | $`\kappa/2`$ | $`(N/R)(\ln N+2\ln\ln N)+O(N)`$ |
| $`W\gt\kappa/4`$ | $`\kappa`$ | $`(N/R)\ln N+O(N)`$ |

**The protocol** couples the first two sites, isolates the endpoint while it decays, and uses two layers of disjoint exchanges on the rest of the path to bring a fresh mode to site 2. After $`N-1`$ pulses, every initially off-port mode has met the endpoint once. The sink stays on throughout. Transport time is included. The construction needs calibrated switching and no measurements, ancillary spins or extra dissipators.

At critical damping, the [extra delay](science/critical-delay.md) is unavoidable. A controller approaching the maximum decay rate has little freedom left to change which mode decays. Above threshold, a pulse of finite duration empties the incoming site exactly for an excitation initially there. The optimum error tends to $`\sqrt{1-e^{-\lambda}}`$ at time $`N\ln(N/\lambda)/\kappa`$ for fixed $`\lambda\gt0`$. Thus

```math
T^*(\epsilon)=\frac{N}{\kappa}
\left[\ln N-\ln\bigl(-\ln(1-\epsilon^2)\bigr)\right]
+o(N).
```

The exact order-$`N`$ offsets at and below threshold remain open. These limits hold at a fixed cap. The time to the first zero of the pair amplitude diverges on approach from above.

## What fixed couplings can do

An engineered static path attains the full cutoff above $`\kappa/\pi`$. For $`\kappa/4\lt W\lt\kappa/\pi`$, switching is strictly faster than **every** static design at the same cap. For any fixed $`0\lt W\lt\kappa/\pi`$, the optimal static time follows the same sharp formula with $`\kappa`$ replaced by $`2c_{\mathrm{s}}`$, where

```math
\begin{aligned}
\frac{c_{\mathrm{s}}}{W}
+\arctan\frac{\kappa/2-c_{\mathrm{s}}}{W}&=\frac{\pi}{2},\\
0\lt c_{\mathrm{s}}&\lt\kappa/2 .
\end{aligned}
```

At fixed weak hopping the effective rate is asymptotic to $`4W^2/\kappa`$ in the strong-loss limit. Increasing the sink strength can slow the reset.

| Result | What determines it |
|---|---|
| [Unrestricted reset cutoff](science/cutoff.md) | At time $`N\ln(N/\lambda)/\kappa`$ for fixed $`\lambda\gt0`$, the optimal error tends to $`\sqrt{1-e^{-\lambda}}`$. A number-conserving reference witness gives the matching lower bound. |
| [Static cutoff with weaker coupling](science/weak-coupling-reset.md) | An engineered broad mode and a narrow revival recover the sharp reference-aware profile below the equal-attenuation norm threshold. |
| [Exact norm for equal attenuation](science/static-design.md) | The minimum one-particle Hamiltonian norm at a given exact attenuation time is attained by a real, zero-field path with equally spaced real parts of the dissipative eigenvalues. |
| [Coupling precision](science/precision.md) | For the static repeated-revival design above $`\kappa/\pi`$, coherent errors of norm $`o(\kappa/N)`$ preserve the leading time. Errors of norm $`o(\kappa/(N\ln N))`$ preserve its cutoff. |

The [noise-assisted chain](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset) reaches the same leading order through weak dephasing at every site. Here the engineered exchange couplings alone spread the loss. The [related-work account](references/RELATED_WORK.md) separates the inherited inverse spectral and determinant arguments from the reset construction and its converse.

## Read the science

Start with the [model and resources](science/model.md). Follow the [science overview](science/README.md) for the construction, full spin channel, converse, and perturbation limits. The [reading guide](llms.txt) maps specific questions to the corresponding proofs.

## Learn the project

The educational anchor is John Watrous’s *The Theory of Quantum Information* (2018). The [Watrous bridge](learning/WATROUS_BRIDGE.md) connects singular values, channel dilations, and quantum distinguishability to the reset problem. The [30-milestone map](learning/MILESTONES.md) follows those ideas through static design, switched control and the critical delay.

## Reproduce the finite checks

From the repository root, run

```bash
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/check.py
```

The [verification guide](verification/README.md) describes the switched-path, moving-subspace, spectral, full spin, reference and perturbation checks and their finite-size coverage.

## Two losses reset the entire chain

Two adjacent vacuum sinks reset every fermionic input, including correlations with a reference, in optimal time of order N^(5/2) at fixed error. Counting large resolvent responses controls all occupied modes together.

[Derivation](science/two-sink-reset.md) · [Sparse-Fermion-Cooling](https://github.com/GoGoKo699/Sparse-Fermion-Cooling)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
