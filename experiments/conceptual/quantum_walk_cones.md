# Exact support, continuum propagation and clock geometry

Fixed-graph quantum walks are controlled examples at a later stage of the research. They let us compare strict signaling support with long-wavelength Lorentz behavior while knowing which geometry and ordering inputs were supplied.

## One strict support cone and two measured speeds

**F.** Suppose a line of sites with spacing $a$, a two-state internal degree of freedom, and a time parameter $\tau$ per shift have been given. A conditional shift has Fourier representation $S(q)=e^{-iq\sigma_z}$ with $q=ka$. With a local coin $C_\theta=e^{-i\theta\sigma_x}$ and a single step $S C_\theta$, the two eigenvalues have phases $\pm\omega\tau$, where $\cos(\omega\tau)=\cos q\cos\theta$. This follows from its half trace. For $a=v\tau$ and $\theta=\mu\tau$ with fixed $k,\mu,v$, the step expands as $I-i\tau(vk\sigma_z+\mu\sigma_x)+O(\tau^2)$. The leading energy operator divided by $\hbar$ is the corresponding massive Dirac operator. The finite step always stays within one neighboring site. For nonzero $\cos\theta$, the extremal displacement is possible through the path with every shift pointed the same way. The microscopic array and its clock labels are inputs. In this formulation a generic boost does not preserve the spacetime lattice itself, even where the long-wavelength equation is Lorentzian. [Strauch](https://arxiv.org/abs/quant-ph/0508096) · [Arrighi, Nesme & Forets](https://arxiv.org/abs/1307.3524) · [Arrighi, Facchini & Forets](https://arxiv.org/abs/1404.4499)

**F.** For a stricter comparison of speeds, use two species on the same sites with common update interval $2\tau$. Each applies two shifts per update. Between them insert opposite real coins $C_\alpha=e^{-i\alpha\sigma_y}$ and $C_\alpha^\dagger$ so the full step is

$$
U_\alpha(q)=S(q)C_\alpha S(q) C_\alpha^\dagger .
$$

The even displacement bound per step is the same for every $\alpha$. The only way to move the maximum distance $2Na$ to the right in $N$ steps is by always using the right shift. Writing $P$ for the right-shift projector, the operator multiplying this amplitude is $(P C_\alpha P C_\alpha^\dagger)^N=(\cos\alpha)^{2N-1}P C_\alpha^\dagger$. Hence for $0\le\alpha<\pi/2$ the extremal amplitude is nonzero for a suitable single-site input. Both species have the same tight discrete support cone. This is an exact support test from which a signal would be readable in the idealized experiment, even when its probability is small.

The half trace now gives $\cos(2\tau\omega_\alpha)=1-2\cos^2\alpha\,\sin^2 q$. Near $q=0$ the leading continuum generator is

$$
\frac{a}{\tau} \cos\alpha\,k\,(\cos\alpha\,\sigma_z+\sin\alpha\,\sigma_x).
$$

A constant unitary basis rotation gives the massless Dirac form with speed $v_\alpha=(a/\tau)\cos\alpha$. A pair with $\alpha=0$ and $\alpha=\pi/3$ has low-energy speeds in the ratio two to one while sharing the same exact limiting displacement per step. One can detect the slow species at the faster microscopic front in this model, but the front amplitude is exponentially small in step count at fixed $\alpha\ne0$. The supplied controls and full lattice readouts distinguish the front from the dominant long-wavelength motion. In common coordinates the two continuum sectors have distinct null rays. A connected linear symmetry preserving both ray pairs fixes each of four distinct projective lines, so it must be scalar and cannot supply nontrivial ordinary boosts. A universal support bound alone cannot identify a universal limiting speed of the continuum dynamics. [Related tunable-walk construction](https://quantum-journal.org/papers/q-2018-08-22-84/)

## A square support bound with a circular continuum cone

**F.** On a supplied square array take one conditional shift along $x$ and one along $y$ with their respective internal projectors directed by the noncommuting Pauli matrices:

$$
U(k_x,k_y)=e^{-iak_y\sigma_y}e^{-iak_x\sigma_x}.
$$

One full step changes each coordinate by at most one cell and its four corner displacements are available. Along a given corner, the history uses the same two projectors at every step. Their eigenstate overlap has modulus $1/\sqrt{2}$, so the corner transmission operator after $N$ steps has norm $(1/\sqrt{2})^{2N-1}$, which is nonzero. The tight convex support bound is the square with corners $(\pm Na,\pm Na)$. This assertion needs only attainment of the four corners and the coordinate bound. It allows parity gaps and interference elsewhere inside the square.

Using one duration $\tau$ per full step and $a=v\tau$, the limiting generator for fixed wavevectors is $v(k_x\sigma_x+k_y\sigma_y)$. Its eigenvalues are $\pm v\sqrt{k_x^2+k_y^2}$. The continuum characteristic cone is circular in space. For a bounded band of momenta the individual step has $O(\tau^2)$ operator-norm error relative to the continuum step, and telescoping over $t/\tau$ steps bounds the evolution error by $O(t\tau)$ at fixed $t$. This comparison uses states in a fixed momentum band. It cannot control arbitrarily sharp localization by the same estimate. In particular the nonzero microscopic corner is compatible with this limiting circular dispersion. [Early cellular-automaton constructions](https://doi.org/10.1103/PhysRevD.49.6920) · [Dirac convergence analysis](https://arxiv.org/abs/1307.3524)

**A.** The comparison distinguishes four different accomplishments. A model can give strictly finite support, reproduce Lorentzian continuum equations in one sector, make several sectors share the same local limiting speed, or recover a frame-independent geometry for all operational probes. The paired walks separate the first from the third. The square-array example separates microscopic support from the shape of a limiting continuum cone. Neither calculation derives the given sites, ticks or local controls. The architectural target would require a physical origin for those or substitute access rules, and a reason different sectors and physical clocks converge on the same geometry. [Geometric diagnostics](../../phenomena/causal_geometry_diagnostics.md)

**F/A.** Interacting continuum theories provide examples in which velocities initially differ and renormalization drives them toward a common value. The result depends on the field content, interactions and the accessible range of scales. For some models the approach is logarithmic. Such results provide a mechanism worth testing if a candidate yields interacting sectors and a coarse-graining rule. They do not supply an exact operational cone or eliminate the need to model physical clocks. [Anber & Donoghue](https://arxiv.org/abs/1102.0789) · [Roy, Juričić & Herbut](https://arxiv.org/abs/1510.07650)
