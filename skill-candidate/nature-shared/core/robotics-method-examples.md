# Robotics Method examples: section progression, paragraphs and sentences

Read this file when a robotics or control paper drafts or revises its Method
(controller design, learning law, estimator, model construction and their
theory). It is selected from the task index of
[robotics-writing-examples.md](robotics-writing-examples.md), whose common
instructions and author requirements stay in force (requirements 4, 5 and 9 to
13 concern the Method). B04, B05 and B07 in that file remain the cards for
estimation chains, method choice and modelling assumptions around an equation.

The cards are organized in three layers: how a Method section progresses
(M01, M02, M14), the paragraphs that carry a Method (M03–M10, M12, M13, M15) and
sentence patterns with what to leave out (M11). Each card quotes complete original sentences,
gives its logic skeleton (what each step does, why it sits there, which
pattern of robotics-logic-skeletons.md it instances), states the function of
each sentence and what transfers. The science of an
exemplar never transfers. Quotations only join layout line breaks and repair
hyphenation; an equation that interrupts a quotation is marked as such. PDF
pages count from the first page of the file.

How to use the cards:
1. Write the Chinese outlines of the section, the subsection and the
   paragraph, in that order, as [robotics-logic-skeletons.md](robotics-logic-skeletons.md)
   (LS01) describes, and have each confirmed by the author before English is
   written. Every step of the logic the author confirmed appears in the draft,
   in the confirmed order, and nothing the author has not confirmed is added.
   Each step is carried by what it says, not by a sentence of its own: a step
   that explains why a construct works is usually carried by the verb of the
   construction sentence and by its equation, as C01 s7 and the approved
   realizations in M13 and K04 do.
2. Pick the card whose paragraph function matches: opening a subsection,
   continuing from the previous section's result, motivating a design detail,
   introducing a new construct, closing a gap with a borrowed tool, presenting
   an equation, stating a property. Judge a card sentence by what it does in
   its paragraph, not by its sentence pattern. Set the exemplar's steps beside
   the steps of the paper's algorithm and decide, each with a reason, what is
   imitated and what is not (requirement 16).
