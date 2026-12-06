# Relays, joint readouts, and exact operational isolation

The earlier investigations used exact equality at a specified interface. The question here is how that equality changes when controls and readouts can be composed, and which assumptions would make availability into a relation with a transitive closure.

## Pull back the whole available readout

**F.** Work with a fixed finite-dimensional interface, including any probe or flag registers already supplied, and a declared family of preparations. Let a sender choose deterministic intervention $S_0$ or $S_1$. Let $\mathcal B$ be the real span of receiver effects and let $\mathcal W$ be the allowed deterministic continuations, including the empty continuation. For any $W\in\mathcal W$ and $b\in\mathcal B$, the probability difference is

$$
\operatorname{Tr}\big[\rho (S_1^\dagger-S_0^\dagger)W^\dagger(b)\big].
$$

Exact isolation is equivalent to this being zero for every admitted preparation, continuation and effect. If preparations separate all Hermitian operators, it is equivalent to equality of the two adjoint maps on the real span of the pullbacks $W^\dagger(b)$. For a finite list of generators freely composable under the same inputs, start with $\mathcal B$, repeatedly adjoin its pullbacks under each generator, and stop once the real span stops growing. The identity and all permitted effects are treated as observable tests. Products of effects are added only when they are realized by the specified instruments or a joint readout. A restricted preparation set requires testing its annihilator explicitly. This is a decision procedure in the fixed finite model. Its inputs already include which continuations and probes can run. Unbounded ancillary resources need a separate closure argument. [Lorenz & Barrett](https://arxiv.org/abs/2001.07774) · [Vilasini & Colbeck](https://arxiv.org/abs/2109.12128)

**F.** An operationally no-signaling quantum channel established on all product states and all receiver effects satisfies a stronger statement than equality in a limited test. By linearity and the spanning property of product preparations, its receiver marginal channel factors through the receiver's input marginal. Tensoring the equation with an identity on an untouched reference preserves it. The argument holds for that channel and the same output marginal. Giving the reference or a flag a new joint output or changing the completion of the channel changes the proposed experiment.

For a narrow test, ancillas can matter even with the same isolated receiver marginal. Let the sender choose the classical control bit of a controlled-$Z$. If the only receiver input is an incoherent mixture in the $Z$ basis, every receiver effect gives the same probabilities. If the receiver can instead hold a second qubit and prepare a Bell pair across its two qubits, the same sender choice converts the pair between two distinct relative phases. The receiver's target qubit still has the maximally mixed state, but a joint $X\otimes X$ measurement now reads the sender's choice. This diagnoses the restricted preparation/readout assumptions. Complete no-signaling would have excluded the channel already. [Beckman et al.](https://arxiv.org/abs/quant-ph/0102043)

## When weak links compose exactly

**F.** Suppose the $i$th link is operated in a fixed reproducible context. It accepts a binary input $z$ and gives a binary readout with probability $p_i(z)$ for outcome one. Let every intermediate interface be able to use that result as the next input, with fresh or appropriately reset resources so that $p_i$ stays the relevant conditional law. Writing $\delta_i=p_i(1)-p_i(0)$, if the first sender chooses $x$ then the probability $P_i(x)$ of the $i$th output being one satisfies

$$
P_i(x)=p_i(0)+\delta_i P_{i-1}(x),\qquad P_0(x)=x .
$$

The endpoint contrast is $\prod_i \delta_i$. Any path of nonzero-contrast links gives a nonzero-contrast protocol if these compatibility and reinitialization premises hold. Under repeatable independent uses the endpoint can amplify any nonzero contrast statistically, at a cost that increases as the contrast decreases. On a bidirectional chain of distinct interfaces with unrestricted repetitions and relays, even distant endpoints can then signal. A finite causal cone must refer to event occurrences, physical budgets or failure of relay composition. Endpoint connectivity for unrestricted protocols loses that distinction. This is a conditional statement about resources and composition. It requires no universal clock. [Exact relay checks](../computational/check_causal_support.py)

**F.** For quantum channels with full preparations and effects, there is a useful optimal case. For a channel $\Phi$ define $D(\Phi)$ as the maximum trace distance between its outputs on any pair of input states. The trace distance is one-half the trace norm of their difference. Take two deterministic channels $\Phi:A\rightarrow B$, $\Psi:B\rightarrow C$ and allow any deterministic intervention on the intermediate register $B$, with no bypass outputs or pre-shared auxiliary route. Then

$$
\max_M D(\Psi M\Phi)=D(\Psi)D(\Phi).
$$

For the upper bound, any difference of density matrices is its trace distance times the difference of two normalized states with orthogonal supports, from the positive and negative parts. Thus $D(\Psi)$ is the largest possible contraction coefficient of $\Psi$ on such differences, and a deterministic $M$ has coefficient at most one. To reach the bound, take a maximizing input pair for $\Phi$ and measure the resulting outputs with a two-outcome optimal discrimination measurement. Its outcome contrast is $D(\Phi)$. Conditioned on that outcome, prepare one of a maximizing input pair for $\Psi$. The output difference is $D(\Phi)$ times the difference of the two selected outputs of $\Psi$. Physically granting that measurement-and-preparation intervention supplies the compatible relay. [Hiai & Ruskai](https://arxiv.org/abs/1508.03551)

### Two failures of naive transitivity

- **Incompatible axes (F).** A qubit channel dephases in the $Z$ basis. A following readout measures $X$. Each operation can convey a distinction in isolation, but the specified composite gives a fair result for every input. Insert a Hadamard rotation and the same interfaces convey a chosen $Z$ bit exactly. The difference comes from the admitted intermediate control.
- **Correlated memory (F).** Let the first link report $x\oplus R$ and the second report $y\oplus S$, where $(R,S)$ is freshly drawn from probabilities $1/2$ on $(0,0)$ and $1/4$ each on $(0,1)$ and $(1,0)$. Each isolated link has bit-flip probability $1/4$. With just one paired use, any deterministic binary relay $y=f(x\oplus R)$ is constant, identity or negation. A constant relay is independent of $x$. For identity or negation, $R\oplus S$ is fair, so the endpoint is independent of $x$. A randomized relay is a mixture of these cases. With independent draws for the two links the contrast of an identity relay is instead $1/4$. The difference is entirely in the physical compatibility of the two channel uses. [Exact finite controls](../computational/check_causal_support.py)

A further distinction applies to reversible control. For a single two-factor unitary with complete input and output facilities, exact absence of influence in one direction forces it to factor and therefore excludes influence in either direction. A many-port unitary can still route information directionally among specified input/output occurrences. For example, a cyclic permutation can map only the preceding port's input to each output in one use. Treating each port as the same event makes an artificial causal loop. Iterating the permutation with those same carriers is a different experiment. [Beckman et al., § VII](https://arxiv.org/abs/quant-ph/0102043) · [Lorenz & Barrett](https://arxiv.org/abs/2001.07774)

## Coherent wiring can change what the receiver gets

**F.** The quantum switch offers a control against treating reduced channel outputs as a complete account of every possible readout. In the setup of Ebler, Salek and Chiribella, coherently order two completely depolarizing $d$-dimensional channels using a two-level order control initially in $|+\rangle$. In the control's order basis, their combined target-control output for an input state $\rho$ is

$$
\frac{1}{2}
\begin{pmatrix}
I_d/d & \rho/d^2\\
\rho/d^2 & I_d/d
\end{pmatrix}.
$$

The target marginal is maximally mixed and the control marginal is the same for every $\rho$. For two orthogonal inputs, the joint output trace distance is $1/d^2$. Comparing just the target outputs from two ordinary fixed-order uses would miss the distinction. The switch supplies a coherent operation on the channel slots and a joint output interface. Its information is in relative order coherence, which is absent from the target marginal. This is an example of the difference between a complete experiment and a restricted interface description under a change of resources. It supplies no faster-than-light protocol. [Ebler, Salek & Chiribella](https://arxiv.org/abs/1711.10165)

**A.** The simplest record of availability needs to say what the independently choosable control is, which physical contexts can co-occur, and which single or collective readout can use the difference. A pairwise graph can be derived for a declared task. Its transitive closure and its ability to represent jointly accessible information need justifications of their own. [Cotler et al., § 4.1](https://arxiv.org/abs/1811.05485) · [Vilasini & Colbeck](https://arxiv.org/abs/2109.12128)
