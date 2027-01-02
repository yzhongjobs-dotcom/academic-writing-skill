# Introduction examples

These cards are read while an Introduction is being written, for the paragraph
at hand. What each paragraph has to establish is decided first with
[../sections/introduction.md](../sections/introduction.md); a card then shows how
an exemplar said it, from the progression of the paragraph to the constructions
of its sentences. The scientific content never transfers.

P17 is the main model and is given whole, in order, so that its line and its
proportions can be seen; P05 is the second complete model. Cards marked
*adapted* are learning versions of the published paragraph, edited lightly for
clear reference; the others quote the publication. Citation numbers belong to
the source. PDF pages count from the first page of the file.

| What the paragraph has to do | Card |
|---|---|
| Lead from the value of the field to the specific problem | N01 (P17), N09a (P05), N12 (ESO2017) |
| Show what a class of methods can do, as the basis of the design | N02, N04 (P17) |
| Turn abilities of earlier work into a need | N03 (P17) |
| Show that earlier work rests on a condition the task does not allow | N09b, N09c (P05), N11 (Fuzzy2023) |
| Give the reason and then the design | N05, N07 (P17), N09g (P05), N10 (Fuzzy2023) |
| Open the need for the second part of a system and choose its tool | N06 (P17) |
| Tell the approach of the whole paper before the contributions | N07 and N08 (P17), N16 second quotation (P11) |
| Join the parts of the design | N07 (P17) |
| State what the whole paper offers against the closest work | N08 (P17) |
| Close with the objective and the numbered items | N09h (P05), N11 (Fuzzy2023) |
| Make a missing condition visible by a scene | N14 (G02) |
| Name a limit by the setting in which a result was derived | N13 (G10) |
| Take another principle without claiming a failure | N15 (L03) |
| Explain why joining two known abilities is not enough | N16 (P11) |
| Say what is solved for a neighbouring object and open for this one | N17 (P07) |
| Start from one's own earlier method and its limit | N18 (G03) |
| Wording for one sentence | the table at the end |

## P17, the main model

*Robot Learning System Based on Adaptive Neural Control and Dynamic Movement
Primitives*, TNNLS 30(3), 2019, §I, PDF pp.1–2. All paragraphs *adapted*.

The line: products change quickly, so robots must learn → learning from
demonstration needs a motion model → DMP represents motion stably from one
demonstration, while the best demonstration is hard to obtain → probabilistic
methods keep the features of several demonstrations → the two are combined → a
generated motion must still be executed under unknown dynamics → an adaptive
controller does this → together they form the framework.

### N01｜Field to problem

> Recently, robots have been widely applied in various fields, especially in manufacturing. Adaptable robots are required due to the increasingly fast updates of the manufactured products. Hence, it is necessary to develop methods for enhancing robot learning. Robot learning from demonstration (LfD) is a valuable technique to simplify the strategy of robot learning [1], [2]. The human tutor shows the way to complete a task and then the robot learns, via motion modeling, to reproduce the skill. Therefore, it is essential to consider how to model motions effectively.

Each sentence narrows by a reason: use, the need it creates, the kind of method,
the route, the step this route depends on. The last sentence is the subject of
the next paragraph. The field is not described beyond what this chain needs.

### N02｜What a class of methods can do, and what it costs

> The dynamic system (DS) is a powerful tool for motion modeling [3]. In comparison to conventional methods, such as interpolation techniques, DS offers a flexible solution to model stable and extensible trajectories. In addition, the motion encoded with the DS is robust to perturbations. In [4], an approach based on DS was used to learn human motions. The unknown mapping of the DS was approximated using a neural network (NN) called extreme learning machine [5]. The DS-based motion model learned using extreme learning machine showed adequate stability and generalization. However, the DS-based motion learning approach using extreme learning machine required considerable demonstration data for training. In contrast, the dynamic movement primitive (DMP), which is based on a nonlinear DS [6], only requires one demonstration to model motion. The DMP models the movement trajectory as a spring-damper system integrated with an unknown function to be learned. The inherent property of the spring-damper system enhances the stability and robustness (to perturbations) of the generated motion.

