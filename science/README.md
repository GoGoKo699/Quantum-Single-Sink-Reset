# From a local sink to a whole-register reset

The total loss action fixes the geometric mean of the mode survival probabilities, even when the Hamiltonian varies in time. This constrains global reset because all excitations in a filled input must be removed. Designing a chain in which every mode receives equal attenuation makes the bound attainable for the filled-state output. Correlations with a reference give a stronger constraint on full reset. They change the error profile within the cutoff window.

| Question | Scientific account |
|---|---|
| Which operations, timing and error metric define the task? | [Model and resources](model.md) |
| How do prescribed damped poles determine the static exchange couplings? | [Static coupling design](static-design.md) |
| How does single-particle attenuation determine the spin channel with a reference? | [Complete reset and the single-sink converse](complete-reset.md) |
| Which witness yields the optimal cutoff against time-dependent controls? | [The half-diamond cutoff](cutoff.md) |
| What is the optimal cutoff below the coherent norm needed for equal attenuation? | [Weak-coupling reset](weak-coupling-reset.md) |
| How does uncertainty in the Hamiltonian affect the result? | [Precision](precision.md) |
| What comes from earlier spectral, mixing, and reset work? | [Related work](../references/RELATED_WORK.md) |

For a specified deadline, the construction starts with the equally spaced real parts and a common negative imaginary part. Inverting that desired spectrum gives the couplings of the static path. For a reusable design set a fixed grid width and use a sequence of equally spaced revival times. Those are two ways of choosing the same type of static Hamiltonian. Below the equal-attenuation threshold, the desired spectrum has one broad pole and a grid of narrow poles. The narrow poles revive together, and the broad pole changes at most two singular survivals.

The [verification suite](../verification/README.md) checks finite spin superoperators as well as one-particle quantities. The [learning map](../learning/MILESTONES.md) supplies the background for each proof in dependency order.
