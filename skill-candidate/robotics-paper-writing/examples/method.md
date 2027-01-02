# Method examples

Used while writing with [../sections/method.md](../sections/method.md): choose
the card whose passage has the same function at the same position, and write
from its English with the author's science. The cards run from whole
progressions to single sentences. Quotations are complete and follow the
source; only layout breaks are joined and obvious hyphenation repaired, and a
mark such as [Remark 4] or an equation number stands for what is not printed.
Pages count from the first page of the PDF. The science of a source never
transfers. More on estimation chains, choice of a method and modelling
assumptions is in B04, B05 and B07 of [body.md](body.md).

| Function | Card |
|---|---|
| A whole Method that grows from the simplest answer | M01 (P11) |
| Building a law step by step from a borrowed lemma | M02 (L03) |
| Order inside a learning subsection | M03 (T02, P05) |
| A method of several parts; an optimization problem and its constraints | M04 (HQP) |
| Opening a subsection on a new construct | M05 (P03, P17) |
| Opening from what the previous part achieved or left undone | M06 (C01, K16, R13) |
| A construct from an insight | M07 (C01) |
| The reason for one design detail | M08 (P11, L01) |
| A learned policy: bounds, special case, reward | M09 (AER) |
| An observer or estimator: what is estimated and why | M10 (ESO) |
| Auxiliary terms that make an unmeasurable error usable | M11 (P05) |
| A learner's prediction rewritten with a designed data set | M12 (R13) |
| From an energy function that fails to a theorem and its meaning | M13 (K16) |
| What a theorem gives and what it does not | M14 (P11, G03) |
| Sentences | M15 |

## Progressions

### M01｜A Method that grows from the simplest answer (P11)

**Source.** Xing et al., *Impedance Learning for Human-Guided Robots in Contact
With Unknown Environments*, T-RO 39(5), 2023, §II-B to §IV, PDF pp.4–5.

The model with gravity compensation only:

> It is clear that when the disturbance is resistive to the robot movement, i.e., the matrices K and K_v are positive definite, the human-guided robot in (8) could become unstable in the presence of large disturbances because of the undesired terms B̄, C̄x, and ā in (9), such that more human effort is needed for a stable contact. Therefore, to achieve a stable contact with the environment while maintaining the robot's maneuverability, a robotic controller is required to attenuate the effect of the disturbance.

The ideal law and what stops it:

> According to the model in (1), if the environmental disturbance d is measurable, a robot controller with gravity compensation can be designed as u = −d + g (10) such that (7) holds even with the disturbance. This would enable the human to use little effort to ensure the contact stability and guide the robot. In practical operation, the environmental disturbance is hard to be accurately estimated.

After the control law (11) and the learning laws (12), how they act:

> As a result, the controller will update its three parameters according to the current tracking performance, which is indicated by ė, and the current degree of disturbance, which is indicated by x and ẋ.

After the closed loop (14)–(16), the learned law beside the ideal one:

> When K̂x + K̂_v ẋ + k̂_p ≃ Kx + K_v ẋ − Kx_e, (7) holds with an additional assistive force K_e ė provided by the robot such that the human can guide the robot with f_h free from the disturbance.

**Logic.** Which terms do the harm → the law that would remove them → the
quantity it lacks → the law that learns it → what drives the update, read from
(12) → when it equals the ideal law → theorem and its meaning (M14). Section IV
then opens from the property of repetitive tasks (the disturbance is a function
of position), names the design it modifies, and writes only what changes (B06).

**What transfers.** The ideal law makes the reader want the estimate. The
explanation after a law names the signals that drive it. "When ... ≃ ..., (7)
holds" gives the ability with its condition, not as a fact of every instant.

### M02｜Building a law step by step from a borrowed lemma (L03)

**Source.** Li and Ge, *Impedance Learning for Robots Interacting With Unknown
Environments*, TCST 22(4), 2014, §III, PDF pp.3–4.

The preliminary gives the borrowed lemma with one sentence of purpose. The
design then opens:
> To develop impedance learning, a cost function to measure the interaction performance is usually defined. We denote this cost function as Γ(t) and explain it later. Because arbitrary selection of Md(t) may cause instability [42], it is fixed to equal to the apparent inertia and only Cd(t) and Gd(t) are updated during the learning process. To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:

