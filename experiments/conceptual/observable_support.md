# Diagnostics for reconstructing support from physical comparisons

These comparisons separate the support of a physical coupling, the algebra that represents an intervention at a specified boundary, and the support of a detectable change in some continuation. The field examples use existing spacetime and equations so these meanings can be tested against one another. The modular examples ask what can be reconstructed after removing spatial labels from the input. [Synthesis](../../synthesis/support_from_observables.md) · [Source notes](../../literature/source_notes/observable_support.md)

## Two different sources can have the same final effect

**F.** In Minkowski spacetime, let $P=\partial_t^2-\nabla^2+m^2$ and let $\psi$ solve $P\psi=0$ with nonzero smooth, compactly supported Cauchy data. Take two smooth time cutoffs $\chi_1,\chi_2$ that each rise from zero to one in a bounded time interval, with the first strictly before the second. Define two source profiles by

$$
f_i=P(\chi_i\psi)=[P,\chi_i]\psi .
$$

Derivatives of the cutoffs vanish outside their slabs. Finite propagation from the compact Cauchy data bounds the spatial support of $\psi$ there. Each source is therefore compactly supported in its own slab. The retarded solution to $Pu=f_i$ with zero past data is $G_{\rm ret}f_i=\chi_i\psi$. The advanced solution with zero future data is $G_{\rm adv}f_i=(\chi_i-1)\psi$. Consequently the causal propagator $E=G_{\rm ret}-G_{\rm adv}$ gives the same $Ef_i=\psi$ for both sources. Equivalently $f_1-f_2=P((\chi_1-\chi_2)\psi)$ with compactly supported argument. [Green-operator and source framework](../../literature/source_notes/observable_support.md#field-responses-and-physical-probes)

For a classical external source linearly coupled to the quantum field, the completed scattering transformation shifts the free field by the corresponding homogeneous solution, up to a common convention for the source sign. The final transformation of every field observable is the same for $f_1$ and $f_2$. In the free Weyl algebra this is also the field-equation identity $W(f_1)=W(f_2)$. Conditioning on a coherent reference to the source, or including the source apparatus and its records, enlarges the experiment and could distinguish the implementations. The equality is for the field with the full source completed.

A probe between the slabs sees the retarded displacement $\psi$ for $f_1$ and zero for $f_2$. Smear a field readout near any point in that slab where $\psi$ is nonzero to obtain a nonzero difference. One comparison thus describes the field completely at the final boundary and cannot determine how it got there. An intervention in the interval reveals the missing distinction. Orientation in this test comes from comparing preparations with a common past and the supplied retarded condition. The antisymmetric $E$ that fixes the final transformation supplies no such physical orientation on its own.

## Silence can have more than one physical cause

**F.** For two real smearings $f,g$ take the convention $W(f)W(g)=\exp(-iE(f,g)/2)W(f+g)$, with $E(f,g)$ the real antisymmetric causal pairing in this convention. An admitted classical source or Weyl kick of strength $\lambda$ conjugates the second operation by a phase.

$$
W(\lambda f)^* W(g) W(\lambda f)=\exp\bigl(i\lambda E(f,g)\bigr)W(g).
$$

If the pairing is zero, all preparations give the same statistics for the real and imaginary quadratures of this observable before and after the kick. If the pairing is nonzero, one can choose $\lambda$ and a quadrature to distinguish the two operations in the free vacuum, whose expectation of $W(g)$ is real and nonzero. Implementing either quadrature is a premise of the comparison. With variable strengths this test determines the zero pairing without starting from unrestricted state preparation.

In $3+1$-dimensional flat spacetime the free massless scalar's causal propagator is supported on the null cone. Take two small open regions so that every point of the second is strictly to the timelike future of every point of the first. Then $E(f,g)=0$ for all smearings supported respectively in those regions. In particular, their free Weyl algebras commute. In the massive case the propagator has a smooth, generically nonzero term proportional to $mJ_1(m\sqrt{t^2-|\mathbf{x}|^2})/\sqrt{t^2-|\mathbf{x}|^2}$ in the timelike interior, up to a conventional sign and constant factor. Around a timelike pair where this term is nonzero, sufficiently small smearings of one sign give a nonzero pairing. Massive and massless fields on the same geometry can thus respond differently to entirely timelike comparisons. The wave operator, spacetime dimension and admissible couplings enter this test. [Huygens and massive-response sources](../../literature/source_notes/observable_support.md#field-responses-and-physical-probes)

**F/A.** If a deterministic unitary implementation fixes every observable in a candidate algebra under all states in a family that separates operators, it commutes with that algebra. The proof promotes equality of expectations to $U^*bU=b$, then multiplies by $U$. This identifies the family unaffected by this operation. It requires the separating preparations and admitted readouts. There is an analogous way to organize whole families of interventions. For any such family, collect the effects fixed by every nonselective, complete intervention in it. Adding permitted interventions can only shrink this set. The resulting inclusion order classifies invariance under the available operations. It offers a possible starting datum for reconstruction, conditional on how the operations and their physical reuse have been selected. A complement of commuting observables alone may contain more than the observables physically generated in the proposed complementary regions. [Duality and measurement assumptions](../../literature/source_notes/observable_support.md#which-observable-algebras-have-physical-support)

## What an exact modular construction demands

**F.** Let $N\subset M$ be von Neumann algebras with a common cyclic and separating unit vector $\Omega$. Cyclic means that applying algebra elements to $\Omega$ generates a dense set of vectors. Separating means that two elements agree as operators if they agree on $\Omega$. Use a half-sided convention where $\Delta_M^{it}N\Delta_M^{-it}\subset N$ for $t\le 0$, with $\Delta_M$ the modular operator of $M$ with respect to $\Omega$. The half-sided modular inclusion theorem gives strongly continuous unitaries $U(a)=e^{iaQ}$ fixing $\Omega$, with $Q\ge 0$, and

$$
N=U(1)M U(1)^*,\qquad
U(a)M U(a)^*\subset M\quad (a\ge 0),\qquad
\Delta_M^{it}U(a)\Delta_M^{-it}=U(e^{-2\pi t}a).
$$

This permits a labeling of the translates $M_a=U(a)M U(a)^*$ by ordered half-lines. For $a<b$, the candidate bounded interval algebra consists of the elements of $M_a$ commuting with $M_b$. To get the standard interval reconstruction from the initial pair, require that $\Omega$ is also cyclic for $M\cap N'$. This is an extra hypothesis with content. Lechner and Scotford exhibit a family of genuine half-sided inclusions sharing $U$, $\Omega$ and the modular data of $M$. At positive deformation parameter they have trivial relative commutants. Sided translation survives and the construction yields only scalars in every bounded interval. [Statement and correction](https://arxiv.org/abs/math/0412061) · [Interval reconstruction](https://arxiv.org/pdf/hep-th/9703129#page=11) · [Counterexample](https://doi.org/10.1007/s00220-022-04324-x)

Two restrictions follow directly.

1. Differentiating the scaling law in the translation parameter, in the sense of the unitary generator, gives $\Delta_M^{it}Q\Delta_M^{-it}=e^{-2\pi t}Q$. If $Q$ is nonzero, some value in its spectrum is strictly positive. Unitary invariance and scaling imply that every positive value is in its spectrum, and zero is in its closure. Exact nontriviality requires an unbounded generator. The convention for setting $N=M_1$ calibrates the relative position of the chosen pair and supplies no physical length unit.
2. If $N$ is finite dimensional, each prescribed half-sided image inside $N$ has the same dimension as $N$, so every such inclusion under modular flow is equality. Inverting the flow yields equality for the other parameter sign. A stronger obstruction holds for a pure-point $\Delta_M$ in a separable representation. Its modular unitary is strongly recurrent, by simultaneous approximation of the phases on successively larger finite lists of eigenvectors. For any $t$ on the other half-line, choose recurrent times $s_n$ in the assumed half-line with $s_n+t$ still there and $\Delta_M^{is_n}$ converging strongly to the identity. Strong closure of $N$ then gives $\Delta_M^{it}N\Delta_M^{-it}\subset N$ for that $t$ as well. Invariance in both directions gives a state-preserving conditional expectation onto $N$ by Takesaki's theorem. On $x\Omega$ it acts by projection onto the closure of $N\Omega$, which is the whole space by cyclicity. Separation for $M$ then makes the expectation the identity and forces $N=M$. This applies, for example, to a faithful normal state in the standard representation of a separable type-I factor, where the eigenvalues of $\Delta_M$ on matrix units are ratios of density-matrix eigenvalues. [Modular invariance and expectation](../../literature/source_notes/observable_support.md#what-the-modular-results-reconstruct)

For a finite-dimensional single algebra with a full-rank density matrix $\rho$, modular flow is conjugation by $\rho^{it}$. The maximally mixed choice makes it trivial even when the set of allowed operations is unchanged. This checks that the parameter measures a property of the state and algebra. A physical clock or source of usable directed operations needs further explanation.

## A held-out test for the next candidate

**H.** Begin with physically justified alternatives and continuation rules. Record separately a comparison that the process allows, one that it prevents, and whether either conclusion is conditional on a field, a reference state, or an omitted record. Infer candidate observable families from which differences survive. Test those families with couplings, relative shifts, or intervening observations excluded from the selection. The free-field source construction gives a way to disconfirm a rule based solely on final scattering data. The half-sided examples with trivial relative commutant test a rule that claims to derive bounded regions from sidedness alone. A candidate should say what makes a specific inclusion physically relevant and how it supports comparisons before the regions, lengths, or clock readings are assigned. [Follow-up protocol](../../OPEN_QUESTIONS.md#next-investigation)
