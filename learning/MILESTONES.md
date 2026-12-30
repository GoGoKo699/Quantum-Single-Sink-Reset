# Project understanding map

The 30 milestones form a shared route through the science. The first 12 build the background for complete-channel reset from local loss. The next 18 follow the determinant bound, static construction, sharp cutoff, precision analysis and switched protocol. The [Watrous bridge](WATROUS_BRIDGE.md) connects the quantum-information foundations to this project.

| Phase | Milestones | Route |
|---|---|---|
| Background and preliminaries | [M01](#m01-vacuum-and-occupied-states)–[M05](#m05-modes-that-survive-the-longest) | From a single occupied configuration to finite-time survival in the one-particle sector. |
| Background and preliminaries | [M06](#m06-a-dilation-for-a-vacuum-collision)–[M12](#m12-the-complete-reset-design-problem) | From vacuum collisions to a whole-register task with an external reference. |
| Narrative and innovation | [M13](#m13-the-fixed-product-of-survival-probabilities)–[M20](#m20-the-coherent-norm-frontier) | From the determinant constraint to the minimum strength of a static scalar revival. |
| Narrative and innovation | [M21](#m21-the-leading-reset-time)–[M26](#m26-the-optimal-cutoff-profile) | From the leading reset time to the sharp error profile. |
| Narrative and innovation | [M27](#m27-precision-in-the-coherent-hamiltonian)–[M30](#m30-the-complete-scientific-argument) | Precision, switched exchange, moving loss directions and the critical delay. |

## Phase I. Background and preliminaries

### M01 Vacuum and occupied states

**Central question** What does an empty spin register mean?

**Understanding target** Identify each computational-basis configuration by its occupied sites. Distinguish the zero-excitation vacuum from arbitrary configurations and superpositions.

**Prerequisites** None within this map.

**Conceptual connection** The vacuum is a single global state. A decay guarantee for one site leaves the state of the remaining sites unspecified.

**Canonical sources** [Model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M02 Endpoint loss and its rate

**Central question** How fast can a single spin lose a population?

**Understanding target** Use the endpoint Lindblad jump to identify the decay rate $`\kappa`$ for the occupation and $`\kappa/2`$ for the off-diagonal amplitude.

**Prerequisites** [M01](#m01-vacuum-and-occupied-states)

**Conceptual connection** This convention determines the numerical time coefficient, and a vacuum jump leaves the vacuum unchanged.

**Canonical sources** [Model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M03 Hopping as a coherent resource

**Central question** How are static and switched spin couplings charged?

**Understanding target** Relate passive, nearest-neighbor XX hopping to a tridiagonal one-particle matrix. Interpret its operator norm as the coherent budget, distinct from the norm on the many-spin space.

**Prerequisites** [M01](#m01-vacuum-and-occupied-states), [M02](#m02-endpoint-loss-and-its-rate)

**Conceptual connection** An operator-norm cap bounds each nearest-neighbor entry. A layer of disjoint bonds has norm equal to its largest hopping magnitude. The number of active bonds can grow without increasing the one-particle norm.

**Canonical sources** [Model](../science/model.md) · [Static spectral design](../science/static-design.md) · [Matching layers](../science/switched-reset.md#route-the-modes-on-a-path)

### M04 The one-particle propagator

**Central question** What equation tracks a surviving excitation?

**Understanding target** Identify the endpoint damping term in the generator for $`K(t)`$ and explain why $`K(t)`$ is a contraction even for time-dependent Hermitian hopping.

**Prerequisites** [M02](#m02-endpoint-loss-and-its-rate), [M03](#m03-hopping-as-a-coherent-resource)

**Conceptual connection** The missing squared norm is the probability that the excitation entered the sink. This gives a single-excitation view of the physical evolution.

**Canonical sources** [Model](../science/model.md) · [Complete reset](../science/complete-reset.md)

### M05 Modes that survive the longest

**Central question** What is the worst surviving direction at a specified time?

**Understanding target** Use singular values to read the largest and smallest single-particle survival probabilities of $`K(t)`$.

**Prerequisites** [M04](#m04-the-one-particle-propagator)

**Conceptual connection** Singular values answer a finite-time question. Eigenvalues of the dissipative generator describe mode evolution, and nonnormality can complicate the link between the two.

**Canonical sources** [Model](../science/model.md) · [Static spectral design](../science/static-design.md)

### M06 A dilation for a vacuum collision

**Central question** How can one loss event be part of a unitary evolution?

**Understanding target** Describe a passive mixing with a fresh vacuum mode followed by tracing out that mode. Identify the system amplitudes and the complementary amplitudes in the isometry.

**Prerequisites** [M02](#m02-endpoint-loss-and-its-rate), [M04](#m04-the-one-particle-propagator)

**Conceptual connection** Sequential collisions realize the endpoint Lindblad process. Stinespring language also retains a clean comparison with the ideal reset channel.

**Canonical sources** [Watrous bridge](WATROUS_BRIDGE.md) · [Complete reset](../science/complete-reset.md)

### M07 Fermionic occupation sectors

**Central question** How does a one-particle isometry determine many-particle amplitudes?

**Understanding target** Explain why occupied modes transform through antisymmetrized tensor powers and why exchanges can change amplitudes' signs.

**Prerequisites** [M01](#m01-vacuum-and-occupied-states), [M05](#m05-modes-that-survive-the-longest), [M06](#m06-a-dilation-for-a-vacuum-collision)

**Conceptual connection** The Jordan–Wigner and environment orderings let the calculation describe the full spin matrix algebra. This is needed for coherence between occupation configurations.

**Canonical sources** [Complete reset](../science/complete-reset.md)

### M08 The fully occupied input

**Central question** Why can a filled register be analyzed in the singular basis?

**Understanding target** Recognize that a unitary basis rotation changes the filled state by a global phase. After the isometry, compute its vacuum probability as the product of the loss probabilities of its singular modes.

**Prerequisites** [M05](#m05-modes-that-survive-the-longest), [M07](#m07-fermionic-occupation-sectors)

**Conceptual connection** Fermionic mode counting turns the probability of an entirely empty register into one determinant involving $`K(t)`$.

**Canonical sources** [Complete reset](../science/complete-reset.md)

### M09 Reading a global error

**Central question** What can a vacuum test certify?

**Understanding target** Relate the vacuum versus non-vacuum measurement to a lower bound on trace distance. Compare this event with the expectation of the total particle number.

**Prerequisites** [M01](#m01-vacuum-and-occupied-states), [M08](#m08-the-fully-occupied-input)

**Conceptual connection** A small survival probability per mode can coexist with appreciable probability that some mode survives. The whole-register test registers that difference.

**Canonical sources** [Watrous bridge](WATROUS_BRIDGE.md) · [Complete reset](../science/complete-reset.md)

### M10 The reference in a reset guarantee

**Central question** What must happen if the input is entangled with another system?

**Understanding target** Describe the product of the vacuum and the original reference marginal produced by ideal reset. Use half the diamond norm to quantify the largest possible output discrepancy.

**Prerequisites** [M06](#m06-a-dilation-for-a-vacuum-collision), [M09](#m09-reading-a-global-error)

**Conceptual connection** Residual coherences can scale with a survival amplitude even when the population scales with its square. The one-spin example makes the distinction observable.

**Canonical sources** [Watrous bridge](WATROUS_BRIDGE.md) · [Cutoff](../science/cutoff.md)

### M11 The logarithmic time window

**Central question** When does the chance of a survivor change appreciably?

**Understanding target** Track the limit of $`(1-\lambda/N)^N`$ for fixed $`\lambda`$. Explain why survival probability of order $`1/N`$ sets a time centered at $`N\ln N/\kappa`$ if the survival rates are equal.

**Prerequisites** [M08](#m08-the-fully-occupied-input), [M09](#m09-reading-a-global-error)

**Conceptual connection** This locates a candidate cutoff window of order $`N/\kappa`$. A reference-sensitive proof is required to identify the channel-error profile inside that window.

**Canonical sources** [Complete reset](../science/complete-reset.md) · [Cutoff](../science/cutoff.md)

### M12 The complete reset design problem

**Central question** What hardware and inputs enter the main comparison?

**Understanding target** Compare static and switched zero-field chains with one continuous sink, a coherent norm budget, the elapsed time, and a full-register error criterion.

**Prerequisites** [M03](#m03-hopping-as-a-coherent-resource), [M05](#m05-modes-that-survive-the-longest), [M08](#m08-the-fully-occupied-input), [M10](#m10-the-reference-in-a-reset-guarantee), [M11](#m11-the-logarithmic-time-window)

**Conceptual connection** The lower-bound class allows long-range hopping. Explain why a time-dependent path that reaches its limit must account for routing while the port continues to decay.

**Canonical sources** [Model](../science/model.md)

## Phase II. Narrative and innovation

### M13 The fixed product of survival probabilities

**Central question** What quantity is fixed by the sink regardless of the coherent control?

**Understanding target** Differentiate the determinant of $`K(t)`$ and use the trace of the generator to obtain $`\prod_j p_j=e^{-\kappa t}`$.

**Prerequisites** [M04](#m04-the-one-particle-propagator), [M05](#m05-modes-that-survive-the-longest), [M12](#m12-the-complete-reset-design-problem)

**Conceptual connection** Hamiltonian control changes the allocation of survival across modes. Its Hermitian generator contributes only a phase to the determinant.

**Canonical sources** [Complete reset](../science/complete-reset.md)

### M14 The filled-input bound

**Central question** Which allocation of survival is most favorable for emptying the register?

**Understanding target** At fixed product of the survival probabilities, use concavity of $`\log(1-e^x)`$ in the logarithmic variables to derive the optimal filled-input vacuum probability.

**Prerequisites** [M08](#m08-the-fully-occupied-input), [M09](#m09-reading-a-global-error), [M13](#m13-the-fixed-product-of-survival-probabilities)

**Conceptual connection** This bound holds at finite size and for time-dependent quadratic controls. Equality identifies equal attenuation as a concrete design target.

**Canonical sources** [Complete reset](../science/complete-reset.md)

### M15 Choosing damped eigenvalues

**Central question** What spectrum produces the same amplitude on every mode at a specified time?

**Understanding target** Choose a common imaginary part $`-\kappa/(2N)`$ and real parts separated by integer multiples of $`2\pi/T`$.

**Prerequisites** [M04](#m04-the-one-particle-propagator), [M05](#m05-modes-that-survive-the-longest), [M13](#m13-the-fixed-product-of-survival-probabilities), [M14](#m14-the-filled-input-bound)

**Conceptual connection** Common damping shares the sink across modes, while commensurate real frequencies align the coherent phases at the deadline.

**Canonical sources** [Static spectral design](../science/static-design.md)

### M16 Reconstructing the tridiagonal chain

**Central question** How does a target complex spectrum determine real hopping coefficients?

**Understanding target** Read the endpoint resolvent from the real and imaginary parts of the target characteristic polynomial. Explain how its interlacing poles and positive weights define a Jacobi matrix.

**Prerequisites** [M03](#m03-hopping-as-a-coherent-resource), [M15](#m15-choosing-damped-eigenvalues)

**Conceptual connection** An inverse spectral problem turns the target attenuation into a nearest-neighbor Hamiltonian, with the sink left at its specified site and rate.

**Canonical sources** [Static spectral design](../science/static-design.md)

### M17 Zero fields and bounded couplings

**Central question** Why does a symmetric spectrum simplify the hardware?

**Understanding target** Relate reflection symmetry of the real target energies to a symmetric endpoint spectral measure and zero diagonal of the reconstructed Jacobi matrix.

**Prerequisites** [M03](#m03-hopping-as-a-coherent-resource), [M15](#m15-choosing-damped-eigenvalues), [M16](#m16-reconstructing-the-tridiagonal-chain)

**Conceptual connection** The outer resolvent pole bounds the coherent norm and hence every hopping amplitude. A fixed-band design keeps this cost bounded as the chain grows.

**Canonical sources** [Static spectral design](../science/static-design.md)

### M18 Exact scalar attenuation

**Central question** Why can a nonnormal generator still give the same propagation on every state?

**Understanding target** Use diagonalizability and the alignment of the exponentiated eigenvalues at the revival to recover $`K(T)`$ proportional to the identity.

**Prerequisites** [M05](#m05-modes-that-survive-the-longest), [M15](#m15-choosing-damped-eigenvalues), [M16](#m16-reconstructing-the-tridiagonal-chain), [M17](#m17-zero-fields-and-bounded-couplings)

**Conceptual connection** This argument avoids a bound on eigenvector conditioning at the revival. The scalar survival probability makes the filled-input bound an equality there.

**Canonical sources** [Static spectral design](../science/static-design.md) · [Complete reset](../science/complete-reset.md)

### M19 The constraint imposed by one sink

**Central question** Why does any static Hamiltonian with exact isotropy have a scalar revival?

**Understanding target** If $`K(T)`$ is proportional to a unitary, analyze the invariant blocks of its unitary factor. Use rank-one damping and strict contraction at the deadline to show that just one phase block remains.

**Prerequisites** [M04](#m04-the-one-particle-propagator), [M05](#m05-modes-that-survive-the-longest), [M13](#m13-the-fixed-product-of-survival-probabilities), [M18](#m18-exact-scalar-attenuation)

**Conceptual connection** Scalar attenuation forces commensurate generator eigenvalues. This converts a target channel property into a necessary spectral packing condition.

**Canonical sources** [Static spectral design](../science/static-design.md)

### M20 The coherent norm frontier

**Central question** How much coherent strength is required for an exact revival at time $`T`$?

**Understanding target** Connect the phase sum for the extreme resolvent pole to the minimum gaps of the real poles. Explain why the centered equally spaced mesh attains the smallest norm.

**Prerequisites** [M15](#m15-choosing-damped-eigenvalues), [M16](#m16-reconstructing-the-tridiagonal-chain), [M17](#m17-zero-fields-and-bounded-couplings), [M19](#m19-the-constraint-imposed-by-one-sink)

**Conceptual connection** The two-spin example gives the finite-time formula explicitly. Below the norm floor for exact isotropy, a bound on the total width of the narrow eigenmodes controls how much approximate reset is possible.

**Canonical sources** [Static spectral design](../science/static-design.md) · [Weak-coupling phase bound](../science/weak-coupling-reset.md#a-phase-bound-on-the-slow-modes) · [Watrous bridge](WATROUS_BRIDGE.md)

### M21 The leading reset time

**Central question** How do the static design and the lower bound yield the same leading coefficient?

**Understanding target** Convert a small probability of leaving the vacuum into a channel-error upper bound and compare it with the filled-input lower bound at fixed error.

**Prerequisites** [M09](#m09-reading-a-global-error), [M10](#m10-the-reference-in-a-reset-guarantee), [M11](#m11-the-logarithmic-time-window), [M14](#m14-the-filled-input-bound), [M18](#m18-exact-scalar-attenuation), [M20](#m20-the-coherent-norm-frontier)

**Conceptual connection** Above the static norm threshold the two bounds yield the same leading $`N\ln N/\kappa`$ time even when the comparator can vary its passive Hamiltonian in time.

**Canonical sources** [Complete reset](../science/complete-reset.md)

### M22 The cutoff coordinate

**Central question** How can two reset curves share the same leading time but differ at fixed offset?

**Understanding target** Set $`t=(N/\kappa)(\ln N-\ln\lambda)`$ and identify the associated scalar attenuation $`\lambda/N`$. Read the filled-input vacuum probability at this time.

**Prerequisites** [M11](#m11-the-logarithmic-time-window), [M18](#m18-exact-scalar-attenuation), [M21](#m21-the-leading-reset-time)

**Conceptual connection** Changing $`\lambda`$ by a constant factor shifts the deadline by order $`N/\kappa`$. A sharper channel test is needed on this scale.

**Canonical sources** [Complete reset](../science/complete-reset.md) · [Cutoff](../science/cutoff.md)

### M23 The reference-aware upper profile

**Central question** How can one compare the realized channel directly with ideal reset?

**Understanding target** Use a common environment for the two dilations. At scalar attenuation, bound their overlap by the least amplitude for transferring an occupation configuration entirely to the environment.

**Prerequisites** [M06](#m06-a-dilation-for-a-vacuum-collision), [M07](#m07-fermionic-occupation-sectors), [M10](#m10-the-reference-in-a-reset-guarantee), [M18](#m18-exact-scalar-attenuation), [M22](#m22-the-cutoff-coordinate)

**Conceptual connection** After tracing out the environment, state distinguishability can only decrease. This bounds the error for every input and reference simultaneously.

**Canonical sources** [Cutoff](../science/cutoff.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M24 The complementary reference witness

**Central question** Which entangled input detects the remaining coherent error?

**Understanding target** Purify a distribution of singular-basis occupation configurations using complementary labels on the reference. Resolve the output difference into blocks indexed by the lost set.

**Prerequisites** [M07](#m07-fermionic-occupation-sectors), [M08](#m08-the-fully-occupied-input), [M10](#m10-the-reference-in-a-reset-guarantee), [M23](#m23-the-reference-aware-upper-profile)

**Conceptual connection** Each block compares a loss amplitude with its matching ideal reset contribution. Complementary labels keep the total system-reference filling fixed while preserving the relevant coherences.

**Canonical sources** [Cutoff](../science/cutoff.md)

### M25 Comparing unequal survival profiles

**Central question** Can a different allocation beat the cutoff even though it cannot improve the leading time?

**Understanding target** Use the filled input to bound total survival for any competitive strategy. Set aside unusually large survival probabilities and use the determinant to bound the sum of the remaining ones. For the static problem below its coherent norm threshold, use a product bound from an exterior power of the propagator instead of the full determinant.

**Prerequisites** [M13](#m13-the-fixed-product-of-survival-probabilities), [M14](#m14-the-filled-input-bound), [M22](#m22-the-cutoff-coordinate), [M24](#m24-the-complementary-reference-witness)

**Conceptual connection** On the remaining modes the distributions of input and loss occupations approach one another. Their small difference permits a lower bound governed by the ratio of coherent overlap to total probability.

**Canonical sources** [Cutoff](../science/cutoff.md) · [Weak-coupling converse](../science/weak-coupling-reset.md#from-pole-widths-to-the-complete-channel-converse)

### M26 The optimal cutoff profile

**Central question** What curve describes the best attainable error across the reset window?

**Understanding target** Combine the reference-aware upper bound and the complementary reference witness to obtain the limiting error $`\sqrt{1-e^{-\lambda}}`$ at the fixed offset.

**Prerequisites** [M20](#m20-the-coherent-norm-frontier), [M21](#m21-the-leading-reset-time), [M22](#m22-the-cutoff-coordinate), [M23](#m23-the-reference-aware-upper-profile), [M25](#m25-comparing-unequal-survival-profiles)

**Conceptual connection** When the coherent norm cap exceeds the static threshold, exact isotropy attains the profile and the converse allows time-dependent controls. Below threshold, identify the slower deadline from the effective rate and show how a broad pole and narrow revival recover the same profile for the static problem.

**Canonical sources** [Cutoff](../science/cutoff.md) · [Weak-coupling reset](../science/weak-coupling-reset.md)

### M27 Precision in the coherent Hamiltonian

**Central question** How do coupling and onsite errors affect the guarantee?

**Understanding target** Use the perturbation comparison for propagators to distinguish two sufficient precision bounds, one for the leading time and a stronger one for the cutoff profile.

**Prerequisites** [M03](#m03-hopping-as-a-coherent-resource), [M04](#m04-the-one-particle-propagator), [M18](#m18-exact-scalar-attenuation), [M21](#m21-the-leading-reset-time), [M26](#m26-the-optimal-cutoff-profile)

**Conceptual connection** A stability estimate concerns the implemented Hamiltonian and its finite-time loss. The perturbation bound uses repeated static revivals. It supplies no automatic tolerance for pulse timing in a switched schedule.

**Canonical sources** [Coupling precision](../science/precision.md)

### M28 Switched exchange on a path

**Central question** When can the next mode reach the endpoint while the previous mode decays?

**Understanding target** Solve for the first zero of the second diagonal entry of the damped pair above $`W=\kappa/4`$. Track a mode through both swap layers and count the decay intervals. Include the port input in the recurrence and explain how the row norms yield the full cutoff. At and below threshold, sum the pair norm bounds and identify the extra linear prefactor at the repeated eigenvalue.

**Prerequisites** [M03](#m03-hopping-as-a-coherent-resource), [M04](#m04-the-one-particle-propagator), [M23](#m23-the-reference-aware-upper-profile), [M26](#m26-the-optimal-cutoff-profile)

**Conceptual connection** A single pair can empty its second site for an excitation initially there while leaving amplitude in the port. Reusing the port with unknown input requires bounding this carryover. Compare the timing and resources with the static path and with distributed dephasing.

**Canonical sources** [Path protocol](../science/switched-reset.md#route-the-modes-on-a-path) · [Damped exchange](../references/RELATED_WORK.md#damped-exchange-and-switching) · [Finite checks](../verification/README.md)

### M29 A moving subspace and the cost of changing direction

**Central question** Why does a cap on hopping constrain the decay of modes initially orthogonal to the port?

**Understanding target** Follow the normal to their image with the inverse adjoint. Bound its angle to the moving port, derive the projected loss rate and recover the leading time from volume loss. At equality, relate the shortfall from maximal decay to the speed of the projected direction. Explain why the inverse adjoint in this smaller space singles out one heavily damped direction.

**Prerequisites** [M05](#m05-modes-that-survive-the-longest), [M13](#m13-the-fixed-product-of-survival-probabilities), [M14](#m14-the-filled-input-bound), [M28](#m28-switched-exchange-on-a-path)

**Conceptual connection** The full determinant fixes total logarithmic loss. The restricted determinant tells us how much reaches the other modes. A controller that nearly saturates this second bound has little freedom left to rotate the loss inside the subspace.

**Canonical sources** [Moving subspace](../science/switched-reset.md#a-moving-subspace-bounds-every-control) · [Concentration](../science/critical-delay.md#concentration-on-one-direction) · [Watrous bridge](WATROUS_BRIDGE.md)

### M30 The complete scientific argument

**Application.** Identify the retained singular values in the vacuum dilation. Compare a filled input with the isometry that loses every mode. [Check the argument](../science/two-sink-reset.md).

**Central question** Why does the optimal rate jump and why is a further delay unavoidable at equality?

**Understanding target** Truncate each log singular loss at half the logarithm of the register size. Prove the product bound by counting replaced directions. Combine it with the deficit integrated over an interval to recover the critical second term. Compare the three optimal times with the static thresholds and check which regimes have a proved limiting error profile.

**Prerequisites** [M20](#m20-the-coherent-norm-frontier), [M26](#m26-the-optimal-cutoff-profile), [M27](#m27-precision-in-the-coherent-hamiltonian), [M28](#m28-switched-exchange-on-a-path), [M29](#m29-a-moving-subspace-and-the-cost-of-changing-direction)

**Conceptual connection** Finite tests can verify a routed schedule, the volume identity and the singular-value inequalities for specific products. The time laws for all possible controls depend on the analytic converse. Identify the order of limits and the terms still unknown at and below critical damping.

**Canonical sources** [Critical delay](../science/critical-delay.md) · [Switched reset](../science/switched-reset.md) · [Static comparison](../science/weak-coupling-reset.md) · [Finite checks](../verification/README.md)