The class is the subject of the first sentence and is tied to the task. One work
is followed for three sentences (task, how, result), then its cost is a fact:
"required considerable demonstration data". "In contrast" brings the method that
does not have this cost, and the last two sentences say by which structure it has
its abilities.

### N03｜From uses to a need

> DMPs have often been employed to solve robot learning problems because of their flexibility. In [7], DMPs were modified to model fast movement inherent in hitting motion. Another study used reinforcement learning to combine DMP sequences so that the robot could perform more complex tasks [8]. While the studies in [7] and [8] employed multiple DMPs to compose a complete action, another study [9] used multiple DMPs to model a style-adaptive trajectory. The style of the generated motion could be changed by modulating the weight parameters that were coupled with the goals. The work in [10] indicates that optimal demonstration is difficult to obtain and multiple demonstrations can encode the ideal trajectory implicitly. Therefore, we consider integrating multiple demonstrations into one DMP model in this paper.

Uses are grouped by what they do with several DMPs. The need comes from a
finding of earlier work (the optimal demonstration is hard to obtain, several
encode it implicitly), and the choice of this paper follows with "Therefore, we
consider". No earlier work is said to have failed.

### N04｜Abilities that prepare the design

> Probabilistic approaches have shown good performance in motion encoding [11]–[13]. The inherent variability of the demonstrations can be extracted, and thus, more features of the demonstrations can be preserved. In [14], an LfD framework using a Gaussian mixture model (GMM) and a Bernoulli mixture model was used to extract the features from multiple demonstrations. A new motion was generated through Gaussian mixture regression (GMR). In contrast with the DS-based and DMP-based motion-learning methods discussed above, GMM combined with GMR can provide additional motion information for robots when learning from multiple demonstrations. In [3], a learning approach named stable estimator of dynamical systems (SEDS) was proposed for motion modeling, where the unknown function was modeled using GMR. DS-GMR is another method that combines the DS with the statistical learning approach [15]. Both SEDS and DS-GMR exploit the robustness and generalization capability of the DS as well as the excellent learning performance of the probabilistic methods.

The paragraph ends with two abilities side by side, "the robustness and
generalization capability of the DS as well as the excellent learning
performance of the probabilistic methods". This is the reason for the next
paragraph; no gap is stated.

### N05｜Reason, design, effect

> To take advantage of the performance of the DS and the probabilistic approach, we integrate DMP and GMM into our robot learning system, where the nonlinear function of DMP is modeled with GMM and its estimate is retrieved through GMR. The DMP motion model integrating GMM and GMR enables the robot to extract more features of the motions from multiple demonstrations and to generate motions that synthesize these features. In [16], the original DMP was learned using locally weighted regression (LWR), and in [17], locally weighted projection regression (LWPR) was employed to optimize the bandwidth of each kernel of LWR. Despite the added complexity of the learning procedure, LWR and LWPR enable the DMP to learn from only one demonstration. Reservoir computing [18] is another method used to approximate the nonlinear function of DMP, but its computing efficiency is less than that of GMR.

The first sentence holds the reason, the design and the job of each part. The
second gives what the combination makes possible. The comparison with other
learners of the same function follows on the same axis, how much demonstration
and how much computation.

### N06｜The need for the second part

> The imitation performance of robots also depends on the accuracy of the trajectory tracking controller that involves the robot dynamics. Generally, model-based control performs better if the robot dynamic model is accurate enough [19]. However, an accurate dynamic model of a manipulator cannot be obtained in advance due to some uncertainties, e.g., unknown payload. Approximation-based controllers have been designed to overcome uncertainties in the robot dynamics. They utilize function approximation tools to learn the nonlinear characteristics of the robot dynamics. NNs have been widely used in controller design because of their approximation ability [20]–[22]. In [23], the backpropagation NN (BPNN) was utilized to approximate the unknown nonlinear function in the model of the vibration suppression device. In [24], the radial basis function NN (RBFNN) was utilized to approximate the unknown nonlinearity of the telerobot system. In comparison to BPNN, the learning procedure of RBFNN is based on local approximation. Thus, RBFNN can avoid getting stuck in the local optimum and has a faster convergence rate. Besides, the number of hidden layer units of RBFNN can be adaptively adjusted during the training phase, making RBFNN more flexible and adaptive. Therefore, RBFNN is more appropriate for the design of real-time control.

