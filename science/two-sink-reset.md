# Complete reset with two interior fermion losses

For an open chain of N−1 modes with unit nearest-neighbor hopping H, the optimal time to reset the register to vacuum at fixed half-diamond error between zero and one is of order $`N^{5/2}`$ when the only design freedoms are **two static loss sites and one common loss rate**. Choose consecutive sites starting at $`a=\mathrm{round}((3-\sqrt5)N/2)`$ and put $`\sqrt{2\gamma} c_j`$ at each with $`\gamma=N^{-1/2}`$. No Hamiltonian design, switching or dephasing is used.

## Why the reference is controlled

In the [vacuum dilation](complete-reset.md) alternate a short unitary step with a collision at each of the two sites, each time using a new vacuum mode. Put all bath modes before the register, ordered by use. For an interior fermionic loss the strings on previous bath modes cancel and those on later bath modes act on vacuum. The entire register string up to the chosen site remains. Thus on a step of duration h the two loss Kraus operators at site j are

```math
I-(1-e^{-\gamma h})c_j^\dagger c_j,
\qquad \sqrt{1-e^{-2\gamma h}}\,c_j.
```

The product formula on the full matrix algebra gives a passive vacuum channel with one-particle block $`S(t)=\exp[(-iH-\gamma P)t]`$, where P projects onto the two sites. Bare spin-lowering jumps at interior sites would give a different channel.

Let $`p_i`$ be the squared singular values of S. The exterior-power isometry in singular bases gives vacuum probability $`\prod_i(1-p_i)`$ for the filled register. Its overlap operator with the isometry transferring the whole input to the bath is diagonal, with all-lost amplitude $`\prod_{i\in A}\sqrt{1-p_i}`$ on each occupied set A. This is bounded below by the amplitude for the filled register. Comparing purifications including any reference and dropping the bath yields

```math
1-\prod_i(1-p_i)\le D\le\sqrt{1-\prod_i(1-p_i)}
\le\sqrt{\mathrm{Tr}\,S^\dagger S}
```

for half-diamond error D. The determinant alone gives $`\prod_i p_i=e^{-4\gamma t}`$, too little information about the largest survivals.

## How many modes survive?

The [two-site trace bound](https://github.com/GoGoKo699/Sparse-Fermion-Cooling/blob/93dba23ecd904568860f573fffde8caa6cdae376/science/two-sink-reset.md) gives

```math
\mathrm{Tr}\,S(t)^\dagger S(t)\le C (N^{5/2}/t)^3.
```

The key is to localize large responses of the real-frequency resolvent R in gaps of the clean spectrum. Solving the forced sine recurrence separately from both ends bounds the number of gaps with $`\|R\|\ge N^{5/2}/A`$ by O(A) for $`1\le A\le c\sqrt N`$. The rank-two perturbation bounds the integral of the trace of its imaginary part on each gap by twice π. Summing in dyadic ranges and using the vanishing integral of the trace of the fourth resolvent power controls the squared Hilbert–Schmidt norm of the squared resolvent in frequency integral. Plancherel then bounds the time integral of $`t^2\mathrm{Tr}\,S^\dagger S`$, and dissipation gives the displayed estimate.

Thus the time for 0.1 error is at most a constant times $`N^{5/2}`$ even for a full register entangled with an arbitrary reference. The lower bound already holds on one excitation. The [two real-time witnesses](https://github.com/GoGoKo699/Sparse-Fermion-Cooling/blob/63fb62849728896dc05eb41f211ae7e80b2f48b7/science/result.md) force time at least a constant times the larger of $`N^2/\gamma`$ and $`\gamma N^3`$ for any positions and positive common rate. Equal attenuation and the single-endpoint cutoff are unnecessary here. The result gives the order at fixed error and leaves the optimal constant open.

[Return to the project](../README.md)

[Companion analysis in Sparse-Fermion-Cooling](https://github.com/GoGoKo699/Sparse-Fermion-Cooling/blob/93dba23ecd904568860f573fffde8caa6cdae376/science/two-sink-reset.md). Count the clean spectral gaps near large response peaks. Explain how the fourth moment avoids a dimension factor.
