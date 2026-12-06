# Findings

## First investigation

| Class | Finding | Scope |
| --- | --- | --- |
| E | Controlled double-slit and which-way experiments demonstrate phase-sensitive distributions and changes in observed visibility with path marking. | They support the operational signatures of coherent alternatives. Several interpretations of the modeled alternatives remain available. [Bach et al.](https://arxiv.org/abs/1210.6243) · [Dürr et al.](https://doi.org/10.1038/25653) |
| E | The Hensen experiment reports a CHSH violation under the specified timing, detection, and setting assumptions. | This constrains joint models under Bell's assumptions. Exact no-signaling for every admissible operation is a distinct formal result. [Hensen et al.](https://arxiv.org/abs/1508.05949) |
| E | Optical teleportation experiments verified conditional transfer and a subsequent continuous-variable implementation with feed-forward. | The measured claims are tied to the implementations, observable records and fidelity criteria in each study. [Bouwmeester et al.](https://doi.org/10.1038/37539) · [Furusawa et al.](https://doi.org/10.1126/science.282.5389.706) |
| F | Factorized deterministic local quantum operations preserve the other side's reduced state. Joint probabilities and conditional states can change. | The exact null requires prescribed controls and readouts. Its derivation uses no metric or global time. [Conceptual diagnostics](experiments/conceptual/availability_tests.md) |
| F | Some bipartite channels satisfy both no-signaling conditions and lack a local implementation using shared entanglement alone. | No-signaling behavior is an insufficient implementation specification. [Beckman et al.](https://arxiv.org/abs/quant-ph/0102043) |
| F | A symmetry can protect a distinction for a chosen readout yet permit a joint operation that changes that readout. | The two-qubit parity model gives an explicit instance. The symmetric sectors alone do not select two independent controls. [Parity diagnostic](experiments/conceptual/availability_tests.md#4-test-symmetry-as-an-origin-of-restricted-access) |
| A | Joint or coherent participation, the ability to control a difference, and the ability to use that difference are experimentally and formally separable. | An architecture should preserve this distinction. Standard quantum operational models and multiple interpretations of them already reproduce it for specified interfaces. Corresponding classical restrictions can reproduce the generic distinction without reproducing the full Bell setting family. [Evidence matrix](literature/evidence_matrix.md) |
| H | Intrinsic algebraic restrictions together with admissible reference resources could select physical interfaces. | Tests must derive both independent controls and a usable coupling. [Open questions](OPEN_QUESTIONS.md) |
| S | A generalized pipeline might organize the reuse of available relationships. | The analogy currently has no rule for choosing the dependencies. [Candidate registry](architectures/candidate_registry.md#5-asynchronous-availability-of-dependencies) |
| R | Generic dark fringes, normalization alone, a prescribed clockless dependency graph, and redundant records as a universal precondition are insufficient origin explanations. | Counterexamples and missing inputs are recorded in the audit. [Circularity audit](critiques/circularity_audit.md) |
| R | Exact local no-signaling for specified interfaces implies an invariant finite causal cone. | The theorem has no construction of a dependency geometry. An all-to-all availability model and an assembly of entirely isolated interfaces can both be built from quantum operations. The restriction and its organization are separate targets. [Relativistic benchmarks](phenomena/relativistic_causality.md) |

## Second investigation

| Class | Finding | Scope |
| --- | --- | --- |
| F | Global symmetry data alone cannot equivariantly select two complementary full quantum factors within one multiplicity block. A static invariant reference, or a commuting family of such references, leaves a rank-one phase obstruction. | Assumes finite dimension, a given symmetry representation, and identification of a pair up to exchange. It permits block selection, unresolved families of decompositions, and extra noncommuting or operational inputs. [Symmetry and reference test](experiments/conceptual/interface_selection.md#1-test-symmetry-and-static-references) |
| F | A real four-dimensional connected reversible control group has two intrinsic Lie ideals that give two commuting qubit algebras. | Read and write access uses additional phase-reference probes, and exact standalone isolation uses separate probe access. [Construction](experiments/conceptual/interface_selection.md#3-derive-and-operate-the-two-control-families) |
| F | An orientation-reversing exchange gains determinant plus one when extended by a two-level spectator. A coherent shared probe with the specified local conditional couplings generates the same larger real control algebra. | The resulting available transformations can affect the other family's readout even though the bare control group factorizes. [Composition tests](experiments/conceptual/interface_selection.md#4-test-a-spectator-and-a-reusable-probe) |
| F | Single-charge probes can preserve an opposite irreducible factor under symmetry-preserving interactions. Four spin-one-half probes can also support a usable, neutral encoded register. | A resource rule admitting every neutral register where neutral coupling is permitted allows an encoded relay. [Charge-selective test](experiments/conceptual/interface_selection.md#5-test-a-charge-selective-repair) |
| A | The availability of a quantum control can depend on whether its probe, reference, or record can be reused in other operations. | A stable control interface requires a composition rule for both native and generated resources. This is an architectural inference from the contrasting toy cases. [Second investigation](synthesis/interface_selection.md) |
| H | A principled constraint on preparation and reuse of generated control resources could select which interfaces connect. | A three-family model must exhibit a permitted signal and a robust inaccessible readout across the same admitted composition rules. [Next investigation](OPEN_QUESTIONS.md#next-investigation) |
| R | Connected control on each isolated system, or a symmetry label alone on each resource, supplies compositional isolation by itself. | A spectator or shared probe defeats the real-rotation rule under the tested extensions. An encoded neutral register defeats the tested charge-only relay rule. [Circularity audit](critiques/circularity_audit.md#second-investigation) |

## Third investigation

| Class | Finding | Scope |
| --- | --- | --- |
| F | Compatible and independently reproducible links have an endpoint contrast equal to the product of link contrasts under a read-and-reprepare relay. | A fixed composition can erase the required input distinction or share correlated memory. These invalidate the relay premise. [Relay tests](experiments/conceptual/relays_and_joint_readout.md) |
| F | Positive mode charges and a cubic interaction restriction permit exact communication within a charge block and exclude it between two specified blocks. An occupied resonant mode opens the second dependency under the same rule. | Holds for the stated modes, instruments and coherent compositions. Quartic gates, a shared neutral mediator, a shared reservoir or an external program can change access. [Charge-selection test](experiments/conceptual/resource_selection_candidates.md) |
| A | A proposed receiver's full set of readouts includes effects it can obtain by physically composing its tools. | The admissible resource class matters, as shown by shared references, correlated programs and joint target–control outputs of coherently ordered operations. [Operational reachability](experiments/conceptual/relays_and_joint_readout.md#pull-back-the-whole-available-readout) |

## Fourth investigation

| Class | Finding | Scope |
| --- | --- | --- |
| F | On the same graph, a finite depth cap gives exact exclusion and continuous finite-dimensional hopping gives small nonzero tails. | Fixed bounded analytic evolution with fixed access has no delayed exact onset followed by a detectable signal. [Finite support tests](experiments/conceptual/finite_causal_support.md) |
| F | Exact relay orders can have non-Lorentzian cones or finite comparison patterns that do not embed exactly into flat Minkowski spacetime of the target dimension. | The embedding test concerns equality of two relations. It allows extra geometric precedence pairs with no usable channel in a specific experimental setting. [Geometry tests](phenomena/causal_geometry_diagnostics.md) |
| F | In higher-dimensional Minkowski spacetime a pair of spacelike records can have an entire region of comparison and no least common future event. | Computed with supplied geometry and signaling readouts. An apparatus that compares only at selected locations changes the operational requirement. [Joint comparison](phenomena/causal_geometry_diagnostics.md#a-comparison-can-have-a-region-of-availability) |
| F | The same exact microscopic support can coexist with different continuum wave speeds. A shared causal cone and straight inertial trajectories can coexist with different clock rates in a broader clock theory. | These are nonuniqueness tests with explicit supplied lattice or geometry. [Walk controls](experiments/conceptual/quantum_walk_cones.md) · [Clock laws](phenomena/causal_geometry_diagnostics.md#a-shared-cone-and-straight-inertial-paths-need-a-clock-law) |

## Fifth investigation

| Class | Finding | Scope |
| --- | --- | --- |
| F | A finite internal propagation clock gives exact data conditional on a stage label, even when continuous evolution has early endpoint tails in unconditional readouts. | The program and clock couplings are inputs. Changing clock instruments or retaining a repeated label changes what can be inferred. [Internal clock test](experiments/conceptual/relational_clock.md) |
| F | A finite conserved resource can impose an exact transport bound and still act as a signaling mediator returned exactly to its starting state. | The mechanism uses resident excitations and the same fuel mode at both interfaces. Distinct fuel spectra can restrict the elementary couplings while leaving timed protection and state dependence open. [Fuel and catalyst test](experiments/conceptual/fuel_and_catalysts.md) |
| R | Finite fuel expenditure or a clock label by itself supplies a strict causal cone. | Counterexamples preserve net fuel or a conditional stage while allowing an accessible distinction. They retain the local prerequisites for the tested carrier mode. [Resource tests](experiments/conceptual/fuel_and_catalysts.md) · [Clock tests](experiments/conceptual/relational_clock.md) |

## Sixth investigation

| Class | Finding | Scope |
| --- | --- | --- |
| F | An idle resource mode may be populated by a reverse conversion and then open a channel. | Mode absence and vacuum preparation are distinct operational inputs under the same charge rule. [Dormant-mode test](experiments/conceptual/programmed_access.md#a-dormant-mode-can-still-support-a-channel) |
| F | Overlapping program states can switch a particular receiver from exact isolation to a noisy signal. | If a fixed processor returns either program exactly and uncorrelated with the data, nonzero program fidelity forces the data channels to agree. [Programming tests](experiments/conceptual/programmed_access.md#programming-a-protocol-and-programming-a-reversible-gate-are-different) |
| F | Equality of complete outputs for a program entangled with a retained full-Schmidt-rank reference forces equality for all program states on that support. | Both sender choices use the same specified process and output registers. Equality on the program marginal by itself does not give this conclusion. [Reference test](experiments/conceptual/programmed_access.md#an-exact-null-with-a-complete-reference-cannot-be-undone-by-the-same-inputs) |
