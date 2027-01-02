# Robotics contribution examples: whole lists, single items and wording

These cards are read while a contribution statement is being written, for the
item or list at hand. What a contribution says, where the comparison goes and
how the items are ordered are decided first, with
[../sections/contributions.md](../sections/contributions.md); the cards then
show how exemplars said it. Each quotes complete original sentences, gives their
function and logic, and states what transfers. A card teaches what its sentences
do and how they are worded; how much an item has to say follows from what the
reader already knows, as the guide describes. The scientific content never
transfers. Quotations only join layout line breaks and repair hyphenation; PDF
pages count from the first page of the file.

| Need | Card |
|---|---|
| A whole list: framework, core design, the condition that completes it | K01 (P05), with the comparison made just before the list |
| A whole list: designs and the property they give together, one item naming earlier work | K02 (Fuzzy2023) |
| A whole list: each design answers what the one before leaves open | K10 (FVIC) |
| A whole list: by the structure of the system | K11 (L03) |
| A contribution paragraph | K03 (P17); B03 in [body.md](body.md) |
| An item set against the closest work | K04 (C01), K07 (Dyck) |
| An item that says what earlier methods need, how this design avoids it and what follows | K12 (NAAC) |
| A problem formulated anew | K05 (T01) |
| An item built on an existing method or idea | K06 (T03), K08 (Wij); G10 in K09 |
| A sentence for one kind of change | K09 |

Choose a card by what its sentences do and imitate its logic, level of detail
and wording together. A step of the outline may be carried by a verb or a
clause; it does not need a sentence of its own. When no card has the same
function, write the item with the expression of K09 instead of joining
sentences from several cards.

## Layer 1. The contribution block

### K01｜Positioning paragraph, then lead-in and numbered list (P05)

**Source.** *Composite-Learning-Based Adaptive Neural Control for Dual-Arm
Robots With Relative Motion*, TNNLS 33(3), 2022 (P05), §I, PDF p.2, last
Introduction paragraph; the caption of Fig. 1, which interrupts the
paragraph in the PDF, is left out.

> Motivated by the abovementioned idea, in this article, we develop a composite learning controller for the dual-arm robot to perform bimanual relative motion tasks. To the best of our knowledge, few studies have investigated the learning control in the frame of the dual-arm robot systems subject to relative motion and unknown dynamics. Moreover, different from the work in [46], a PPE condition is also introduced in the estimation scheme to achieve a relaxation of the requirement of the PE condition. In comparison to the method in [45], the estimation error of the NN weights is properly expressed and employed to enhance the approximation of the neural network. The objective of this article is to develop a control framework for dual-arm robot tracking control under relative motion. The main contributions of this article can be summarized as follows.
>
> 1) A novel neural control framework is developed for dual-arm robot systems to perform asymmetric bimanual tasks with no prior knowledge of the dynamics.
> 2) A novel composite learning algorithm is designed for NN weights adaptation such that information of the estimate errors could be appropriately integrated into the adaptation law to improve the estimation performance.
> 3) A partial persistent condition is introduced for the adaptation of NN weights such that the requirement of conventional PE condition can be greatly relaxed.

| Position | Function | Link to the next |
|---|---|---|
| Para. s1 | The design follows from the idea built in the preceding paragraphs ("Motivated by the abovementioned idea") | names the controller and its task |
| Para. s2 | Scope of the gap in one sentence | prepares the comparisons |
| Para. s3–s4 | Positioning against the two closest works, one sentence each ("different from the work in [46]", "In comparison to the method in [45]") | the comparisons are settled before the list |
| Para. s5–s6 | Objective, then the lead-in | opens the list |
| Item 1 | Framework: "is developed for" system "to perform" task "with no prior knowledge of" | the overall design |
| Item 2 | Algorithm: "is designed for" object "such that" information "could be integrated into" law "to improve" performance | design, mechanism and effect in one sentence |
| Item 3 | Borrowed condition: "is introduced for" object "such that" requirement "can be relaxed" | the effect is a relaxed requirement |

