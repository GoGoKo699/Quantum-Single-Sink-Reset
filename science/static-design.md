# Static couplings for equal loss at a prescribed time

Let $`T\gt 0`$ be the requested time and let $`\kappa\gt 0`$ be the occupation decay rate of the single loss port in the [model](model.md). Write $`\gamma=\kappa/2`$, $`a=\gamma/N`$, and $`P_1=|1\rangle\langle1|`$. The effective one-particle generator is $`M=h-i\gamma P_1`$ and its propagator is $`K(t)=e^{-iMt}`$. Equal squared singular values at time $`T`$ mean $`K(T)^\dagger K(T)=e^{-\kappa T/N}I`$. The common survival is fixed by the determinant.

For $`N\geq2`$, define the centered frequencies and band edge by

```math
y_j=\frac{2\pi}{T}\left(j-\frac{N+1}{2}\right),\qquad
B=y_N=\frac{\pi(N-1)}{T}.
```

There is a real, zero-field nearest-neighbor chain with

```math
\mathrm{spec}\,M=\{y_j-ia:1\leq j\leq N\},\qquad
K(T)=(-1)^{N+1}e^{-aT}I.
```

Among all static Hermitian one-particle Hamiltonians with the same port strength that give equal loss at $`T`$, the minimum $`\|h\|`$ is the unique solution $`W_N(T)\gt B`$ of

```math
\sum_{j=1}^N\arctan\frac{a}{W_N(T)-y_j}=\frac{\pi}{2}.
```

The nearest-neighbor chain attains this minimum, so the same value applies when the admissible Hamiltonians are restricted to chains. For $`N=1`$ the zero Hamiltonian attains equal loss at every time and the minimum norm is zero.

## Constructing the couplings

Form the monic polynomial $`F(z)=\prod_j(z-y_j+ia)`$. Write it as $`F=p+i\gamma q`$, with $`p,q`$ real polynomials. Its phase along the real axis has the continuous representative

```math
\theta(z)=\sum_j\mathrm{atan2}(a,z-y_j),\qquad
\theta'(z)=-\sum_j\frac{a}{(z-y_j)^2+a^2}.
```

The phase decreases from $`N\pi`$ to zero. The $`N`$ roots $`x_1,\ldots,x_N`$ of $`p`$ occur at the successive half-integer multiples of $`\pi`$. They are real and simple. On the real line away from these roots, $`q/p=\tan(\theta)/\gamma`$. Its residues are

```math
w_\ell=-\frac{1}{\gamma\theta'(x_\ell)}\gt 0,\qquad
\frac{q(z)}{p(z)}=\sum_{\ell=1}^N\frac{w_\ell}{z-x_\ell}.
```

The coefficient of $`i z^{N-1}`$ in $`F`$ is $`Na=\gamma`$, so the weights sum to one. Apply Lanczos to $`\mathrm{diag}(x_1,\ldots,x_N)`$ starting with the vector of square roots of the weights. Equivalently, express multiplication by $`x`$ in the basis of orthonormal polynomials for this discrete measure, with positive leading coefficients. This yields a symmetric tridiagonal matrix $`h`$ with positive off-diagonal entries, eigenvalues $`x_\ell`$, and boundary resolvent $`\langle1|(zI-h)^{-1}|1\rangle=q(z)/p(z)`$. The symmetry of $`y_j`$ gives opposite parity for $`p`$ and $`q`$, so this discrete spectral measure is symmetric. The diagonal entries of $`h`$ are zero because each is the mean of $`x`$ against the square of a polynomial of definite parity.

The rank-one determinant identity gives the characteristic polynomial of the effective generator,

```math
\det(zI-h+i\gamma P_1)=p(z)\left(1+i\gamma\frac{q(z)}{p(z)}\right)=F(z).
```

This matrix is diagonalizable because the roots of $`F`$ are distinct. All multipliers $`e^{-iT(y_j-ia)}`$ coincide, giving the scalar propagator. Between its exact revivals, the propagator is a contraction since $`\frac{d}{dt}\|K(t)v\|^2=-\kappa\|P_1K(t)v\|^2`$ for any vector $`v`$.

