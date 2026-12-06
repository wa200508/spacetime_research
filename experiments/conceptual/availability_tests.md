# Conceptual diagnostics for causal availability

These are finite analytical checks. System or label choices are model inputs. No model uses spatial separation, elapsed time, simultaneity, or a light cone. The direction of an intervention and its readout is specified for each task.

## 1. Change a joint phase

**F.** Start with the two-qubit Bell state $(|00\rangle+|11\rangle)/\sqrt{2}$. Alice can apply the identity or her local phase flip $Z_A$, giving the plus or minus Bell state. Bob's density matrix is $I/2$ for both choices. Comparing the two $X$-basis outcomes distinguishes the choices perfectly. Their product is $+1$ for the plus state and $-1$ for the minus state. Bob's individual $X$ measurement is uniform, and every qubit measurement he can perform has a distribution independent of the choice. There is control of a distinction and there is a joint readout, while the chosen distinction remains outside Bob's separate readout. This example uses a supplied factorization and measurement families. It is a joint-phase diagnostic. A Bell inequality uses an additional family of settings. [Composed operations](https://arxiv.org/abs/quant-ph/0102043)

**Control.** In a classical pair let $r$ be a fair bit, let Bob hold $r$, and let Alice hold $r\oplus x$ after choosing $x$. Bob sees a fair bit whatever the choice. The joint XOR is $x$. So the generic separation between joint distinction and individual readability requires neither interference nor uniquely quantum probabilities. Matching Bell correlations across independent settings is the further constraint. [Bell test](https://arxiv.org/abs/1508.05949)

## 2. Derive the exact null

**F.** Let $\rho_{AB}$ be any shared state. A setting $x$ applies a channel $\mathcal E_x$ on $A$, so the joint change is $\mathcal E_x\otimes\mathrm{id}_B$. For a Bob measurement effect $M_b$,

$$
p(b\mid x)
 = \operatorname{Tr}\!\left[(I_{A'}\otimes M_b)(\mathcal E_x\otimes \mathrm{id}_B)(\rho_{AB})\right]
 = \operatorname{Tr}\!\left[(\mathcal E_x^\dagger(I_{A'})\otimes M_b)\rho_{AB}\right]
 = \operatorname{Tr}\!\left[(I_A\otimes M_b)\rho_{AB}\right].
$$

The adjoint of a trace-preserving channel sends the output identity $I_{A'}$ to the input identity $I_A$. The exact null is valid for arbitrary $\rho_{AB}$, including shared ancillas incorporated in the two interfaces, provided the extended intervention remains confined to Alice's side. The same reasoning applies to a composite local protocol when all local adaptive branches are included. A broader algebraic sufficient condition is that the total map fixes each Bob readout in the Heisenberg picture. For a reversible operation and a sufficiently rich family of preparations, equality for every Bob effect and every preparation is equivalent to commutation of the unitary with those effects. This criterion identifies what a theory of the controls has to supply. [Beckman et al.](https://arxiv.org/abs/quant-ph/0102043)

**Control 1.** If Alice measures $Z_A$ on the plus Bell state, Bob's state conditioned on her outcome is $|0\rangle$ or $|1\rangle$. His raw state is still $I/2$. Giving Bob an outcome flag changes the allowed readout. A rule that gives him the statistics of a selected branch while omitting all failed trials by fiat changes the intervention. Realizable heralding requires a physical flag or a receiver-side test and the appropriate accounting of outcomes.

**Control 2.** Give Alice and Bob the product input $|x\rangle_A|0\rangle_B$, with $x$ her chosen bit. Permit a global SWAP, then let Bob read his qubit in the bit basis. Bob learns $x$ perfectly. The same compositional quantum theory allows exact isolation and exact transfer. The difference is which joint operation is available.

## 3. Supply a correction label

**F.** Ideal qubit teleportation with one maximally entangled pair produces one of four branches with probability $1/4$, independently of the input state $\rho$. Bob's state conditional on branch $m$ is $P_m \rho P_m^\dagger$, with $P_m$ one of the four Pauli corrections up to phase. The unconditional average is $I/2$ for every input. The branch label alone also has the same distribution for every input. The controlled correction on the combined resource implements the identity on $\rho$. The comparison holds with the resource and the two interfaces fixed, and varies whether an actual classical connection delivers the label. This distinguishes the physical availability of the relation from both the availability of the qubit and the availability of the label in isolation. [Bennett et al.](https://doi.org/10.1103/PhysRevLett.70.1895)

## 4. Test symmetry as an origin of restricted access

**F.** Use a four-dimensional algebra with a $\mathbb Z_2$ symmetry represented by $P=Z_A Z_B$. Admit all global unitary controls and observable effects commuting with $P$ for the symmetry test. The bit labels $A,B$ are bookkeeping for exhibiting operators. The proposed selection rule receives only the global algebra and $P$, not a prescribed tensor decomposition.

1. In the even sector, the states $(|00\rangle\pm|11\rangle)/\sqrt2$ differ by a phase. Each is indistinguishable from the other under any separate $Z_A$ or $Z_B$ readout. The invariant joint observable $X_A X_B$ distinguishes them perfectly, and $Z_A$ interchanges them. This supplies an explicit invariant, jointly readable distinction.
2. On that sector the restrictions of $Z_A$ and $Z_B$ coincide. They are one bit observable represented twice, so identifying commuting observables in this example supplies no two separately writable bit interfaces. The invariant unitary $X_A X_B$ can also take $|00\rangle$ to $|11\rangle$. Whoever is granted control of that unitary can choose whether a $Z_B$ readout changes. Symmetry permits such global control but makes no assignment of it.
3. The invariant observable algebra is the direct sum of two full two-dimensional matrix algebras, one per parity sector. Arbitrary changes of basis within a sector preserve the data given to the proposed selector. The sector decomposition is intrinsic. Picking $Z_A$ as the privileged direction inside the even sector requires extra input. This rules out the simplest proposal of reading off those two interfaces from the parity grading alone. It leaves candidates with stronger intrinsic data open.

The two equal sector dimensions and exact symmetry are inputs to this diagnostic. A code can go further with declared shares. In the three-qutrit secret sharing example, every single share's reduced state is independent of the secret, while any two shares can decode it. The code establishes an exact access rule on the specified shares. It leaves the physical selection of those shares open. [Cleve, Gottesman & Lo](https://arxiv.org/abs/quant-ph/9901025) · [Observable-induced structure](https://arxiv.org/abs/quant-ph/0308043)

## 5. Vary a phase without redefining the detector

**F.** An ideal balanced two-path interferometer can have output amplitude $(1+e^{i\phi})/2$, giving a dark outcome at $\phi=\pi$. A phase change by $\epsilon$ produces probability $\sin^2(\epsilon/2)$ at the same detector. The fact that either route contributes supplies no independent connection to that outcome. Exact cancellation at this setting is weaker than invariance of all allowed receiver marginals under every allowed intervention. To make a cancellation account for the latter, fix the readouts and vary all admissible preparation, control, and reference resources. Any claimed protection must explain why the relevant identity holds throughout that domain. [Feynman](https://authors.library.caltech.edu/records/9h858-5hv71) · [Englert](https://doi.org/10.1103/PhysRevLett.77.2154)

## 6. Test whether distinguishability composes

**F.** Use three labeled interfaces in a classical control example. $A$ chooses $x$, which a readout at $B$ can see. A different switch at $B$ chooses $y$, which a readout at $C$ can see. If the admitted operations have no way to make $y$ depend on the first readout, variation of $x$ leaves $C$ unaffected. If the protocol provides an admissible relay that sets $y=x$, the composite conveys the bit. The blocked version prescribes the lack of a relay and serves only as a counterexample to automatic transitivity after grouping both operations as $B$.

**F.** A coalition can also expose a distinction absent from every individual's marginal. If $B$ gets $x\oplus r$ and $C$ gets an independent fair mask $r$, neither has $x$ alone, while comparing the two records recovers it. Thus a pairwise availability graph can omit the physical requirements of a joint readout. Coherent quantum effects add possible experiments to this test. They are unnecessary for this particular limitation. [Quantum analogue with declared shares](https://arxiv.org/abs/quant-ph/9901025)
