# Topological composition diagnostics

These exact examples use established models. They ask which consequences follow from the physical constraints and which require a choice of support, state, or instrument. The lattice and the family of allowed physical operations are separate inputs throughout. [Synthesis](../../synthesis/topological_excitations.md) · [Source notes](../../literature/source_notes/topological_excitations.md)

## Endpoints and routes in the toric code

**F.** Take a square lattice on a torus with one spin per edge. Kitaev's commuting checks are a product of Pauli $X$ on edges incident on a vertex and a product of Pauli $Z$ around a plaquette.

$$
A_v=\prod_{e\ni v}X_e,\qquad B_p=\prod_{e\in\partial p}Z_e,
\qquad H=-J_e\sum_v A_v-J_m\sum_p B_p .
$$

Positive $J_e,J_m$ favor the all-$+1$ vacuum subspace with projector $P$. A negative $A_v$ identifies an electric excitation $e$ and a negative $B_p$ identifies a magnetic excitation $m$. On the closed lattice, every edge appears twice in each of the respective products, so $\prod_v A_v=\prod_p B_p=I$. Both kinds of bulk excitation occur in even numbers in every sharp syndrome. With an $e$-condensing boundary, an $e$ string can terminate on the edge of the sample without a second bulk $e$. The boundary changes the local checks and the support available to the strings. [Kitaev, §1](https://arxiv.org/abs/quant-ph/9707021) · [Kitaev & Kong](https://arxiv.org/abs/1104.5047)

For a simple open primal path $\gamma$, the product $Z_\gamma$ anticommutes with the two endpoint vertex checks and commutes with every other check. The interior vertices each see two anticommutations. The dual $X$ string creates magnetic endpoints by the same parity argument. These are identifications by changed observables. A fixed identification of the excitation with one spin would fail as soon as the path is extended.

Two $Z$ paths with the same endpoints differ by a closed set of edges. If their symmetric difference is the boundary of a set of plaquettes $R$, then

$$
Z_{\gamma'}Z_\gamma=\prod_{p\in R}B_p .
$$

In a state with a definite magnetic syndrome, their actions differ by the sign given by the parity of enclosed $m$ charges. An interference experiment can compare this sign if a physical arrangement realizes coherent alternatives with a common final comparison. The sign of a single unreferenced operation has no such readout. The equivalent calculation uses an $X$ string and a $Z$ string crossing an odd number of times, whose products anticommute. Equal endpoints alone identify neither the operation nor its behavior in every background. [Kitaev](https://arxiv.org/abs/quant-ph/9707021)

In the odd sector, choosing either route alone induces the same density-matrix transformation on the spins. The opposite signs cancel in each route's density matrix. A coherent comparison of the two routes is a different physical operation. It retains the relative sign in the joint state with the interference reference. Equality as transformations on a stated set of inputs is preserved under ordinary composition on those outputs. Access to a reference that can compare implementations gives a stronger test of equivalence.

On the torus, paths can differ by a noncontractible cycle $W$. This closed $Z$ string preserves the vacuum subspace and acts nontrivially there. A dual winding $X$ loop with odd intersection anticommutes with $W$ and also preserves that subspace, proving that $W$ cannot be scalar on it. Conversely, an operator supported in a disk whose inclusion in the torus is contractible compresses to a scalar on the exact vacuum subspace. Expand the operator in Pauli products. Terms that flip a check have zero compression. For terms commuting with every check, the $X$ and $Z$ components are closed dual and primal chains. In the disk they are homologically trivial and represent products of checks, up to phases. Thus disk readouts have the same statistics for all ground states, while a winding readout can distinguish them. Readouts can still identify an excited endpoint within the disk because that state lies outside the vacuum subspace. [Kitaev](https://arxiv.org/abs/quant-ph/9707021)

An energy eigenspace and a string formula supply no mechanism for transporting an excitation under the undriven code Hamiltonian. Every check commutes with $H$, so every syndrome probability is constant under that evolution. Sequential edge controls and a hypothetical primitive operation on an entire string give the same final change of syndrome. They differ in the means required to produce it and in the intermediate comparisons they admit. To use the string in an explanation of causal access would require a physical account of those means. Even an exact support result within this model would use the supplied locality. [Source and input audit](../../literature/source_notes/topological_excitations.md#which-locality-and-dynamics-enter-the-lattice-models)

## What an equivalent readout leaves available

**F.** Compress the action of each open $Z$ path to the vacuum sector. For any open path with distinct endpoints, $PZ_\gamma P=0$. Now choose two paths $\gamma$ and $\gamma'$ with the same endpoints whose difference winds around the torus. Their product returns to the vacuum sector and acts there as the nontrivial logical loop $W$.

$$
(PZ_{\gamma'}P)(PZ_\gamma P)=0,\qquad
P Z_{\gamma'}Z_\gamma P=PWP\ne 0 .
$$

In general the contribution lost when one compresses after each step is $P O_2(I-P)O_1P$ for operations $O_1$ followed by $O_2$. Here it is the whole effect of the composition. Physically projecting onto the vacuum between the two steps changes the experiment. Suppressing intermediate excitations as an approximation also needs a separate argument about control and energetics. The comparison uses strings physically available to the extended experiment. It is an exact test of the boundary description conditional on that availability.

**F.** Compare two instruments for the same winding loop bit $W$. One resolves the two eigenspaces of $W$ using the projectors $P_\pm=(I\pm W)/2$ and keeps coherence within each eigenspace. The other measures $Z$ on each edge of the loop separately and reports only the product. Summing the products of the single-edge projectors over fine records with given parity gives the same $P_\pm$. Both instruments therefore have the same reported outcome probabilities for every input.

Their output states differ. The first measurement preserves every check eigenvalue on a sharp syndrome because $P_\pm$ commute with the checks. After the second measurement, where the fine record is discarded, the dual channel of any measured incident edge sends a vertex check to $(A_v+Z_e A_v Z_e)/2=0$. Other measured edges leave this zero unchanged. A subsequent test of such a vertex on an input vacuum therefore has expectation $+1$ after the ideal loop instrument and zero after the fine instrument with the record discarded. With the reported parity bit retained, the difference can still be detected by a check test that ignores the bit. The full instrument, including which distinctions enter physical records, determines what can be done next. Implementing the ideal loop instrument is a separate physical requirement. [Measurement framework](../../literature/source_notes/first_investigation.md)

## Which relationships become readable in fusion

**F.** In the Ising theory, $\sigma\times\sigma=1+\psi$, where $\psi$ is a fermionic charge with $\psi\times\psi=1$. Consider four $\sigma$ excitations with fixed total vacuum charge. In the basis $|1\rangle,|\psi\rangle$ that records the fusion channel of pair $12$, pair $34$ must have the same charge to make the total vacuum. As operators on this whole fusion space, the projectors for vacuum outcomes on $12$ and $34$ are identical. This is a constraint on every state in the space. A Bell correlation between separate outcomes in a particular state is a different proposition. The restriction is compatible with a much larger microscopic state space and distinct physical apparatuses at the two pairs. [Kitaev, §§8 and E](https://arxiv.org/abs/cond-mat/0506438)

A change of association gives the vacuum projector for pair $23$ in the same basis. With one standard phase convention the two projectors are

$$
P^1_{12}=P^1_{34}=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
P^1_{23}=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

The states $(|1\rangle\pm|\psi\rangle)/\sqrt{2}$ give equal distributions for the $12$ and $34$ readouts. Their $23$ vacuum probabilities are one and zero, respectively. An ideal nonselective measurement of $23$ changes the later vacuum probability for $12$ from one to one half on input $|1\rangle$. If one first records the $12$ charge projectively, discarding its outcome leaves the two states identical in the reduced four-excitation description. A continuation that gets only that reduced state cannot regain the crossed distinction. A continuation that also receives a coherent apparatus or other retained degrees of freedom needs a separate test. A formal change of fusion basis does not operate either measurement.

As a control, place a compensating $\psi$ charge outside the four excitations while the combined system stays in total vacuum. The four-excitation cluster now has total $\psi$, and the two disjoint pair labels are opposite. Across the two choices of compensating charge, each pair assignment is compatible with global fusion. That compatibility does not certify an independently writable pair of bits. One must show how the compensator can be prepared, how charge can be transferred, and what records remain available under the transfers. Even the fixed-sector agreement alone is possible with ordinary charges subject to a conserved total. Braiding or a route comparison supplies distinct evidence for topological behavior.

## What a proposed architectural rule has to recover

**A/H.** The examples give three withheld tests for a rule that identifies emergent entities. It should predict which alternative routes have identical action in a specified sector, which joint or extended comparison can make them distinguishable, and how a changed boundary or apparatus changes those predictions. The target includes composition through intermediate states and subsequent checks on records. A rule that gets the current probabilities right can fail both tests. In the examples above, the laws of comparison can be derived from the microscopic operator relations after their support is supplied. Recovering a physically relevant support rule from information that does not already specify spatial regions remains open. [Next investigation](../../OPEN_QUESTIONS.md#next-investigation)