**Logic skeleton.** The preceding introduction paragraphs give each class of
prior work its limit at the level of mechanism or assumption; this paragraph
then positions the design against the two closest works on principle
(assumed rigid grasp, PE versus PPE, tracking-error versus weight
convergence), and the three items answer those limits one to one: framework,
learning law, borrowed condition. The evidence matches each item: item 2 has
the weight-error convergence of Theorem 1 and Remark 6, item 3 the argument of
Remark 2 (../sections/contributions.md).

**What transfers.** Comparisons with the closest works can sit in the paragraph
before the list, so that each item states only the design and its effect.
Without such a paragraph the item of the main novelty carries the comparison
(K04, K12). Each item has the design as subject, a passive "is developed /
designed / introduced", and a such that clause carrying the effect. Borrowed
parts are introduced, new parts are designed.

**Boundaries.** "To the best of our knowledge, few studies" is optional and
needs real support. "Novel" is the source's habit, not required.

### K02｜Three items with guarantees, one naming prior work (Fuzzy2023)

**Source.** *Fixed-Time Fuzzy Control of Uncertain Robots With Guaranteed
Transient Performance*, TFS 31(3), 2023, §I, PDF p.2.

> The major contributions of our work can be listed as follows. 1) A novel symmetric BLF is designed to avoid the violation of the output constraints; thus, the desired transient performance of the robot system can be guaranteed. 2) A novel adaptive law is proposed such that the boundedness of all the closed-loop signals can be proved. Then, the assumption that the weight estimation is bounded in recent fixed-time control research [23]–[25] can be relaxed. 3) The tracking performance of the robot system can achieve practical fixed-time convergence regardless of the initial conditions.

| Position | Function | Link to the next |
|---|---|---|
| Lead-in | "The major contributions of our work can be listed as follows." | |
| Item 1 | design "is designed to" avoid a violation, then the guarantee | design and guarantee |
| Item 2 s1 | law "is proposed such that" a property "can be proved" | the proved property |
| Item 2 s2 | "Then," the assumption "in recent ... research [23]–[25] can be relaxed" | names prior work as the object of the change |
| Item 3 | the system "can achieve" a performance "regardless of" a condition | the overall guarantee |

