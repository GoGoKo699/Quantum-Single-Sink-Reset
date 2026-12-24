# Switching the couplings of a single-sink register

[Model](model.md) · [Spin channel](complete-reset.md) · [Reference lower bound](cutoff.md) · [Critical delay](critical-delay.md)

A lossy pair has two qualitatively different behaviors. With sufficiently strong exchange, a finite pulse can make the amplitude on the second site vanish for an excitation starting there. The first site can then decay while a fresh mode moves into place. For weaker exchange the second-site amplitude never crosses zero. A bound on the rotation of the loss direction shows why even arbitrary hopping among many sites cannot bypass this distinction.

## Optimal reset time

Allow any deterministic, piecewise continuous number-conserving quadratic control with one-particle norm bounded by $`W`$ at every time. The endpoint has a single continuous vacuum sink of occupation rate $`\kappa`$. Take $`N\to\infty`$ with $`W,\kappa\gt0`$ and the target half-diamond error $`0\lt\epsilon\lt1`$ fixed. Write $`\gamma=\kappa/2`$ and let $`T^*`$ be the infimum reset time.

**Below threshold**, for $`0\lt W\lt\gamma/2`$, put $`2c=\gamma-\sqrt{\gamma^2-4W^2}`$. Then

```math
T^*=\frac{N}{2c}\ln N+O(N).
```

**At threshold**, for $`W=\gamma/2`$, the two decay exponents of the pair coalesce. The optimal time includes a second term from the delay at critical damping.

```math
T^*=\frac{N}{\gamma}
\bigl(\ln N+2\ln\ln N\bigr)+O(N).
```

**Above threshold**, for $`W\gt\gamma/2`$, the full sink rate is available. At $`T=N\ln(N/\lambda)/\kappa`$, fixed $`\lambda\gt0`$, the infimum error tends to $`\sqrt{1-e^{-\lambda}}`$. Thus

```math
T^*=\frac{N}{\kappa}
\bigl[\ln N-\ln(-\ln(1-\epsilon^2))\bigr]+o(N).
```

A switched, zero-field nearest-neighbor XX chain attains all three laws. The lower bounds allow long-range hopping and arbitrary onsite terms within the same norm cap. All times include transport. No ancillas, bath records or extra dissipators are required. The schedules assume calibrated couplings and times, with no additional switching latency or bound on slew rate.

The leading rate $`\lim N\ln N/T^*`$ doubles from $`\kappa/2`$ at the threshold to $`\kappa`$ for every fixed larger cap. The order of limits matters. In particular the first-zero pulse duration diverges as the cap approaches threshold from above. The result leaves open the finite-size crossover and the exact order-$`N`$ offsets at and below threshold.

## Route the modes on a path

During each of $`N-1`$ pulses, turn on only bond $`(1,2)`$ at real hopping $`W`$. For amplitudes ordered as port, second site, the propagator is

```math
A(t)=\exp\!\left[t
\begin{pmatrix}
-\gamma&-iW\\
-iW&0
\end{pmatrix}\right].
```

Between pulses, decouple the port from site 2. On sites 2 through $`N`$, run the disjoint bonds starting at even sites and then those starting at odd sites. Each layer takes $`\pi/(2W)`$ at strength $`W`$ and swaps one-particle labels up to phases. Each matching has norm at most $`W`$. The port keeps decaying during both layers. The schedule uses two matching layers in each of the $`N-2`$ gaps, with $`N-2`$ individual bond exchanges per gap.

One application of the two layers is a single cycle on the $`N-1`$ labels. Indeed, the transpositions use each edge of a tree once. Each new edge connects two different components of the previous forest, merging two permutation cycles. Repeating the cycle between pulses presents every label to site 2 exactly once. This costs $`\pi/W`$ per gap, including any empty layer. The known phases and final label permutation can be absorbed in the input and output bases. The [spin dilation](complete-reset.md) accounts for fermionic exchange signs when lifting the singular values to the full channel.

## Above threshold

Let $`\nu=\sqrt{W^2-\gamma^2/4}`$. The second diagonal entry of $`A(t)`$ is

```math
e^{-\gamma t/2}
\left(\cos(\nu t)+\frac{\gamma}{2\nu}\sin(\nu t)\right).
```

