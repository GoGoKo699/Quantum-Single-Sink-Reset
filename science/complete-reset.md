# Complete reset and a single-sink converse

[Model and resources](model.md) · [Static coupling design](static-design.md) · [Sharp cutoff](cutoff.md)

Write $`P_1=|1\rangle\langle1|`$ for the lossy site on the one-particle space. The occupation of an isolated lossy site decays as $`e^{-\kappa t}`$. For a deterministic number-conserving quadratic Hamiltonian with one-particle matrix $`h(t)`$, define

```math
\dot K(t)=\bigl[-i h(t)-\tfrac{\kappa}{2}P_1\bigr]K(t),
\qquad K(0)=I.
```

This contraction determines the entire spin channel up to vacuum-preserving input and output unitaries. In particular, its singular values determine the half-diamond distance from vacuum replacement. The spin dilation below establishes this reduction on the full matrix algebra, including inputs entangled with a reference.

## Full spin dilation

Keep the Jordan–Wigner ordering of the input spins. For the proof, introduce fresh vacuum fermions before the spins in the global occupation order, with the fresh fermions listed in order of use. On one short time step $`\Delta t`$, apply a number-conserving beam splitter between the next fresh mode and spin 1 with one-particle retained amplitude $`a=e^{-\kappa\Delta t/2}`$. In the ordinary occupation tensor product its two Kraus operators on the spins are

```math
I-(1-a)c_1^\dagger c_1,
\qquad \sqrt{1-a^2}\,c_1,
```

up to a phase on the second Kraus operator. To see the cancellation, write $`b_j`$ for the active bath annihilator and $`\widetilde c_1`$ for the global register annihilator. The hopping term is $`b_j^\dagger\widetilde c_1=\sigma_j^+\bigl(\prod_{r\gt j}Z_r\bigr)\otimes c_1`$, with identities on earlier bath modes and the product over later bath modes. Those later modes are still vacant. This gives the same spin operators even when the spins and earlier outgoing modes are entangled. The Kraus map is the exact $`\Delta t`$ loss semigroup for $`\kappa\mathcal D[c_1]`$. The quadratic Hamiltonian acts only on the spins, since the two external Jordan–Wigner strings cancel in every number-conserving term. Alternating the Hamiltonian and loss steps therefore converges to the stated Lindblad dynamics. Finite-dimensional norm convergence also holds in the presence of a reference. For time-dependent $`h(t)`$, one may approximate an integrable Hermitian matrix function by piecewise-constant ones and use continuity of the solution in the integrated norm.

The one-particle columns of the joint unitary associated with the initial spin modes form an isometry $`\binom{B}{K}`$, with the bath rows first and $`B^\dagger B=I-K^\dagger K`$. The spin input is mapped by the fermionic Fock lift of this isometry, whose action on the $`n`$-particle sector is its $`n`$th exterior power. A change of bath basis replaces $`B`$ by $`\sqrt{I-K^\dagger K}`$, with unused vacuum rows padded or removed as needed. This canonical representative is continuous in $`K`$ at fixed register size, including singular directions with zero bath amplitude. The finite-step construction and its limit thus yield the same formula on the full spin matrix algebra.

Use a singular value decomposition $`K=U\mathrm{diag}(\sqrt{p_i})V^\dagger`$. The Fock lifts of $`V`$ and $`U`$ give the input and output singular bases. Both preserve the vacuum, so either basis change leaves the distance from vacuum replacement invariant. In these bases the isometry maps an occupied set $`A`$ to

```math
|A\rangle \longmapsto
\sum_{S\subseteq A}\sigma(S,A)
\left[\prod_{i\in S}\sqrt{1-p_i}\right]
\left[\prod_{i\in A\setminus S}\sqrt{p_i}\right]
|S\rangle_E\,|A\setminus S\rangle.
```