To compute the coherent norm, the largest $`x_\ell`$ is the first root of $`p`$ reached from $`+\infty`$, where $`\theta=\pi/2`$. The least root is its negative. For $`N\geq2`$ the rightmost root lies strictly above $`B`$ because the phase at $`B`$ exceeds $`\pi/2`$. On $`z\gt B`$ every summand is $`\arctan(a/(z-y_j))`$, giving the equation for $`W_N(T)`$. This construction uses the inverse spectral theory for rank-one dissipative Jacobi matrices. [Arlinskii and Tsekanovskii, Theorem 5.1](https://arxiv.org/abs/math/0602033)

## Why the norm is minimal

Suppose a static Hermitian $`h`$ gives $`K(T)=r U`$ for a unitary $`U`$ and $`0\lt r\lt 1`$. Since $`M`$ commutes with its exponential, the eigenspaces of the unitary $`U`$ reduce both $`M`$ and $`M^\dagger`$. They also reduce $`P_1`$, whose range can belong to only one eigenspace. Any other eigenspace would evolve unitarily, contradicting $`r\lt 1`$. Thus $`U`$ is scalar.

A scalar exponential at $`T\gt 0`$ excludes nontrivial Jordan blocks. In any Jordan block the exponential of the nilpotent part minus identity is the product of that nilpotent part and an invertible polynomial in it. All eigenvalues of $`M`$ therefore have the form $`u_j-ia`$ and share the same phase at $`T`$. No eigenvalue can have an eigenspace of dimension greater than one. Such a space would include a nonzero eigenvector orthogonal to the loss port, giving a real eigenvalue of $`h`$. The energies in increasing order consequently have gaps $`u_{j+1}-u_j\geq 2\pi/T`$.

If $`\|h\|\leq W`$, each real part $`u_j`$ lies strictly inside $`(-W,W)`$. Equality at either edge would imply that its right eigenvector lies in the corresponding extreme eigenspace of $`h`$. It would then be an eigenvector of the projection $`P_1`$ with eigenvalue $`a/\gamma=1/N`$, which is impossible for $`N\geq2`$.

The real part of $`\prod_j(z-u_j+ia)`$ on the real line is $`\det(zI-h)`$ by the rank-one determinant identity. The outermost phase roots must both lie in $`[-W,W]`$. With $`f(x)=\arctan(a/x)`$ for $`x\gt 0`$, this requires

```math
\sum_j f(W-u_j)\leq\frac{\pi}{2},\qquad
\sum_j f(W+u_j)\leq\frac{\pi}{2}.
```

The function $`g(x)=f(W-x)+f(W+x)`$ is even and strictly convex on $`(-W,W)`$, since $`f''(x)=2ax/(x^2+a^2)^2`$ for $`x\gt 0`$. In particular $`g`$ increases with $`|x|`$. Put $`z_j=(u_j-u_{N+1-j})/2`$. Convexity and symmetry give $`\sum_j g(u_j)\geq\sum_jg(z_j)`$. The energy gaps imply $`|z_j|\geq |y_j|`$. Summing the two inequalities now gives

```math
\pi\geq\sum_jg(u_j)\geq\sum_jg(y_j)=2\sum_jf(W-y_j).
```

The last expression decreases strictly with $`W`$, proving $`W\geq W_N(T)`$.

## Band and norm budgets

Since $`\arctan v\leq v`$ for $`v\geq0`$, the norm obeys

```math
W_N(T)\leq B+\frac{\kappa}{\pi}.
```

At fixed $`N\geq2`$, a finite $`T`$ yields a strictly larger norm than $`a\cot(\pi/(2N))`$. This follows by strict convexity of $`f`$ and the nonzero frequency spacing. The norm approaches that value as $`T\to\infty`$ and the frequencies tend to zero. The limiting floor in $`N`$ is $`\kappa/\pi`$. This threshold concerns exact equal loss at a prescribed time. The optimal large-register reset at a smaller fixed norm uses a different spectrum. See [Weak-coupling reset](weak-coupling-reset.md).

At any fixed norm cap $`W\gt \kappa/\pi`$, one can choose a fixed positive bandwidth margin and build a chain with revival period proportional to $`N`$. One can also hit an exact cutoff time by using an integer number of such periods, as described in the [precision analysis](precision.md). The [complete-reset proof](complete-reset.md) explains how equal loss controls the error on the full register and its reference.