Use its first zero,

```math
s=\frac{\pi-\arctan(2\nu/\gamma)}{\nu}.
```

Then $`A(s)`$ has diagonal entries $`a,0`$ and equal off-diagonal entries $`b`$, with $`|b|^2=e^{-\gamma s}`$ by the determinant. The port can retain amplitude from the previous pulse. Its direct survival amplitude is $`a=-(\gamma/W)e^{-\gamma s/2}`$, obtained from the first diagonal entry by reversing the sign of the sine term. The damping regimes of the pair are [established physics](../references/RELATED_WORK.md#damped-exchange-and-switching).

At the stated deadline $`T`$ use $`N`$ equal intervals of port decay, one before the first pulse and one after each pulse, of duration

```math
d=\frac{T-(N-1)s}{N}.
```

Eventually $`d\ge\pi/W`$, so transport fits entirely inside the intervening intervals. Set $`z=e^{-\gamma d}`$. For input amplitudes $`y_0`$ at the port and $`y_j`$ in visitation order, the port after each decay interval and the outgoing labels satisfy

```math
\begin{aligned}
x_0&=zy_0,\\
x_j&=z(a x_{j-1}+b y_j),\\
y'_j&=b x_{j-1}.
\end{aligned}
```

The final port output is $`x_{N-1}`$. Let $`q_j`$ be the squared norm of the row taking the input vector to $`x_j`$. The two terms use disjoint input labels, so

```math
q_0=z^2,\qquad
q_j=z^2(|a|^2 q_{j-1}+|b|^2).
```

Since $`z^2=O(1/N)`$, this gives $`q_j=z^2|b|^2+O(z^4)`$ uniformly for $`j\ge1`$. The sum of squared singular values of the complete propagator $`K`$ is

```math
\begin{aligned}
\|K\|_F^2
 &= |b|^2\sum_{j=0}^{N-2}q_j+q_{N-1}\\
 &= (N-2)|b|^4z^2+O(Nz^4+z^2)\\
 &\longrightarrow \lambda ,
\end{aligned}
```

using $`|b|^4z^2=(\lambda/N)e^{-2\gamma s/N}`$. Also $`\|K\|=O(z)`$ in operator norm. Indeed, summing the recurrence for a single input yields

```math
(1-2z^2)\sum_j |x_j|^2\le 2z^2\|y\|^2.
```

Every output uses one of these amplitudes, each used only once, with a coefficient of modulus at most one. Thus the squared singular values $`p_i`$ have vanishing maximum and sum tending to $`\lambda`$. It follows that $`\prod_i(1-p_i)\to e^{-\lambda}`$. The [dilation upper bound](complete-reset.md#finite-time-lower-and-upper-bounds) and the [reference lower bound](cutoff.md#all-deterministic-quadratic-controls) agree in the limit. Monotonicity under continued vacuum-preserving evolution and continuity of the limiting profile give the stated fixed-error time.

## At and below threshold

Extend the definition of $`c`$ by $`c=\gamma/2`$ at threshold. Couple the port to each fresh label for the same duration $`\tau`$. Let $`a_\tau=\|A(\tau)\|\le1`$. During each pulse the squared amplitudes of the two outputs sum to at most $`a_\tau^2`$ times the squared input norm of the pair. Adding these inequalities cancels the intermediate port terms, since each next port input has modulus at most the preceding port output. Consequently $`\|K\|\le a_\tau`$.

Below threshold the pair generator has two distinct eigenvalues $`-c`$ and $`-(\gamma-c)`$. At equality, subtracting the repeated eigenvalue gives a square-zero matrix. For fixed parameters there is a constant $`C`$ such that

```math
a_\tau\le
\begin{cases}
C e^{-c\tau}, & W\lt\gamma/2,\\
C(1+\gamma\tau)e^{-c\tau}, & W=\gamma/2.
\end{cases}
```

The channel error is at most $`\sqrt N\,a_\tau`$ by the dilation bound. Choose $`2c\tau=\ln N+C_\epsilon`$ below threshold and add $`2\ln\ln N`$ to the right side at equality. A sufficiently large constant $`C_\epsilon`$ at fixed rates ensures the target error for all large $`N`$. Total time is $`(N-1)\tau+(N-2)\pi/W`$, proving the upper bounds.

## A moving subspace bounds every control

For the converse with $`W\le\gamma/2`$, pass to the interaction picture of the coherent evolution $`U`$, with $`\dot U=-ih(t)U`$. Denote the transformed propagator again by $`K`$. The moving port $`p=U^\dagger|1\rangle`$ obeys

```math
\dot K=-\gamma pp^\dagger K,\qquad
\|(I-pp^\dagger)\dot p\|\le W.
```

The speed on the right measures only the direction of a unit vector, ignoring its phase. Consider the initial modes orthogonal to the port. Their image $`V(t)=K(t)p(0)^\perp`$ has a unit normal $`v`$ obtained by normalizing $`(K^\dagger)^{-1}p(0)`$. Write $`\cos\theta=|v^\dagger p|`$ for the angle between their lines. The normal evolves by

```math
\dot v=\gamma(pp^\dagger-\cos^2\theta\,I)v.
```

This turns the normal toward the port. Choose the phase of $`p`$ so that $`v^\dagger p=\cos\theta`$. For $`0\lt\theta\lt\pi/2`$, set $`u=(v-p\cos\theta)/\sin\theta`$. Differentiating gives

```math
\dot\theta=-\gamma\sin\theta\cos\theta
-\mathrm{Re}(u^\dagger\dot p).
```

In particular $`\dot\theta\le W-\gamma\sin\theta\cos\theta`$. Angles are absolutely continuous, and at alignment the inequality still holds almost everywhere by the speed bound. Starting at zero, scalar comparison keeps $`\theta`$ below or at the smaller root $`\theta_*`$ of $`\gamma\sin\theta_*\cos\theta_*=W`$. The root is a constant solution of the scalar equation. Comparison uses a Lipschitz right side and includes the double root $`\theta_*=\pi/4`$. It also justifies staying in the phase chart above.

Choose a parallel orthonormal frame $`E`$ for $`V`$, for instance by solving $`\dot E=-v\dot v^\dagger E`$ from an orthonormal basis at zero. Differentiation preserves $`v^\dagger E=0`$ and $`E^\dagger E=I`$, with $`E^\dagger\dot E=0`$. The restriction $`B=E(t)^\dagger K(t)E(0)`$ then obeys

```math
\begin{aligned}
\dot B&=-rqq^\dagger B,\\
q&=E^\dagger p/\sin\theta,\\
r&=\gamma\sin^2\theta\le\gamma\sin^2\theta_*=c .
\end{aligned}
```

At alignment $`r=0`$ and the unit vector $`q`$ is immaterial. These coordinates are only for the proof and require no hardware operations.

For any successful schedule the [filled-input bound](complete-reset.md#finite-time-lower-and-upper-bounds) implies $`\|B\|_F^2\le\|K\|_F^2\le-\ln(1-\epsilon)`$. Apply the arithmetic–geometric mean inequality to the $`N-1`$ squared singular values of $`B`$. With the determinant identity this gives

```math
\begin{aligned}
cT\ge\int_0^T r\,dt
 &=-\ln|\det B(T)|\\
 &\ge\tfrac12(N-1)\ln N-O(N).
\end{aligned}
```

This proves the leading lower bound. At equality of the coupling and damping scales, a schedule must also pay for changing the direction of $`q`$ often enough to damp all the modes. The [critical delay proof](critical-delay.md) shows that this costs the full extra term in the pair protocol.

## Comparison with fixed couplings

In the interval $`\kappa/4\lt W\lt\kappa/\pi`$, the switched path uses the entire asymptotic sink rate. The [best static rate](weak-coupling-reset.md) is strictly smaller even with long-range hopping. At and below $`\kappa/4`$ switching also strictly improves the leading coefficient. Indeed $`c(\gamma-c)=W^2`$, so $`c/W=W/(\gamma-c)\gt\arctan(W/(\gamma-c))`$. Monotonicity of the static width equation puts its solution strictly below $`c`$. Both rates are asymptotic to $`4W^2/\kappa`$ in the strong-loss limit.