Here $`S`$ denotes the lost subset, the bath is ordered before the register, and $`\sigma(S,A)\in\{-1,1\}`$ is the resulting wedge-reordering sign. For $`S=A`$ that sign is positive. The singular values therefore describe register populations directly. The formula also retains the action on coherences, which is needed for the [cutoff witness](cutoff.md#reference-witness).

For completeness, the single-particle density matrix of any spin input, with entries $`C_{ij}=\mathrm{Tr}(\rho c_j^\dagger c_i)`$, obeys $`C\mapsto KCK^\dagger`$. This follows by transforming the bilinears through the quadratic unitary and taking the bath vacuum expectation. The anticommutation rules imply $`0\preceq C\preceq I`$, so the output mean particle number is bounded by $`\mathrm{Tr}(K^\dagger K)`$. The dilation specifies the entire channel beyond this covariance identity.

## Finite-time lower and upper bounds

Let $`d(\Phi_t)=\tfrac12\|\Phi_t-\mathcal R_N\|_\diamond`$, where $`\mathcal R_N`$ replaces the register by the vacuum. The filled register has vacuum probability precisely $`\prod_i(1-p_i)`$ after propagation. Measuring vacuum versus any excitation on that output gives

```math
1-\prod_i(1-p_i)\ \le\ d(\Phi_t).
```

The determinant identity for the linear differential equation gives $`\prod_i p_i=|\det K(t)|^2=e^{-\kappa t}`$. If some $`p_i=1`$ the filled input remains outside the vacuum with certainty. Otherwise apply Jensen's inequality to the strictly concave function $`x\mapsto\ln(1-e^x)`$ on $`x\lt 0`$ to obtain

```math
1-(1-e^{-\kappa t/N})^N\ \le\ 1-\prod_i(1-p_i).
```

This determinant bound is also used in [Noise-Assisted Fermionic Reset](https://github.com/GoGoKo699/Noise-Assisted-Fermionic-Reset/blob/966a4024b1bee9a8583c98aa501cdf62b9e8389a/science/reset_theorem.md). Here equality in the vacuum-probability step identifies the engineering target. It requires all $`p_i`$ equal, which the [static design](static-design.md) attains at its revivals.

To get an upper bound valid with a reference, compare the dilation in singular bases with the vacuum-replacement dilation $`|A\rangle\mapsto|A\rangle_E|\varnothing\rangle`$. Their overlap operator on the input basis is positive diagonal, with entry $`\prod_{i\in A}\sqrt{1-p_i}`$ on $`|A\rangle`$. Its minimum is $`\prod_i\sqrt{1-p_i}`$. For every pure spin–reference input, the overlap of the two dilated outputs is at least this minimum. Pure-state trace distance and contractivity under discarding the bath imply the upper bound below. Purifying any mixed input extends the bound to the full diamond distance.

```math
1-\prod_i(1-p_i)\ \le\ d(\Phi_t)\ \le\ \sqrt{1-\prod_i(1-p_i)}.
```

This comparison uses a common mathematical dilation. The protocol runs only the prescribed spin Hamiltonian and the one sink.

## Optimal leading reset time

At a static scalar revival, $`p_i=q=e^{-\kappa t/N}`$ for every mode, and the complete-reset error is at most $`\sqrt{1-(1-q)^N}`$. For fixed $`0\lt \epsilon\lt 1`$, the determinant converse implies that every successful deterministic quadratic schedule has time at least

```math
-\frac N\kappa\ln\bigl[1-(1-\epsilon)^{1/N}\bigr].
```

The static design meets the target at time

```math
-\frac N\kappa\ln\bigl[1-(1-\epsilon^2)^{1/N}\bigr]
```

for sufficiently large $`N`$ at any fixed one-particle norm cap $`W\gt \kappa/\pi`$. This is achieved by designing the revival at the displayed deadline. Its real energy grid has half-width of order $`\kappa/\ln N`$, so the sufficient norm bound for the design eventually fits the cap. A design with fixed nonzero spectral half-width can use the next revival instead, adding at most one revival period of order $`N`$ at fixed spectral width.

Both bounds have leading term $`N\ln N/\kappa`$ and corrections of order $`N/\kappa`$ at fixed error and fixed $`W/\kappa\gt 1/\pi`$. The [sharp cutoff](cutoff.md) resolves the complete-channel error across that time window.