After (10): "where positive scalars βC and βG represent the learning rates."

Then the step that lacks a quantity, and the tool:

> Because the environment dynamics are unknown, the gradient of reinforcement ∂Γᵏ(t)/∂fᵏ(t) is not available. The betterment scheme in Lemma 1 is adopted to cope with this problem in the following.

The derivation applies the lemma (12)–(18) and gives the law (19); remarks hold
discussion and practical notes.

**Logic.** Lemma as a preliminary → purpose and cost → what is fixed and what is
updated, with the reason → the gradient law → the gradient is not available,
with its cause → the tool that yields it → derivation → final law.

**What transfers.** Before an equation, its purpose; a choice gets one because
clause; after it, the identity of the symbols. The gap appears at the step that
lacks the quantity. Borrowed parts are "adopted" or "employed".

### M03｜Order inside a learning subsection (T02, P05)

**Source 1.** Li et al., *Impedance Learning-Based Adaptive Force Tracking for
Robot on Unknown Terrains*, T-RO 41, 2025 (T02), §II-C "DRL for Impedance
Learning", PDF pp.4–5.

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

**Logic.** Model → data the learner uses → prediction or error computed from
them → update law → a remark for a reason longer than one sentence, placed after
its equation.

**What transfers.** The equations of a learning subsection follow the
algorithm's dependency: the model, the data the prediction uses, the
prediction or error computed from those data, the update law that uses it,
and, for a learner with a persistent model, the maintenance of that model.
Each quantity is defined before the equation that uses it, so a designed data
set comes right before the prediction it changes, not after the update law. A
reason for a choice of data goes to a remark after its equation when it needs
more than one sentence.

### M04｜A method of two parts; an optimization problem and its constraints (HQP)

**Source.** *An HQP-Based Obstacle Avoidance Control Scheme for Redundant Mobile
Manipulators Under Multiple Constraints*, TIE 70(6), 2023, §III, PDF pp.4–5.

The overview before the parts:

> The main ideas of this control scheme are as follows: HQP is used to account for physical constraints and obstacle avoidance to obtain reference velocity ξ̇_r. Control input u₁ is provided by PPC to ensure tracking accuracy. PPC provides the velocity tracking error boundary for HQP and ensures that the constraints are not violated even if there is a velocity tracking error. HQP provides the reference velocity for PPC, which allows the robot to avoid obstacles while tracking the desired trajectory O_er.

The goals are then listed, and the problem (20)–(23) is written with one line per
goal. Each constraint has its own short part. The joint limits:

> According to [22], (31) can be converted into the following inequalities: ζ⁻ ≤ ξ̇ ≤ ζ⁺ (32) [where clause] Considering velocity tracking errors and their bound ρ_ξ, we have ζ⁻ + ρ_ξ ≤ ξ̇_r ≤ ζ⁺ − ρ_ξ. (33) Letting ζ̃⁻ = ζ⁻ + ρ_ξ and ζ̃⁺ = ζ⁺ − ρ_ξ, we can obtain the joint limit constraint (23).
>
> *Remark 2:* The possible error in velocity tracking is taken into account in HQP so that the robot does not violate the constraints in actual operation. In contrast, the error range must be determined in advance, which requires a higher control performance.

**Logic.** What each part does → what it hands to the other → goals → the
problem, line by line against the goals → each line from the physical limit to
the form the solver uses → what the tightening gives, and its price.

**What transfers.** The overview tells the exchange in both directions, so the
reader knows why ρ_ξ appears in the constraint before meeting it. Every symbol in
a constraint is traced to the part that supplies it. The benefit and the cost of
one design stand in two adjacent sentences.

## Openings

### M05｜Opening on a new construct: class, limit, design (P03, P17)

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

**Logic.** Class of methods → their limit, stated as a mechanism →
purpose → the design. In P03 (§III) and P17 (§IV) this opening sits at the
subsection of the paper's most distinctive module, where the reader needs to
know which mechanism the new construct removes before meeting its equations.
The limit is a mechanism, not a missing feature, so that the design that
follows reads as its remedy.

**What transfers.** This opening belongs to a subsection that introduces a
core new construct. It addresses a class of methods or a
practical condition, not one named paper. The limit is stated through its
cause, and the design follows in a purpose clause or an "In this paper"
sentence. The whole opening takes two to four sentences. A subsection that
continues a derivation, presents a borrowed module or states a theorem opens
from the previous result or a definition instead (M06).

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
construct (M06).