"also depends on" opens the second need from the first part's output. The chain:
a model helps if it is accurate; it is not available, with one concrete cause;
approximators remove the need; among them one is chosen by its mechanism. The
choice ends the paragraph.

### N07｜The second design and the link between the parts

> In this paper, an NN-based controller is designed to guarantee the tracking performance of the manipulator in joint space, where RBFNN is employed to approximate the nonlinear functions of the robot dynamics. The stability of the NN-based controller is guaranteed by the Lyapunov stability theory. The robot learning system consists of the motion generation component and the trajectory tracking component (Fig. 1). The motion generation component utilizes the DMP-based motion model to learn and generalize motion skills, which are represented as a set of trajectories in joint space. The trajectory tracking component employs the adaptive controller to track the joint-space trajectories generated by the motion generation component, and RBFNN is incorporated into the controller to compensate for the uncertain robot dynamics.

Role and approximated object in one sentence, the basis of stability in one, then
the two components through what passes between them: trajectories generated by
one and tracked by the other.

### N08｜The whole against the closest work

> We present a novel and complete robot learning framework that considers the performance of both motion generation and trajectory tracking. The SEDS presented in [3] is similar to our DMP-based model. However, the constraints that guarantee the stability of SEDS are derived using Lyapunov theory and increase the complexity of learning the SEDS motion model. In contrast to [3] and [25] which considered only motion modeling, our robot learning system is enhanced by an NN-based controller, and the effect of dynamic environments on the robot can be compensated by neural learning. This design enables the robot to perform the learned motions steadily and more robustly in the real world.

