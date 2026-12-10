# Robotics Method examples: section progression, paragraphs and sentences

Read this file when a robotics or control paper drafts or revises its Method
(controller design, learning law, estimator, model construction and their
theory). It is selected from the task index of
[robotics-writing-examples.md](robotics-writing-examples.md), whose common
instructions and author requirements stay in force (requirements 4, 5 and 9 to
13 concern the Method). B04, B05 and B07 in that file remain the cards for
estimation chains, method choice and modelling assumptions around an equation.

The cards are organized in three layers: how a Method section progresses
(M01–M02), the paragraphs that carry a Method (M03–M10, M12) and sentence patterns
with what to leave out (M11). Each card quotes complete original sentences,
states the function of each sentence and what transfers. The science of an
exemplar never transfers. Quotations only join layout line breaks and repair
hyphenation; an equation that interrupts a quotation is marked as such. PDF
pages count from the first page of the file.

How to use the cards:
1. Settle in Chinese the logic of the whole section (what each subsection
   solves, how the problem arises, what it leads to, how the design resolves
   it), then of the paragraph at hand. Every step of the logic the author
   confirmed appears in the draft, in the confirmed order, and nothing the
   author has not confirmed is added.
2. Pick the card whose paragraph function matches: opening a subsection,
   continuing from the previous section's result, motivating a design detail,
   introducing a new construct, closing a gap with a borrowed tool, presenting
   an equation, stating a property. Judge a card sentence by what it does in
   its paragraph, not by its sentence pattern.
3. Imitate the logic and the expression of the whole paragraph together, with
   the author's content. Each sentence of the draft follows one main card
   sentence; compare it with that sentence at the same level of detail (length,
   subject, verb) and check that a fact is stated once in the paragraph.

Main anchors: L03 (M01, M08, M09) for a learning law built step by step; C01
(M05, M07) for constructs introduced from an insight; P11 (M02, M04) and P03
(M03) for subsection openings.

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

**What transfers.** A section that extends an earlier design opens with the
property that makes the extension possible and names the earlier design it
modifies; the equations follow in the order model, control, learning law, and
the motivation of a design detail comes right after the law it explains.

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

**What transfers.** A subsection opens with a class of methods or a practical
condition, not with one named paper. The limit is stated through its cause,
and the design follows in a purpose clause or an "In this paper" sentence. The
whole opening takes two to four sentences. A section that continues from the
result of the previous section (from a theorem to the algorithm that uses it,
for example) opens from that result instead, as in M12.

**Author-approved realization (TCYB revision, §III-A opening, 2026-12-09).**

> Gaussian process methods share the impedance learned at similar robot states to improve the learning efficiency of the ILC [5], [6]. However, since successive time instants have similar states, each update is inherited by the next instant and accumulates along time, which may cause oscillation. To avoid this accumulation, an ILC-informed fast-AGP is developed based on [26], which embeds the ILC recursion into the GP prediction through a time–iteration memory.

It follows P03 for the class and its mechanism-level limit and P17 for the
purpose clause; the author asked that the opening address the method class
("Gaussian process methods") rather than one paper.

Drafts the author rejected for the same paper, with the reason in the
author's words (2026-12-09):

| Rejected draft | Author's reason | What the approved version does instead |
|---|---|---|
| "the previous-iteration impedance at the same time instant" | "extremely jarring" | the time and iteration qualifiers are replaced by one concept, "a time–iteration memory" |
| "which predicts the impedance from the previous iteration at the same time instant while sharing it among adjacent time instants" | "not high-level"; "adjacent" not plain | "which embeds the ILC recursion into the GP prediction through a time–iteration memory": the verb says what the design does to the base method |
| "learn the impedance along iterations and share it along time" | "not high-level" | the two directions are carried by the concept name, not listed as two verb phrases |
| "Since the GP prediction is determined by its conditioning set, the ILC recursion can be embedded by organizing this set along both time and iterations." | the innovation is not understood; packaging, logic and expression all weak | the opening states the problem the design removes (accumulation along time) before the construction |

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

**What transfers.** A design detail is motivated by contrast with the
traditional practice of the class, in three sentences of about 50 to 80
words. The conflict is a fact (of the task or of the mechanism), and the last
sentence names the design by its equation number.

**Author-approved realization (TCYB revision, §III-B opening, 2026-11-25).**

> In existing ILC methods such as [18] and [6], the impedance parameters are updated with fixed learning rates. However, a fixed learning rate can hardly balance learning efficiency and update stability. In our proposed method, the update in (15) is scaled by an adaptive moment-based optimization strategy inspired by AdamW [25].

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