**Author-approved realization.**

> Gaussian process methods share the impedance learned at similar robot states to improve the learning efficiency of the ILC [5], [6]. However, since successive time instants have similar states, each update is inherited by the next instant and accumulates along time, which may cause excessive impedance updates. To avoid this accumulation, an ILC-informed fast-AGP is developed based on [26], which embeds the ILC recursion into the GP prediction through a time–iteration memory.

The class is addressed, not one paper. The limit is the direct result of the
mechanism ("may cause excessive impedance updates"), not a stronger effect that
depends on further conditions. The verb says what the design does to the base
method ("embeds the ILC recursion into the GP prediction"), and one concept
("a time–iteration memory") carries what its indices do in the equation.

### M06｜Opening from what the previous part achieved or left undone (C01, K16, R13)

**Source 1, left undone.** C01 (M07), §III-B, PDF pp.2–3.

> While the selective damping in Section III-A allowed selective energy dissipation, it can not drive the robot forward along the integral curves of f. The system would hence only move if external energy is provided to it, in which case kinetic energy along the desired direction of motion would be accepted while kinetic energy in directions perpendicular to the desired motion would be dissipated. In order to make the robot move along the integral curves of f without external input, we have to add some driving control to Eq. (2).

**Source 2, achieved.** K16 (M13), §IV-B, PDF p.4.

> The stability conditions presented in the previous section are constraints only on the stiffness and damping profiles. This means that it can be directly incorporated in an optimization or learning procedure, which is often utilized to generate impedance profiles. The outcome of these algorithms can hence be guaranteed to result in stable control.

**Source 3, a section with two steps.** R13 (M12), §IV, PDF p.8.

> In this section, we first learn an original ADS ẋ = o(x) with a desired equilibrium point, i.e., o(0) = 0, using a modified Gaussian process regression (GPR) algorithm [47]. Then, we introduce an approach to formulate a GAS ADS by combining the original ADS and the NEUM learned in the previous section.

**Logic.** Source 1: what the construct gives → what it cannot do → the
consequence → the purpose of the next. Source 2: the result by its kind
("constraints only on ... profiles") → what this kind permits → what its use
guarantees. The paper's motivation is not repeated, because the previous result
is the reason.

**What transfers.** "While A allowed X, it can not Y" joins two parts by one
fact. A previous result is named by its kind and not restated.

## Key designs

### M07｜A construct from an insight (C01)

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

**Logic.** Why the earlier restriction existed (a term in the
previous derivation) → when that term actually has to be handled → the insight
(the dissipated energy is an unused margin) → the construct that exploits it →
what it enables → the borrowed concept named with its sources. The need comes
from a term the paper has already written, and the construct from a property
of that term.

**What transfers.** A core construct is introduced from an insight about the
system, with the construct as the means that exploits it ("This fact can be
exploited by"). The construct is described by its capability, the next
sentence states what it enables, and the borrowed name comes last with its
sources. The subject of the key sentences is the fact or the construct, and the
verbs say what they do (provide, exploit, store, release).

### M08｜The reason for one design detail (P11, L01)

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

P11 continues with how the detail acts:

> When the current velocity increases, the learning speed will correspondingly decrease due to the decrease of Λ, so that the possible spatial inconsistency caused by the varying velocity can be corrected with our proposed update laws, and the stability of the human–robot–environment interaction system can be guaranteed.

**Logic.** What the traditional practice of the class requires →
the fact of the task or mechanism that conflicts with it → the design detail,
by its equation number. It comes right after the law whose detail it
motivates, so the reader can tie the reason to one term.

**What transfers.** A design detail is motivated by contrast with the
traditional practice of the class, in three sentences of about 50 to 80
words. The conflict is a fact (of the task or of the mechanism), and the last
sentence names the design by its equation number.

**Author-approved realization.**

> In existing ILC methods such as [18] and [6], the impedance parameters are updated with fixed learning rates. However, a fixed learning rate can hardly balance learning efficiency and update stability. In our proposed method, the update in (17) is scaled by an adaptive moment-based optimization strategy inspired by AdamW [25].

### M09｜A learned policy: bounds, special case, reward (AER)

**Source.** *Learning Variable Impedance Control for Aerial Sliding on Uneven
Heterogeneous Surfaces by Proprioceptive and Tactile Sensing*, RA-L 2022, §III,
PDF pp.3–4.

The problem statement ends with what the policy must fulfill: "1) minimize the
tracking error [...]; 2) ensure f_con > 0; 3) ensure the platform stability." The
policy is added to the constant-gain controller:

