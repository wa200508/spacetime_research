# Can a physical program open or close a connection?

A candidate architecture might explain different physical permissions by the preparation of a resource or by the provenance of a probe. This comparison distinguishes an exact change in a specified experiment from a change in which operations are possible across the full interface.

## A dormant mode can still support a channel

**F.** In the charge-conversion model, eliminating the elementary weight-3 mode leaves two charge blocks exactly separated under the stipulated cubic controls. Including that mode in vacuum preserves a null readout in the task where the receiver begins empty and the sender cannot supply the missing quantum. The reverse conversion is already allowed if a weight-4 mode is occupied. Use a resident receiver excitation to populate the weight-3 mode and a spare weight-1 mode by reverse conversion. The newly populated mode can now be consumed to convert a sender excitation into a different receiver mode. These two operations and preparations obey the same interaction rule. The receiver can distinguish the sender's chosen rail occupancy. Thus treating the absence of a physical interaction operand as equivalent to an idle operand would miss the available reverse preparation. [Charge-selection model](resource_selection_candidates.md)

## Programming a protocol and programming a reversible gate are different

**F.** A fixed unitary processor with distinct, exact, deterministic data unitaries requires orthogonal pure programs for different gates, except when the gates differ by a global phase. Suppose the input program is $|p_i\rangle$ and the processor implements $U_i$ for every data state. Because all pure data outputs must be pure, the processor output has the form $U_i|\psi\rangle\otimes|p'_i\rangle$. The final program vector is independent of $|\psi\rangle$ by linearity on superpositions. Preserving inner products for arbitrary data inputs implies

$$
\langle p_i|p_j\rangle I=\langle p'_i|p'_j\rangle U_i^\dagger U_j.
$$

For two gates whose product here is not a scalar, both overlaps vanish. This is the Nielsen–Chuang no-programming result applied to a reversible access switch. An exact deterministic program to choose between identity and SWAP must use physically distinguishable input programs within these hypotheses. Retaining or discarding the final program changes the available further operations. The theorem itself does not explain who can create or access those programs. [Nielsen & Chuang](https://arxiv.org/abs/quant-ph/9703032)

**F.** The weaker distinction between zero signaling and some signaling does not require orthogonal controls. Use the same fixed controlled-SWAP with program $|0\rangle$ or $|+\rangle$. Discard the program. With $|0\rangle$, the data channel is the identity, and a receiver register initialized to zero is insensitive to the sender. With $|+\rangle$, the channel is an equal mixture of identity and SWAP. A receiver click has probability zero when the sender chooses bit zero and probability $1/2$ when the sender chooses bit one. The programs overlap. The on operation is a deterministic use of a noisy channel. No postselected flag is needed for the receiver to test a difference. A channel-access definition based on any reproducible distinguishability is weaker than perfect gate programmability.

**F.** Suppose instead that the fixed processor returns each program exactly and uncorrelated with the data for every data input. Even for noisy channels and mixed programs, a nonzero fidelity between the programs forces their data channels to coincide. For the same data input under each program, the input fidelity is the program fidelity. The output fidelity is that same fidelity times the data-output fidelity, since both returned states factor from the data. Fidelity cannot decrease under the processor, so the output data fidelity must be one. Exact return of a pure program automatically gives that factorization. The controlled-SWAP above changes the $|+\rangle$ program when the two specified bit states being swapped differ. A mixed program can be returned only in its marginal while taking on correlations. For instance, $|0\rangle\langle0|$ and $I/2$ as controls of the same swap retain their initial marginals and lead to different receiver statistics. A model must specify what degree of independence is needed to reuse a returned program. [Related catalytic distinction](fuel_and_catalysts.md#distinguish-a-net-charge-guarantee-from-a-signaling-guarantee)

## An exact null with a complete reference cannot be undone by the same inputs

**F.** Fix all operations and available outputs of an experiment. For sender choices $x=0,1$, write $\mathcal T_x$ for its channel from a program register to the receiver. Suppose the receiver can retain an untouched reference entangled with the whole allowed program subspace. Choose a pure state of full Schmidt rank on that subspace,

$$
|\psi\rangle=\sum_i\sqrt{\lambda_i}|i\rangle_P|i\rangle_R ,
\qquad \lambda_i>0 .
$$

If the complete receiver–reference output agrees between the two sender choices on this preparation, taking each reference matrix element gives

$$
\sqrt{\lambda_i\lambda_j}(\mathcal T_1-\mathcal T_0)(|i\rangle\langle j|)=0 .
$$

All matrix units are tested. Therefore changing the program state, including its correlations with untouched ancillas, cannot open a signal within that subspace with those same operations and outputs. This is a use of standard faithful process tomography. It requires a physically preparable joint program–reference state and complete readout access. A change of interaction operations, outputs or physically available program space is a distinct possibility. A null in an actual finite experiment can only bound channel differences, and an almost singular Schmidt spectrum can make the bound weak along some directions. [D'Ariano & Lo Presti](https://doi.org/10.1103/PhysRevLett.91.047902)

By contrast, equality on a mixed program with an unobserved reference can conceal a distinction. If $\mathcal T_0$ passes a qubit and $\mathcal T_1$ flips it with $X$, they agree on $I/2$. If the receiver retains the purification of that same marginal, the two output Bell states are distinguishable. These are two operational facilities, despite identical statistics on the program alone. This is the same problem faced by assigning resource permissions based only on a local state or an informal record of where it came from. [Operational isolation tests](relays_and_joint_readout.md#pull-back-the-whole-available-readout)

**A.** If two resources have the same operational possibilities under the full set of admitted compositions, their claimed provenance cannot supply different future permissions on its own. A proposed difference must show up in couplings, a physical state or correlation, or the class of operations itself. The tests distinguish preparation-based gating within a fixed interaction class from a genuine change of interfaces. They leave open how a physical system creates and protects new interface types without admitting every reference, encoded program, or reverse reaction that could use them.

With SymPy installed, run `python experiments/computational/check_programmed_access.py` from the repository root to reproduce the overlapping-program and retained-reference comparisons.
