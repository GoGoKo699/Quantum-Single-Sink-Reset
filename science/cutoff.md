# The half-diamond cutoff

[Model and resources](model.md) · [Complete reset](complete-reset.md) · [Static coupling design](static-design.md)

The relevant time window is of width $`N/\kappa`$ around $`N\ln N/\kappa`$. At a fixed point in that window write

```math
t_N(\lambda)=\frac{N}{\kappa}\ln\frac{N}{\lambda},
\qquad \lambda\gt 0.
```

The smallest half-diamond distance to vacuum replacement over deterministic number-conserving quadratic controls with the single port tends to

```math
\lim_{N\to\infty}\inf_{h(\cdot)}d(\Phi_{t_N(\lambda)})
=\sqrt{1-e^{-\lambda}}.
```

The infimum may include arbitrary prescribed time dependence and arbitrary hopping geometry. The static nearest-neighbor chain attains the same limit under any fixed one-particle norm cap $`W\gt \kappa/\pi`$. For each selected deadline, its revival has squared survival $`p_i=\lambda/N`$ for every singular mode. The [dilation upper bound](complete-reset.md#finite-time-lower-and-upper-bounds) then gives $`d(\Phi_{t_N})\le\sqrt{1-(1-\lambda/N)^N}`$. The limit here concerns the optimum at a specified deadline. The achieving static couplings are designed for that deadline.

The [weak-coupling cutoff](weak-coupling-reset.md) gives the corresponding optimum over static Hamiltonians when the coherent norm cap is below $`\kappa/\pi`$. It uses the reference witness below with a separate bound on singular survivals.

The converse uses a reference to probe coherences between register occupations. At a scalar revival the filled-state vacuum test gives only the error $`1-(1-\lambda/N)^N`$, which tends to $`1-e^{-\lambda}`$.

## Reference witness

Work in the singular input basis of the contraction and keep a selected set of $`m`$ modes active. Prepare the other modes vacant. On the active modes, let each occupation in a subset $`A`$ have independent Bernoulli weight $`u\in(0,1)`$. Write the probability of one such subset as $`w_A`$ and use the pure state

```math
|\Psi\rangle=\sum_{A}\sqrt{w_A}\,|A\rangle\,|A^{\rm c}\rangle_R.
```

The reference has one mode for every active mode. Each basis term has exactly $`m`$ joint particles, so the test is compatible with conservation of the joint particle number. Preparation of a witness for the channel norm imposes no extra control or workspace on the reset protocol.

For a particular lost set $`S`$, tracing out the bath leaves a subnormalized vector $`|z_S\rangle`$ on the register and reference. Its basis support consists of $`|A\setminus S\rangle|A^{\rm c}\rangle_R`$ with $`S\subseteq A`$. Each pair of labels determines $`S`$, so different loss sets occupy orthogonal subspaces. The vacuum-replacement output lies in the same subspaces. In the $`S`$ block it has weight $`w_S`$ on $`|\varnothing\rangle|S^{\rm c}\rangle_R`$. Indeed, only the term $`A=S`$ appears in the vacuum part of that block.

Write $`R_S=\langle z_S|z_S\rangle`$ for the loss-set probability and $`v_S=\prod_{i\in S}(1-p_i)`$. The distribution $`R`$ is a product of Bernoulli laws with parameters $`u(1-p_i)`$ under independent occupation and loss. The squared overlap of $`|z_S\rangle`$ with the reset vector of unit norm is $`w_S v_S`$ by the [Fock dilation](complete-reset.md#full-spin-dilation). Wedge signs disappear in these squared overlaps. Taking the trace norm of the difference of the two rank-one contributions in each block gives the exact witness distance

```math
\frac12\sum_S\sqrt{(R_S+w_S)^2-4w_S^2 v_S}.
```

If $`R=w`$, the expression is $`\mathbb E_{S\sim w}\sqrt{1-v_S}`$. In general, substituting $`w`$ for $`R`$ changes it by at most $`\sqrt{\|R-w\|_1}`$. In fact, the difference of the square roots in one block is at most $`\sqrt{|R_S-w_S|(R_S+3w_S)}`$. Cauchy–Schwarz and normalization then give the stated bound.

## All deterministic quadratic controls

Take any sequence of deterministic quadratic controls at $`t_N(\lambda)`$ with the same port rate. Their singular probabilities $`p_i`$ obey $`\prod_i p_i=(\lambda/N)^N`$. For a lower bound on their limiting errors it is sufficient to consider subsequences with error bounded away from one. Along such a subsequence the filled-state lower bound forces $`\prod_i(1-p_i)`$ to be bounded away from zero, hence $`\sum_i p_i=O(1)`$.

Leave vacant the modes with $`p_i\gt N^{-1/3}`$, and apply the reference witness to the remaining light modes. There are only $`O(N^{1/3})`$ discarded modes. If $`m`$ denotes the number of light modes, their product is at least $`(\lambda/N)^N`$ because the discarded factors were at most one. The arithmetic–geometric mean therefore gives

```math
\sum_{i\ \mathrm{light}}p_i
\ \ge\ m(\lambda/N)^{N/m}=\lambda-o(1).
```

Choose $`u=1-N^{-1/6}`$. For Bernoulli laws with parameters $`a`$ and $`u`$, the relative entropy in natural logarithms is at most $`(a-u)^2/[u(1-u)]`$. Additivity for products gives

```math
D(R\|w)\le \frac{u}{1-u}\sum_{i\ \mathrm{light}}p_i^2
\le \frac{u\max_{i\ \mathrm{light}}p_i}{1-u}\sum_{i\ \mathrm{light}}p_i
=o(1).
```

Pinsker's inequality implies $`\|R-w\|_1=o(1)`$. Define $`\ell_i=-\ln(1-p_i)`$ on the light modes and $`L=\sum_i\ell_i`$. Here $`L=O(1)`$ by the filled-state bound, and $`L\ge\sum_i p_i\ge\lambda-o(1)`$. The missing sum $`L-\sum_{i\in S}\ell_i`$ has expectation $`(1-u)L=o(1)`$ under $`w`$. Since $`|\sqrt{1-e^{-x}}-\sqrt{1-e^{-y}}|\le\sqrt{|x-y|}`$ for $`x,y\ge0`$, the mean of $`\sqrt{1-v_S}`$ differs from $`\sqrt{1-e^{-L}}`$ by $`o(1)`$. The exact witness distance consequently has lower limit at least $`\sqrt{1-e^{-\lambda}}`$. This applies to a sequence of near-minimizing deterministic controls, which proves the converse for the infimum.

## Fixed-error reset time

The minimum achievable error is nonincreasing in time. For an individual control, the later evolution fixes the vacuum and contracts the distance. The unrestricted deterministic class can extend any successful earlier schedule, and each static design can run for longer with the same parameters. Inverting the continuous cutoff profile then gives, at fixed $`0\lt \epsilon\lt 1`$ and fixed port rate,

```math
t_N^*(\epsilon)=\frac{N}{\kappa}
\left[\ln N-\ln\bigl(-\ln(1-\epsilon^2)\bigr)\right]
+o(N/\kappa).
```

This expansion applies to the unrestricted deterministic quadratic optimum and to the static nearest-neighbor optimum with any fixed cap $`W\gt \kappa/\pi`$. The control comparison permits prescribed time dependence and holds the loss action $`\kappa t`$ fixed. Its hypotheses restrict the controls to deterministic, number-conserving quadratic dynamics. The more general Gaussian action optimization in [Fermionic Reset Complexity](https://github.com/GoGoKo699/Fermionic-Reset-Complexity/blob/6fbc469231d083ecb2c17afd408a81f813f019ab/science/universal-frontier.md) permits additional controls and randomization.