> The proposed approach adds a control gain adaptation policy to the standard impedance controller (4). The policy adapts the impedance controller gains based on the proprioceptive measurements and the tactile feedback via the adaptive unit described in Fig. 3. In particular, the desired stiffness K_des(z) ∈ R^{6×6} is a function of the m-dimensional measurements z ∈ R^m:
>
> $$K_{des}(z)=K_{min}+(K_{max}-K_{min})\,\mathrm{diag}\{\pi(z)\} \quad (6)$$

After the where clause:

> These constraints on the mapped value make sure the adaptive gains have lower and upper bounds. The lower bound K_min ensures a minimum tracking performance while the upper bound K_max prevents the system from instabilities caused by actuator saturation and system delay.

After the closed loop (9):

> Note that changing the stiffness K_des(z) affects the interaction wrench w_dist. To see this, consider (9) at steady state ẽ̇_v = ẽ_v = 0 and projected along the surface normal direction. We obtain k⊥(z)δ = F⊥, (10) where k⊥(z) is the position stiffness gain in the surface normal direction. Assuming the end effector is in contact with the surface, which results in a constant position tracking error δ, F⊥ is thus proportional to k⊥(z). This is the intuition of why we adapt the stiffness gain to counteract surface disturbances.

After the reward (12), each term by its purpose ("The purpose of this term is to
make sure that the policy keeps the end effector in contact with the surface."),
then the whole:

> The loss components are designed to reduce the tracking error while keeping contact with the surface without causing discontinuities in the actions and thus the actuator commands. These terms are in line with the problem statement in Section III-A.

**Logic.** Criteria → baseline → the policy as one change of it, with inputs and
output → why the output is bounded on each side → closed loop → steady state
shows why this gain and not another → reward terms answer the criteria.

**What transfers.** The learned quantity is a term in an equation the reader
already knows. Two bounds have two reasons. The special case is the shortest
proof that the design acts where it should. The network and the known algorithm
(PPO) take three lines.

### M10｜An observer: what is estimated and why (ESO)

**Source.** *Extended State Observer-Based Integral Sliding Mode Control for an
Underwater Robot With Unknown Disturbances and Uncertain Nonlinearities*, TIE
64(8), 2017, §II–§III, PDF pp.3–4.

The formulation says which sensor gives what, and "There is no sensor available
to measure the velocity of the robot directly." The section opens:

> In this section, motivated by the adaptive sliding mode observer [41] and the ESO [32], we design an adaptive MIMO-ESO. Beside the velocity estimation, the unknown external disturbance H_d is estimated simultaneously.

The disturbance is defined as an extended state, the system is rewritten with it
(6)–(9), and the observer follows (10)–(13). After the error dynamics (16):

> *Remark 2:* Different from the observers that are used to estimate the lumped disturbance that contains the unknown external disturbance and the nonlinear uncertainties in [26] and [38], we only estimate the unknown external disturbance. The boundedness of the first-time derivative of the lumped disturbance is required for the control design in [26] and [38]. In practice, the uncertainty part is always involved with the velocities of the robot. Then, the time derivative of the uncertainty contains the accelerates that are strongly dependent on the control inputs. The switching control input in the SMC will lead to a large value of the derivative of the uncertainty, and consequently the boundedness assumption of the derivation of uncertainty can be violated. In this paper, we regard the unknown external disturbance as an augmented state, thus the assumption is relaxed.

**Logic.** Measured and unmeasured quantities → the unknown becomes a state →
model in the form the observer needs → observer → error dynamics → what is
estimated here and there → the assumption the other choice needs → the chain by
which it fails → what the present choice changes.

**What transfers.** The comparison goes to one assumption and follows the
mechanism to its end; the claim ("the assumption is relaxed") is no larger than
the chain. A matching condition the proof needs is said to be assumed (Remark 1).

### M11｜Auxiliary terms that make an unmeasurable error usable (P05)

**Source.** Jiang et al., TNNLS 33(3), 2022 (P05), §III-B "Composite
Learning", PDF p.6, from the start of the subsection to (46); Remark 4 sits
between (44) and (45).

> It should be emphasized that the robot dynamics f(xc) is strongly nonlinear and often not available in practice. Therefore, an RBFNN is introduced to address the nonlinearity. The RBFNN is constructed to approximate f(xc) as f(xc) = ŴᵀS (43) where S is a vector of the radial basis function, and Ŵ is the estimation of W∗. To improve the learning performance of the neural weights, the following auxiliary term is introduced to design the learning law:
>
> $$P=\int_0^t e^{-\gamma(t-\tau)}S(x_c(\tau))S(x_c(\tau))^T d\tau,\quad Q=\int_0^t e^{-\gamma(t-\tau)}S(x_c(\tau))\big(S(x_c(\tau))^TW^*+\varepsilon\big)d\tau \quad (44)$$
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

**Logic.** The unknown left over by the previous subsection's
derivation → the approximator → the purpose of the auxiliary terms → the terms
→ the new error built from them → that it is computable → its relation to the
weight error, derived from the equations → a remark for the forgetting factor.
P05 §III-B opens from the unknown of §III-A; why the new error
improves convergence is left to Remark 6 after the proof, where its evidence
is.

**What transfers.** When an update needs an error that cannot be measured,
the paragraph gives the purpose and introduces the auxiliary terms by their
role, writes them in one equation, and names the new parameter in the where
clause. That the terms are computable from measured signals takes one "Note
that" sentence, and their relation to the unknown error is derived from the
equations ("The combination of (44) and (45) yields"), not asserted before
them. A reason that needs more than a clause, such as why the forgetting
factor keeps the terms bounded, goes to a remark.

### M12｜A learner's prediction rewritten with a designed data set (R13)

**Source.** Jin et al., *Learning a Flexible Neural Energy Function With a
Unique Minimum for Globally Stable and Accurate Demonstration Learning*, T-RO
39(6), 2023 (R13), §IV-A "Learning GPR-Based Original ADS With the Desired
Equilibrium Point", PDF p.9, equations (34)–(40), then Proposition 6.

The subsection first states the base model and its posterior on the original
data. It opens "Given the demonstration set D = {x_{t,n},
ẋ_{t,n}}_{t=1,n=1}^{T_n,N} with size M = Σ_{n=1}^{N} T_n, we assume that the
observations ẋ_{t,n} are generated from a disturbed ADS as follows:" (34)
$\dot x_{t,n}=g_T(x)+\phi_{t,n}$; states that each component follows a GP whose mean
and kernel "are defined as" (35)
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

