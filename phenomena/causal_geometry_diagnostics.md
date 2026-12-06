# Geometric diagnostics for operational availability

Exact support, transitive composition and acyclicity can give a partial order of event occurrences, subject to the relay conditions. Lorentzian geometry adds stronger requirements. These controls ask which patterns of access could describe a flat relativistic region. The geometry in a benchmark is supplied so the result can help diagnose a candidate. [Operational and relativistic benchmarks](relativistic_causality.md) · [Finite support under composition](../experiments/conceptual/finite_causal_support.md)

## Exact local relays can give the wrong cone

**F.** A graph of directed unit coordinate steps on an integer grid realizes coordinatewise precedence. Its scaling cone is the positive orthant. In two total dimensions its two boundary rays can be identified with the null directions of a two-dimensional Minkowski cone. In three or more dimensions, the orthant has finitely many extremal rays. A future Lorentzian cone in the same total dimension has a continuum of extremal null rays. A linear coordinate change preserves extreme rays, so it cannot turn the orthant into that cone. The example supplies exact support, homogeneous composition and an acyclic order. It fails a local cone-shape test. A tree of unidirectional relays supplies a different negative control. All intervals between comparable events in a tree are chains, leaving no room for the structure of multidimensional causal intervals.

**F.** Even a known flat Lorentzian sampling model can make some familiar local constructions fail. Bombelli, Henson and Sorkin show that no measurable Lorentz-equivariant rule can extract a timelike direction from a Poisson sprinkling into Minkowski space in their setup. This prevents an equivariant nontrivial finite-valency graph of the sprinkled points of the indicated type. The result constrains reconstructions that start with a supplied invariant sprinkling law. It does not exclude every finite-degree microscopic model. [Bombelli, Henson & Sorkin](https://arxiv.org/abs/gr-qc/0605006)

## An exact finite obstruction in fixed spacetime dimension

**F.** In total spacetime dimension $D$, place $D+2$ independently selectable source events in a first layer. In a second layer build one receiver for every subset of those sources, with a readout depending on exactly that subset. For example, a supplied directed wire circuit can afford each receiver one bit from each member and use their parity. Every connection is operationally testable by varying one source at a time. Within each layer take all events incomparable. This finite acyclic order exists as an abstract relay model, with explicit wires as its input. In $3+1$ dimensions it would have six sources and 64 receivers.

This order has no *exact* representation as causal precedence of distinct events in flat Minkowski spacetime of dimension $D$. Let $a_i$ be the source coordinates of a hypothetical embedding and $b$ a given receiver. Use units with $c=1$ and write $q(x)$ for the interval quadratic form, positive for timelike vectors. Comparability of a cross-pair has known forward orientation. An incomparable cross-pair is spacelike for the inclusive causal relation. For a finite embedding, translate every receiver a sufficiently small increment into the future if needed, so that present null relations become strictly timelike and all absent cross-relations stay spacelike. For an embedding of the strict chronological relation, incomparable cross-pairs can be null. In that case the small shift of a lifted coordinate used below turns zeros into negatives.

After lifting a receiver to $(b,z)$ in $D+1$ real dimensions with $z=q(b)$, the source tests are affine functions

$$
f_i(b,z)=q(a_i)-2\langle a_i,b\rangle_L+z ,
$$

where $\langle\,\cdot,\cdot\,\rangle_L$ is the Minkowski bilinear form. In the strictly chronological case use $z=q(b)-\varepsilon$, with $\varepsilon$ less than the smallest strictly positive test value in the finite set. The desired subsets require every one of the $2^{D+2}$ strict sign patterns of these $D+2$ affine functions. Their coefficient vectors are linearly dependent in $D+1$ dimensions. Some nonzero coefficients $c_i$ therefore make $\sum_i c_i f_i$ constant. A sign pattern with $f_i$ matching the sign of each nonzero $c_i$ would make that constant positive. The opposite pattern would make it negative. This is impossible. The proof scopes the diagnostic to exact flat fixed-dimensional precedence. It leaves higher dimensions, curved spacetime, approximate representation, and the possibility of extra geometric pairs with unavailable actual circuits distinct. Existing sphere-order theory also contains finite posets that cannot be embedded in any dimension of flat Minkowski causal order. [Meyer](https://mathweb.ucsd.edu/~dmeyer/research/publications/spherical/spherical.pdf) · [Felsner, Fishburn & Trotter](https://doi.org/10.1016/S0012-365X(98)00314-8)

## A comparison can have a region of availability

**F.** Suppose a controller at event $A$ can vary a relation that one can read only by combining records from events $B$ and $C$. For a hypothetical parity box, the records are $r$ and $r\oplus x$ for a fair mask $r$ and a chosen bit $x$. They are individually uniform. If the only joint test requires that both classical records arrive, a receiver can use the distinction only in $J^+(B)\cap J^+(C)$. In a supplied relativistic spacetime this task is compatible with no faster-than-light availability from $A$ only if the entire intersection lies within $J^+(A)$. This is the binary condition in the jamming literature, stated for a defined set of admissible operations. It is a conditional comparison benchmark and no realization of the hypothetical parity box is assumed. Complete quantum no-signaling for an operation on a separated tensor factor would also preserve the joint marginal of all the other factors. [Grunhaus, Popescu & Rohrlich](https://arxiv.org/abs/quant-ph/9508001) · [Vilasini & Colbeck](https://arxiv.org/abs/2109.12128) · [Grothus & Vilasini](https://arxiv.org/abs/2403.00916)

For a flat Minkowski calculation, take a sender at $(t_A,\mathbf x)$ and records at $(t_i,\mathbf b_i)$. Copies can travel at speed $c$. At a comparison position $\mathbf y$, the earliest allowed comparison time is $\max_i(t_i+\|\mathbf y-\mathbf b_i\|/c)$. For the entire comparison region to lie in the sender's future requires

$$
ct_A \le \inf_{\mathbf y} \max_i
    [ct_i+\|\mathbf y-\mathbf b_i\|-\|\mathbf y-\mathbf x\|].
$$

For unrestricted comparison positions this infimum equals

$$
\min_{\|\mathbf n\|=1}\max_i[ct_i+\mathbf n\cdot(\mathbf x-\mathbf b_i)] .
$$

For the lower bound use $\mathbf n=(\mathbf y-\mathbf x)/\|\mathbf y-\mathbf x\|$ and $\|\mathbf y-\mathbf b_i\|\ge \mathbf n\cdot(\mathbf y-\mathbf b_i)$, or choose any unit vector if $\mathbf y=\mathbf x$. Conversely take $\mathbf y=\mathbf x+R\mathbf n$ and let $R$ grow. Each distance difference tends to the corresponding dot product inside the maximum. The result tests every possible direction available to records and does not assign a preferred comparison frame to the abstract task.

Take simultaneous records at $\pm a\,\mathbf e_1$ at time zero. If space is one-dimensional the bound on $ct_A$ is $a-|x|$. In higher spatial dimension the bound is $-\operatorname{dist}(\mathbf x,[-a,a]\mathbf e_1)$. For a point on the segment, a transverse unit direction gives zero and all directions give nonnegative values. For a point off the segment, let $\mathbf s$ be its nearest point on the segment. The maximum of the two endpoint dot products is at least the dot product associated with $\mathbf s$, giving the lower bound $-\|\mathbf x-\mathbf s\|$. The direction $(\mathbf s-\mathbf x)/\|\mathbf s-\mathbf x\|$ attains it by the projection property. Consequently a sender at the center can be later than the records in one spatial dimension but only simultaneous or earlier in higher dimensions if comparison is unrestricted. The qualitative dimension distinction appears in earlier work. [Grothus & Vilasini, Fig. 6 and Appendix B](https://arxiv.org/abs/2403.00916)

**F.** Restrict the comparison positions to a spatial ball of radius $R$ about the midpoint with a central sender and at least two spatial dimensions. The threshold is now $\sqrt{a^2+R^2}-R$. At a fixed radius $r$ the comparison penalty is smallest in a transverse direction, where it equals $\sqrt{a^2+r^2}-r$. This quantity decreases with $r$, so the minimum on the ball is at $R$. Such a restriction could come from the apparatus in a specified frame. It is not an invariant restriction derived from the causal order. For $a=c=1$ and $t_A=1/4$, a permitted comparison at transverse distance 3 and time $\sqrt{10}$ is outside the sender's future. A comparison at the central earliest time 1 is inside it. Testing the central detector alone misses the problem.

The central earliest event is not even a least upper bound when there are transverse directions. If a least common future existed it would have to be the unique common-future point at the minimum coordinate time $a/c$. The transverse comparisons at $(\sqrt{a^2+r^2}/c,r\mathbf e_2)$ are spacelike to that point. By contrast a common-future least bound exists for any pair of events in $1+1$ Minkowski space by taking the componentwise maximum of null coordinates. A composition rule that always reduces collective access to a single ready event would force the wrong order structure in our dimension under this readout model. [Grothus & Vilasini, Appendix B](https://arxiv.org/abs/2403.00916)

## A shared cone and straight inertial paths need a clock law

**F.** As a controlled example, choose flat $1+1$ coordinates with $c=1$. Let $(u,v)$ be a future timelike tangent and let a postulated clock accumulate the integral of the square root of

$$
L_\varepsilon(u,v)=(u^2-v^2)\bigl(1+\varepsilon(v/u)^2\bigr),
\qquad 0<\varepsilon<1/3 .
$$

It is homogeneous of degree two, positive for future timelike tangents, and vanishes on the same null rays as the Minkowski quadratic form. Its second derivatives $L_{uu}=2-6\varepsilon(v/u)^4$ and $L_{vv}=-2+2\varepsilon-12\varepsilon(v/u)^2$ have opposite signs inside the cone. The fiber Hessian is nondegenerate with Lorentzian signature there. Since $L_\varepsilon$ is independent of position, its freely extremizing affine-parameter trajectories have constant tangent, from conservation of the velocity derivative and the nondegenerate Hessian. It therefore shares the straight inertial paths and causal boundary. Rest clocks share the same normalization. A moving clock accumulates a duration multiplied by $\sqrt{1+\varepsilon(v/u)^2}$ relative to a metric Minkowski clock on the same path. This direction-dependent clock law uses a preferred rest frame. It is a counterexample to reconstructing the actual clock law from the cone and straight paths without restricting the allowed form of clock dynamics. It makes no claim about observed clocks. [Javaloyes & Sánchez](https://arxiv.org/abs/1805.06978) · [Ehlers, Pirani & Schild](https://doi.org/10.1007/s10714-012-1353-4)

**F/E.** For a positive control, take a readable superposition of two co-propagating narrow wave packets with distinct rest energies $m_i c^2$, common velocity $v$, and a shared metric dispersion. On their common central path $x=vt$, the phase rate of each term is set by $E_i-p_i v=m_i c^2/\gamma$. An instrument comparing the relative phase then reads ticks proportional to $t/\gamma$. A single overall phase provides no readout of these ticks. The derivation assumes the shared dispersion, co-propagation and a physical comparison of the modes. Optical-clock comparisons directly observe velocity-dependent clock rates in actual instruments. An architecture would need to explain why its own physically realizable clocks agree with that behavior. [Zych et al.](https://doi.org/10.1038/ncomms1498) · [Chou et al.](https://doi.org/10.1126/science.1192720)

**A.** A candidate causal structure should specify which occurrences can precede others, admit exact support under the full resource rule, have appropriate interval structure, and account for a region of independently realizable comparisons for multiple records. Jointly accessible distinctions add information beyond a list of individually reachable interfaces. A physical account of clocks and universal inertial motion adds further requirements. [Walk and clock comparisons](../experiments/conceptual/quantum_walk_cones.md)
