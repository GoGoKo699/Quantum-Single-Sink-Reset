# Precision of the static couplings

Let $`h`$ be a [static design](static-design.md) whose one-particle propagator $`K(t)`$ first becomes scalar at a planned period $`\tau`$. Write $`q_0=e^{-\kappa\tau/(2N)}`$ for the norm of this scalar propagator. Let the actual coherent matrix be $`h+E`$, with $`E=E^\dagger`$ and $`\|E\|\leq\delta`$. The perturbation is static and the loss rate and loss port are fixed. For bond errors $`b_j`$ and onsite errors $`d_j`$, one can take

```math
\delta=\max_{1\leq j\leq N}(|d_j|+|b_{j-1}|+|b_j|),\qquad b_0=b_N=0.
```

This follows from the maximum row-sum norm of the Hermitian perturbation. In particular, bounding each bond and onsite error by $`\eta`$ permits $`\delta=3\eta`$ as a bound. A design with slack in the coherent norm cap can absorb this perturbation without exceeding the cap.

## A finite-time bound

Let $`\widetilde K`$ be the perturbed propagator. Both propagators are contractions, because their only anti-Hermitian term is loss. Duhamel's formula gives

```math
\widetilde K(\tau)-K(\tau)
=-i\int_0^\tau \widetilde K(\tau-s)E K(s)\,ds,\qquad
\|\widetilde K(\tau)\|\leq q_0+\delta\tau.
```

Set $`\rho=\min\{1,q_0+\delta\tau\}`$. The semigroup property and contraction give $`\|\widetilde K(t)\|\leq\rho^{\lfloor t/\tau\rfloor}`$ at all times. At $`t=m\tau`$, the one-particle singular survivals are each at most $`\rho^{2m}`$. The [complete-channel bound](complete-reset.md) implies

```math
d_{\rm reset}(m\tau)
\leq \sqrt{1-(1-\rho^{2m})^N}
\leq \sqrt{N}\rho^m.
```

When $`q_0+\delta\tau\lt 1`$, define the decay exponent of this upper bound by

```math
\beta=-\frac{\ln(q_0+\delta\tau)}{\tau}
=\frac{\kappa}{2N}-\frac{\ln(1+\delta\tau/q_0)}{\tau}
\geq \frac{\kappa}{2N}-\frac{\delta}{q_0}.
```

To guarantee half-diamond error $`\epsilon`$, one may take $`m=\lceil\ln(N/\epsilon^2)/(2\beta\tau)\rceil`$ periods.

## How the bound scales with size

Fix $`\kappa\gt 0`$ and a norm cap $`W\gt \kappa/\pi`$. Choose a fixed positive spectral band below $`W-\kappa/\pi`$, so $`\tau=\Theta(N/\kappa)`$ with constants depending on the band relative to $`\kappa`$. Then $`q_0`$ is bounded below by a positive constant independent of $`N`$.

| Static coherent error | Guaranteed performance at fixed target error |
| --- | --- |
| $`\delta=o(\kappa/N)`$ | The optimal leading time $`(1+o(1))N\ln N/\kappa`$ is retained. |
| $`\delta=O(\kappa/(N\ln N))`$ | The correction to $`N\ln N/\kappa`$ remains $`O(N/\kappa)`$. |
| $`\delta=o(\kappa/(N\ln N))`$ | With the deadline-specific period below, the [sharp cutoff profile](cutoff.md) is retained. |

For the profile at parameter $`\lambda\gt 0`$, set $`T_N=(N/\kappa)(\ln N-\ln\lambda)`$. Fix any $`b\in(0,W-\kappa/\pi)`$. For sufficiently large $`N`$, choose

```math
m_N=\left\lfloor\frac{bT_N}{\pi(N-1)}\right\rfloor,\qquad
\tau_N=T_N/m_N.
```

The exact design at period $`\tau_N`$ has band edge at most $`b`$, and $`\tau_N=\Theta(N/\kappa)`$. Its $`m_N`$-th revival meets the desired time exactly. For the perturbed design,

```math
\|\widetilde K(T_N)\|^2
\leq q_0^{2m_N}(1+\delta\tau_N/q_0)^{2m_N}
\leq \frac{\lambda}{N}\exp(2\delta T_N/q_0).
```

When $`\delta=o(\kappa/(N\ln N))`$, the exponent tends to zero. The singular-survival upper bound gives a limiting half-diamond error at most $`\sqrt{1-e^{-\lambda}}`$. The cutoff converse applies to the perturbed deterministic passive evolution and gives the matching lower bound.

## A dark-state obstruction for unrestricted errors

Let $`h`$ have eigenvalues in $`[-W,W]`$. For $`N\geq2`$ some adjacent pair has gap at most $`2W/(N-1)`$. Move those two eigenvalues to their midpoint while retaining their eigenvectors. This Hermitian perturbation has norm at most $`W/(N-1)`$ and leaves the resulting coherent norm at most $`W`$. The degenerate eigenspace contains a unit vector orthogonal to the port. That vector is a dark mode of the perturbed generator. A particle prepared in it remains orthogonal to vacuum at every time, so the reset error is one.

This gives an obstruction at error scale $`W/N`$ for unrestricted coherent perturbations. The rank-two perturbation may have matrix elements beyond nearest neighbors. A matching obstruction for strictly local bond and onsite errors, and the sharp precision required for the cutoff profile, remain open. A uniform onsite shift is an example of an exactly harmless local error of arbitrary size for reset performance. It multiplies the propagator by a phase and composes the full channel with an output number rotation that leaves the vacuum invariant.