**Logic.** Base model and its prediction on the original data →
the limit of that prediction → the designed data set, named → the prediction
rewritten on that set → each new term defined → the algorithm's output from
the new prediction → the property announced and proved. The data set comes
right before the prediction it changes and the property right after the
construct; the core construct is disclosed down to the formula
that computes the prediction.

**What transfers.** The added samples are named as a set, written as an equation
and followed into the formula that computes the prediction, each new block
defined from the existing ones with a symbol of its own. The prediction is
written in the form of the learner the paper uses (sparse, weighted, online), not
in the exemplar's.

**Author-approved realization.** The learner is a sparse weighted GP, so the new
samples show in its statistics (16). One construction sentence names what the set
preserves; the law follows from one lead-in; the maintenance of the persistent
window comes last.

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

## Theory

### M13｜From an energy function that fails to a theorem and its meaning (K16)

**Source.** Kronander and Billard, *Stability Considerations for Variable
Impedance Control*, T-RO 32(5), 2016, §II-C to §III-A, PDF pp.2–4.

The usual candidate V₁ is differentiated along the system:

> The mixed term with q̃̇ and q̃ is hence cancelled but the potentially positive term with K̇ remains (6)

What this means, and the obvious remedy:

> As seen from (6), the classical energy function does not allow us to conclude stability with a varying stiffness profile. By inspection of the expression in (6), the obvious solution to the problem would be to design a controller that tries to follow the desired stiffness profile as well as possible, but limiting it when (6) becomes positive. However, such an approach has several disadvantages, the most important being 1) the admissible stiffness profile depends on the state of the robot and can hence not be known beforehand and 2) there are no guarantees in terms of capability of following the desired stiffness profile.

