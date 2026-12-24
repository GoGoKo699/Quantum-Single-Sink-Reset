# Why the critical delay is unavoidable

[Switched reset theorem](switched-reset.md) · [Moving subspace](switched-reset.md#a-moving-subspace-bounds-every-control) · [Channel bounds](complete-reset.md)

At $`W=\kappa/4`$ a single pair decays with a linear prefactor multiplying the exponential. This gives the pulse protocol a delay proportional to $`N\ln\ln N`$. To show that every controller pays it, we have to explain why another direction of hopping cannot spread the loss more evenly.

Use time in units of $`1/W`$ throughout the proof, so that $`W=1`$, $`\gamma=\kappa/2=2`$ and $`c=1`$ in the scaled equations. Set $`m=N-1`$ and $`L=\tfrac12\ln N`$. In the moving subspace of initially off-port modes the restriction $`B`$ evolves by $`\dot B=-rqq^\dagger B`$. Define

```math
\begin{aligned}
\delta&=\pi/4-\theta,\\
r&=1-\sin(2\delta),\\
D&=\int_0^T\sin(2\delta)\,dt.
\end{aligned}
```

Thus $`D`$ measures the shortfall from the largest available logarithmic volume loss in this subspace. At fixed half-diamond error below one the [moving-subspace estimate](switched-reset.md#a-moving-subspace-bounds-every-control) gives

```math
T-D=-\ln|\det B(T)|\ge m L-O(N).
```

We prove $`D\ge N\ln L-O(N)`$. The key is that when $`r`$ stays near one, the loss direction $`q`$ can turn through only a small angle in one unit of time. Most of the attenuation in such an interval then falls on a single direction. For complete reset that concentration ceases to help once the direction is sufficiently damped.

## How fast can the remaining loss direction move?

Write $`\sigma=\|(I-qq^\dagger)\dot q\|`$ for the speed of the line of $`q`$ where $`\theta\gt0`$. Recall the phase convention $`v^\dagger p=\cos\theta`$, the unit vector $`u=(v-p\cos\theta)/\sin\theta`$ and the parallel frame $`E`$. The component of $`\dot p`$ perpendicular to both $`p`$ and $`v`$ has norm $`\sin\theta\,\sigma`$. Indeed, differentiate $`p=v\cos\theta+Eq\sin\theta`$. The derivative of $`v`$ lies in the span of $`p,v`$, and each derivative of a frame column is along $`v`$.

The real component of $`\dot p`$ along $`u`$ equals $`-(\dot\theta+\sin 2\theta)`$. The sum of its square and the squared perpendicular component is at most one by the speed cap. Hence, almost everywhere,

```math
\begin{aligned}
\sin^2\theta\,\sigma^2
&\le 1-(\cos(2\delta)-\dot\delta)^2\\
&\le 2(2\delta^2+\dot\delta).
\end{aligned}
```

The last step uses $`1-x^2\le 2(1-x)`$. The angle comparison also gives

```math
\dot\delta\ge -2\sin^2\delta.
```

Fix a small positive constant $`\eta\lt\pi/16`$, independent of $`N`$. Starting at $`\delta(0)=\pi/4`$, mark an interval when $`\delta`$ first falls to $`\eta`$. End it when $`\delta`$ first rises to $`2\eta`$ or the experiment ends. Repeat from each such rise. Denote the interval lengths by $`t_j`$.

Outside the marked intervals, $`\delta\ge\eta`$, so the total unmarked time is $`O_\eta(D)`$. Each completed marked interval contributes at least a constant times $`\eta^2`$ to $`D`$. In fact $`|\dot\delta|\le2`$, and the last rise from $`\eta`$ to $`2\eta`$ takes time at least $`\eta/2`$. There are at most $`O_\eta(D+1)`$ intervals.

On marked intervals $`\sin\theta`$ is bounded below by $`\sin(\pi/8)`$. Integration of the speed bound gives two estimates.

- On any piece of a marked interval of length at most one, $`\int\sigma^2\,dt\le C\eta`$ with an absolute $`C`$. The integrated derivative is the change in $`\delta`$, at most $`2\eta`$.
- Summed over all marked intervals, $`\int\sigma^2\,dt=O_\eta(D+1)`$. Here $`\delta^2`$ is bounded by a constant times $`\sin(2\delta)`$, and we count each endpoint contribution once.

## Concentration on one direction

On a marked interval reset the local clock to zero. Let $`X`$ be the propagator of $`-rqq^\dagger`$ started at identity there. The vector $`w=(X^\dagger)^{-1}q(0)`$ obeys $`\dot w=rqq^\dagger w`$. Set $`b=\|w\|`$. Let $`\psi`$ be the angle between $`w`$ and $`q`$. Normalizing $`w`$ and differentiating the absolute inner product, as for the first moving subspace, gives

```math
\begin{aligned}
\dot\psi&\le \sigma-r\sin\psi\cos\psi,\\
\frac{d}{dt}\ln b&=r\cos^2\psi .
\end{aligned}
```

We have $`r\ge1/2`$ on every marked interval. As long as $`\psi\le\pi/4`$, we have $`r\sin\psi\cos\psi\ge\psi/\pi`$. Since $`\psi(0)=0`$,

```math
\psi(t)\le\int_0^t e^{-(t-s)/\pi}\sigma(s)\,ds.
```

Break the integral into unit windows back from $`t`$ and apply Cauchy–Schwarz on each. The result is at most $`\sqrt{C\eta}/(1-e^{-1/\pi})`$. Choose $`\eta`$ so this is strictly below $`\pi/4`$. Continuity rules out a first crossing, so the estimate holds on the whole interval. Cauchy–Schwarz with the exponential weight followed by integration in $`t`$ also yields $`\int\psi^2\le\pi^2\int\sigma^2`$.

For a contraction let a singular value $`s_i`$ have logarithmic loss $`-\ln s_i`$. The largest such loss of $`X`$ is at least $`\ln b`$ since the initial vector has unit norm. The sum of all losses is $`\int r`$. All except the largest therefore sum to at most

```math
\int r\sin^2\psi\,dt\le\pi^2\int\sigma^2\,dt.
```

The exceptional direction can differ between intervals. The next step accounts for such changes without aligning their singular bases.

## Limit the credit given to one direction

For an invertible contraction $`Y`$ on the $`m`$ modes define

```math
F_L(Y)=\sum_i\min\{-\ln s_i(Y),L\}.
```

**Product inequality.** For any finite product of such contractions, $`F_L`$ of the product is at most the sum of $`F_L`$ of the factors. To see this, replace each singular value below $`e^{-L}`$ in every factor by one, retaining the singular vectors. If $`k`$ values are replaced in total, telescoping shows that the original product $`Y`$ and modified product $`Z`$ differ by rank at most $`k`$. When $`k\ge m`$ the inequality is immediate. Otherwise, in decreasing order,

```math
s_i(Y)\ge s_{i+k}(Z),\qquad 1\le i\le m-k.
```

Indeed, intersect the span of the first $`i+k`$ right singular vectors of $`Z`$ with the kernel of $`Y-Z`$. This gives at least $`i`$ dimensions on which $`\|Yx\|\ge s_{i+k}(Z)\|x\|`$ for every vector $`x`$. Apply the variational characterization of singular values. The first $`m-k`$ terms of $`F_L(Y)`$ therefore cost at most $`-\ln|\det Z|`$. The remaining terms cost at most $`kL`$. Their combined bound is the sum of the truncated losses of the original factors, proving the inequality.

For the final restriction $`B(T)`$, the shortfall of $`F_L`$ from $`mL`$ is at most $`e^{2L}\|B(T)\|_F^2=O(N)`$, using $`\max\{0,\ln x\}\le x^2`$ and the filled-input test. Apply the product inequality across the marked and unmarked intervals. Unmarked intervals contribute at most their duration. Each marked interval has one loss contributing at most $`\min(t_j,L)`$, since $`r\le1`$. The other losses contribute $`O_\eta(D+1)`$ in total. Thus

```math
\sum_j\min(t_j,L)\ge mL-O_\eta(N+D).
```

## The cost of approaching critical damping

At the start of each marked interval $`\delta=\eta`$. Since $`\dot\delta\ge-2\sin^2\delta`$, the local elapsed time $`s`$ satisfies $`\cot\delta(s)\le\cot\eta+2s`$. This bound also prevents reaching zero in finite time. For $`x=\cot\delta\ge1`$, the function $`2x/(1+x^2)=\sin(2\delta)`$ decreases in $`x`$. With $`a=\cot\eta`$, the interval's deficit is therefore at least

```math
f(t_j)=\frac12\ln\frac{1+(a+2t_j)^2}{1+a^2}.
```

This increasing concave function vanishes at zero and satisfies $`f(L)\ge\ln L-C_\eta`$. Hence $`f(t_j)\ge f(L)\min(t_j/L,1)`$. Summation gives, for large $`N`$,

```math
D\ge(\ln L-C_\eta)
\left(m-\frac{C'_\eta(N+D)}{L}\right).
```

Moving the term proportional to $`D`$ to the left and dividing by $`1+O_\eta((\ln L)/L)`$ costs at most $`O_\eta(N)`$ in this lower bound, since $`(\ln L)^2/L`$ tends to zero. We obtain $`D\ge N\ln\ln N-O(N)`$. Consequently the scaled time is at least $`N(\tfrac12\ln N+\ln\ln N)-O(N)`$. Dividing by the physical $`W=\gamma/2`$ gives the [claimed critical time](switched-reset.md#optimal-reset-time), matching the switched path through the second term.
