# Reproduce the finite checks

Run from the repository root with Python 3.12.

```bash
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/check.py
```

The endpoint population loss rate is $`\kappa`$, as in the [model](../science/model.md). The suite covers the following independent comparisons.

| Check | Coverage |
| --- | --- |
| Inverse Jacobi chain | 24 designs from 2 through 128 sites at three loss rates. Computes the couplings from boundary spectral weights, then checks zero onsite fields, complex pole positions, the predicted coherent norm and the scalar propagator by direct matrix exponentiation. |
| Unequal-width revival | Twelve subthreshold designs for three norm caps through 128 sites. Verifies the norm cap, zero onsite fields, broad-mode projection norm, and the singular survivals against a direct matrix exponential. |
| Coherent budget and control precision | 45 alternative commensurate frequency grids test the norm inequality. Another 27 direct exponentials test the perturbation bound for small Hermitian hopping and onsite errors. |
| Complete register dynamics | Nine direct spin Liouvillian calculations check the filled-input vacuum probability. Six additional calculations compare every matrix element of the ordinary spin channel with the Fock dilation, including coherences and piecewise-constant dynamics. |
| Reference witness | Eight direct joint-system trace norms check the loss-set block formula for both equal and unequal survivals, using purifications with fixed total particle number. |
| Cutoff profile | Twelve binomial witness calculations evaluate the reference-sensitive error as the size grows to 32,768 sites. They compare the analytic witness with the finite isometry bound and the limiting profile. |

The largest revival error in the recorded run was $`1.02\times10^{-10}`$ in operator norm. Among the three tested cutoff parameters, the largest witness-to-limit gap at 32,768 sites was $`0.007`$.

The tests compare finite calculations with the [static design](../science/static-design.md), [complete reset](../science/complete-reset.md), [cutoff](../science/cutoff.md), [weak-coupling reset](../science/weak-coupling-reset.md), and [precision](../science/precision.md) proofs. The asymptotic converse and the worst-input optimization follow from those proofs.
