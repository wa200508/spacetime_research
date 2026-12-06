# Finite causal support under different composition rules

An access rule can give a strict causal boundary for a specified class of operations, an approximate bound, or unrestricted reach across a connected component. Use the same local interaction graph as a control while changing how operations are composed. This uses the graph deliberately as an input to expose how much it explains.

## One graph, three support rules

Take a path with endpoints $A$ and $B$ separated by $d$ edges. In the quantum examples we may transmit a bit by choosing a one-excitation input at $A$ or a vacuum reference. The measurement at $B$ is occupancy.

| Admitted operation | First distinguishing readout | Where the boundary came from |
| --- | --- | --- |
| Edge-contained deterministic channels, at most $n$ sequential edge uses along any branch of the receiver's dependence on its inputs, with communication flags counted | Exact independence for $n<d$. A sequence of swaps attains $n=d$. | Both the local supports and the rule bounding sequential edge uses are inputs. No physical duration is assigned to a use. |
| Edge-contained deterministic channels with arbitrary relay composition | Any endpoint within the path can be reached by a finite sequence. | The connected graph and the permission to reuse an edge result are inputs. Dropping the protocol depth leaves an all-pairs endpoint reachability relation in this example. |
| Simultaneous continuous evolution with a fixed finite hopping Hamiltonian on the same weighted edges | The receiving probability is positive for arbitrarily small positive values of the evolution parameter, with leading order $s^{2d}$. | The Hamiltonian and its parameter are inputs. Distance suppresses influence at small parameter values. |

**F.** For the first case, pull a receiver effect back through the protocol. Each adjoint local channel fixes the identity on its own output. A gate whose support misses the readout's current support therefore leaves the pulled-back effect unchanged. A gate touching it can add only the other site on the edge. The same reasoning holds for disjoint gates in parallel or adaptive local gates if the signals controlling the adaptations are also accounted for as physical gates and record wires. With at most $n$ sequential edge additions on each branch, every pulled-back effect is supported in the $n$-neighborhood. Initial entanglement does not change the support statement. It changes joint probabilities while leaving the independence condition exact under the stated gate rules. A freely shared controller or data port could alter the graph. [Arrighi, Nesme & Werner](https://arxiv.org/abs/0711.3975) · [Relay conditions](relays_and_joint_readout.md#when-weak-links-compose-exactly)

**F.** In the third case let $H$ be the real symmetric weighted adjacency of a finite path in its one-excitation sector. The matrix element $(H^k)_{BA}$ is zero for $k<d$, as terms count weighted walks. At $k=d$ there is one path and its contribution is the product of the $d$ hopping weights. For nonzero weights, the receiver amplitude is therefore

$$
(e^{-isH})_{BA}=\frac{(-i s)^d}{d!}\prod_{j=1}^{d} w_j+O(s^{d+1}).
$$

The squared modulus starts at order $s^{2d}$, and the vacuum is stationary. With four edges and weights $1,2,3,4$, the leading probability term is exactly $s^8$. This is more specific than an upper bound that merely allows leakage. An arbitrary graph can also give competing shortest paths and cancellations. In a sum with no sign fine tuning, closure of paths can suppress without establishing an exact interval of vanishing signal. [Farhi & Gutmann](https://doi.org/10.1103/PhysRevA.58.915) · [Bravyi, Hastings & Verstraete](https://arxiv.org/abs/quant-ph/0603121)

## Analytic obstruction to a delayed exact onset

**F.** Take any finite-dimensional model with a fixed Hamiltonian $H$, fixed sender preparations $\rho_0,\rho_1$, and a fixed readout effect $E$. At parameter value $s$ let

$$
\Delta_E(s)=\operatorname{Tr}\big[E e^{-isH}(\rho_1-\rho_0)e^{isH}\big].
$$

This is analytic in $s$. If it vanishes over any open interval, it vanishes everywhere. For a fixed set of admissible preparations and effects, apply the argument to each of them. A hard waiting interval followed by a usable signal is impossible in this model. The same proof applies to a fixed finite-dimensional quantum Markov generator, because the propagator on density matrices is again a matrix exponential. It extends to bounded Hamiltonians with normal states and bounded effects by analyticity in operator norm. The argument assumes access to comparisons at arbitrary parameter values in the waiting interval. It does not require that parameter to be a fundamental time. A piecewise intervention rule, a discrete step count, a changing set of accessible readouts, or an infinite or unbounded limit can invalidate the hypotheses. An unbounded generator can also retain analyticity for particular states and effects, so escaping the hypothesis is a possibility to check, not a derivation of a cone. [Hegerfeldt](https://doi.org/10.1103/PhysRevLett.72.596) · [Buchholz & Yngvason](https://arxiv.org/abs/hep-th/9403027)

The finite proof uses differences of probabilities under explicit input changes. A detector can be excited with a nonzero probability even when it is completely insensitive to the sender. A proof about a single transition probability, including the probability of exciting a detector without subtracting its background, has a different operational interpretation. In relativistic field theory exact off-support response uses the localized intervention and detector algebra and the causal support of the equations. The input geometry and the measurement model do causal work there. [Fewster & Verch](https://arxiv.org/html/1810.06512)

## A sharp limit can be a readout threshold

**F.** A concrete limit shows how scope can change. Prepare $N$ receiver spins down. Fix one lab operation on the composite, a conditional rotation that runs if a sender's flag is one and leaves the spins unchanged if it is zero. Under flag one each spin independently has occupation probability $p(s)=\sin^2(s/2)$. Let the only declared receiver statistic be whether half or more of an odd number $N$ of spins are excited. For any $s$ with $0<p(s)<1$ this has strictly positive probability at finite $N$. In the large-$N$ limit it tends to zero for $p(s)<1/2$ and to one for $p(s)>1/2$. Symmetry gives probability $1/2$ at equality. Thus this declared readout displays a sharp threshold in the limit even though reading a single receiver spin could have detected the sender's choice for every $s$ with $p(s)>0$. The model uses a supplied common control, independent spin dynamics, a large-system limit and a chosen coarse readout. The resulting threshold is readout-specific. It cannot be identified with isolation against all physically available controls.

**A.** The target for a causal architecture is stronger than a low signal probability outside a region. It is the absence of any accessible distinction there, with a specification of how event and resource restrictions scope the claim. Finite-parameter analytic hopping is a negative control for that target. Finite-depth circuits give a positive control for *bounded support*, with both the support graph and the rule for allowed compositions supplied. [Geometric diagnostics](../../phenomena/causal_geometry_diagnostics.md)

## Reproduce the finite checks

With SymPy installed, run `python experiments/computational/check_causal_support.py` from the repository root. The script verifies the exact support of a discrete swap path, the leading hopping coefficient on the identical graph, and independent and memory-correlated relay protocols. Its separate four-hop stochastic check assumes at most one advancement per granted tick. The clock and its cap are inputs to that last calculation.