The closest works are named with what they cover ("considered only motion
modeling"); the difference is what this paper adds and what this makes possible.

## P05, the second model

### N09｜A chain of conditions, to the numbered contributions

*Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots With
Relative Motion*, TNNLS 33(3), 2022, §I, PDF pp.1–2. *Adapted*, except (e).
Each paragraph starts from the condition that the one before found missing.

**(a) Value of the field.** The advantages are named as abilities. The source then
turns to the difficulty ("However, controlling the dual-arm robots is
challenging", because motion control and path planning become more complex) and
so to the control methods of (b).

> Coordination control of dual-arm robots has received increasing attention due to the advantages of dual-arm robot systems over traditional single-arm robot systems, including stronger payload capability, larger workspace, and more flexibility. Thus, dual-arm robots have been involved in many applications, such as intelligent assembly, repair in space, and assistance for elderly people [1]–[3].

**(b) Abilities, the assumption they share, the task that breaks it.** The three
works are named again with the assumption, so it is clear to whom it belongs.

> In [9], an adaptive decentralized control scheme was proposed to address the object handling problem of a cooperative robot, where an implicit force control scheme was employed to simultaneously regulate the force and position. In [10], a decentralized control structure for multiple mobile manipulators was developed, where the internal forces were constrained by employing an augmented object model for the multiple systems with a virtual linkage. In [11], the loading problem for multiple manipulators was addressed by analyzing the grasp space of the robot. The adaptive decentralized controller in [9], the decentralized control structure in [10], and the grasp-space analysis method in [11] were developed under the assumption that the object is firmly held by the robotic arms such that no relative motion occurs between the arms and the object. However, in practical applications, such as polishing, grinding, and welding, the robot end-effectors need to operate along the object’s surface, where sliding movements usually occur between the robotic arm and the object [12]–[14].

**(c) The task taken up, and the next condition.**

> In this respect, the coordination control of dual-arm robots with relative motion deserves further investigation. The relative motion is also known as the asymmetric bimanual task. In [15], a relative impedance controller was developed by using a relative Jacobian method such that the dual-arm system can be treated as a single-arm robotic system. In [16], a brain-actuated control architecture was proposed for dual-arm robots to perform the asymmetric bimanual task. Electroencephalogram signals and visual stimulation were employed to send control commands through a brain–machine interface. However, the relative impedance controller in [15] and the brain-actuated control architecture in [16] were designed under the assumption that the robot dynamics are fully available. The studies in [15] and [16] did not provide a stability analysis of the contact force between the robotic arm and the object.

**(d) Why this condition fails in practice, and what removes it.** One concrete
case, the unknown dynamics of a grasped object, carries the claim.

> The dynamic model of the robot system is of great importance in controller design [17]–[22]. However, the robot dynamic model is often unavailable in practice. For example, in carrying tasks, the dynamics of the grasped object are hard to obtain in advance. Without a precise dynamic model, model-based control becomes invalid and may degrade control performance. Hence, advanced control strategies have been presented to compensate for the model uncertainties. Neural networks (NNs) alleviate the modeling difficulties of nonlinear systems through their powerful approximation ability [23]. Thus, NN-based control has been widely used in controller design for nonlinear robotic systems [24]–[32].

**(e) What the available tool establishes and what it leaves open.**

> A fuzzy neural network control approach was presented for pure-feedback stochastic systems by using a semi-Nussbaum function [33]. In [34], an adaptive NN control strategy was proposed for an uncertain robot to ensure the state not to violate the prescribed constraints. Recently, a sensorless admittance controller was designed to solve the unknown environments’ interaction by using the NN technique [35]. Significant works have been done in [36]–[38] to make a complex topic understandable about modeling and control of flapping-wing flying robots to the average reader. While the NN controllers have been successfully developed in the abovementioned work, a major limitation for existing adaptive NN control schemes lies in that only convergence of the tracking errors can be achieved, instead of the convergence of NN weights to their ideal values. Without the convergence of NN weights, the NN compensation can be hardly accomplished, and the system performance may be degraded and, eventually, became unstable. In this respect, developing a novel control scheme with guaranteed NN convergence is of great significance.

**(f) The condition for the missing result.**

> In our recent work [39], a filtered operation was presented to control the robotic arm with finite-time convergence under a linear-in-parameter (LIP) robotic dynamic model. Nevertheless, convergence guarantees for the NN weights are more difficult to establish. It is well known that the persistent excitation (PE) condition is important to guarantee convergence of NN weight estimation [40]. However, in practice, it is very stringent to ensure the PE condition of neural networks due to the sparse characteristics of the NN regressor vector. In [41], a partial persistent excitation (PPE) condition was presented as an alternative to the traditional PE condition for neural networks. For a radial basis function neural network (RBFNN) defined in a regular lattice, it has been proven that neural nodes can be partially activated by any recurrent NN input trajectory that remains in the local region [41]. In [42], the PPE-based partial activation of RBFNN nodes was employed in the control design of nonlinear strict-feedback systems to guarantee system stability and accurate NN approximation. However, the NN input trajectory still needs to be recurrent. A small input excitation strength may lead to slow NN learning.

**(g) The finding that gives the design, the design, and its difference from the
two closest works, one sentence each.** Before "Moreover", the source also sums up
the gap: few studies have investigated learning control for dual-arm robots
"subject to relative motion and unknown dynamics".

> The work in [43] indicates that parameter convergence can be improved if information about the parameter estimation error can be integrated into the parameter adaptation. In [44], a novel parameter estimation law was proposed for a robotic system with unknown dynamics by using a sliding mode technique and a finite-time estimator. In [45], the NN weight estimation error was integrated into the adaptation scheme of a class of nonlinear systems to achieve convergence of the NN weights. We therefore develop a composite learning controller for the dual-arm robot to perform bimanual relative motion tasks. Moreover, in contrast to the work in [46], a PPE condition is also introduced in the NN weight estimation scheme to relax the requirement of the PE condition. In comparison to the method in [45], the estimation error of the NN weights is properly expressed and employed to enhance the approximation of the neural network.

**(h) Objective, lead-in and items.** The comparison was made in (g), so the
items give the design and its effect.

> The objective of this article is to develop a control framework for dual-arm robot tracking control under relative motion. The main contributions of this article can be summarized as follows.
>
> 1) A novel neural control framework is developed for dual-arm robot systems to perform asymmetric bimanual tasks with no prior knowledge of the dynamics.
> 2) A novel composite learning algorithm is designed for NN weight adaptation such that information about the NN weight estimation errors can be appropriately integrated into the adaptation law to improve estimation performance.
> 3) A partial persistent excitation condition is introduced for NN weight adaptation such that the requirement of the conventional PE condition can be greatly relaxed.