The new candidate:

> Experience of varying stiffness control suggests that in general, reasonable varying stiffness profiles show no destabilization tendencies. This motivates the search for a less conservative Lyapunov candidate function than (5). In adaptive control, it is common to construct energy functions of weighted sums of the velocity error and the position error. The same approach can be used for varying stiffness control to establish state-independent stability conditions relating the stiffness and damping profiles. Consider the following Lyapunov candidate function: (7)

Between (8) and the theorem:

> This candidate function is a generalized version of a Lyapunov function which is used for the analysis of time-varying scalar systems in [26]. Note that α → 0 ⇒ V₂ → V₁. In contrast to V₁, however, this function allows to establish sufficient constraints for stability that are independent of the state. This is formalized in the following theorem.

After the theorem, a paragraph explains the one condition that looks strange ("It
is perhaps not intuitively clear why the derivative of the damping appears"),
and two scalar examples turn the conditions into bounds on k̇(t).

**Logic.** The term that remains → what cannot be concluded → the obvious remedy
and its two costs → why a better function should exist → where its form comes
from → its relation to the old one → what it adds → theorem → the odd condition →
readable cases.

**What transfers.** The derivation is written for the term that matters. The new
function has an origin, a limit case and one stated advantage. "does not allow us
to conclude" keeps a failed proof apart from an unstable system.

### M14｜What a theorem gives and what it does not (P11, G03)

**Source 1.** P11, PDF p.5, after Theorem 1.

> Theorem 1 indicates that the disturbance can be learned using our adaptive impedance control scheme, thus the controller in (11) enables (7) to hold for the closed-loop interaction system. As impedance learning in (12) regulates the robot impedance to compensate for the effect of the disturbance during the interaction, the human user does not need to overcome the contact instability caused by the disturbance, and the effort to steer the robot is reduced.

**Source 2.** Li et al., *Force, Impedance, and Trajectory Learning for Contact
Tooling and Haptic Identification*, T-RO 34, 2018 (G03), §III-A, PDF p.4.

> However, note that the analysis of Appendix A does not show that F, K_S, and K_D converge to the respective values F*, K_S*, and K_D* of the environment. This can be seen from (10): F̃ + K̃_S x + K̃_D ẋ = 0 does not imply that F̃, K̃_S, and K̃_D become negligible. In order to achieve the convergence of F̃, K̃_S, and K̃_D to zero, the signals x and ẋ need to satisfy the condition of persistent excitation (PE) as in traditional adaptive control [26]. This will be illustrated in Section IV.
>
> In summary, the proposed controller ensures that the interaction force f follows the desired force F_d and that the reference trajectory x_r follows x_d, the trajectory which yields F_d due to the physical properties of the environment.

**Logic.** Source 1: the result in terms of the system → what it spares the user.
Source 2: what the proof does not show → the equation that shows why → the
condition under which it would hold → what is ensured.

**What transfers.** The limit is explained by the paper's own equation and is
followed by the result that stands, so it reads as command of the method. G03
later says that the learned terms guarantee compensation and are "not set to
identify each component's contribution".

## Sentences

### M15｜Sentences by purpose

"..." marks the slot for the author's own content.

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
| How a formula acts | "When the current velocity increases, the learning speed will correspondingly decrease due to the decrease of Λ"; "The lower bound ... ensures ... while the upper bound ... prevents ..." | P11, AER |
| Data of an equation | "where ν_{p−1}(t) is the regression vector containing the signals recorded during the previous trial"; "Given a demonstration set D = ..., we present ..." | T02, R13 |
| Condition or price | "Notice that (2) is not used in the following robot controller design, but only for analysis purpose"; "In contrast, the error range must be determined in advance" | P11, HQP |
| No proof given | "This is left as future work. Instead we discuss here practical measures to face possible causes of the instability." | AER |

The key sentence of a construct has the fact, the method or the construct as
subject and a verb that says what it does (exploit, augment, introduce, embed,
share). Procedural verbs ("updates the set with") and stacked modifiers are
absent. The where clause identifies symbols; what several parts form together is
said in the sentence before the equation. Equations are not repeated in words,
step-by-step procedure goes to an algorithm box, and tuning advice to a remark or
the experiments.
