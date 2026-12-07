# From Watrous to single-sink quantum reset

Consider an unknown state on a spin chain that you want to return to the
vacuum. Only one endpoint can release excitations. A successful reset must
prepare the entire register in the vacuum and preserve the marginal state of
any external reference. In the ideal output the register and reference are
uncorrelated.

The educational anchor is **John Watrous, *The Theory of Quantum
Information***, Cambridge University Press, April 2018. Section numbers
refer to the author's January 2018 prepublication manuscript. The links give
direct access to the manuscript and its contents.
[Author's page](https://cs.uwaterloo.ca/~watrous/TQI/) ·
[Manuscript contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)

## Targeted reading

Use the relevant sections alongside the [milestone map](MILESTONES.md).
The articles supporting the physics and spectral construction appear in
the research references.

| Project use | What to take from the anchor | Manuscript |
|---|---|---|
| One-particle modes and singular values | Unitary changes of basis, the singular value decomposition, and the distinction between trace and operator norms. | [§§1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) |
| Input, output, and reference | Density operators, partial traces, and purifications. | [§§2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| Vacuum loss and reset | Complete positivity, Kraus maps, and Stinespring representations. | [§§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| Reading the reset error | Trace-distance discrimination together with the pure-state fidelity and its purification interpretation. | [§§3.1.1, 3.2.1–3.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| Whole-register channel error | The channel-discrimination experiment and the completely bounded trace norm. | [§§3.3.1–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| Comparing two distributions of lost excitations | Relative entropy as a quantitative measure of the difference between classical distributions. | [§§5.1.1–5.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) |

Watrous supplies the state and channel formalism. The project supplies the
Jordan–Wigner representation, the vacuum-collision dilation of the spin
process, the inverse spectral design, and the proof of its reset profile.
The [weak-coupling extension](../science/weak-coupling-reset.md) uses the same
channel-distance argument for unequal attenuation. Follow the singular-basis
analysis in §§1.1.2–1.1.3 and compare the product of eigenvalue moduli with
the product of leading singular values before applying the reference witness.

## Notation and the physical task

| Anchor convention | Project convention | Meaning |
|---|---|---|
| $`\mathcal X`$ and $`\mathcal Y`$ | $`S`$ for input and output | The same $`2^N`$-dimensional spin register appears at both ends of the channel. |
| A second factor in a purification or channel test | $`R`$ | The reference is untouched by the physical evolution. |
| Stinespring operator and environment | The spin dilation and its vacuum environment | Tracing out the environment gives the complete channel on the ordinary spin matrix algebra. |
| $`\lVert X\rVert_1`$ and $`\lVert X\rVert_\infty`$ | The same trace and operator norms | Trace norm measures state distinguishability. Operator norm measures coherent strength or largest survival amplitude. |
| Completely bounded trace norm | $`\lVert\cdot\rVert_\diamond`$ | It measures the channel difference when inputs may be entangled with a reference. The project takes half this norm as its error. |

The target channel sends $`X`$ to $`\mathrm{Tr}(X)\lvert\mathrm{vac}\rangle\langle\mathrm{vac}\rvert`$.
Its action on an entangled input
$`\rho_{SR}`$ is the product of the vacuum projector on $`S`$ and the initial
reference marginal $`\rho_R`$. The one-particle matrix $`h`$ encodes the spin
couplings, and $`P_1`$ projects onto the endpoint in that sector. The
occupation loss rate at the endpoint is $`\kappa`$. The corresponding
one-particle amplitude decay term is $`-\kappa P_1/2`$.
[Model](../science/model.md)

## A one-spin reference test

For one spin with no hopping, let $`q=e^{-\kappa t}`$ be the survival
probability of the excited state. A vacuum collision gives the Kraus
operators

```math
A_0=\lvert 0\rangle\langle0\rvert+\sqrt q\,\lvert1\rangle\langle1\rvert,
\qquad
A_1=\sqrt{1-q}\,\lvert0\rangle\langle1\rvert.
```

Start with $`\lvert\psi\rangle=(\lvert01\rangle+\lvert10\rangle)/\sqrt 2`$ on
$`S R`$. The actual and ideal outputs have the same reference marginal
$`I_R/2`$. The actual output has coherence $`\sqrt q/2`$ between
$`\lvert01\rangle`$ and $`\lvert10\rangle`$, and the ideal output has zero
coherence there. The output difference in that block is

```math
\begin{pmatrix}
0 & \sqrt q/2 \\
\sqrt q/2 & q/2
\end{pmatrix}.
```

The remaining nonzero block is the scalar $`-q/2`$ on $`\lvert00\rangle`$.
Adding the absolute eigenvalues and dividing by two gives the trace
distance $`(\sqrt{q^2+4q}+q)/4`$. A filled spin instead has vacuum error
$`q`$. At small $`q`$ the reference therefore reveals a residual error of
order $`\sqrt q`$. The test has a fixed total excitation number across the
spin and reference. The large-register cutoff proof builds a different
reference test by purifying occupation configurations in the singular basis.
[Reference-sensitive cutoff](../science/cutoff.md)

## A two-spin coupling check

Take identical zero onsite fields and real hopping $`J`$. The eigenvalues
of $`M=h-i\kappa P_1/2`$ are

```math
-\frac{i\kappa}{4}\pm\sqrt{J^2-\kappa^2/16}.
```

For any specified $`T\gt 0`$, choosing
$`J=\sqrt{(\pi/T)^2+\kappa^2/16}`$ makes both phases at time $`T`$ equal to $`-1`$.
The one-particle propagator is then $`K(T)=-e^{-\kappa T/4}I`$, so the
survival probability of every one-particle input is $`q=e^{-\kappa T/2}`$.
Starting with both spins occupied, the probability of a completely empty
register is $`(1-q)^2`$. The two-spin coupling is also the minimum coherent
norm needed for exact isotropy at that deadline.
[Static spectral design](../science/static-design.md) ·
[Complete reset](../science/complete-reset.md)

## From an isometry to the whole register

For $`N`$ sites, vacuum collisions and coherent hopping produce a
one-particle isometry with two parts. $`K(t)`$ maps input amplitudes into
the spins, and an environment map $`B(t)`$ carries the rest, with
$`B^*B=I-K^*K`$. The full spin channel comes from lifting this isometry
to antisymmetric occupation sectors and tracing out the environment.
The antisymmetry fixes the signs of loss amplitudes. An environment
ordering makes this a dilation on the ordinary spin tensor product,
including off-diagonal terms between occupations.
[Complete reset](../science/complete-reset.md)

If all $`N`$ input modes are filled and the survival probabilities in a
singular basis are $`p_1,\ldots,p_N`$, the probability of the vacuum is
$`\prod_j(1-p_j)`$. The endpoint fixes $`\prod_jp_j=e^{-\kappa t}`$.
At fixed product, equal $`p_j`$ maximize the filled-input vacuum
probability. Engineering a common attenuation at a finite time attains
that benchmark. The bound from the filled input and a reference-aware
upper bound already give the same leading reset time. The sharper
profile requires the additional reference witness in the cutoff argument.
[Complete reset](../science/complete-reset.md) ·
[Reference-sensitive cutoff](../science/cutoff.md)

The inverse spectral step differs from the channel steps. It uses the
endpoint resolvent to reconstruct a real tridiagonal Hamiltonian with the
desired decay eigenvalues. Once the coherent phases coincide at the
deadline, even a nonnormal generator gives scalar attenuation. The
spectral proof characterizes the least coherent strength for this
condition, and a perturbation argument tracks the effect of errors in
the designed Hamiltonian.
[Static spectral design](../science/static-design.md) ·
[Coupling precision](../science/precision.md)