## Two requirements side by side: Fuzzy2023

*Fixed-Time Fuzzy Control of Uncertain Robots With Guaranteed Transient
Performance*, TFS 31(3), 2023, §I, PDF pp.1–2. *Adapted*.

### N10｜A requirement, what serves it, the design

> In practice, undesirable transient performance may lead to system instability and sometimes even safety problems. Recently, barrier Lyapunov functions (BLFs) have been widely used to enforce state and output constraints in nonlinear control problems [12]–[16]. In [12], with the exponential-type BLF, a practical event-triggered prescribed-time controller has been proposed for a class of space teleoperation systems. In [14], a new command-filtered fuzzy controller has been proposed for a class of unknown nonlinear systems to handle full-state constraints and finite-time convergence simultaneously. In [16], an adaptive fuzzy leader-following tracking control scheme has been proposed for heterogeneous nonlinear multiagent systems with finite-time output constraints. In this article, a novel symmetric BLF is designed to guarantee the desired transient performance of the robot system.

The need opens the paragraph by its consequence (instability, safety). The works
share one tool, each with the system and the property it obtained. The design
closes in one sentence, by its duty.

### N11｜A second requirement, a condition that is not available, and the close

> In many industrial systems, fast convergence of the system states is required for better control performance. Previous studies have focused on the convergence time of the systems [17]–[19]. In [17], an adaptive observer-based fuzzy controller has been proposed for a class of strict-feedback nonlinear systems to achieve finite-time convergence. In [18], an adaptive finite-time sliding-mode control scheme has been proposed for a class of nonlinear systems with some matched uncertainties. Nevertheless, for existing finite-time control schemes, the convergence time of the systems is always related to the initial conditions, which are sometimes unavailable. To improve the control performance, the fixed-time control schemes have been proposed and applied in the nonlinear control community [20]–[22]. In [20], a novel fixed-time adaptive fuzzy control scheme combined with the BLF technique has been proposed for uncertain nonstrict-feedback nonlinear systems. In [21], an adaptive event-based fixed-time control scheme has been proposed for active vehicle suspension systems, and the predefined constraints can be guaranteed.

The limit is a dependence ("is always related to the initial conditions") and the
next clause says why it matters ("which are sometimes unavailable"). The two
requirements meet in the objective:

> We therefore investigate fixed-time tracking control for uncertain robot systems using fuzzy logic systems (FLSs) and the BLF technique. The major contributions of our work can be listed as follows.
>
> 1) A novel symmetric BLF is designed to avoid violation of the output constraints. Thus, the desired transient performance of the robot system can be guaranteed.
> 2) A novel adaptive law for fuzzy weight estimation is proposed such that the boundedness of all the closed-loop signals can be proved. Then, the assumption that fuzzy weight estimates are bounded in recent fixed-time control research [23]–[25] can be relaxed.
> 3) Robot tracking can achieve practical fixed-time convergence regardless of the initial conditions.

## From the use of a system to the control need: ESO2017

### N12｜A short opening