**Logic skeleton.** The introduction runs three technical lines (approximator
control, BLF constraints, finite or fixed time), each ending with what this
paper does on that line; the three items answer them in order. The comparison
with prior work sits at the level of an assumption ("they assume it, we prove
it"), and its evidence is the proof, discussed again in Remark 2 after it
(../sections/contributions.md; Theory in ../sections/method.md).

**What transfers.** When an item must name prior work, the cited work is the
object of the change (an assumption that is relaxed, a requirement that is
removed), described by what it assumes, not by a judgment. A second sentence
opened by "Then," adds the consequence of the first.

**Boundaries.** N11 in introduction.md gives an adapted version of these items;
this card quotes the original. The source joins design and guarantee with a
semicolon in item 1; write the guarantee as its own sentence or a such that
clause instead.

### K03｜Contributions written into a paragraph (P17)

**Source.** *Robot Learning System Based on Adaptive Neural Control and Dynamic
Movement Primitives*, TNNLS 30(3), 2019 (P17), §I, PDF p.2.

> Here, we present a novel and complete robot learning framework that considers the performance of both motion generation and trajectory tracking. The SEDS presented in [3] is similar to our DMP-based model. However, the constraints that guarantee the stability of SEDS are derived by the Lyapunov theory that increases the complexity of the learning. In contrast to [3] and [25] which considered only motion modeling, our system is enhanced by an NN-based controller and the effect caused by the dynamic environments can be compensated by neural learning. This design enables the robot to perform the learned motions steadily and more robustly in the real world.

| Position | Function | Link to the next |
|---|---|---|
| s1 | The framework and the two capabilities it joins | |
| s2 | Acknowledges the closest work as similar | sets up the difference |
| s3 | The cost of the closest work, stated as a fact about its derivation | |
| s4 | "In contrast to [3] and [25] which considered only ...", the paper's design and what it compensates | principle-level contrast |
| s5 | "This design enables" the robot to | the effect |

**Logic skeleton.** The framework and what it joins → the closest work
acknowledged as similar → its cost, as a fact about how its stability is
obtained → the difference in scope (motion modelling only versus generation
plus tracking) → the effect, supported by experiments only and therefore
stated qualitatively (../sections/contributions.md).

**What transfers.** Similarity first, then the difference in what each work
covers, then the effect with "This design enables". Usable when the venue or
the author prefers a paragraph to a numbered list.

B03 in body.md (P11) is a second contribution paragraph:
it turns from works that handle one interaction to the paper's joint setting,
gives the reason a simple combination fails and the idea that resolves it.

### K10｜Each item answers what the one before leaves open (FVIC)

**Source.** *Force-Dependent Variable Impedance Controller for Contact-Rich
Tasks Under Reference Trajectory Uncertainty*, IEEE Control Systems Letters 9,
2025 (FVIC), §I, end of the Introduction.

> The main contributions of this letter are as follows.
> • Proposing a force-based adaptation strategy for robotic stiffness to reduce contact force in the presence of reference uncertainty while maintaining high stiffness when the reference is certain.
> • Introducing damping variation based on contact force rate to reduce oscillations due to sudden stiffness changes.
> • Developing stability conditions for implementing the above strategy so that the desired impedance performance is not compromised, in contrast to available stability implementation methods such as virtual energy tank.

| Position | Function | Link to the next |
|---|---|---|
| Item 1 | The core design, told by the information it uses ("force-based"), and the two behaviours it brings in the two conditions | the stiffness now changes, and can change suddenly |
| Item 2 | The second design, again by its information ("contact force rate"), and the problem of item 1 that it removes | both gains now vary, so stability has to be shown |
| Item 3 | The conditions for using "the above strategy", what they preserve, and the class of methods that does not preserve it | closes the list |

**Logic skeleton.** The Introduction has said that learning methods give "high
contact forces at the beginning phases of the learning process" while the
reference is still uncertain. Item 1 answers this; item 2 answers what item 1
causes; item 3 makes both usable. The comparison appears once, in the item
where the difference from earlier work lies.

**What transfers.** The design is told by what it depends on, so one phrase
gives both the design and its principle. The purpose clause of an item can name
what the previous item has caused, which joins the two without a connective.

### K11｜A list that follows the structure of the system (L03)

**Source.** *Impedance Learning for Robots Interacting With Unknown
Environments* (L03), §I, last paragraphs of the Introduction.

> With the above discussion, we highlight the contributions of this paper as follows. 1) Physical robot–environment interaction is investigated, where the environment is described as a time-varying system in the state-space form. 2) Impedance learning is proposed to iteratively adjust the impedance parameters of the robot arm, such that the desired impedance model is obtained despite unknown environments. 3) Adaptive control is developed for the position control in the two-loop control framework, and trajectory tracking is achieved without using the regressor.

| Position | Function | Link to the next |
|---|---|---|
| Item 1 | The problem setting: the form in which the environment is described | the system on which the learning acts |
| Item 2 | The core design: what is adjusted and how, then what it obtains and under which difficulty | gives the target of the inner loop |
| Item 3 | The inner-loop design and the requirement it removes | |

**Logic skeleton.** Environment → impedance learned for it → position control
that realizes the result. The Introduction has just discussed adaptive control
that needs the regressor and learning approaches used to avoid it, so "without
using the regressor" is understood at once and needs no comparison in the item.