3. When a card has a paragraph at the same position with the same function,
   imitate its logic and expression together, with the author's content: each
   sentence of the draft follows one main card sentence, compared at the same
   level of detail (length, subject, verb), and a fact is stated once.
   When no card has a paragraph at the same position with the same function,
   settle the logic first and write it with the expression the cards teach
   (the sentence table in M11, each card's What transfers); do not stitch
   sentences from several cards together. A part without a whole exemplar is
   not a weaker draft for that reason.

Main anchors: L03 (M01, M08, M09) for a learning law built step by step; C01
(M05, M07) for constructs introduced from an insight; P11 (M02, M04) and P03
(M03) for subsection openings; T02 and P05 (M14) for the order of a learning
subsection; R13 (M13) for a learner whose prediction is rewritten with a
designed data set; P05 (M15) for auxiliary terms that make an unmeasurable
error usable.

## Layer 1. Section progression

### M01｜From a borrowed lemma to the proposed law (L03)

**Source.** Li and Ge, *Impedance Learning for Robots Interacting With Unknown
Environments*, TCST 22(4), 2014 (L03), §III, PDF pp.3–4.

The section runs in this order:
1. §III-A "Preliminary: Generic Betterment Scheme": one sentence of purpose
   ("For the development of impedance learning in the following section, we
   introduce the following lemma about the betterment scheme."), then Lemma 1
   with its citation.
2. §III-B opens with the purpose and the design (M09), then a gap and the
   borrowed tool that closes it (M08).
3. The derivation that applies the tool: state-space form (12), comparison of
   (16) and (17), and the resulting learning law (19).
4. Remarks 1 to 4 hold discussion, practical notes and limitations (M10).

**Logic skeleton.** Borrowed lemma as a preliminary with one sentence of
purpose → purpose and design of the proposed law → the quantity the design
needs but cannot obtain (the environment gradient) → the borrowed tool that
produces it → the derivation that applies the tool → the law → remarks. The
lemma comes first because the derivation applies it; the gap appears at the
step that lacks the quantity, not in an opening paragraph (LS04, LS06 route c).

**What transfers.** A borrowed result is placed as a preliminary with one
sentence of purpose and is not proved again. The proposed part is built in the
order purpose, design, gap, tool, derivation, final law, and the discussion
goes to remarks. The section contains the algorithm and its theory only.

### M02｜From a task property to a redesigned controller (P11)

**Source.** Xing et al., *Impedance Learning for Human-Guided Robots in
Contact With Unknown Environments*, T-RO 39(5), 2023 (P11, called L10 in the
author's notes), §IV, PDF p.5.

The section runs in this order:
1. The opening paragraph (quoted and analysed in B06 of
   robotics-writing-examples.md): the property of a repetitive task, what it
   means for the disturbance coefficients, and "We modify here the adaptive
   impedance control proposed in Section III for repetitive tasks".
2. The disturbance in spatial form (19), from which the control is redesigned
   (20) and the learning laws are given (21) with one where clause.
3. Three sentences that motivate the piecewise form of (21) (M04), then the
   role of the new factor Λ.

**Logic skeleton.** Task property (repetition) → what it implies for the
unknown (a spatial form) → the earlier design named as the one being modified
→ redesigned control → learning law → motivation of a design detail right
after the law. The property opens the section because it is what makes the
extension possible; each equation needs the one before it (LS04, LS06
route d).

**What transfers.** A section that extends an earlier design opens with the
property that makes the extension possible and names the earlier design it
modifies; the equations follow in the order model, control, learning law, and
the motivation of a design detail comes right after the law it explains.

### M14｜A learning subsection ordered by what each step needs (T02, P05)

**Source 1.** Li et al., *Impedance Learning-Based Adaptive Force Tracking for
Robot on Unknown Terrains*, T-RO 41, 2025 (T02; P10 in the author's notes),
§II-C "DRL for Impedance Learning", PDF pp.4–5.

**Source 2.** Jiang et al., *Composite-Learning-Based Adaptive Neural Control
for Dual-Arm Robots With Relative Motion*, TNNLS 33(3), 2022 (P05), §III-B
"Composite Learning", PDF p.6.

| Step | T02 §II-C | P05 §III-B |
|---|---|---|
| What is modelled | "The control signal consists of two parts u(t) = uf(t) + ub(t)" (12) | "The RBFNN is constructed to approximate f(xc) as f(xc) = ŴᵀS" (43) |
| The data the learner uses | "uf p(t) = g(νp−1(t))" (13), "where νp−1(t) is the regression vector containing the signals recorded during the previous trial", and its components (14) | "To improve the learning performance of the neural weights, the following auxiliary term is introduced to design the learning law:" P and Q with the forgetting constant γ (44) |
| What is computed from them | the MLP output (15) and its evaluation, observations, reward and Q-function (16)–(19), and the cost (20)–(21) | "Then, let us define a novel predication error as" ε = Q(t) − P(t)Ŵ (45), with ε = P(t)W̃ + εa (46) |
| The update law | "the gradient of the expected cost concerning the controller hyperparameters θp is computed as" Δθp = −η∂Jcost/∂θp (22) | "The neural weight adaptation law is designed as follows:" (48), with the projection (49) |
| Discussion | Remark 1 after (14): why the regression vector holds the input and the state | Remark 4 after (44): why the forgetting factor is used; Remark 5 after (49) |

**Logic skeleton.** This is LS04 inside one learning subsection: model →
data the learner uses → prediction or error computed from them → update law →
a remark for a reason longer than one sentence, placed after its equation
(LS07).

**What transfers.** The equations of a learning subsection follow the
algorithm's dependency: the model, the data the prediction uses, the
prediction or error computed from those data, the update law that uses it,
and, for a learner with a persistent model, the maintenance of that model.
Each quantity is defined before the equation that uses it, so a designed data
set comes right before the prediction it changes, not after the update law. A
reason for a choice of data goes to a remark after its equation when it needs
more than one sentence.

## Layer 2. Paragraphs

### M03｜Subsection opening: the method class, its limit, the proposed design (P03, P17)

**Source 1.** Li et al., *Asymmetric Bimanual Control of Dual-Arm Exoskeletons
for Human-Cooperative Manipulations*, T-RO 34(1), 2018 (P03), §III, PDF p.2.

> Various approaches have been proposed for estimating the stiffness of robot actuators [13]–[16]. However, these approaches cannot be applied to human–robot cooperation due to ignoring the estimation of human intention.

Two further sentences on how human intention is represented follow, and the
paragraph closes with the proposed design: "In this paper, a six-axis
force/torque sensor is used to estimate the muscular efforts that the subject
contributes to the end-effector, as shown in Fig. 1(b) and (c) and to predict
the operator's motion in advance."

**Source 2.** *Robot Learning System Based on Adaptive Neural Control and
Dynamic Movement Primitives*, TNNLS 30(3), 2019 (P17), §IV, PDF p.5.

> In practice, robot manipulators have to interact with various payloads. To account for the influence of the unknown payload on the manipulator dynamics, an NN-based controller is designed to track the reference trajectory generated from the motion model in joint space.

| Position | Function |
|---|---|
| P03 s1 | The class of existing approaches, with a group citation |
| P03 s2 | Why the class falls short here, as a mechanism ("due to ignoring") |
| P03 last | "In this paper," the proposed design and its role |
| P17 s1 | The practical condition the subsection addresses |
| P17 s2 | Purpose clause ("To account for"), then the design and its task |

**Logic skeleton.** Class of methods → their limit, stated as a mechanism →
purpose → the design. In P03 (§III) and P17 (§IV) this opening sits at the
subsection of the paper's most distinctive module, where the reader needs to
know which mechanism the new construct removes before meeting its equations.
The limit is a mechanism, not a missing feature, so that the design that
follows reads as its remedy.

**What transfers.** This opening belongs to a subsection that introduces a
core new construct (requirement 11). It addresses a class of methods or a
practical condition, not one named paper. The limit is stated through its
cause, and the design follows in a purpose clause or an "In this paper"
sentence. The whole opening takes two to four sentences. A subsection that
continues a derivation, presents a borrowed module or states a theorem opens
from the previous result or a definition instead, as in M12.

**Variant 1: the chain right before the construct.** When the subsection must
first set up a baseline or a model, it opens with a definition and the chain
stands in its middle, right before the new construct. G05 §III-B ("Event-
Triggered Adaptive Neural Impedance Control of Robotic Systems", TNNLS 2024)
opens "Define a filter error vector as" (p.4), writes the continuous baseline
ANIC, and only then gives its cost, "the states have to be continuously
updated, which need continuous sampling and communication" (p.4), before the
event-triggered law. G06 §III-A (TNNLS 2018) writes the model-based law and
its stability first, then "the model-based control (18) may be not be
realizable. Therefore, fuzzy NN is used to approximate the uncertainties via
the online learning." (p.4).

**Variant 2: the paper's own baseline as the existing practice.** The
"existing" side of the chain may be a construct the paper has just written:
G05's ANIC, and C01 §III-A, which starts from the simplest structure ("Consider
a feedback controller consisting solely of a damping term and a gravity
cancellation term", p.2) and states what it cannot do before the next
construct (M07).

**Author-approved realization (TCYB revision, §III-A opening, approved
2026-12-09, consequence revised 2026-12-10).**

> Gaussian process methods share the impedance learned at similar robot states to improve the learning efficiency of the ILC [5], [6]. However, since successive time instants have similar states, each update is inherited by the next instant and accumulates along time, which may cause excessive impedance updates. To avoid this accumulation, an ILC-informed fast-AGP is developed based on [26], which embeds the ILC recursion into the GP prediction through a time–iteration memory.

It follows P03 for the class and its mechanism-level limit and P17 for the
purpose clause; the author asked that the opening address the method class
("Gaussian process methods") rather than one paper. The consequence was first
"which may cause oscillation"; the author changed it to "excessive impedance
updates" because that is the direct result of the mechanism, while oscillation
is a stronger effect that depends on conditions and should not be attributed
to the existing methods in general. "may" stays, because the excess can occur
but does not always occur.

What the approved version does, as the author settled it (2026-12-09): the
time and iteration qualifiers are replaced by one concept, "a time–iteration
memory"; the verb says what the design does to the base method ("embeds the
ILC recursion into the GP prediction") instead of listing what it does along
each direction; and the opening states the problem the design removes
(accumulation along time) before the construction.

The same holds inside a paragraph: a sample set or memory is named by the
concept it realizes, and its time and iteration indices go to the equation.

### M04｜Motivation of a design detail in three sentences (P11, L01)

**Source 1.** P11, §IV, PDF p.5, right after the learning laws (21).

> In traditional iterative learning control, a fixed iteration period is needed to ensure system stability. However, humans never repeat a movement with exactly the same time duration [27]. In our proposed method, the learning laws in (21) are designed as piecewise functions.

**Source 2.** Ganesh et al., *Biomimetic Motor Behavior for Simultaneous
Adaptation of Force, Impedance and Trajectory in Interaction Tasks*, ICRA 2010
(L01), PDF p.6.

> In traditional iterative or adaptive control, as the learning is related to feedback, random trial errors in different directions can lead to the cancelation of model from the previous trials [14]. In the proposed algorithm, any error, irrespective of its direction, leads to an initial increase in impedance which helps reduce the error and promotes the iterative learning of force.

| Position | Function |
|---|---|
| s1 | What the traditional method class requires or does |
| s2 | "However," the fact of the task that conflicts with it |
| s3 | "In our proposed method," the design detail, citing its equation |

**Logic skeleton.** What the traditional practice of the class requires →
the fact of the task or mechanism that conflicts with it → the design detail,
by its equation number. It comes right after the law whose detail it
motivates, so the reader can tie the reason to one term (LS07).

**What transfers.** A design detail is motivated by contrast with the
traditional practice of the class, in three sentences of about 50 to 80
words. The conflict is a fact (of the task or of the mechanism), and the last
sentence names the design by its equation number.

**Author-approved realization (TCYB revision, §III-B opening, 2026-11-25; the learning law is (17) in the final numbering of 0869dd5).**

> In existing ILC methods such as [18] and [6], the impedance parameters are updated with fixed learning rates. However, a fixed learning rate can hardly balance learning efficiency and update stability. In our proposed method, the update in (17) is scaled by an adaptive moment-based optimization strategy inspired by AdamW [25].

### M05｜A new construct introduced from an insight (C01)

**Source.** Kronander and Billard, *Passive Interaction Control With Dynamical
Systems*, RA-L 1(1), 2016 (C01), §III-C, PDF p.3.

> The restriction to conservative systems previously was necessary to cancel the term λ1 ξ̇ᵀ f(ξ) in the rate of change of the kinetic energy in the system. However, that term only has to be canceled for ξ̇ᵀ f(ξ) > 0. If ξ̇ᵀ f(ξ) ≤ 0, the control is contributing to the decrease of kinetic energy. Consider at time t0 that the system has a particular energy level W(t0). Now assume that at t1 > t0 energy has been dissipated so that W(t1) < W(t0). This dissipated energy provides in a sense a passivity margin — the system would be passive even if W(t1) = W(t0). This fact can be exploited by augmenting the state vector with a virtual state that is capable of storing energy that would otherwise be lost in dissipation. This stored energy can then be released in order to implement control actions that would be non-passive in the original system without the storage element. This concept, sometimes referred to as energy tanks, features prominently bilateral tele-manipulation [17]–[19] and has also been applied to variable stiffness control [20].

| Position | Function |
|---|---|
| s1–s3 | Why the earlier restriction existed and when it is actually needed |
| s4–s6 | The insight: dissipated energy is a margin the system does not use |
| s7 | "This fact can be exploited by augmenting" the state with a construct described by what it can do |
| s8 | What the construct makes possible |
| s9 | The name of the concept and where it comes from |

**Logic skeleton.** Why the earlier restriction existed (a term in the
previous derivation) → when that term actually has to be handled → the insight
(the dissipated energy is an unused margin) → the construct that exploits it →
what it enables → the borrowed concept named with its sources. The need comes
from a term the paper has already written, and the construct from a property
of that term (LS06 routes a and e).

**What transfers.** A core construct is introduced from an insight about the
system, with the construct as the means that exploits it ("This fact can be
exploited by"). The construct is described by its capability, the next
sentence states what it enables, and the borrowed name comes last with its
sources. The subject of the key sentences is the fact or the construct, and the
verbs say what they do (provide, exploit, store, release).

### M06｜Limitation, mechanism, result (L09)

**Source 1.** Peng, Chen and Yang, TNNLS 33(9), 2022 (L09), §II-D-2, PDF p.3.

> In a deterministic learning theory, it has been pointed out that approximation of unknown functions can be achieved by local RBFNN (ŴᵀS) with the convergence of tracking errors [42]. However, activation responses are small for the NN nodes whose centers are far from the input, as shown in Fig. 2. When this happens, the learning ability of the RBFNN could not guarantee the desired approximation performance since not enough NN nodes can be used to accumulate the learning the ability. To solve this, the developed RBFNN learning framework can automatically place new NN nodes with centers close to input trajectory and discard the NN nodes that have little responses to the activation function during the learning period, as shown in Fig. 2. After that, the network will have a compact set N1 to cover the input trajectory. According to Lemma 1, the dynamic RBFNN could achieve the desired approximation performance.

| Position | Function |
|---|---|
| L09 s1 | What the existing theory provides |
| L09 s2–s3 | The limitation and its consequence |
| L09 s4 | "To solve this," the mechanism with concrete verbs (place, discard) |
| L09 s5–s6 | The result and the guarantee it restores |

**Logic skeleton.** What the existing theory provides → its limitation
and the consequence for this method → what is added or removed → the result
and the guarantee it restores. It sits where the structure is used, after the
theory it relies on (LS06 route b).

**What transfers.** A modification of a structure is written as limitation,
then what is added or removed, then the result. When the modification is a
data set that changes a learner's prediction, M13 shows how the change is carried
through the equations of the prediction, which one sentence pattern cannot
do.

### M07｜The next construct from the shortfall of the previous one (C01)

**Source.** C01, §III-B, PDF pp.2–3.

> While the selective damping in Section III-A allowed selective energy dissipation, it can not drive the robot forward along the integral curves of f. The system would hence only move if external energy is provided to it, in which case kinetic energy along the desired direction of motion would be accepted while kinetic energy in directions perpendicular to the desired motion would be dissipated. In order to make the robot move along the integral curves of f without external input, we have to add some driving control to Eq. (2).

**Logic skeleton.** What the previous construct achieves → what it leaves
undone → the consequence → the purpose → the next construct. The subsection
opens from the shortfall of the paper's own previous construct, so the
"existing method" of the chain is the paper's baseline (LS06 route b).

**What transfers.** "While A achieved X, it cannot Y" links two subsections
by what the first construct leaves undone; the purpose clause "In order to"
then states the need and the next construct.

### M08｜A gap closed by a borrowed tool (L03)

**Source.** L03, §III-B, PDF p.3.

> Because the environment dynamics are unknown, the gradient of reinforcement ∂Γᵏ(t)/∂fᵏ(t) is not available. The betterment scheme in Lemma 1 is adopted to cope with this problem in the following.

**Logic skeleton.** Why a quantity is unavailable → the borrowed tool
adopted to obtain it. It stands at the step of the derivation that needs the
quantity (LS06 route c).

**What transfers.** One sentence for the gap with its cause, one for the
borrowed tool. Borrowed parts are "adopted" or "employed", not "proposed".

### M09｜Purpose, design, equation, where clause (L03, R13, T02)

**Source 1.** L03, §III-B, PDF p.3; learning law (10) follows the quotation.

> To develop impedance learning, a cost function to measure the interaction performance is usually defined. We denote this cost function as Γ(t) and explain it later. Because arbitrary selection of Md(t) may cause instability [42], it is fixed to equal to the apparent inertia and only Cd(t) and Gd(t) are updated during the learning process. To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:

After (10): "where positive scalars βC and βG represent the learning rates."

**Source 2.** R13, §III, PDF p.5; the energy function (5) follows.

> Given a demonstration set D = {x_{t,n}, ẋ_{t,n}}_{t=1,n=1}^{t=T_n,N}, we present the following neural energy function to capture demonstration preferences:

**Source 3.** Li et al., T-RO 41, 2025 (T02), PDF p.4, the where clause after
uᶠₚ(t) = g(νₚ₋₁(t)) (13).

> where νp−1(t) is the regression vector containing the signals recorded during the previous trial.

**Logic skeleton.** Purpose or input → a design choice with its reason →
the equation in the form the method computes → each symbol's identity. This is
the unit that presents every key equation (LS07).

**What transfers.** Before an equation, one sentence gives its purpose or its
input ("To", "Given"); a design choice that needs a reason gets one because
clause with a citation; after the equation, one where clause gives each
symbol's identity, with its value or the reason for it when the text needs
them. What several parts form together is named in the construction sentence
before the equation, as C01 s7 says what the augmented state can do (M05); the
where clause does not add it. A new construct is introduced once. The
sentence before its equation names it by its role and may give its symbol, as
L03 does ("We denote this cost function as Γ(t)") and R13 does ("we denote
the novel demonstration set as D̄"); P05 leaves the symbols to the equation
(M15). A relation the reader needs before the equation goes into that
sentence; a relation derived from the equation comes after it. Data from a previous trial or iteration are
identified in the where clause only by where they come from.

### M10｜After a result: one sentence of meaning, remarks for discussion (K16, R13, L03)

**Source 1.** Kronander and Billard, *Stability Considerations for Variable
Impedance Control*, T-RO 32(5), 2016 (K16), §III, PDF p.3.

> This candidate function is a generalized version of a Lyapunov function which is used for the analysis of time-varying scalar systems in [26]. Note that α → 0 ⇒ V2 → V1. In contrast to V1, however, this function allows to establish sufficient constraints for stability that are independent of the state. This is formalized in the following theorem.

**Source 2.** R13, §III, PDF p.5.

> Given Proposition 1, we can state that a Cartesian space vector x must have a corresponding polarlike space vector (r, θ). The conversion from the Cartesian space to the polarlike space actually decouples the length and direction components of the Cartesian space vector x.

**Source 3.** L03, Remark 3, PDF p.4.

> It is found that the above learning law has a simple formulation, which is developed based on the sensory feedback from the environment instead of modeling the environment.

**Logic skeleton.** A special case in one sentence → the property
announced → the theorem or proposition → at most two sentences of meaning →
remarks for discussion and limits. It comes right after the construct it
concerns (LS08).

**What transfers.** A special case of a construct takes one "Note that"
sentence and is not made a proposition; a property that matters is announced
("This is formalized in the following theorem") and proved. After a
proposition, at most two sentences give its meaning. Discussion, practical
notes and limitations go to remarks.

### M12｜A section that opens from the previous section's result (K16, R13)

**Source 1.** K16, §IV-B "Validating Impedance Profiles", PDF p.4, first three
sentences.

> The stability conditions presented in the previous section are constraints only on the stiffness and damping profiles. This means that it can be directly incorporated in an optimization or learning procedure, which is often utilized to generate impedance profiles. The outcome of these algorithms can hence be guaranteed to result in stable control.

**Source 2.** R13, §IV, PDF p.8, opening.

> In this section, we first learn an original ADS ẋ = o(x) with a desired equilibrium point, i.e., o(0) = 0, using a modified Gaussian process regression (GPR) algorithm [47]. Then, we introduce an approach to formulate a GAS ADS by combining the original ADS and the NEUM learned in the previous section.

| Position | Function |
|---|---|
| K16 s1 | The previous result, described by what kind of object it is ("constraints only on the stiffness and damping profiles") |
| K16 s2 | What that kind of object permits (it can be incorporated in an optimization) |
| K16 s3 | What the use of the result guarantees |
| R13 s1–s2 | What the section does first and then, with the previous section's construct named as an input |

**Logic skeleton.** The previous result stated by its kind → what that
kind of result permits → the design of this section. The section does not
repeat the paper's motivation, because the previous section's result is its
reason (LS04, LS05).

**What transfers.** When a section builds on a theorem or construct of the
previous section, the first sentence states the previous result by its kind
(constraints, a function, a condition), the next says what this permits, and
the design follows; two or three sentences carry the transition. The previous
result is not restated in full, and the details of the new problem (its
constraints, its objective) go to the equation and the text after it.

### M13｜A learner's prediction rewritten with a designed data set (R13)

**Source.** Jin et al., *Learning a Flexible Neural Energy Function With a
Unique Minimum for Globally Stable and Accurate Demonstration Learning*, T-RO
39(6), 2023 (R13), §IV-A "Learning GPR-Based Original ADS With the Desired
Equilibrium Point", PDF p.9, equations (34)–(40), then Proposition 6.

The subsection first states the base model and its posterior on the original
data. It opens "Given the demonstration set D = {x_{t,n}, ẋ_{t,n}} with size
M, we assume that the observations ẋ_{t,n} are generated from a disturbed ADS
as follows:" (34) $\dot x_{t,n}=g_T(x)+\phi_{t,n}$; states that each
component follows a GP whose mean and kernel "are defined as" (35)
$m_i(x)=0$, $k_i(x,x')=\sigma^2_{ker,i}\exp[-\tfrac12(x-x')^T\Sigma_i^{-1}(x-x')]$;
gives the joint Gaussian distribution of a query output and the data outputs
(36); and gives the posterior (37), whose mean is
$\mu_i(x^*)=m_i(x^*)+\vec k_i^T(x^*)(K_i+\sigma^2_{no}I)^{-1}(\vec{\dot x}_i-\vec m_i)$.
The paragraph that changes the data set follows, quoted whole with its
equations:

> The estimation of the true ADS can be set as ẋ = μ(x) = [μ1(x), . . . , μdx(x)]ᵀ, which can be used as the original ADS. However, we cannot ensure that the learned original ADS will have a desired equilibrium point. This issue can be solved by introducing a determined input–output pair (0, 0) into the demonstration set, and we denote the novel demonstration set as D̄. We can then rewrite (36) as
>
> $$\begin{bmatrix}\dot x_i^*\\ \vec{\dot x}_i\\ 0\end{bmatrix}\sim\mathcal N\left(\begin{bmatrix}m_i^*\\ \vec m_i\\ 0\end{bmatrix},\begin{bmatrix}k_i(x^*,x^*)&\vec k_i^T(x^*)&k_i(x^*,0)\\ \vec k_i(x^*)&K_i+\sigma^2_{no}I&\vec k_i(0)\\ k_i(0,x^*)&\vec k_i^T(0)&k_i(0,0)\end{bmatrix}\right) \quad (38)$$
>
> and compute the novel mean function of the posterior as
>
> $$\mu'_i(x^*)=m_i(x^*)+\vec k_i'^T(x^*)K_i'^{-1}(\vec{\dot x}'_i-\vec m'_i) \quad (39)$$
>
> where
>
> $$\vec k_i'^T(x^*)=[\vec k_i^T(x^*)\ \ k_i(x^*,0)],\quad K'_i=\begin{bmatrix}K_i+\sigma^2_{no}I&\vec k_i(0)\\ \vec k_i^T(0)&k_i(0,0)\end{bmatrix},\quad \vec{\dot x}_i'^T=[\vec{\dot x}_i^T\ \ 0],\ \vec m_i'^T=[\vec m_i^T\ \ 0]. \quad (40)$$
>
> We can then formulate the original ADS as ẋ = o(x) = [μ′1(x), . . . , μ′dx(x)]ᵀ. We will show that the original ADS has the desired equilibrium point, i.e., o(0) = 0.

| Position | Function |
|---|---|
| (34) | What is learned, and the data it is learned from |
| (35) | The GP model: mean and kernel |
| (36)–(37) | The joint distribution on the original data and the posterior it gives |
| s1 | The output of the original model |
| s2 "However," | The limitation of that output, in one sentence |
| s3 "This issue can be solved by introducing ..., and we denote ..." | The samples added to the data set, and the name of the new set |
| (38) "We can then rewrite (36) as" | The new joint distribution: where the added samples enter |
| (39) "and compute the novel mean function of the posterior as" | The new posterior mean, in the same form as (37) |
| (40) "where" | Each new block written from the original blocks and the added samples |
| s4 "We can then formulate" | The algorithm's output, built from the new posterior |
| s5 and Proposition 6 | The property the new set gives, announced and then proved |

**Logic skeleton.** Base model and its prediction on the original data →
the limit of that prediction → the designed data set, named → the prediction
rewritten on that set → each new term defined → the algorithm's output from
the new prediction → the property announced and proved. The data set comes
right before the prediction it changes and the property right after the
construct (LS04, LS08); the core construct is disclosed down to the formula
that computes the prediction (LS07).

**What transfers and what does not.**

| Transfers | Does not transfer |
|---|---|
| The organization of the mathematics: base model, the designed data set named and written as an equation, the prediction rewritten on that set, each new term defined, the algorithm's output taken from the new prediction | The sentence "This issue can be solved by introducing"; the author rejected a subsection opening built on it (M03, 2026-12-09) |
| The level of disclosure: the reader can follow the added samples into the formula that computes the prediction | Stopping at an abstract conditional expectation over the new set, which hides how the added samples and their weights enter |
| The prediction is written in the computational form of the learner the paper actually uses (sparse, weighted or online), with its statistics | The standard GPR joint distribution and posterior, when the paper's learner is a different one |
| New terms defined from the existing ones in one where block | The exemplar's result, assumptions and proof; the paper's own theory takes their place |
| The step R13 does not need: a learner with a persistent model is followed by its maintenance (M14) | Repeating in words why the data were chosen once the opening has stated the purpose |
| The new terms get symbols of their own (R13's k′ and K′), so the algorithm box and the appendix can point to them | Writing the new terms only inside one long posterior expression |
| The added data enter the prediction only; the maintenance paragraph and the algorithm box show what the persistent model keeps | A sentence saying in which steps the added data are not used |

What the approved version below does at this position, as the author settled
it (2026-11-25, 2026-12-09): one construction sentence carries the step. Its
purpose clause names what the set preserves ("the impedance information
propagated by the ILC recursion"), not the purpose the opening already gave;
the prediction is conditioned on the concept, and the two parts are named by
what they are, without a clause on what each does; the equation carries the
indices. The construction states the paper's own use of the learner, not its
original use and then an extension. The learning law follows from one
derivation lead-in, "Using the posterior means in the ILC law in (12), we
obtain the impedance learning law as follows:".

**Author-approved realization (TCYB revision, §III-A, commits 730899b,
4186b29 and 0869dd5, 2026-12-10).** After the opening (M03) and the GP model
(13), the conditioning set, the posterior and its statistics, and the learning
law follow in that order; the maintenance paragraph comes after the law.

> To preserve the impedance information propagated by the ILC recursion, we condition the GP prediction on a time–iteration memory formed by the sliding window and a forward sample block from the previous iteration:
>
> $$\widetilde X_t=X_{t-1}\cup\big\{(\mathcal Z^{j-1}(t+i),y^{j-1}(t+i)):0\le i\le\ell\big\} \quad (14)$$
>
> where $X_{t-1}$ is the sliding window of length $T$ before the current impedance update and $\ell$ denotes the forward horizon of the sample block.
>
> Given $\widetilde X_t$ and an inducing set $r$, the posterior mean of fast-AGP can be computed as
>
> $$\widehat y_t=\sigma_n^{-2}k_{r*}^{T}\left(K_{rr}+\sigma_n^{-2}\widetilde A_t\right)^{-1}\widetilde b_t \quad (15)$$
>
> where
>
> $$\widetilde A_t=K_{r\widetilde X_t}\widetilde\Lambda_t K_{\widetilde X_t r},\quad \widetilde b_t=K_{r\widetilde X_t}\widetilde\Lambda_t\widetilde{\boldsymbol y}_t,\quad \widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t). \quad (16)$$
>
> Here, $K_{ab}$ denotes the kernel matrix between the inputs in $a$ and $b$, $k_{r*}=K_{r\mathcal Z(t)}$, and $\widetilde{\boldsymbol y}_t$ is the vector of impedance labels in $\widetilde X_t$. For a window $X_s$ with $n_s=|X_s|$ samples ordered from oldest to newest, $\Lambda_s=\operatorname{diag}(\lambda^{n_s-1},\ldots,1)$, where $0<\lambda\leq1$ is the forgetting factor. The diagonal matrix $W_t$ contains the positive weights of the forward sample block.
>
> Using the posterior means $\hat{\mathcal B}_d(t)$ and $\hat{\mathcal S}_d(t)$ in the ILC law in (12), we obtain the impedance learning law with fast-AGP as follows:
>
> $$\mathcal B_d^j(t)=\hat{\mathcal B}_d(t)-\gamma_{\mathcal B}\dot e^j(t)\big(\dot\nu^j(t)-\dot\nu_d(t)\big)^T,\quad \mathcal S_d^j(t)=\hat{\mathcal S}_d(t)-\gamma_{\mathcal S}e^j(t)\big(\dot\nu^j(t)-\dot\nu_d(t)\big)^T \quad (17)$$
>
> After each impedance update, the GP model is incrementally updated by incorporating the new sample $(\mathcal Z(t),y^j(t))$ into the sliding window $X_t$. To adapt the inducing set to the updated window, we define
>
> $$S_{\mathrm{tot}}=\operatorname{tr}\left[\Lambda_t\left(K_{X_tX_t}-K_{X_tr}K_{rr}^{-1}K_{rX_t}\right)\right]. \quad (18)$$
>
> The input $\mathcal Z(t)$ is added to $r$ if $S_{\mathrm{tot}}>S_{\mathrm{th,tot}}$, and the least relevant inducing point is removed if $|r|>L$. The overall procedure is summarized in Algorithm 1, with its computational complexity analyzed in the Appendix. Compared with IL-SOGP [6], the improved learning efficiency is achieved at the expense of higher per-step computational cost.

| R13 | This realization |
|---|---|
| D̄, the demonstration set with (0, 0) added | $\widetilde X_t$ (14), the window with the forward block added, named by its concept in the sentence before the equation |
| (38), the new joint distribution | not copied: the learner is a sparse weighted GP, so the new samples show in the statistics (16) |
| (39), the new posterior mean | (15), the fast-AGP posterior on $\widetilde X_t$ |
| (40), the new blocks | (16) and the "Here" sentence: kernel matrices, labels, window weights and block weights |
| o(x) from the new posterior | (17), the ILC law that starts from the posterior means |
| none | (18) and Algorithm 1: maintenance of the persistent window and inducing set, with only the score the text uses; the deletion criterion stays in the Appendix |

### M15｜Auxiliary terms that make an unmeasurable error usable (P05)

**Source.** Jiang et al., TNNLS 33(3), 2022 (P05), §III-B "Composite
Learning", PDF p.6, from the start of the subsection to (46); Remark 4 sits
between (44) and (45).

> It should be emphasized that the robot dynamics f(xc) is strongly nonlinear and often not available in practice. Therefore, an RBFNN is introduced to address the nonlinearity. The RBFNN is constructed to approximate f(xc) as f(xc) = ŴᵀS (43) where S is a vector of the radial basis function, and Ŵ is the estimation of W∗. To improve the learning performance of the neural weights, the following auxiliary term is introduced to design the learning law:
>
> $$P=\int_0^t e^{-\gamma(t-	au)}S(x_c(	au))S(x_c(	au))^T d	au,\quad Q=\int_0^t e^{-\gamma(t-	au)}S(x_c(	au))ig(S(x_c(	au))^TW^*+arepsilonig)d	au \quad (44)$$
>
> where γ is a forgetting constant. [Remark 4] Then, let us define a novel predication error as
>
> $$\epsilon=Q(t)-P(t)\hat W \quad (45)$$
>
> Note that Q can be calculated from (32) and (43) as Q = ∫₀ᵗ e^{−γ(t−τ)} S(SᵀW∗ + ε)dτ = ∫₀ᵗ e^{−γ(t−τ)} Sτ′dτ, where τ′ = Nᵀτd. The combination of (44) and (45) yields ϵ = P(t)W̃ + εa (46) where εa = ∫₀ᵗ e^{−γ(t−τ)} S(xc(τ))ε(τ)dτ and W̃ = W∗ − Ŵ.

Remark 4: "e−γ(t−τ) in (44) is introduced to remain the boundedness of the
auxiliary terms: P and Q. This is because noises and external disturbances may
be accumulated over time in the integration, which leads to the oversize of P,
Q. The forgetting factor γ can help to maintain the amplitude of P and Q by
reducing the influence of the past time variables and, thus, help to improve
the convergence speed."

| Position | Function |
|---|---|
| s1–s2 | What is unknown, and the approximator introduced for it |
| (43) and where | The approximator and its estimated weights |
| "To improve ..., the following auxiliary term is introduced to design the learning law:" | Purpose, then the construct named by its role; P and Q appear first in (44) |
| "where γ is a forgetting constant" | The identity of the new parameter only |
| Remark 4 | Why the forgetting factor is there |
| "Then, let us define a novel predication error as" (45) | The quantity the learning law will use, built from the auxiliary terms |
| "Note that Q can be calculated from" | That the construct uses measurable signals only |
| "The combination of (44) and (45) yields" (46) | That the new quantity carries the weight error W̃ |

**Logic skeleton.** The unknown left over by the previous subsection's
derivation → the approximator → the purpose of the auxiliary terms → the terms
→ the new error built from them → that it is computable → its relation to the
weight error, derived from the equations → a remark for the forgetting factor.
P05 §III-B opens from the unknown of §III-A (LS06 route c); why the new error
improves convergence is left to Remark 6 after the proof, where its evidence
is (LS08).

**What transfers.** When an update needs an error that cannot be measured,
the paragraph gives the purpose and introduces the auxiliary terms by their
role, writes them in one equation, and names the new parameter in the where
clause. That the terms are computable from measured signals takes one "Note
that" sentence, and their relation to the unknown error is derived from the
equations ("The combination of (44) and (45) yields"), not asserted before
them. A reason that needs more than a clause, such as why the forgetting
factor keeps the terms bounded, goes to a remark.

## Layer 3. Sentences and omissions

### M11｜Sentence patterns and what the exemplars leave out

In the table, "..." marks the slot for the author's own content.

| Purpose | Exemplar wording | Source |
|---|---|---|
| Lead into an equation | "To gradually decrease Γ(t) by updating ..., the following learning law is proposed:"; "Given a demonstration set D, we present the following ... to ...:"; "Consider now a modified controller with negative velocity error feedback:" | L03, R13, C01 |
| Reason for a choice | "Because arbitrary selection of Md(t) may cause instability [42], it is fixed ..." | L03 |
| Link to the previous construct | "While the selective damping in Section III-A allowed ..., it can not ..." | C01 |
| Gap and tool | "... is not available. The betterment scheme in Lemma 1 is adopted to cope with this problem" | L03 |
| New construct | "This fact can be exploited by augmenting ... with ..."; "This issue can be solved by introducing ... into ..., and we denote ... as ..." (for a data set that changes a prediction, M13 gives what transfers beyond this sentence) | C01, R13 |
| Derivation | "Comparing (16) and (17), we obtain"; "Substituting (11) and (18) to (10), we obtain the learning law"; "The last equality is due to ..." | L03, C01 |
| Method already proposed in the Introduction | "the gradient-following scheme is employed and the following learning law is proposed:" (method or law as subject); "we present the following neural energy function to ...:" | L03, R13 |
| Property | "Note that ..."; "This is formalized in the following theorem."; "Given Proposition 1, we can state that ..." | K16, R13 |

**What the exemplars leave out of the Method text.**
1. Verbal explanations of what each parameter does, when the equation and its
   where clause already show it.
2. Restating an equation in words, and contrasts written as "not X but Y".
3. Tuning advice, discussion and limitations, which go to remarks.
4. Step-by-step procedure, which goes to an algorithm box.
5. Implementation properties such as a fixed size or truncation of a set,
   unless a later result uses them.
6. Engineering safeguards (clipping, projections, prior means), which go to
   the experimental setup.

**Level of a sentence.** In the exemplars the key sentence of a construct has
the fact, the method or the construct as subject and a verb that says what it
does (exploit, augment, introduce, embed, share); procedural verbs ("updates
the set with") and stacked modifiers ("under recency-weighted updates") are
absent. The insight behind the mechanism is what makes the sentence read as
high-level.
