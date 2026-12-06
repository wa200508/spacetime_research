# Tests of identity and composition from whole-system dynamics

These diagnostics compare evidence for a persistent excitation with evidence for independent composition. The underlying models use ordinary quantum dynamics. The test scales, the admissible probes, and the meanings of spectral frequency or asymptotic time are inputs. The tests ask what part of the interpretation can be derived after those choices and which claims need further evidence. [Eighth investigation](../../synthesis/persistence_and_composition.md)

## What a spectral feature can identify

**F.** Let $H$ describe a quantum system with a pure stationary ground state $\lvert\Omega\rangle$ of energy $E_0$. Consider a given family of observable insertions $A_i$ that might overlap with an excited eigenspace of energy $E$. There is no assigned tensor representation for these probes. Set $\hbar=1$ and form the spectral correlation

$$
C_{ij}(t)=\langle\Omega| A_i^\dagger e^{-it(H-E_0)} A_j|\Omega\rangle .
$$

The coefficient of the line at $E-E_0$ is

$$
R_{ij}(E)=\langle\Omega|A_i^\dagger P_E A_j|\Omega\rangle ,
$$

where $P_E$ is the spectral projection. For a spectral band one can replace $P_E$ by the projection on that band to obtain its integrated weight. The coefficient is the Gram matrix of the vectors $P_E A_j|\Omega\rangle$. It is positive semidefinite. Its rank gives the dimension of the span of this family of excited vectors. This is elementary spectral analysis. It does not depend on a basis of the eigenspace or an invertible change of basis in the probe family. In physical response measurements, which correlation functions are obtained and which asymptotic quantities can be accessed depend on the apparatus and the applicable response relation. [Lehmann](https://doi.org/10.1007/BF02783624) · [Kubo](https://doi.org/10.1143/JPSJ.12.570)

A rank-one nonzero response means all excitations produced by the tested probes and projected onto that line are proportional. It supplies an operational sense of identifying the same excitation at that resolution. Another physical probe can increase the span and reveal degeneracy that these probes missed. Even a spanning probe family gives a subspace of states at that energy. Independent control, ability to add another excitation, and what an observer can reuse are different tests. In a band containing several energies, the rank refers to the combined span of the projected probe outputs. It does not identify a single dynamical mode.

## When a persistent line loses its isolation

**F/E.** Suppose the effective dynamics allows a putative excitation to couple to a continuum of two separated daughter excitations. At fixed total momentum $\mathbf p$, matching energy and momentum requires its energy to reach the lower edge

$$
E_{\rm th}(\mathbf p)=\inf_{\mathbf k}
  \big[\varepsilon_1(\mathbf k)+\varepsilon_2(\mathbf p-\mathbf k)\big],
$$

where the $\varepsilon_i$ are the two dispersions. Below this edge the specified decay is kinematically forbidden. Above it, a nonzero coupling to final states and sufficient phase space are also required. No general decay rate or exact isolation from other channels follows merely from the threshold.

For two rotons with an isotropic minimum $\Delta$ at momentum magnitude $p_0$, the lower edge of the separated two-roton continuum is $2\Delta$ when $0\leq |\mathbf p|\leq 2p_0$. Each daughter energy is at least $\Delta$. Over that range of total momentum two vectors of length $p_0$ can sum to $\mathbf p$, attaining the bound. In the helium neutron spectra, changes in pressure and temperature shift the two-roton threshold relative to the phonon–roton branch. At finite temperature there is existing thermal broadening. Additional broadening appears where the pair channel opens. The observed loss of a narrow line is a test of the reduced description, tied to a physical complement that becomes available as the constraints change. Energy, momentum, isotropy, the liquid and its allowed interactions are premises of that explanation. [Nichitiu, Brown & Zaliznyak, especially Figs. 2–4](https://arxiv.org/abs/2309.08790)

## A repeatable line does not establish composition

**F.** Compare a harmonic oscillator of frequency $\omega$ with a two-level system of the same ground-to-excited gap. Shift both ground energies to zero. Set $X=a+a^\dagger$ in the oscillator and $X=\sigma_-+\sigma_+$ in the two-level system. Each $X$ sends its ground state to a normalized first excited state. Thus $\langle0|X(t)X(0)|0\rangle=e^{-i\omega t}$ in both models. Their linear response to this perturbation from the ground state also agrees. Applying the raising operator twice gives a vector with squared norm $2$ in the oscillator and zero in the two-level system. An equal-time comparison gives $\langle0|X^4|0\rangle=3$ and $1$, respectively. Higher-order or multi-excitation experiments probe a composition law that the entire two-point response cannot supply.

This is a diagnostic using two standard spectra and operators. It does not identify either with a specific apparatus by fitting a line. As a physical illustration, Birnbaum and colleagues observe photon blockade in light transmitted through a strongly coupled atom–cavity system. They measure different conditional arrival behaviour following a first detected photon. Transmission of a single quantum is compatible with suppressed coincidence transmission. The experimental setup and interaction make that higher-order comparison possible. [Birnbaum et al.](https://doi.org/10.1038/nature03804)

## What a single Hamiltonian cannot select

**F.** In a finite-dimensional global quantum theory, suppose the data are a self-adjoint $H$ and possibly additional jointly commuting Hermitian operators including $H$. Consider a rule that selects two complementary full quantum factors of sizes $p,q>1$ on dimension $pq$. Require covariance under unitary changes of all the supplied data. If a unitary leaves the inputs unchanged, it must leave a uniquely selected pair invariant, including a pair specified up to exchange.

Pick a common eigenvector of the inputs and its rank-one projector $P$. The continuous family $\exp(itP)$ fixes the inputs. A continuous path beginning at the identity cannot exchange the members of a fixed unordered pair. It must preserve both factors separately. A unitary that normalizes $M_p\otimes I_q$ implements an inner automorphism there. After removing the first-factor unitary, the remaining operator commutes with that factor and acts on the other. Hence any such unitary is a product. A product unitary has eigenvalues that form a table of products of two eigenvalue lists. Products on opposing corners of a two-by-two rectangle in this table agree. For $\exp(itP)$ with $e^{it}\ne1$ there is just one entry $e^{it}$ and all other entries are $1$. A rectangle containing that entry cannot obey the product identity. The required unique selection is impossible. [Earlier static-reference test](interface_selection.md#1-test-symmetry-and-static-references) · [Soulas, Franzmann & Di Biagio](https://arxiv.org/abs/2512.07468) · [Stoica](https://arxiv.org/abs/2102.08620)

For instance, a four-dimensional $H=\operatorname{diag}(0,1,3,4)$ can be written as a sum of one-factor terms in a displayed two-qubit basis. The unitary $\operatorname{diag}(1,1,1,-1)$ commutes with $H$ and moves $X\otimes I$ to $X\otimes Z$. The same sum rule also holds with the conjugated factors. A description can specify the same dynamics in those factors while attributing one-factor status to different readouts. If the state and readouts are all transformed together, this can be a redescription. If an independently calibrated state and readout are held fixed, one can tell the candidate operations apart. The data used to give them that meaning are then larger than the bare Hamiltonian.

The proof leaves spectral projections, algebras of commuting variables, and whole orbits of eligible factorizations open. It also leaves open a model supplying a state or additional physical operations that break the phase symmetry. For example, extra operators may commute with a degenerate $H$ individually while failing to commute with each other. They are outside the premise of jointly commuting data. Work on locality from the spectrum can use a specified class of factorizations and locality criterion, and identify equivalence classes in that setting. Such an equivalence class is a different target from the distinguished pair above. [Cotler, Penington & Ranard](https://arxiv.org/abs/1702.06142) · [Carroll & Singh](https://arxiv.org/abs/2005.12938)

### Adding one physically distinguished probe

**F.** The other extreme also has a failure mode. Assume the energy spectrum is simple and all nonzero *ordered* energy gaps are distinct. Supply one Hermitian $A$ with off-diagonal entries that connect the energy eigenvectors as a graph. The translates $A(t)$ are a finite sum of distinct exponentials, with coefficients $P_r A P_s$ for $r\ne s$. Linear independence of these time dependences lets the linear span of translates isolate every nonzero off-diagonal coefficient. If the associated algebra also contains arbitrary products and adjoints, it contains the matrix units on each edge and their products along paths, hence the full matrix algebra. This is a statement about generated algebras under the stated ideal arithmetic. It grants neither the time control and phase resolution needed for physical isolation of coefficients nor the operational ability to reuse a product of noncommuting observables. A physical rule needs to explain when those permissions hold. Supplying one spectral probe and declaring its entire algebra independently executable could supply too much access. [Earlier operational closure test](relays_and_joint_readout.md#pull-back-the-whole-available-readout)

## Where boundary sufficiency stops

**F.** Two intermediate descriptions can be equivalent for a declared family of comparisons. For example, say two candidate descriptions agree if they give the same prediction in every admitted continuation. If the admitted continuations are closed under composition, replacing a description by an equivalent one stays valid under further admitted composition. This yields an exact notion of sufficient boundary data without specifying tensor factors. The family of continuations is an input and the result need not extend to new physical readouts. Predictive equivalence and minimal-state reconstruction show this in an ordered stochastic setting, where the order and observation alphabet are supplied. [Shalizi & Crutchfield](https://arxiv.org/abs/cond-mat/9907176)

An exact physics example is scattering equivalence. Let $\Omega_\pm$ be the assumed incoming and outgoing wave operators for a Hamiltonian $H$ and free dynamics $H_0$. Suppose a unitary $W$ satisfies $(W-I)e^{-iH_0t}\to0$ strongly as $t\to\pm\infty$. Its adjoint has the same property. With the same free dynamics, $H'=WHW^\dagger$ has $\Omega_\pm'=W\Omega_\pm$. This follows by inserting $W^\dagger$ on the free input in the defining limit and using the asymptotic condition. The scattering operator $\Omega_+^\dagger\Omega_-$ is therefore identical. Field identifications or finite-time observables can still depend on the description chosen. If all those observables are mapped along with the dynamics the physics is unitarily equivalent. If a finite-time observable is calibrated and held fixed, its measurement can add data beyond the scattering operator. A sufficient boundary for the scattering experiment has not thereby fixed every physical use of the process. [Ekstein](https://doi.org/10.1103/PhysRev.117.1590)

**A.** The spectral, asymptotic and composition tests suggest a disciplined distinction. A physical pattern can be identifiable in a given range of experiments before there is evidence that all the operations we call a subsystem can act on it. Further composition tests can promote that pattern to an effective system description, or expose the interaction, shared constraint or restricted readout on which the description depended. To explain the underlying architecture one still has to specify how the relevant continuations become possible.