**What transfers.** When each design serves one part of the system, the position
in the system orders the list. The items are short because the paragraphs above
have already set each design against earlier work. The requirement removed can
stand in the words the Introduction used for it.

## Layer 2. A single contribution

### K04｜Principle against principle (C01)

**Source.** Kronander and Billard, *Passive Interaction Control With Dynamical
Systems*, RA-L 1(1), 2016 (C01), §I, PDF p.1.

> In this work, we aim to combine the advantages of impedance control and a passive control system without dependency on time. In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy in directions that are irrelevant to the task. As we shall see, this allows to easily tune the mechanical impedance while ensuring passivity.

| Position | Function |
|---|---|
| s1 | The aim: two advantages joined |
| s2 | "In contrast to [x] which are based on" their principle, "we propose" a structure as the main clause; C01 names the paper's principle in a second which clause, and when the paper's design is defined by what it does, that function follows "is developed to" instead (see the realization) |
| s3 | "this allows to" the effect "while ensuring" the guarantee |

**Logic skeleton.** The aim → the closest works by their principle, the
design by its principle → the effect with the guarantee. Before this
paragraph C01 has stated what the closest works cannot do (their closed loop
is complicated and the impedance hard to specify); the contribution therefore
only needs to set principle against principle. The guarantee ("ensuring
passivity") is backed by Proposition 1 and Theorem 1, and the experiment
compares against classical impedance control (../sections/contributions.md).

**What transfers.** The contrast clause holds only the closest work's principle.
The paper's design is the subject of the main clause, and its function (what it
predicts or provides, and for which base method) is the infinitive after "is
developed to" or "is proposed to" (C01: "we propose a control structure"), not a
which clause set parallel to the other side and not a present-tense verb of the
design itself. The reader sees the difference without any judgment. The effect
follows in a separate short sentence. This is the pattern for the one or two
items that must name the closest work; when the closest works are of two kinds,
the contrast clause names the principle they share. When they share only an
outcome, the clause may state it as a fact (for example, that they guarantee
only local stability). When the design's function is itself the guarantee, the
effect sentence states what the guarantee allows, as C01 s3 states what
passivity allows ("this allows to easily tune the mechanical impedance while
ensuring passivity"), not the guarantee again. The source's "this allows to" is
written as "this allows X to".

**Author-approved realization (TCYB revision, contribution (i)).** Imitating
s2 and s3, with the paper's own concept name (the concept name, ../SKILL.md step 1):

> In contrast to the SOGP in [5], [6], which retains data by their novelty in the kernel space, an ILC-informed fast-AGP is developed to predict the impedance parameters for the ILC in [18] from a time–iteration memory. This allows the ILC to reach the desired performance in fewer iterations.

The first sentence holds the principle-level contrast, the design and its
function (what it predicts and for which base method); the second gives the
effect at the strength of the experiments. This realization illustrates the
pattern; it is not a template for other papers.

What the approved version does, as the author settled it (2026-11-23): it
names the function (predicts the impedance parameters) and the concept (a
time–iteration memory) instead of listing construction steps; it states what
the design provides to the base method rather than a pair of behaviours; the
design takes "is developed to predict", not a present-tense verb of its own;
and the effect is one short sentence, "This allows the ILC to reach the
desired performance in fewer iterations."

### K05｜Reframing the problem (T01)

**Source.** Geiger et al., Diffusion-Based Impedance Learning, T-RO 2026, arXiv
version (T01), §I, PDF p.2.

> This paper addresses this gap by formulating impedance adaptation as an equilibrium reconstruction problem rather than a trajectory learning problem. We present Diffusion-Based Impedance Learning, a framework that integrates generative modeling with energy-consistent impedance control.

**Function.** s1 states the new view of the problem with "formulating A as B
rather than C"; s2 names the framework and the two fields it joins.

**Logic skeleton.** The gap from the preceding paragraph → the problem
formulated anew → the framework that solves the new formulation. The new
formulation is the contribution, so it comes before the method's name.

**What transfers.** When the advance is a change of viewpoint, say which
problem the task is formulated as. "Rather than" is acceptable here because it
contrasts two formulations, not two defensive readings.

### K06｜Acknowledge the source, then state the upgrade (T03)

**Source.** Xue et al., *Robust Contact-Rich Manipulation Through Implicit
Motor Adaptation*, IJRR, preprint (T03), §1, PDF p.2.

> Instead, we propose implicit motor adaptation (IMA) in this work. IMA can be seen as an elaborated version of DR, leveraging instance-aware distributions instead of being parameter-blind, while also retaining the advantage of DR in not relying heavily on good-quality system identification.

**Function.** s1 names the method; s2 admits its source ("an elaborated
version of DR"), states the upgrade with "leveraging ... instead of ..." and
keeps the source's merit with "while also retaining".

**Logic skeleton.** The method named → its lineage (an elaborated version
of an existing method) → what it changes → what it keeps. The comparison is
on the information the method uses (instance-aware versus parameter-blind).

**What transfers.** For an improvement of an existing method, an honest
lineage reads as stronger than a claim of complete novelty: source, upgrade,
retained merit, in one sentence.

### K07｜Capability with its guarantee (Dyck)

**Source.** Dyck et al., *Impedance Control on Arbitrary Surfaces for
Ultrasound Scanning Using Discrete Differential Geometry*, RA-L 7(3), 2022
(Dyck), §I, PDF p.2.

> In contrast to [7]–[10], [13]–[16], we present a novel method for interaction with arbitrary surfaces, relying solely on classical impedance control augmented by special task coordinates, inherently guaranteeing stability and passivity.

**Function.** One sentence: contrast class, the method and its scope, the
means ("relying solely on ... augmented by ..."), the guarantee as a participle
("inherently guaranteeing").

**Logic skeleton.** The contrast class → the method and its scope → the
means → the guarantee that follows from the construction. The guarantee needs
no separate evidence sentence because it is a property of the construction
proved in the Method.

**What transfers.** A guarantee that follows from the construction itself can
close the sentence as a participle phrase.

### K08｜Inspired by a field, but decomposed differently (Wij)

**Source.** Wijayarathne et al., *Real-Time Deformable-Contact-Aware Model
Predictive Control for Force-Modulated Manipulation*, T-RO 39(5), 2023 (Wij),
§I, PDF p.2.

> Instead of solving a large-scale optimization in a holistic way, we propose a distributed optimization framework inspired by works from the legged locomotion community [39], [40], [41], [42], [43], but employ a different way for decomposing the original problem given the soft manipulation task.

**Logic skeleton.** The alternative way of solving the problem → the
proposed framework with its real source → the point where it departs from
that source, given the task. The novelty is placed on the departure, not on
the borrowed idea.

**What transfers.** A real source of inspiration is named, and the difference
follows at once with "but employ a different way for". Use "inspired by" only
when the design actually derives from the cited works.

### K12｜What earlier methods need, how it is avoided, what follows (NAAC)

**Source.** *Neural Adaptive Admittance Control With Guaranteed Performance for
Physical Human–Robot Interaction*, TASE 23, 2026 (NAAC), §I, PDF pp.2–3, end of
the Introduction.

> 1) In the high-level interaction strategy, the damping term of the admittance model is dynamically regulated according to interaction force feedback. Meanwhile, an adaptive NN is employed to approximate the uncertainties induced by time-varying human intentions, thereby generating a compliant reference trajectory that satisfies the requirements of human-robot coordinated motion. Compared with existing HMI-estimation-based interaction methods [4], [13], [29], [40], the proposed strategy does not require an explicit human intention prediction model. Instead, the unknown HMI-related effects are formulated as a coupled uncertainty and compensated for online within the admittance framework, thereby improving adaptability to operator-dependent variations while maintaining interaction compliance.

> Unlike existing PPC methods [39], [44], [45], [47] that predominantly focus on individual performance indices, the resulting formulation permits the upper and lower bounds to be specified independently and enforces error convergence within a user-defined time.

| Position | Function |
|---|---|
| Item 1 s1–s2 | The design and what each part takes as its input or target |
| Item 1 s3 | "Compared with" a class named by its principle, the requirement that is no longer needed |
| Item 1 s4 | "Instead," how the design treats the same difficulty, then what is gained |
| Second quotation (item 2, s2) | A class named by what it covers, then what the new formulation permits |

**Logic skeleton.** The design → what the closest methods require → how this
design handles the same difficulty without it → the gain. The sentence opened by
"Instead" is the reason; it turns "does not require" from a claim into something
the reader can follow.

**What transfers.** The relation between s3 and s4, usually as two clauses of
one sentence: what the closest methods require, and how the same difficulty is
treated here. The known network is presented through the difficulty it handles
in this problem, so the item is about the treatment of the unknown intention
and not about the network.

**Boundaries.** This is the longest item among the exemplars: s1 and s2 list
components and the last clause adds a second gain. Take the relation, and keep
the form and extent of K04.

## Layer 3. Sentences and words

### K09｜Sentences by the change they state

Complete items or clauses, quoted. Keep the construction and replace the
science.

| Change | Exemplar | Source |
|---|---|---|
| A requirement or assumption removed | "A partial persistent condition is introduced for the adaptation of NN weights such that the requirement of conventional PE condition can be greatly relaxed." | P05 |
| | "Then, the assumption that the weight estimation is bounded in recent fixed-time control research [23]–[25] can be relaxed." | Fuzzy2023 |
| | "designing a novel parameters adaptation framework by applying a set of auxiliary filtered matrices, such that the parameter estimation errors could be appropriately expressed without using the robot joint accelerations" | Finite-time fuzzy control of a dual-arm robot |
| A property gained | "A proper BLF has been integrated into the NN controller design such that the prescribed transient performance can be guaranteed and the tracking errors will not violate the output constraints." | Fixed-Time Neural Control |
| | "The tracking performance of the robot system can achieve practical fixed-time convergence regardless of the initial conditions." | Fuzzy2023 |
| A new ability | "Unlike existing ADS learning approaches, we show that the learned ADS can handle position constraints due to the special properties of the neural energy function." | R13 |
| | "This design enables the robot to perform the learned motions steadily and more robustly in the real world." | P17 |
| Better performance, with what produces it | "A novel composite learning algorithm is designed for NN weights adaptation such that information of the estimate errors could be appropriately integrated into the adaptation law to improve the estimation performance." | P05 |
| Effect with its guarantee | "As we shall see, this allows to easily tune the mechanical impedance while ensuring passivity." | C01 |

| Function | Exemplar | Source |
|---|---|---|
| Lead-in | "The main contributions of this article can be summarized as follows." | P05 |
| Core design with what makes it work | "Specifically, we present a polarlike space analysis approach to derive the neural-parameter constraints, which ensure the unique-minimum, positive-definite, and continuously differentiable properties of the neural energy function." | R13 |
| | "A simple constraint is introduced into the GMM optimization step to make the resulted GMR system be consistent with the impedance system, and hence we can skip the complicated works to obtain the ground-truth information of human impedance parameters." | G10 |
| A method carried further | "To ensure the stability of the learned impedance system, we extend the Lyapunov function-based method presented in [22] for the first-order system to the second-order system" | G10 |
| Closest work, by its principle | "In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy in directions that are irrelevant to the task." | C01 |
| A borrowed tool with its purpose | "Integrate an adaptive disturbance observer to compensate for the external disturbances caused by measurement noises, external forces and frictions." | Multi-hierarchy interaction control |
| Validation outside the list | "The proposed method is validated by various experiments conducted on the 7-DOF Franka Panda robot." | G10 |
