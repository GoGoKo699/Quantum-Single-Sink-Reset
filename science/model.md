# Reset the whole register through one endpoint

A local sink removes excitations at one site. Coherent hopping determines how often the rest of the register reaches that site. The task is to initialize all spins in the vacuum and erase their correlations with an external reference. Even a state with small occupation per site can have appreciable probability of retaining an excitation somewhere in a long chain.

## Dynamics and charged resources

Consider $`N`$ spins ordered along an open path. The Jordan–Wigner annihilators $`c_j`$ satisfy the canonical anticommutation relations. The first one is the local spin lowering operator. Write $`h`$ for the one-particle Hamiltonian, $`H=\sum_{i,j}h_{ij}c_i^\dagger c_j`$ for its number-conserving lift, and $`P=|1\rangle\langle1|`$ for the one-particle projector onto the endpoint. We take $`\hbar=1`$ and use the generator

```math
\frac{d\rho}{dt}=-i[H,\rho]+\kappa\left(c_1\rho c_1^\dagger-\tfrac12\{c_1^\dagger c_1,\rho\}\right),
\qquad \kappa\gt0.
```

The population of an isolated occupied endpoint decays as $`e^{-\kappa t}`$. Its amplitude decays at rate $`\kappa/2`$. Both constructions use real symmetric tridiagonal matrices with zero diagonal. The static chain fixes its exchange couplings. The switched path changes which disjoint nearest-neighbor bonds are active. The hardware uses the register and a single continuously active Markovian vacuum sink. The elapsed time, sink rate and operator norm $`\|h\|_{\mathrm{op}}`$ quantify its resources. In particular $`\|h\|_{\mathrm{op}}\le W`$ bounds every individual bond by $`W`$.

For the general control class let $`h(t)`$ be any prescribed piecewise-continuous Hermitian one-particle Hamiltonian on the same register. This comparison allows long-range couplings and time dependence. The switched construction belongs to this class and obeys the cap at every time. All designs here have deterministic number-conserving coherent dynamics with the same single sink. For interacting control and for protocols with randomized or number-changing Gaussian operations, see [Fermionic Reset Complexity and the comparison](../references/RELATED_WORK.md#fermionic-reset).

## Complete-channel error

The vacuum is $`|\Omega\rangle=|0\rangle^{\otimes N}`$ in the occupation basis. For the time-$`t`$ channel $`\Phi_t`$, the reset error is

```math
d_N(t)=\frac12\|\Phi_t-\mathcal R\|_\diamond,
\qquad \mathcal R(X)=\mathrm{Tr}(X)|\Omega\rangle\langle\Omega|.
```

Equivalently, optimize the half trace distance of the joint register–reference output to the vacuum tensored with the original reference marginal. We use ordinary spin tensor factors and the usual diamond norm. A reference is used to define the test and is unavailable to the reset device.

The one-particle contraction $`K(t)`$ solves

```math
\dot K(t)=\bigl(-i h(t)-\tfrac\kappa2P\bigr)K(t),\qquad K(0)=I.
```

Its squared singular values are called survival probabilities. Loss is **isotropic at time $`t`$** if these $`N`$ probabilities coincide. In that case their common value is $`e^{-\kappa t/N}`$. This statement describes equal attenuation for arbitrary one-particle inputs. The [full spin channel](complete-reset.md) specifies what that implies for many-body inputs and coherences.

## Reset time and coherent strength

Fix $`\kappa\gt0`$ and a norm cap $`W\gt0`$ as $`N\to\infty`$. At a requested deadline we may choose a static chain or a prescribed schedule subject to that cap. The candidate chain may depend on $`N`$ and on the deadline. Above the coherent norm threshold, a single design at a fixed spectral bandwidth also gives the same leading reset time for every fixed error through periodic scalar revivals.

- **Bounded switching.** The [switched path](switched-reset.md) attains the optimal leading rate under the instantaneous norm cap for all deterministic number-conserving quadratic controllers. Its transition occurs at $`W=\kappa/4`$. At equality, changing the loss direction incurs a [logarithmic correction](critical-delay.md). Simultaneous disjoint bonds are allowed, every routing layer takes time, and the model has no additional switching delay or slew bound.
- **Reset error versus time with unrestricted control.** At $`t_N(\lambda)=N\ln(N/\lambda)/\kappa`$ with fixed $`\lambda\gt0`$, the best complete-channel error converges to $`\sqrt{1-e^{-\lambda}}`$. The lower bound holds uniformly over the broader deterministic quadratic control class. A single static nearest-neighbor chain designed for this deadline attains the limit when $`W\gt\kappa/\pi`$. See [Cutoff](cutoff.md).
- **Coherent norm versus isotropy time.** For $`N\ge2`$ and a specified finite deadline, an equally spaced real spectrum minimizes the one-particle Hamiltonian norm needed for exact isotropic attenuation with a static rank-one sink. The theorem compares all static Hermitian one-particle matrices and gives the attaining chain. See [Static design](static-design.md).

- **Reset with weaker coherent control.** For $`0\lt W\lt\kappa/\pi`$, the best static complete-channel error has the same limiting profile at the slower time $`N\ln(N/\lambda)/(2c)`$. The converse allows any static Hermitian hopping matrix under the cap. The attaining design is a zero-field path. See [Weak-coupling reset](weak-coupling-reset.md).

The [precision analysis](precision.md) gives sufficient error bounds for calibrated hopping and onsite perturbations of the scalar-revival design.