**What transfers.** A core construct is introduced from an insight about the
system, with the construct as the means that exploits it ("This fact can be
exploited by"). The construct is described by its capability, the next
sentence states what it enables, and the borrowed name comes last with its
sources. The subject of the key sentences is the fact or the construct, and the
verbs say what they do (provide, exploit, store, release).

### M06｜Limitation, mechanism, result (L09, R13)

**Source 1.** Peng, Chen and Yang, TNNLS 33(9), 2022 (L09), §II-D-2, PDF p.3.

> In a deterministic learning theory, it has been pointed out that approximation of unknown functions can be achieved by local RBFNN (ŴᵀS) with the convergence of tracking errors [42]. However, activation responses are small for the NN nodes whose centers are far from the input, as shown in Fig. 2. When this happens, the learning ability of the RBFNN could not guarantee the desired approximation performance since not enough NN nodes can be used to accumulate the learning the ability. To solve this, the developed RBFNN learning framework can automatically place new NN nodes with centers close to input trajectory and discard the NN nodes that have little responses to the activation function during the learning period, as shown in Fig. 2. After that, the network will have a compact set N1 to cover the input trajectory. According to Lemma 1, the dynamic RBFNN could achieve the desired approximation performance.

**Source 2.** Jin et al., *Learning a Flexible Neural Energy Function With a
Unique Minimum for Globally Stable and Accurate Demonstration Learning*, T-RO
39(6), 2023 (R13), PDF p.9; equation (37) precedes the quotation and (38)
follows it.

> The estimation of the true ADS can be set as ẋ = μ(x) = [μ1(x), . . . , μdx(x)]ᵀ, which can be used as the original ADS. However, we cannot ensure that the learned original ADS will have a desired equilibrium point. This issue can be solved by introducing a determined input–output pair (0, 0) into the demonstration set, and we denote the novel demonstration set as D̄. We can then rewrite (36) as

| Position | Function |
|---|---|
| L09 s1 | What the existing theory provides |
| L09 s2–s3 | The limitation and its consequence |
| L09 s4 | "To solve this," the mechanism with concrete verbs (place, discard) |
| L09 s5–s6 | The result and the guarantee it restores |
| R13 s2 | The limitation in one sentence |
| R13 s3 | What is added to the data set, and the name of the new set |
| R13 s4 | The new set enters the equations directly |

**What transfers.** A modification of data or structure is written as
limitation, then what is added or removed, then the result. A new data set is
named in the sentence that introduces it and then appears in an equation; how
many samples it holds or how it is truncated is not explained in the text.

### M07｜The next construct from the shortfall of the previous one (C01)

**Source.** C01, §III-B, PDF pp.2–3.

> While the selective damping in Section III-A allowed selective energy dissipation, it can not drive the robot forward along the integral curves of f. The system would hence only move if external energy is provided to it, in which case kinetic energy along the desired direction of motion would be accepted while kinetic energy in directions perpendicular to the desired motion would be dissipated. In order to make the robot move along the integral curves of f without external input, we have to add some driving control to Eq. (2).

**What transfers.** "While A achieved X, it cannot Y" links two subsections
by what the first construct leaves undone; the purpose clause "In order to"
then states the need and the next construct.

### M08｜A gap closed by a borrowed tool (L03)

**Source.** L03, §III-B, PDF p.3.

> Because the environment dynamics are unknown, the gradient of reinforcement ∂Γᵏ(t)/∂fᵏ(t) is not available. The betterment scheme in Lemma 1 is adopted to cope with this problem in the following.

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

**What transfers.** Before an equation, one sentence gives its purpose or its
input ("To", "Given"); a design choice that needs a reason gets one because
clause with a citation; after the equation, one where clause gives each
symbol's identity, with its value or the reason for it when the text needs
them. What several parts form together is named in the construction sentence
before the equation, as C01 s7 says what the augmented state can do (M05); the
where clause does not add it. Data from a previous trial or iteration are
identified in the where clause only by where they come from.

### M10｜After a result: one sentence of meaning, remarks for discussion (K16, R13, L03)

**Source 1.** Kronander and Billard, *Stability Considerations for Variable
Impedance Control*, T-RO 32(5), 2016 (K16), §III, PDF p.3.

> This candidate function is a generalized version of a Lyapunov function which is used for the analysis of time-varying scalar systems in [26]. Note that α → 0 ⇒ V2 → V1. In contrast to V1, however, this function allows to establish sufficient constraints for stability that are independent of the state. This is formalized in the following theorem.

**Source 2.** R13, §III, PDF p.5.

> Given Proposition 1, we can state that a Cartesian space vector x must have a corresponding polarlike space vector (r, θ). The conversion from the Cartesian space to the polarlike space actually decouples the length and direction components of the Cartesian space vector x.

**Source 3.** L03, Remark 3, PDF p.4.

> It is found that the above learning law has a simple formulation, which is developed based on the sensory feedback from the environment instead of modeling the environment.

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

**What transfers.** When a section builds on a theorem or construct of the
previous section, the first sentence states the previous result by its kind
(constraints, a function, a condition), the next says what this permits, and
the design follows; two or three sentences carry the transition. The previous
result is not restated in full, and the details of the new problem (its
constraints, its objective) go to the equation and the text after it.

## Layer 3. Sentences and omissions

### M11｜Sentence patterns and what the exemplars leave out

In the table, "..." marks the slot for the author's own content.

| Purpose | Exemplar wording | Source |
|---|---|---|
| Lead into an equation | "To gradually decrease Γ(t) by updating ..., the following learning law is proposed:"; "Given a demonstration set D, we present the following ... to ...:"; "Consider now a modified controller with negative velocity error feedback:" | L03, R13, C01 |
| Reason for a choice | "Because arbitrary selection of Md(t) may cause instability [42], it is fixed ..." | L03 |
| Link to the previous construct | "While the selective damping in Section III-A allowed ..., it can not ..." | C01 |
| Gap and tool | "... is not available. The betterment scheme in Lemma 1 is adopted to cope with this problem" | L03 |
| New construct | "This fact can be exploited by augmenting ... with ..."; "This issue can be solved by introducing ... into ..., and we denote ... as ..." | C01, R13 |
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