*Extended State Observer-Based Integral Sliding Mode Control for an Underwater
Robot …*, TIE 64(8), 2017, §I, PDF p.1. *Adapted*.

> Underwater robots, including autonomous underwater vehicles (AUVs), remotely operated vehicles (ROVs), and underwater gliders, have been increasingly employed to expand human capabilities in marine resource exploration and marine scientific research. To exploit the full potential benefits provided by underwater robots, a high-precision controller for underwater robots is required to guarantee the quality of the collected data and to secure high precision in trajectory tracking or station keeping [1]–[6].

Two sentences are enough when the use of the system asks for the technical
ability directly.

## How the difference from the closest work is told

### N13｜The setting in which the result was derived (G10)

*An Optimal Variable Impedance Control With Consideration of the Stability*,
RA-L 2022, §I.

> A control Lyapunov function-based method to ensure the stability of systems learned by general regression algorithms was proposed in [22]. Different with [21], the result in [22] was obtained by solving convex optimization problems which have analytical solutions, and thus is more efficient and practically useful. However, the result was derived for the first-order system and can not be directly used for some second-order systems, such as the impedance system considered in this letter. Another problem for fitting state-dependent variable laws by using regression algorithms is that the ground truth of the human impedance parameters are difficult to be obtained by directly using sensors.

The closest work is credited first, by what makes it better than its neighbour.
The limit is the class of systems for which it was derived. The paper then
"extend[s] the Lyapunov function-based method presented in [22] for the
first-order system to the second-order system", at the same point.

### N14｜A scene that makes the condition visible (G02)

*Spatial Iterative Learning Control for Robotic Path Learning*, TCYB 2022, §I.

> ILC is a suitable control strategy for trajectory learning, because it can update the robot’s trajectory in an iterative manner [23]. However, similarly, as in the literature of force and impedance control, most of the existing works study trajectory learning based on a time period. However, in many practical applications, the learning period is usually time varying. Let us consider a typical scenario of human–robot collaborative manipulation, in which the robot and its human partner, respectively, hold two sides of an object. In the first instance, the robot passively follows its human partner who applies a force onto the object and moves it to his/her target position. Then, in an iterative manner, the robot learns to adjust its own reference trajectory to reduce the human partner’s control effort, and eventually the robot takes full control of the task and frees the human partner. If the robot’s learning is time based, we need an assumption that the human partner can repeat the motion in different trials, but this assumption is difficult to meet due to humans’ varieties, for example, different velocities in each trial. Nevertheless, as the spatial constraints in this scenario remain the same in each trial, it becomes possible for a robot to learn the human partner’s spatial skills. Based on this idea, this article will introduce a novel approach for trajectory learning based on spatial ILC (sILC) [24]. While sILC has been studied mainly in the field of motion control, the present study introduces it to robotic spatial learning for the first time. It will be shown that this approach is effective as the human partner’s speed in each trial can be arbitrary, which addresses potential issues associated with the aforementioned fact that it is difficult for the human partner to maintain the same speed for demonstration each time.

Ability; the shared condition (a fixed time period); the practical fact against
it; the scene, told step by step, in which the reader sees the condition fail
("humans' varieties, for example, different velocities in each trial"); what
stays constant in the same scene (the spatial constraints); the design built on
it. The fact about earlier work is neutral, and the scene does the persuading.

### N15｜Another principle, with no failure claimed (L03)

*Impedance Learning for Robots Interacting With Unknown Environments*, TCST
2014, §I.

> Instead, reinforcement learning is based on the trial-and-error method, which is more similar to the way of human learning [24]. In [25], an equilibrium point control model is employed and the stiffness matrix is updated according to different application requirements using natural actor–critic algorithm. In [26], a supervised learning paradigm is employed to acquire the plant dynamics and its stochastic properties, such that optimal control in the sense of task accuracy and energy cost is achieved. In [27], PI2 (policy improvement with path integrals) algorithm is adopted to make reinforcement learning in high degrees-of-freedom (DOFs) robotic systems become possible. Different from the above works of reinforcement learning, the environment dynamics are described explicitly in this paper so that it is possible to obtain the gradient of the defined cost function. In this way, the proposed impedance learning has a straightforward yet much simpler framework, and it provides feasibility in practical implementations. It is able to adjust time-varying stiffness and damping matrices simultaneously, and is applicable for a large range of applications.

