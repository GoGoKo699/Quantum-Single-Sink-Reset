# Optimal reset below the coherent norm threshold

[Model and resources](model.md) · [Inverse spectral design](static-design.md) · [Reference witness](cutoff.md#reference-witness)

Keep one continuously active vacuum sink with occupation loss rate $`\kappa`$. Choose a static number-conserving one-particle Hamiltonian $`h`$ with $`\|h\|\le W`$. The earlier exact-isotropy construction uses a fixed cap above $`\kappa/\pi`$. Below that cap, one mode can absorb a finite fraction of the available decay while the others receive a smaller rate. An optimized static chain still resets the whole register on the $`N\ln N`$ scale, with a different coefficient.

## The optimal cutoff

Fix $`0\lt W\lt\kappa/\pi`$ and write $`\gamma=\kappa/2`$. Define $`c=c(W,\kappa)`$ as the unique solution in $`(0,\gamma)`$ of

```math
\frac{c}{W}+\arctan\frac{\gamma-c}{W}=\frac{\pi}{2}.
```

The left side increases strictly with $`c`$ on this interval, from below $`\pi/2`$ to $`\gamma/W\gt\pi/2`$. At fixed $`\lambda\gt0`$ and deadline $`T_N(\lambda)=N\ln(N/\lambda)/(2c)`$, the optimal half-diamond reset error tends to

```math
\lim_{N\to\infty}\inf_{\substack{h\;\mathrm{static}\\ \|h\|\le W}}
 d(\Phi_{T_N(\lambda)})=\sqrt{1-e^{-\lambda}}.
```

The converse allows arbitrary static Hermitian matrices, including long-range hopping. A real zero-field nearest-neighbor chain attains the limit. Its couplings can depend on the requested deadline. At fixed $`0\lt\epsilon\lt1`$, the optimal static reset time is therefore

```math
t_N^*(\epsilon)=\frac{N}{2c}
\left[\ln N-\ln\bigl(-\ln(1-\epsilon^2)\bigr)\right]+o(N/c).
```

At fixed $`W`$, increasing $`\kappa`$ above $`\pi W`$ decreases $`c`$. In the strong-loss limit $`W/\kappa\to0`$, the effective occupation-decay rate is $`2c\sim4W^2/\kappa`$. This follows by writing the defining equation as $`c/W=\arctan(W/(\gamma-c))`$. As $`W`$ increases toward $`\kappa/\pi`$ from below, $`c`$ increases to $`\gamma`$. At the threshold itself, monotonicity in the cap and the subthreshold result give the leading reset time $`(1+o(1))N\ln N/\kappa`$. The proof below takes the register-size limit at a fixed strictly subthreshold cap.

## A phase bound on the slow modes

Write $`M=h-i\gamma P_1`$ and its eigenvalues as $`z_j=y_j-ia_j`$, with algebraic multiplicity. The imaginary parts obey $`a_j\ge0`$ and $`\sum_j a_j=\gamma`$. A real eigenvalue has an eigenvector orthogonal to $`P_1`$, which preserves a one-particle input forever and gives reset error one. For a nontrivial reset guarantee assume all $`a_j\gt0`$. For $`N\ge2`$ we then have $`|y_j|\lt W`$. Indeed, a state with expectation $`\pm W`$ for $`h`$ must belong to that eigenspace of $`h`$. To be an eigenvector of $`M`$ with positive damping it would also have to span the port, which would leave the orthogonal complement dark.

Let $`F(z)=\prod_j(z-z_j)`$. By the rank-one determinant identity its real part on the real line is $`\det(zI-h)`$. The decreasing unwrapped phase of $`F(x)`$ is $`\sum_j\mathrm{atan2}(a_j,x-y_j)`$. The extreme roots of the real part occur at phase $`\pi/2`$ and $`(N-1/2)\pi`$. The norm cap therefore gives

```math
\sum_j\arctan\frac{a_j}{W-y_j}\le\frac{\pi}{2},
\qquad
\sum_j\arctan\frac{a_j}{W+y_j}\le\frac{\pi}{2}.
```

For $`a\gt0`$, the function $`x\mapsto\arctan(a/x)`$ is convex for $`x\gt0`$. Averaging at the two ends gives $`\sum_j\arctan(a_j/W)\le\pi/2`$.

Set the width threshold to $`W/\ln N`$. There are only $`O(\ln N)`$ eigenvalues whose widths exceed it. Write $`s`$ for the sum of the remaining $`m=N-O(\ln N)`$ widths. For the narrow group, the linear approximation to the arctangent incurs total error $`O(\ln^{-2}N)`$ because each argument is at most $`1/\ln N`$ and their sum is bounded. For the broad group, concavity and the zero value at zero give a phase contribution at least $`\arctan((\gamma-s)/W)`$. Thus

```math
\frac{s}{W}+\arctan\frac{\gamma-s}{W}
\le\frac{\pi}{2}+O(\ln^{-2}N),
\qquad s\le c+O(\ln^{-2}N).
```

The last implication uses the strictly positive derivative at the fixed subthreshold solution $`c`$.

## From pole widths to the complete-channel converse

At the proposed deadline, set $`K=e^{-iMT_N(\lambda)}`$ and order its squared singular values $`p_1\ge\cdots\ge p_N`$. The spectral radius of the $`m`$th exterior power of $`K`$ is at most its norm. Taking the product of eigenvalue moduli associated with the narrow group gives

```math
\prod_{j=1}^m p_j\ge e^{-2T_N(\lambda)s}.
```

This applies even if $`M`$ is defective. Consider a sequence of designs whose errors stay bounded away from one. The [filled-input bound](complete-reset.md#finite-time-lower-and-upper-bounds) forces $`\sum_jp_j=O(1)`$. Discard the $`r=O(N^{1/3})`$ singular modes with $`p_j\gt N^{-1/3}`$. Their individual factors are at most one. Applying the arithmetic–geometric mean inequality to the remaining factors among the first $`m`$ gives

```math
\sum_{j=r+1}^N p_j\ge(m-r)\exp\left(-\frac{2T_N(\lambda)s}{m-r}\right)
\ge\lambda-o(1).
```

Here $`m-r=N-O(N^{1/3}+\ln N)`$ and the relative correction to $`s`$ multiplied by $`\ln N`$ vanishes. The existing [complementary reference witness](cutoff.md#reference-witness) applies to these light singular modes. For clarity, use independent input occupation probability $`u=1-N^{-1/6}`$ on them. The loss-set and input-set Bernoulli laws have relative entropy at most $`u\sum_{j>r}p_j^2/(1-u)=o(1)`$, so their total variation vanishes. Write $`L=-\sum_{j>r}\ln(1-p_j)`$, which is bounded and at least $`\lambda-o(1)`$. The occupation sample misses an expected logarithmic weight $`(1-u)L=o(1)`$. The block formula for the reference witness then gives error at least $`\sqrt{1-e^{-L}}-o(1)`$. This proves the claimed lower limit. Sequences with error tending to one already meet the bound.

## A static chain attaining the cutoff

At the fixed deadline $`T=T_N(\lambda)`$, prescribe $`N-1`$ narrow poles with real energies $`y_j=(2\pi/T)(j-N/2)`$ for $`1\le j\le N-1`$. Their half-bandwidth is $`b=\pi(N-2)/T=O(1/\ln N)`$. Set their common width to $`a=(c-Cb^2)/(N-1)`$, where $`C`$ is a sufficiently large fixed constant. Set the remaining broad pole to $`z_0=-iA`$ with $`A=\gamma-(N-1)a`$. These widths are positive for large $`N`$, and $`A\to\gamma-c\gt0`$.

Use the [inverse Jacobi construction](static-design.md#constructing-the-couplings) with these unequal widths. The same strictly decreasing phase gives simple real roots and positive boundary weights summing to one, since the widths sum to $`\gamma`$. Reflection symmetry of the complex poles across the imaginary axis makes the boundary spectral weights symmetric. Lanczos therefore gives a real Jacobi matrix with zero diagonal. At $`W`$, the phase of the broad pole is $`\arctan(A/W)`$. In the narrow sum, Taylor expansion of $`\arctan(a/(W-y_j))`$ at $`y_j=0`$ cancels the linear terms. The second derivative is $`O(a)`$ uniformly for $`|y_j|\le b`$, so the sum is at most $`(N-1)a/W+O(b^2)`$. The reduction $`Cb^2`$ in the total narrow width, using the positive derivative in the defining equation for $`c`$, offsets this excess. The largest and smallest real roots of $`\det(zI-h)`$ are within $`[-W,W]`$ by the phase bound and symmetry.

The narrow poles share one scalar multiplier $`v=e^{-iTy_1-aT}`$ at the deadline. With $`P_0`$ the spectral projection of the broad pole, the propagator is

```math
K=v I+(e^{-AT}-v)P_0.
```

The projection can be nonorthogonal. Its norm remains bounded as $`N`$ grows. To verify this, put $`m_h(z)=\langle1|(zI-h)^{-1}|1\rangle`$ and $`F^\#(z)=\overline{F(\overline z)}`$. The rank-one resolvent identity at $`z_0`$ gives

```math
\|P_0\|=\frac{\|(z_0I-h)^{-1}|1\rangle\|^2}{|m_h'(z_0)|}
=\frac{|F^\#(z_0)|}{2A|F'(z_0)|}
=\prod_{j=1}^{N-1}\sqrt{\frac{y_j^2+(A+a)^2}{y_j^2+(A-a)^2}}.
```

For the middle equality, $`1+i\gamma m_h(z)=2F(z)/(F(z)+F^\#(z))`$ and $`\mathrm{Im}m_h(z_0)=1/\gamma`$. The last product is at most $`[(A+a)/(A-a)]^{N-1}=O(1)`$, since $`A`$ tends to a positive constant and $`a=O(1/N)`$.

The squared singular values of $`K`$ equal $`|v|^2`$ except in at most two directions, because $`K^\dagger K-|v|^2 I`$ has range in the span of the ranges of $`P_0`$ and $`P_0^\dagger`$. The exceptional values are $`O(|v|^2)`$ by the projection bound. Since $`b^2\ln N=o(1)`$, $`|v|^2=(\lambda/N)(1+o(1))`$. It follows that $`\prod_j(1-p_j)\to e^{-\lambda}`$. The [complete-channel upper bound](complete-reset.md#finite-time-lower-and-upper-bounds) gives the matching half-diamond error. Monotonicity in time and continuity of the limiting curve give the fixed-error expansion.

The result concerns ideal static quadratic couplings at fixed $`W,\kappa`$. The second-order static cutoff at $`W=\kappa/\pi`$ and tolerance to coupling errors in the unequal-width construction remain open. Under [time-dependent control](switched-reset.md), the threshold for the full sink rate drops to $`\kappa/4`$, with a distinct [critical delay](critical-delay.md) at equality.
