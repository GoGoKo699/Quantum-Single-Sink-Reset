# Reproduce the finite checks

Run from the repository root with Python 3.12.

```bash
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/check.py
```

The endpoint population loss rate is $`\kappa`$, as in the [model](../science/model.md). The suite covers the following independent comparisons.

| Check | Coverage |
| --- | --- |
| Switched XX path | 24 schedules with 3, 6, 9, 16, 31 and 32 sites. Builds the two matching layers explicitly. Checks the instantaneous one-particle cap and total duration, including swaps. Above threshold compares outgoing row norms with the analytic recurrence. At and below threshold checks the pair norm bound. |
| Switched spin channel | All four three-site schedules are also simulated directly on spin density operators. The entire channel, including off-diagonal coherences, is compared with the lift of the one-particle propagator. |
| Moving subspace | For 16 seeded, noncommuting five-site schedules, integrates the normal's projected rate by quadrature and compares with the log volume from a direct singular value decomposition. Four critical pulse durations test the equality case of the angle and deficit bounds. |
| Critical delay | Integrates the restricted two-dimensional equation with a slowly rotating loss direction and checks concentration of log loss. Tests the truncated product inequality on 72 products in dimensions 3, 6 and 9. |
| Inverse Jacobi chain | 24 designs from 2 through 128 sites at three loss rates. Computes the couplings from boundary spectral weights, then checks zero onsite fields, complex pole positions, the predicted coherent norm and the scalar propagator by direct matrix exponentiation. |
| Unequal-width revival | Twelve subthreshold designs for three norm caps through 128 sites. Verifies the norm cap, zero onsite fields, broad-mode projection norm, and the singular survivals against a direct matrix exponential. |
| Coherent budget and control precision | 45 alternative commensurate frequency grids test the norm inequality. Another 27 direct exponentials test the perturbation bound for small Hermitian hopping and onsite errors. |
| Complete register dynamics | Nine direct spin Liouvillian calculations check the filled-input vacuum probability. Six additional calculations compare every matrix element of the ordinary spin channel with the Fock dilation, including coherences and piecewise-constant dynamics. |
| Reference witness | Eight direct joint-system trace norms check the loss-set block formula for both equal and unequal survivals, using purifications with fixed total particle number. |
| Cutoff profile | Twelve binomial witness calculations evaluate the reference-sensitive error as the size grows to 32,768 sites. They compare the analytic witness with the finite isometry bound and the limiting profile. |

The largest revival errors in a Python 3.12 run were $`9.71\times10^{-14}`$ for the scalar designs and $`1.24\times10^{-12}`$ for the unequal-width designs in operator norm. Among the three tested cutoff parameters, the largest witness-to-limit gap at 32,768 sites was $`0.007`$.

For a two-site critical check set $`\gamma=2`$, $`W=1`$ and $`t=3`$. The evolved off-port input is $`e^{-3}(-3i,4)`$. Its norm is $`5e^{-3}`$, so the restricted volume has logarithmic loss $`3-\ln5`$ and the deficit is $`\ln5`$. This probes the factor of two in the growth of $`\cot\delta`$ independently of the large-register asymptotics.

The tests compare finite calculations with the [switched path](../science/switched-reset.md), [critical delay](../science/critical-delay.md), [static design](../science/static-design.md), [complete reset](../science/complete-reset.md), [cutoff](../science/cutoff.md), [weak-coupling reset](../science/weak-coupling-reset.md), and [precision](../science/precision.md) proofs. The asymptotic converse and the worst-input optimization follow from those proofs.
