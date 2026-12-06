# Does an internal clock give a strict causal boundary?

An externally imposed depth cap gave exact limited support in the preceding experiment. This diagnostic replaces an external stage label with a quantum register and checks what follows when its possible readouts are specified. The computation uses a programmed sequence as a calibration case. [Finite support diagnostic](finite_causal_support.md)

## Put the stages inside the model

**F.** Let a finite clock have states $|0\rangle,\ldots,|m\rangle$ and let the program be a sequence of data unitaries $U_1,\ldots,U_m$. Write $V_0=I$ and $V_j=U_j\cdots U_1$. A standard path-shaped propagation Hamiltonian is

$$
H=\sum_{j=0}^{m-1} w_j\bigl(
 |j+1\rangle\langle j|\otimes U_{j+1}
 + |j\rangle\langle j+1|\otimes U_{j+1}^\dagger\bigr),
$$

where the $w_j$ are real. It moves the clock and applies the associated data operation as one coupling. No active program counter update from an external classical controller is required for this Hamiltonian, although the sequence and the clock couplings are explicit inputs. Let $D=\sum_j |j\rangle\langle j|\otimes V_j$. Then $D^\dagger H D$ is the weighted clock adjacency tensored with the data identity. Starting at clock value zero with data $|\psi\rangle$, the evolved state at mathematical control parameter $s$ is

$$
\sum_j (e^{-isH_{\rm path}})_{j0}|j\rangle\otimes V_j|\psi\rangle .
$$

An outcome $j$ in a clock-basis readout yields exactly the programmed data state for that stage, when the outcome has nonzero probability. This gives an internal ordering record and an exact conditional comparison, even when the clock is in coherent superposition. Changing positive path weights preserves the sequence and its conditional data states while changing the clock outcome probabilities as a function of $s$. Conversely changing the gates at fixed weights leaves the propagation spectrum and the clock-only probabilities unchanged. The chosen data effects identify the differences between programs. An internal stage label does not assign a duration to an update or derive the graph of admissible program steps. [Feynman](https://doi.org/10.1007/BF01886518) · [Aharonov et al.](https://arxiv.org/abs/quant-ph/0405098)

## Test elapsed access separately from the stage record

**F.** Arrange the program so a receiver bit remains zero for both sender inputs until stage $m$, then becomes the chosen sender bit. If the receiver can read that bit across the clock sectors, outcomes differ by $|(e^{-isH_{\rm path}})_{m0}|^2$ without postselection. The same difference is available in the joint effect accepting both stage $m$ and receiver bit one. If all the $w_j$ are nonzero, the leading term is proportional to $s^{2m}$ and the difference is positive for arbitrarily small nonzero positive $s$. This follows from the unique weighted walk at order $m$. The sharp assertion about the conditional data at stages $j<m$ coexists with tails in every finite analytic evolution of this kind. Neither comparison identifies the mathematical parameter $s$ with a clock of the surrounding world. A further physical model has to establish which outside operations are available and how their clocks compare with the register.

A fixed history of just two stages illustrates the readout scope without using $s$. Take preparations $|\Psi_x\rangle=(|0\rangle|0\rangle+|1\rangle|x\rangle)/\sqrt{2}$, with the first factor the clock and the second a bit receiver. Conditional on the clock-basis result zero, the receiver always sees zero. If a physical operation can instead compare the two clock states in the $X$ basis, the clock alone shows coherence for $x=0$ and gives uniformly random signs for $x=1$. The conditional independence at the first tick is a true statement about one readout. The alternative is a different experimental operation involving the coherence of the whole prepared history, with no claim of a signal into the past. This is a controlled example of why the physical meaning of a clock reading depends on the possible clock instruments. [Page & Wootters](https://doi.org/10.1103/PhysRevD.27.2885)

## A discrete internal register can repeat a label

**F.** Replace the continuous generator by a discrete reversible clock that updates modulo $m+1$ and executes a stage-dependent unitary. Suppose the last update of a full cycle moves an input bit to the receiver. Before the cycle, clock value zero accompanies the old receiver value. After the cycle, the same clock value accompanies the new one. Repeated labels of a finite cyclic register can leave the chronology of actual operations ambiguous. Counting from a prepared cycle, keeping an additional history record, or requiring an unspent resource are distinct input choices. Simply writing an internal register into the model gives no strict rule for which other events fit before a given reading.

**A.** An internal clock can encode an ordering of operations and make geometric time an observable relation between records. The diagnostics separate that achievement from a hard exclusion of accessible influence. Such an exclusion would require a physical rule determining which control histories, clock interventions and comparison procedures are realizable. In a finite analytic model a conditional stage label alone does not do that work. [Clock and metric benchmarks](../../phenomena/causal_geometry_diagnostics.md#a-shared-cone-and-straight-inertial-paths-need-a-clock-law)

With SymPy installed, run `python experiments/computational/check_relational_clock.py` from the repository root to verify the finite propagation matrix and alternative clock readouts.