Each work gets its method and what it optimizes or adjusts. The difference is
what this paper describes explicitly, and "so that" gives what this makes
possible. The advantage follows from the principle.

### N16｜Why joining two abilities is not enough (P11)

*Impedance Learning for Human-Guided Robots in Contact With Unknown
Environments*, T-RO 2023, §I. First the conflict, before the earlier work:

> Usually, the contact stability is guaranteed at the expense of the maneuverability, or vice versa. When the human user tries to improve their performance, i.e., to reduce the tracking error, they need more effort to compensate for the disturbance, which will result in decreasing maneuverability. Conversely, with less human control effort, the task performance will be deteriorated due to the negative effects of the disturbance. In other words, maneuverability and contact stability are hard to ensure concurrently.

After two groups of earlier work, the first closed by what it does not treat
(concurrent interactions between robot, human and environment), the second by the
partner it leaves out ("do not consider a human operator"), the answer returns to
the conflict:

> It is not a simple combination of two controllers for robot–environment interaction and human–robot interaction, as the two control objectives can be contradictory, leading to a conflicting tradeoff between maneuverability and contact stability as discussed above. Our idea is to maintain the robot’s maneuverability by inferring the human intent while only introducing additional impedance to deal with the environmental disturbance and, thus, ensure contact stability.

### N17｜Solved for a neighbouring object, open for this one (P07)

*Finite-Time Convergence Adaptive Fuzzy Control for Dual-Arm Robot With Unknown
Kinematics and Dynamics*, TFS 2019, §I.

> It is worth mentioning that many existing dual-arm robot coordinated control schemes were developed under the assumption that the robot kinematics are fully known. However, in realistic operational scenarios, kinematic uncertainties widely exist. For example, when a dual-arm robot equips with replaceable tools or grasps an unknown object, the system parameters may be changed and lead to unknown kinematic parameters. Recently, the robot tracking control with uncertain kinematics for single-arm robots has been reported [12]–[16]. An adaptive set-point control scheme of robots with uncertain kinematics and gravitational force was proposed in [14], where the exact knowledge of kinematics and Jacobian matrix was not required. This scheme has been extended to the robot tracking control [15], without using knowledge of robotic kinematics, dynamics, and actuator model. A neural network controller combined with the approximate Jacobian matrix (AJM) scheme was also presented to deal with the robot tracking in the absence of kinematics and dynamics [12]. The uncertain kinematics control of a single-arm robot was well addressed in the above-mentioned works, however, few research in the literature has investigated the control of the dual-arm robot, where accurate kinematic parameters are unavailable. Without precise kinematic information, the task space position cannot be accurately converted into joint space, and therefore, the control performance of the dual-arm robot may be greatly limited.

The assumption, a case that breaks it (tools that are replaced), what has been
achieved for the single arm, and the consequence for the dual arm when the
information is missing. The abilities are stated in full, so the open point is
believed.

### N18｜One's own earlier method and its limit (G03)

*Force, Impedance, and Trajectory Learning for Contact Tooling and Haptic
Identification*, T-RO 2018, §I.

> The dynamic properties of this learning controller were analyzed in [13], and used to demonstrate its capabilities for robot interaction control. This new robot behavior can adapt its end-point force and impedance to compensate for environmental disturbances. This controller increases robot force with the signed error relative to a given planned trajectory, increases the impedance when the unsigned error magnitude is large, and decreases impedance when the magnitude is small. While our previous controller in [13] can adapt to various environments, an obstacle on the robot reference trajectory can lead the force to increase and become very large.
>
> How does the human sensorimotor control address this issue? Recent works that examined how humans interact with rigid objects [14], [15] found that the reference trajectory is deformed by the interaction with the object’s surface, which limits and regulates the interaction force.

How the earlier controller works is told in one sentence, so the reader can see
why the limit arises: force grows with the error, and an obstacle keeps the error
large. The question at the start of the next paragraph takes up exactly this.

## Wording by function

Constructions taken from the cards and from ESO2017. The slots are filled with
the author's exact objects; tense, strength and conditions follow the evidence.

| Function | Construction |
|---|---|
| Field in use | "〈systems〉 have been widely applied in 〈fields〉, especially in 〈the one of this paper〉." "〈systems〉 have been increasingly employed to expand 〈ability〉 in 〈activity〉." |
| Need from use | "〈able systems〉 are required due to 〈cause〉." "To exploit the full potential benefits provided by 〈systems〉, 〈ability〉 is required to 〈aims〉." |
| Topic of a paragraph | "〈method〉 is a powerful tool for 〈task〉." "〈performance〉 also depends on 〈second factor〉." "In this respect, 〈problem just reached〉 deserves further investigation." |
| One work | "In [x], 〈method〉 was proposed/developed/employed to 〈task〉, where 〈mechanism〉." "In [x], 〈problem〉 was addressed by 〈action〉." |
| The same work, continued | "The computational load is reduced by introducing 〈design〉." "The observer estimates not only 〈A〉 but also 〈B〉." "A new motion was generated through 〈tool〉." |
| Two works or a group | "While the studies in [x] and [y] employed 〈A〉 to 〈task〉, another study [z] used 〈A〉 to 〈other task〉." "Both 〈A〉 and 〈B〉 exploit 〈ability〉 as well as 〈ability〉." |
| Shared condition | "〈the named methods〉 were developed under the assumption that 〈condition〉." "for existing 〈class〉, 〈property〉 is always related to 〈condition〉, which is sometimes unavailable." |
| The task breaks it | "However, in practical applications, such as 〈tasks〉, 〈object〉 need(s) to 〈action〉, where 〈relation〉." "However, 〈information〉 cannot be obtained in advance due to 〈cause〉." |
| Resource needed | "〈method〉 required considerable 〈resource〉 for 〈use〉. In contrast, 〈other method〉 only requires 〈resource〉 to 〈same task〉." |
| Finding that gives the design | "The work in [x] indicates that 〈property〉 can be improved if 〈condition〉." |
| Choice between tools | "In comparison to 〈A〉, the learning procedure of 〈B〉 is based on 〈mechanism〉. Thus, 〈B〉 can 〈effect〉." "Therefore, 〈B〉 is more appropriate for 〈task〉." |
| Design with its reason | "To take advantage of 〈abilities〉, we integrate 〈A〉 and 〈B〉 into 〈system〉, where 〈object〉 is modeled with 〈A〉 and 〈quantity〉 is retrieved through 〈B〉." "We therefore develop 〈design〉 for 〈system〉 to 〈task〉." "Motivated by 〈A〉 [x] and 〈B〉 [y], 〈design〉 is proposed to estimate 〈quantities〉." |
| Effect | "〈the design〉 enables 〈system〉 to 〈A〉 and to 〈B〉." "〈condition〉 is introduced to relax the requirement of 〈old condition〉." |
| Difference in principle | "Different from the above works of 〈class〉, 〈object〉 is described explicitly so that it is possible to 〈gain〉." "In contrast to [x] and [y] which considered only 〈scope〉, 〈system〉 is enhanced by 〈part〉." |
| Parts and what passes between them | "〈system〉 consists of 〈A〉 and 〈B〉. 〈A〉 utilizes 〈model〉 to 〈task〉, represented as 〈output〉. 〈B〉 employs 〈controller〉 to track 〈the same output〉 generated by 〈A〉." |
| Close | "The objective of this article is to develop 〈design〉 for 〈task〉 under 〈condition〉. The main contributions of this article can be summarized as follows." |

A pronoun or a short reference is fine when the previous sentence leaves one
candidate; otherwise the object is named again.
