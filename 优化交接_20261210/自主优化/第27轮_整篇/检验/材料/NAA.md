# Abstract

Physical human-robot interaction (pHRI) offers considerable potential for improving task efficiency and alleviating operator workload. Nevertheless, the intrinsic variability of human motion intention (HMI) and robot model uncertainties pose substantial challenges to achieving accurate coordinated control. To address these issues, this paper proposes a guaranteed-performance neural adaptive admittance control framework. First, the damping coefficient is dynamically tuned using real-time interaction force feedback, while a neural network (NN) is employed to estimate HMI-induced uncertainties in the coupled human-robot system. These two components are then integrated into the admittance model to construct a high-level interaction strategy that generates compliant reference trajectories for smooth and stable collaboration. Subsequently, low-level motion control with error transformation is developed to enforce prescribed output constraints, thereby ensuring unified regulation of transient and steady-state performance. Moreover, another NN is introduced to approximate the lumped robot dynamics for improved tracking accuracy. Finally, the effectiveness and superiority of the proposed method are validated through trajectory tracking, circle drawing, and obstacle avoidance tasks.

# Note to Practitioners

This paper focuses on developing an active interaction control approach that enables high-performance tracking for robots subject to model uncertainties while providing high-quality assistance to operators with unknown motion intention. The proposed framework is well-suited to industrial applications such as human-robot cooperative assembly and co-transportation. By incorporating output-constraint-based neural adaptive admittance control, safe, reliable, and compliant physical interaction can be achieved. Consequently, the controller supports further extension to medical rehabilitation and exoskeleton systems, demonstrating broad promise across a wide range of interaction-intensive scenarios.

# I. INTRODUCTION

IN VARIOUS robotic applications, such as micromanipulation [1], co-transportation [2], and exoskeleton systems [3], enabling interaction between operators and robots often leads to more favorable outcomes than full automation. However, in such pHRI scenarios, the unknown human motion intention (HMI) and inevitable robot model error will degrade task performance [4]. Therefore, guided by the hierarchical control philosophy, we decompose pHRI into two levels, namely, high-level interaction strategy and low-level motion control, aiming to facilitate intuitive and effective interaction.

The purpose of high-level strategy is to plan robot trajectories that adapt to potential human intentions, thereby enhancing pHRI characteristics in line with task requirements and motion states. Along with this idea, the work in [5] leverages a minimum jerk model to profile desired human motion trajectories. However, this approach is made available on the premise that the relevant kinematic model is acquired in advance, which makes it difficult to exploit for dynamic interactions. In [6], an autoregressive model-based HMI estimation technique is developed to improve the interaction performance in teleoperation scenarios. In [7], the Bayesian method is used to estimate HMI for efficient cooperative manipulation. In [8], the human intention in the interaction process is inferred by detecting variations in the control input. In [9], a dynamic movement primitive-based observer is designed to predict HMI, but the dependence on offline demonstrations limits its application. In [10], multistep human intent estimation is incorporated into an adaptive passive controller to inform robot behavior adaptation and energy regulation, thereby enhancing assistance performance and interaction safety. In [11], a dynamic cooperative game theory-based assistive control is developed by integrating distributed model predictive control approach with LSTM-based human intention prediction, leading to reduced human effort and improved user-adaptive co-manipulation. In [12], an interaction intention filter is designed from frequency-domain force analysis to distinguish intentional human inputs from unintended force feedback, which contributes to improved interaction transparency and stability. In [2], a visual sensor is employed to capture human movements, and a motion prediction mechanism is introduced to compensate for response delays between human and robot actions, so as to ensure smooth and synchronized collaboration. In [13], a reference trajectory adaptation method based on a human control model and Lyapunov stability criteria is designed, allowing the robot to dynamically track human motion while minimizing interaction forces.

On the other hand, operators generally expect robots to exhibit human-like compliance to ensure smooth and intuitive interaction [14], [15], [16]. Owing to its inherent capability to modulate the force-position relationship in a flexible manner, impedance/admittance control has been widely exploited across diverse pHRI tasks [17], [18], [19], [20]. For instance, the work in [21] investigates human-guided robotic manipulation in contact with an unknown environment and designs iterative learning control and online adaptive control for the repetitive grinding task and the non-repetitive carving task, respectively, to achieve the desired interaction results. In [22], a variable impedance control (VIC) based on the probabilistic dynamic Bayesian network is developed for shared operational scenarios. In [23], HMI is predicted using the robot state and contact forces, and the admittance parameters are then automatically tuned to align robot motion with human intention, which improves oscillation suppression and human energy conservation during pHRI. In [24], a non-force-sensing variable admittance control (VAC) is proposed for lower-limb rehabilitation exoskeleton robots, where a class κ∞ function-based adaptive sliding mode strategy is used to estimate interaction torques and regulate the admittance response, thereby improving tracking accuracy and interaction compliance. In [25], a passivity-based VAC is proposed to reduce interaction forces and human effort while ensuring stability during physical interaction tasks. In [26], a feature-space variable admittance control method is developed within an image-based visual servoing framework, where operator intent inference and adaptive stiffness modulation are employed to improve trajectory adaptability, motion stability, and impact resistance in pHRI. In [27], a conflict-aware admittance-based reference motion generator is developed for human-robot co-carrying tasks, enabling interaction-force-guided motion correction, mitigation of human-robot inconsistency, and synchronized collaborative movement under energy-regulated passive control. In [28], the surface electromyography (sEMG) signals from the human upper limb are utilized to identify variable stiffness, which is subsequently transferred to an impedance-controlled robot to promote biomechanically compatible interactive behavior. In [29], a two-level adaptive admittance control is designed for pHRI scenarios involving dual-arm manipulators, which consists of a force feedback-based variable damping admittance control to enhance system compliance and mitigate the influence of human factors, as well as a neural learning-based variable stiffness admittance control to achieve effective force tracking under uncertain conditions. In addition, it should be emphasized that the control result of the admittance-based interaction system is fundamentally governed by the accuracy of the inner-loop position control [30], [31]. Accordingly, achieving precise and robust trajectory tracking is essential for ensuring the overall control authority and interaction performance of the pHRI system.

The objective of low-level control is to ensure reliable execution of the motion trajectory generated by the high-level strategy, which in turn preserves interaction stability. While model-based methods tend to provide the desired tracking result [32], the highly coupled and nonlinear property of robot dynamics makes it challenging to obtain an accurate model beforehand. The universal approximation capability of NNs [33], [34], [35] has motivated the development and widespread application of adaptive neural control methods [36] in uncertain robotic systems. Among numerous NN architectures, the radial basis function NN (RBFNN) is particularly attractive because the single hidden layer structure enables rapid convergence during training, thus making it well-suited for online learning in real-time control systems. In addition, its local approximation characteristics enable precise modeling of specific regions in the input space, hence achieving higher accuracy when handling nonlinear control problems. Building upon this, the work in [37] develops an adaptive control that exploits RBFNN to compensate for dynamic model uncertainties and improve robot tracking performance. In [38], an adaptive NN is utilized in the trajectory control of fixed-wing UAV systems.

Furthermore, interaction tasks often impose stringent requirements on both transient response and steady-state behavior of robotic systems [18], [39], [40]. Prescribed performance control (PPC) provides a rigorous framework for guaranteeing tracking performance by confining trajectory errors within the bounds specified by a prescribed performance function (PPF) [41], [42], [43], [44], [45]. In detail, the work in [44] designs an output error constraint control to ensure the motion precision of a rigid-flexible coupled robot by integrating the barrier Lyapunov function with PPF. In [40], an adaptive constrained impedance method is designed to ensure the tracking performance of robots in interactive manipulation tasks. In [4], an error transformation-based PPC is embedded within neuroadaptive admittance control for pHRI, promoting specified tracking convergence and stabilized interaction behavior. In [45], an admittance control with prescribed performance is developed to improve the force-position control capability of robots during interactions with unknown environments. In [46], a fault-tolerant prescribed-performance control scheme is developed for admittance-based pHRI systems to handle uncertainties and contact forces while enforcing prescribed error-constrained tracking. In light of the fact that traditional PPF can only achieve asymptotic convergence of the trajectory error, the work in [47] incorporates a predefined time PPF into the controller design to accelerate the convergence rate of the robotic system. In [48], an asymmetric output constraint control is proposed to account for the transient overshoot of the robot. However, this control structure results in asymmetric steady-state performance bounds, which may adversely affect the tracking accuracy and stability of the controlled system [49]. Moreover, it is worth noting that these studies have not yet provided a unified treatment of transient convergence rate, overshoot suppression, and steady-state tracking accuracy. Motivated by the preceding analysis, the primary contributions of this article are summarized below

1) In the high-level interaction strategy, the damping term of the admittance model is dynamically regulated according to interaction force feedback. Meanwhile, an adaptive NN is employed to approximate the uncertainties induced by time-varying human intentions, thereby generating a compliant reference trajectory that satisfies the requirements of human-robot coordinated motion. Compared with existing HMI-estimation-based interaction methods [4], [13], [29], [40], the proposed strategy does not require an explicit human intention prediction model. Instead, the unknown HMI-related effects are formulated as a coupled uncertainty and compensated for online within the admittance framework, thereby improving adaptability to operator-dependent variations while maintaining interaction compliance.

2) In the low-level motion control, an error-transformation mechanism is designed, followed by the development of an output-constrained control architecture based on the backstepping technique to ensure that the trajectory error remains strictly confined within the prescribed envelopes defined by the predefined-time PPF. Unlike existing PPC methods [39], [44], [45], [47] that predominantly focus on individual performance indices, the resulting formulation permits the upper and lower bounds to be specified independently and enforces error convergence within a user-defined time. In this way, a unified performance-guaranteed framework is established to simultaneously regulate convergence rate, transient overshoot, and steady-state tracking accuracy for robotic systems under model uncertainties.

3) A neural adaptive admittance control scheme integrating HMI uncertainty compensation and prescribed performance constraints is implemented and experimentally evaluated on a real robotic platform. A series of comparative experiments is conducted, including trajectory tracking, planar circle drawing, and spatial obstacle avoidance tasks, to assess the proposed method from both motion regulation and physical interaction perspectives. The results demonstrate that the controller improves tracking accuracy, reduces interaction force and operator effort, and provides consistent assistance across different subjects, thereby verifying its practical effectiveness in compliant pHRI tasks.

Organization: Section II outlines the specific structure of RBFNN-based adaptive uncertainty approximation, admittance-based high-level interaction strategy, and PPC-based low-level motion control. Section III demonstrates the advantages of the proposed framework through practical experiments. The conclusion is presented in Section IV.

# II. METHODOLOGY

## A. RBFNN-Based Compensation

The RBFNN model is commonly used to approximate system uncertainties [45], with its output formulated as

$$\varphi(X)=W^\top S(X)\tag{1}$$

where $W\in\mathbb{R}^p$ denotes the weight matrix, $X\in\mathbb{R}^r$ denotes the input vector. Here, $p,r\in\mathbb{R}^+$ denote the number of neurons and input variables, respectively. The basis function $S(X)\in\mathbb{R}^p$ is chosen in the following form

$$S_j(X)=\exp\left(-\|X-C_j\|^2/\sigma_j^2\right),\quad j=1,2,\cdots,p\tag{2}$$

where $C_j\in\mathbb{R}^r$ and $\sigma_j\in\mathbb{R}^+$ denote the center and width of the j-th Gaussian function, respectively.

In theory, φ(X) allows the estimation of any unknown function with arbitrary precision when p is sufficiently large. Specifically, it can be characterized as

$$\varphi(X)=W^{*\top}S(X)+\varepsilon\tag{3}$$

where ε denotes the approximation error bounded by $|\varepsilon|\le\bar\varepsilon$. The optimal weight matrix, denoted as $W^*$, is given by

$$W^*=\arg\min_{W^*\in\mathbb{R}^p}\left\{\sup_{X\in\Omega_X}\left|\varphi(X)-W^\top S(X)\right|\right\}\tag{4}$$

## B. High-Level Interaction Strategy

In this section, a neural adaptive admittance control is developed to rationally regulate the interaction behavior between human operators and robots. The relationship between the interaction force input of the operator and the motion output of the robot is defined as

$$M_d(\ddot x_c-\ddot x_d)+B_d(\dot x_c-\dot x_d)+K_d(x_c-x_d)=F_h\tag{5}$$

where $M_d,B_d,K_d\in\mathbb{R}^{m\times m}$ denote the inertia, damping, and stiffness matrices of admittance model, $x_d,\dot x_d,\ddot x_d\in\mathbb{R}^m$ denote the position, velocity, and acceleration associated with HMI, respectively, $x_c,\dot x_c,\ddot x_c\in\mathbb{R}^m$ denote the output command position, velocity, and acceleration, respectively. $F_h\in\mathbb{R}^m$ denotes the interaction force.

Based on the previous studies [50], [51], [52], it is known that by setting $\ddot x_d$, $\dot x_d$ and $K_d$ to zero, human-guided movement of robots can be realized. Thus, (5) can be rewritten as

$$M_d\ddot x_c+B_d\dot x_c=F_h\tag{6}$$

However, due to the time-varying nature of human motion, directly setting $\dot x_d,\ddot x_d=0$ constitutes an idealized assumption that reflects a trade-off between simplifying control design and achieving compliant physical interaction. In this case, the dynamic response capability of the controlled system defined by the admittance model (6) is restricted, thereby requiring greater human input to drive the robot along the desired motion trajectory. On the other hand, the constant parameter-based admittance model exhibits limited interaction flexibility. Therefore, we develop the following adaptive strategy to simultaneously account for these factors

$$M_d\ddot x_c+\underbrace{B_d(t)}_{\text{VAC}}\dot x_c=F_h+\underbrace{\varphi_h(t)-\hat\varphi_h(t)}_{\text{NN compensation}}\tag{7}$$

For the VAC term, a variable-damping admittance model is employed, together with an explicit positive lower bound on the damping matrix, to enhance contact compliance while preserving system passivity [50], [53], and the corresponding passivity analysis can be established in a similar manner to [25]. The damping parameter is then adaptively regulated according to the interaction force as

$$B_d=\max\left(B_{\min},\,B_0-\mathrm{diag}(\kappa\odot|F_h|)\right)\tag{8}$$

where $B_0,B_{\min}\in\mathbb{R}^{m\times m}$ denote the initial damping matrix and the prescribed minimum positive damping matrix, respectively, $\kappa\in\mathbb{R}^m$ denotes a positive coefficient vector, ⊙ denotes the Hadamard product, and the operator max(·, ·) is applied element-wise to the diagonal entries. Specifically, a larger interaction force leads to a smaller damping value, thereby improving interaction flexibility during large-range motion execution. In contrast, a smaller interaction force results in a larger damping value, which contributes to more stable interaction during precise motion tasks [25], [50], [53]. Although the joint adaptation of $M_d$ and $B_d$ has been reported to further improve stability performance [15], such an extension is beyond the scope of the present work.

For the NN compensation term, $\varphi_h=M_d\ddot x_d+B_d\dot x_d$ denotes the unknown HMI-related parameter, which is usually difficult to predict in advance. $\hat\varphi_h=\hat W_h^\top S_h(X_h)$ is RBFNN-based compensation, where $\hat W_h$ denotes the estimated weight, and $X_h=[\dot x^\top,F_h^\top]^\top$ denotes the input vector. Thus, it is easy to find that we aim to employ an adaptive NN for estimating the motion uncertainty of the interaction system such that $\hat\varphi_h\to\varphi_h$, and it is defined that

$$\tilde\varphi_h=\varphi_h-\hat\varphi_h=\tilde W_h^\top S_h+\varepsilon_h\tag{9}$$

where $\tilde W_h=W_h^*-\hat W_h$ denotes the weight error, and $\varepsilon_h$ represents the approximation error.

The adaptive law of $\dot{\hat W}_{hi}$ is given by

$$\dot{\hat W}_{hi}=Q_{hi}\left(\dot x_{ci}S_{hi}-\mu_{h1}\hat W_{hi}-\mu_{h2}f_{hi}S_{hi}\right)\tag{10}$$

where $\mu_{h1},\mu_{h2}\in\mathbb{R}^+$ denote positive design parameters, and $f_{hi}$ represents the i-th component of $F_h$.

Theorem 1 below summarizes the stability guarantees for the proposed high-level interaction strategy, and the proof of Theorem 1 can be found in Appendix A.

Theorem 1: For the human-guided robot in pHRI tasks, the neural admittance control strategy, formed by combining the variable damping term (8) and the NN adaptive law (10), can effectively mitigate the negative effect caused by unknown HMI while ensuring the uniform ultimate boundedness of the human-robot coupled system under uncertain conditions.

## C. Low-Level Motion Control

The dynamics of an n-DoF robot can be described as

$$D(q)\ddot q+C(q,\dot q)\dot q+G(q)+J^\top F_h=\tau\tag{11}$$

where $D,C\in\mathbb{R}^{n\times n}$ denote the inertia matrix and Coriolis/centrifugal matrix, respectively, and $G\in\mathbb{R}^n$ denotes the gravity vector. $q,\dot q,\ddot q\in\mathbb{R}^n$ denote the joint angle, velocity, and acceleration, respectively. $J\in\mathbb{R}^{m\times n}$ denotes the Jacobian matrix, m denotes the dimension of the considered Cartesian space, and $\tau\in\mathbb{R}^n$ denotes the control input.

Property 1 [54]: $D(q)$ is symmetric and positive definite.

Property 2 [40]: $\dot D(q)-2C(q,\dot q)$ is a skew-symmetric matrix, that is, the following inequality holds

$$y^\top\left[\dot D(q)-2C(q,\dot q)\right]y=0,\quad y\in\mathbb{R}^n\tag{12}$$

The objective of this section is to design an output constraint control scheme for robotic systems with model uncertainty, such that the trajectory error converges to the given symmetric or asymmetric boundary within a predefined time. To this end, the error is defined as $e=q-q_c$, where $q_c\in\mathbb{R}^n$ denotes the joint reference angle. Since the admittance model generates the desired motion command in the task space, a kinematic mapping is required to convert the task-space command into the joint-space reference used by the low-level controller. The forward kinematics of the robot is described as

$$x=\mathcal H(q)\tag{13}$$

where $x\in\mathbb{R}^m$ is the task-space position of the robot end-effector and $\mathcal H(\cdot)$ denotes the forward kinematic function.

Accordingly, $q_c$ is obtained from $x_c$ via a closed-loop inverse kinematics (CLIK) algorithm [55], expressed as

$$q_c=\mathcal L(x_c)=\int_0^t\left[K_cJ^\top(x_c-\mathcal H(q))\right]dt\tag{14}$$

where $K_c\in\mathbb{R}^{n\times n}$ is a positive-definite gain matrix, and $\mathcal L(\cdot)$ represents the inverse kinematics mapping. It can be observed from (14) that CLIK generates the reference joint angles through closed-loop correction of the task-space error, thereby avoiding explicit computation of the Jacobian inverse and improving the numerical robustness of the algorithm.

For the subsequent formulation of the constraint-oriented controller, the following predefined-time PPF is introduced as

$$\varrho(t)=\begin{cases}\left(\dfrac{T-t}{T}\right)^{\phi+1}(\varrho_0-\varrho_\infty)+\varrho_\infty,&t\in[0,T)\\\varrho_\infty,&t\in[T,\infty)\end{cases}\tag{15}$$

where $\varrho_0\in\mathbb{R}^+$ and $0<\varrho_\infty\ll1$ denote the initial performance bound and the desired steady-state bound, respectively, $T\in\mathbb{R}^+$ is the prescribed convergence time, and $\phi\in\mathbb{R}^+$ is a design parameter. Unlike the conventional PPF [44], [45], typically given by $\varrho(t)=(\varrho_0-\varrho_\infty)\exp(-\phi t)+\varrho_\infty$, whose convergence behavior is inherently restricted by the exponential form, the evolution profile in (15) is user-defined, thereby enabling more flexible shaping of the transient response.

Next, the following error transformation mechanism is designed to achieve uniform management of the system output

$$\eta_i(t)=\mathrm{arctanh}(2\psi_i(t)-1)\tag{16}$$

with

$$\psi_i(t)=\frac{e_i(t)+\varrho_{li}(t)}{\varrho_{ui}(t)+\varrho_{li}(t)}\tag{17}$$

where $\eta_i(t)$ denotes the transformed error, and $\psi_i(t)$ denotes the normalization error. Then, if the boundedness of $\eta_i(t)$ is always guaranteed, $0<\psi_i(t)<1$ can be easily deduced by (16). Combined with the definition of $\psi_i(t)$ described in (17), the following inequalities hold

$$0<\frac{e_i(t)+\varrho_{li}(t)}{\varrho_{ui}(t)+\varrho_{li}(t)}<1\tag{18}$$

$$-\varrho_{li}(t)<e_i(t)<\varrho_{ui}(t)\tag{19}$$

In this way, prescribed-envelope satisfaction is achieved, ensuring that the error e(t) remains within the admissible bounds. Notably, the transformation mechanism in (16) enables the upper and lower bounds of the predefined-time PPF $\varrho(t)$ to be specified independently, thereby providing flexible regulation of transient convergence, overshoot suppression, and steady-state accuracy. Consequently, comprehensive tracking performance can be achieved for the robotic system.

To facilitate the design of the backstepping-based adaptive controller, which requires the term $\dot\eta_i(t)$, we differentiate (16) and (17), yielding

$$\dot\eta_i=\frac{2\dot\psi_i}{1-(2\psi_i-1)^2}\tag{20}$$

$$\dot\psi_i=\frac{\dot e_i}{(\varrho_{ui}+\varrho_{li})}-\frac{e_i(\dot\varrho_{ui}-\dot\varrho_{li})+\dot\varrho_{li}\varrho_{ui}-\varrho_{li}\dot\varrho_{ui}}{(\varrho_{ui}+\varrho_{li})^2}\tag{21}$$

Substituting (21) into (20) gives

$$\dot\eta_i=\varpi_{1i}\dot e_i+\varpi_{2i}\tag{22}$$

where

$$\varpi_{1i}=\frac{2}{\left(1-(2\psi_i-1)^2\right)(\varrho_{ui}+\varrho_{li})}\tag{23}$$

$$\varpi_{2i}=-\frac{2\left(e_i(\dot\varrho_{ui}-\dot\varrho_{li})+\dot\varrho_{li}\varrho_{ui}-\varrho_{li}\dot\varrho_{ui}\right)}{\left(1-(2\psi_i-1)^2\right)(\varrho_{ui}+\varrho_{li})^2}\tag{24}$$

Then, on the basis of the above analysis, the following error system is defined according to (11) and (16)

$$\begin{cases}z_1(t)=\eta(t)\\z_2(t)=\dot q(t)-\alpha(t)\end{cases}\tag{25}$$

where $\alpha\in\mathbb{R}^n$ denotes the virtual control law, designed as

$$\alpha=\dot q_c-\varpi_1^{-1}(k_1z_1-\varpi_2)\tag{26}$$

where $k_1=\mathrm{diag}[k_{11},\cdots,k_{1n}]$ denotes the control gain, $\varpi_1=\mathrm{diag}[\varpi_{1i},\cdots,\varpi_{1n}]$ and $\varpi_2=[\varpi_{2i},\cdots,\varpi_{2n}]^\top$.

Combining (11) and (25) gives

$$D\dot z_2+Cz_2=\tau-J^\top F_h-D\dot\alpha-C\alpha-G\tag{27}$$

Hence, the following Lyapunov function is introduced to ensure the boundedness of error signals $z_1$ and $z_2$

$$\bar V_l=\frac12z_1^\top z_1+\frac12z_2^\top Dz_2\tag{28}$$

Differentiating $\bar V_l$ and invoking (25) yield

$$\dot{\bar V}_l=z_1^\top\dot z_1+z_2^\top D\dot z_2+\frac12z_2^\top\dot Dz_2=z_1^\top(\varpi_1\dot e+\varpi_2)+z_2^\top(D\dot z_2+Cz_2)\tag{29}$$

Substituting (26) and (27) into (29) yields

$$\begin{aligned}\dot{\bar V}_l&=z_1^\top\left(\varpi_1(z_2+\alpha-\dot q_c)+\varpi_2\right)+z_2^\top\left(\tau-J^\top F_h-D\dot\alpha-C\alpha-G\right)\\&=-z_1^\top k_1z_1+z_2^\top\left(\tau-J^\top F_h+\varpi_1z_1+\varphi_l\right)\end{aligned}\tag{30}$$

where $\varphi_l(X_l)=[\varphi_{l1},\cdots,\varphi_{ln}]^\top=-D\dot\alpha-C\alpha-G$ denotes the lumped nonlinear term induced by model uncertainty, which is approximated by an RBFNN as $\varphi_{li}(X_l)=W_{li}^{*\top}S_{li}(X_l)+\varepsilon_{li}$ with $X_l=[q^\top,\dot q^\top,\alpha^\top,\dot\alpha^\top]^\top$.

Based on (30), we design the control input $\tau\in\mathbb{R}^n$ and the model uncertainty compensation $\hat\varphi_l\in\mathbb{R}^n$ as

$$\tau=-k_2z_2-\varpi_1z_1-\hat\varphi_l+J^\top F_h\tag{31}$$

$$\hat\varphi_{li}(X_{li})=\hat W_{li}^\top S_{li}(X_{li})\tag{32}$$

where $k_2=\mathrm{diag}[k_{21},\cdots,k_{2n}]$ denotes the control parameter.

The adaptive law for $\hat W_{li}$ is constructed as

$$\dot{\hat W}_{li}=Q_{li}\left(z_{2i}S_{li}-\mu_l\hat W_{li}\right)\tag{33}$$

where $Q_{li}\in\mathbb{R}^{p\times p}$ represents a positive definite diagonal matrix and $\mu_l\in\mathbb{R}^+$ denotes a positive constant.

By substituting (31)–(32) into (30), it follows that

$$\dot{\bar V}_l=-z_1^\top k_1z_1-z_2^\top k_2z_2+\sum_{i=1}^nz_{2i}\tilde W_{li}^\top S_{li}+z_2^\top\varepsilon_l\tag{34}$$

Theorem 2 below presents the stability conditions of the proposed low-level motion controller, and the proof of Theorem 2 is provided in Appendix B.

Theorem 2: For the robotic system (11) interacting with human operators, the combination of the virtual control law (26), the NN adaptive law (33), and the control input (31) not only effectively compensates for model uncertainty, but also enables the robot to accurately track the human-guided trajectory derived from the high-level interaction strategy, and ensures that the error e converges to the given performance boundary within a predefined time T .

In summary, by integrating the admittance model-based high-level interaction strategy with the performance-constrained low-level motion controller, the robot can rapidly adjust its motion in response to human interaction, thereby alleviating operator workload while maintaining accurate trajectory tracking across diverse pHRI tasks. The overall control architecture is illustrated in Fig. 1.

Fig. 1. Control block diagram of the proposed scheme.

# III. EXPERIMENTS

To evaluate the assistive efficacy of the proposed framework, three experiments are conducted. Specifically, trajectory tracking is first performed as a fundamental validation of the interaction control capability, followed by circle drawing and obstacle avoidance to assess performance in representative physical interaction tasks. The experimental setup is illustrated in Fig. 2, where all algorithms are executed on a host computer equipped with an Intel Core i9-12900H processor featuring a maximum turbo frequency of 5 GHz and 32 GB RAM, running Ubuntu 18.04 with a PREEMPT-RT Linux kernel, while the control loop is implemented at 1000 Hz. Although not involved in the control architecture, the MYO armband is employed as an independent evaluation device to acquire upper-limb sEMG signals from the operator. These physiological measurements provide an objective basis for assessing muscle activation and exertion under different control strategies, with the detailed results presented subsequently.

Fig. 2. Experimental setup. (a) ROKAE robot used in experiments. (b) Circle drawing task. (c) Obstacle avoidance task.

## A. Experimental Results of Trajectory Tracking Task

For validating the position-tracking performance of the proposed controller, a comparative experiment is carried out on the ROKAE robot against the fuzzy PID controller [56] and the constraint controller [45], where the former is adopted as a widely used industrial baseline, and the latter is included as a benchmark for evaluating effectiveness in enforcing error constraints. In this experiment, Joints 1-4 are selected for the sake of analytical simplicity and without loss of generality, since these proximal joints generally undergo more pronounced coupling, inertial, and gravitational effects. The reference trajectory is given by $q_c=[0.3\cos(t),-0.3+0.1\sin(t),-0.3\cos(t),1.57+0.1\sin(t)+0.3\cos(t)]^\top$ rad, with an experimental duration of 40 s. For the proposed method, the control parameters are selected according to the stability conditions and then fine-tuned within the admissible range to balance convergence speed, tracking accuracy, and control effort. Following this criterion, the parameters are set as $k_1$ = diag [6, 8, 6, 5], $k_2$ = diag [56, 62, 56, 55], $\phi=3$, $T=5$, $Q_l$ = diag [1, 1, 1, 1], $\mu_l=1$. The RBFNN is configured with 208 hidden nodes, whose centers are evenly distributed over the compact input domain [−3, 3]×[−3, 3]×[−3, 3]×[−3, 3]×[−3, 3]×[−3, 3]× [−3, 3] × [−3, 3] × [−3, 3] × [−3, 3] × [−3, 3] × [−3, 3] × [−3, 3] × [−3, 3] × [−3, 3] × [−3, 3] and the width is set to 10 to provide sufficient coverage and smooth approximation over the operating region. The controller settings of References [45] and [56] are determined in accordance with the tuning guidelines described in the corresponding studies.

Figs. 3–6 compare the reference and actual joint trajectories of different methods together with their associated position errors. It can be observed that Reference [56] has difficulty in strictly confining the tracking error within the desired bounds. Although Reference [45] can provide reliable error-bounding performance, its steady-state accuracy remains lower. By contrast, the proposed method achieves more satisfactory constraint enforcement while exhibiting better tracking consistency. Furthermore, the asymmetric squeezing characteristic of the PPF effectively suppresses transient overshoot in Joints 1 and 3. For Joint 2, since the initial robot state is consistent with the reference signal, a relatively narrow performance bound can be prescribed, thereby enabling refined local regulation. For Joint 4, where a relatively wide symmetric bound is adopted without explicit overshoot constraints, the designed position controller still exhibits faster convergence and higher tracking accuracy. Overall, these results demonstrate the effectiveness of the proposed method in maintaining prescribed output constraints and improving control flexibility. Fig. 7 illustrates the convergence behavior of the estimated weight $\hat W_l$ for model uncertainty estimation. After stabilization, only small fluctuations are observed, confirming the effectiveness of the RBFNN in dynamic compensation. Furthermore, the average jitter introduced by the NN is 0.1923 ms, as calculated from the deviation between the actual execution time of each control cycle and the desired sampling period, indicating that the developed architecture meets the real-time response requirements for practical implementation. Fig. 8 displays the control input τ of the proposed method. Given the torque limit of 85 Nm for the tested joints, it is not hard to see that the generated drive commands remain strictly within the permissible range throughout the entire process, with no input saturation observed, thus verifying its implementation feasibility. Further, the root mean square error (RMSE) is defined to quantitatively evaluate the steady-state performance of the comparison methods as

$$\mathrm{RMSE}=\sqrt{\frac1{n_s}\sum_{i=1}^{n_s}e_i^2}\tag{35}$$

where $n_s$ denotes the total number of sampling points. As shown in Tab. I, it is evident that the proposed method outperforms Ref erences [45] and [56] across all joints, reducing the steady-state tracking errors by approximately 69.1% and 32.8% on average, respectively. Therefore, the designed scheme provides the robot with robust position control capabilities, satisfies the inner-loop accuracy requirements of the admittance model, and establishes a solid motion control foundation for the pHRI system.

Fig. 3. Position tracking and error of the joint 1.

Fig. 4. Position tracking and error of the joint 2.

Fig. 5. Position tracking and error of the joint 3.

Fig. 6. Position tracking and error of the joint 4.

［图 3–6 可读：各关节 PPF 稳态界约 ±0.02 rad；放大窗中 Ref. [56] 的误差周期性越过该界，Ref. [45] 与 Proposed 留在界内；初始误差约为关节 1 −0.3、关节 2 0、关节 3 +0.3、关节 4 −0.3 rad。］

Fig. 7. Norm of the weights $\hat W_l$ for trajectory tracking task.

Fig. 8. Control input torque τ of proposed method.

［图中可读：Fig. 8 纵轴 −30 至 60 Nm，初始瞬间有约 50 Nm 的尖峰，稳定后各关节力矩约在 ±10 Nm 内。］

TABLE I. QUANTITATIVE COMPARISON BETWEEN THE CONTROLLER IN REFERENCES [45] AND [56] AND THE PROPOSED METHOD (UNIT: RAD)

| | Joint 1 | Joint 2 | Joint 3 | Joint 4 |
|---|---|---|---|---|
| Ref. [56] | 1.3 × 10^−2 | 2.8 × 10^−2 | 1.5 × 10^−2 | 2.3 × 10^−2 |
| Ref. [45] | 6.7 × 10^−3 | 8.9 × 10^−3 | 7.1 × 10^−2 | 1.4 × 10^−2 |
| Proposed | **3.3 × 10^−3** | **7.8 × 10^−3** | **5.1 × 10^−3** | **8.4 × 10^−3** |

## B. Experimental Results of Circle Drawing Task

To examine the performance of the high-level interaction strategy, four algorithms are comparatively evaluated: the classic admittance control (CAC) described in (6), the variable damping-based admittance control [25], the direct HMI estimation-based interaction control [13], and the proposed neural adaptive admittance control. In the interaction task, the human guides the robot to draw a planar circle trajectory $x_d=[-8+8\cos(2\pi t/T_f),50-8\sin(2\pi t/T_f)]^\top$ cm, as shown in Fig. 2(b). The goal of this experiment is to equip the robot with the ability to actively follow unknown human motion, thus enabling natural interaction to reduce the force exerted by humans while ensuring precise position tracking. The control parameters are selected by considering compliant force-responsive behavior and stable online NN adaptation, and are set as $M_d$ = diag [1, 1, 1] kg, $B_0$ = diag [200, 200, 200] Ns/m, κ = diag [25, 25, 25], $Q_h$ = diag [1, 1, 1], $\mu_{h1}=2$, and $\mu_{h2}=20$. The NN consisted of 72 hidden nodes, with centers uniformly distributed over [−2, 2] × [−3, 3] × [−2, 2] × [−3, 3] × [−2, 2] × [−3, 3], and the corresponding width parameter is specified as 10.

Fig. 9 presents the motion trajectories of the robot under different controllers, while Fig. 10 illustrates the interaction force along the X- and Y-axes. It can be observed that CAC exhibits relatively limited adaptability and larger trajectory deviations, which can be mainly attributed to fixed admittance parameters and inadequate consideration of operator-dependent motion variations. The method in [25] improves interaction compliance by modulating the damping coefficient, thereby alleviating the excessive conservativeness of CAC. Nevertheless, since the parameter adjustment is mainly force-responsive rather than intent-aware, this method remains limited in capturing time-varying human motion tendencies. As a result, residual trajectory deviations and interaction forces are still observed during the circle drawing task. Although the method in Reference [13] further enhances the interactive control capability through direct HMI estimation, its intent prediction mechanism relies strongly on force sensing accuracy and is therefore susceptible to measurement noise. Moreover, the highly dynamic characteristics of human intention impose stringent requirements on the real-time responsiveness and robustness of the estimation algorithm. In comparison, by comprehensively taking into account interaction uncertainty compensation and compliant adaptation, the proposed method achieves more accurate trajectory following while reducing required operating forces, thereby demonstrating improved control reliability in pHRI tasks. Fig. 11 illustrates the convergence behavior of NN weights in the high-level strategy, where $\hat W_h$ is dynamically regulated according to variations in robot states and force feedback, thereby enhancing the interaction sensitivity of the human-robot coupled system.

Fig. 9. Motion trajectories of the robot for circle drawing task under different interaction strategies.

Fig. 10. Interaction forces $F_h$ for circle drawing task.

［图中可读：X 向力峰值 CAC 约 3.5 N、Ref. [25] 约 2.5 N、Ref. [13] 约 1.5 N、Proposed 约 1 N；Y 向峰值 CAC 约 4.3 N、Ref. [25] 约 2.3 N、Ref. [13] 约 1.4 N、Proposed 约 1 N。］

Fig. 11. Norm of NN weights $\hat W_h$ for circle drawing task.

## C. Experimental Results of Obstacle Avoidance Task

The second experiment aims to test the superiority of the proposed strategy for a spatial obstacle avoidance task. As shown in Fig. 2(c), the human guides a ROKAE robot from the start point to the end point while avoiding obstacles on the path. Figs. 12 and 13 present the actual trajectories taken by the robot and corresponding interaction forces applied by the operator, respectively. Although all comparison methods are capable of completing the task, the proposed approach consistently produces lower interaction forces during movement. Fig. 14 illustrates the temporal evolution of the NN weights, whose adaptive regulation is aligned with the desired human motion direction, thereby effectively compensating for the uncertainty term in the coupled human-robot system.

Collectively, extensive experimental results demonstrate the capability of the proposed scheme to achieve accurate, compliant, and robust human-robot cooperative task execution.

Fig. 12. Motion trajectories of the robot for obstacle avoidance task under different interaction strategies.

Fig. 13. Interaction forces $F_h$ for obstacle avoidance task.

Fig. 14. Norm of NN weights $\hat W_h$ for obstacle avoidance task.

## D. Overall Results of Multiple Subjects for Circle Drawing and Obstacle Avoidance Tasks

Further, a total of eight healthy subjects, including four males and four females with an age of 30 ± 5 years, are recruited to complete the planar circle drawing and spatial obstacle avoidance tasks. None of them reports any known neuromuscular disorders, and all participants provide informed consent before the experiments. Before formal data collection, each subject is allowed to practice until becoming familiar with the task procedure. For each interaction task, every subject performs six trials per control method. The order of different approaches is randomized for each subject, and the participants are unaware of which control mode is used in each trial. A short rest interval is also provided between consecutive trials to reduce possible fatigue effects.

Tabs. II–III summarize the average $L_2$ norm of position error and interaction force for the planar circle drawing task, and Tab. IV reports the average $L_2$ norm of interaction forces for the spatial obstacle avoidance task. It is evident that, in comparison with CAC and methods in References [13] and [25], the proposed strategy delivers superior overall performance across all subjects. Specifically, it not only improves tracking accuracy but also reduces the force exerted by the operator, thereby exhibiting enhanced interaction compliance and more effective human-robot coordination. To quantitatively evaluate human effort [21], the following metric is defined as

$$J_h=\int_0^{T_f}\left|F_h(t)^\top v(t)\right|dt\tag{36}$$

where v(t) is the synergy velocity of the interaction system. In addition, taking CAC as the baseline, we also utilized the upper limb sEMG signals collected by the MYO armband to assess the assistive efficiency (ASE) [18] of the remaining controllers, which is calculated in the following way

$$\mathrm{ASE}=\frac{\int_0^{T_f}|U_{\mathrm{CAC}}(t)|dt-\int_0^{T_f}|U_i(t)|dt}{\int_0^{T_f}|U_{\mathrm{CAC}}(t)|dt}100\%\tag{37}$$

where U(t) denotes the processed sEMG signal. Specifically, the multi-channel raw sEMG signals are aggregated as

$$U_0(t)=\frac1{N_1}\sum_{i=1}^{N_1}|\mathrm{sEMG}_i(t)|\tag{38}$$

where $N_1=8$ denotes the number of MYO armband channels, $\mathrm{sEMG}_i(t)$ is the raw sEMG signal from the i-th channel, and $U_0(t)$ is the averaged rectified sEMG signal. Subsequently, a moving-average operation [4] is applied, yielding

$$\bar U(t)=\frac1{N_2}\sum_{k=0}^{N_2-1}U_0(t-k)\tag{39}$$

where $N_2\in\mathbb{R}^+$ denotes the window length. Finally, a low-pass filter with a cut-off frequency of 2.5 Hz is applied to $\bar U(t)$ to extract the envelope signal U(t), which is used in the ASE calculation described above.

TABLE II. COMPARISON OF THE AVERAGE $L_2$ NORM FOR POSITION ERROR IN THE CIRCLE DRAWING TASK (UNIT: MM)

| | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|
| CAC | 1.067 | 0.898 | 0.712 | 0.852 | 0.969 | 1.095 | 0.799 | 0.956 |
| Ref. [25] | 0.881 | 0.611 | 0.587 | 0.796 | 0.653 | 0.781 | 0.828 | 0.548 |
| Ref. [13] | 0.613 | 0.362 | 0.422 | 0.502 | 0.486 | 0.659 | 0.672 | 0.343 |
| Proposed | **0.384** | **0.199** | **0.308** | **0.326** | **0.249** | **0.291** | **0.264** | **0.169** |

TABLE III. COMPARISON OF THE AVERAGE $L_2$ NORM FOR INTERACTION FORCE IN THE CIRCLE DRAWING TASK (UNIT: N)

| | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|
| CAC | 2.873 | 3.067 | 2.567 | 3.248 | 2.691 | 2.432 | 3.329 | 3.135 |
| Ref. [25] | 2.142 | 1.812 | 1.678 | 1.591 | 1.926 | 1.854 | 1.721 | 1.594 |
| Ref. [13] | 1.839 | 1.535 | 1.623 | 1.687 | 1.721 | 1.496 | 1.379 | 1.348 |
| Proposed | **0.812** | **0.761** | **1.029** | **0.635** | **0.851** | **0.546** | **0.773** | **0.923** |

TABLE IV. COMPARISON OF THE AVERAGE $L_2$ NORM FOR INTERACTION FORCE IN THE OBSTACLE AVOIDANCE TASK (UNIT: N)

| | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|
| CAC | 2.271 | 2.302 | 2.519 | 3.023 | 2.823 | 2.945 | 2.351 | 2.597 |
| Ref. [25] | 1.684 | 1.587 | 1.438 | 1.798 | 1.832 | 1.726 | 1.342 | 1.848 |
| Ref. [13] | 1.399 | 1.186 | 1.572 | 1.641 | 1.223 | 1.278 | 1.376 | 1.493 |
| Proposed | **0.755** | **0.876** | **0.723** | **0.929** | **0.881** | **0.621** | **0.748** | **0.767** |

Figs. 15 and 16 present the quantitative comparisons of human effort and assistive efficiency under different control strategies, respectively. For the circle drawing task in Fig. 15(a), the mean human effort of the proposed method is approximately 9.2 J, in contrast to about 35.8 J for CAC, 19.4 J for Reference [25], and 15.9 J for Reference [13], corresponding to reductions of approximately 74.3%, 52.6%, and 42.1%, respectively. Similarly, for the obstacle avoidance task in Fig. 15(b), the proposed method yields a mean human effort of approximately 8.2 J, whereas CAC, Reference [13] and [25] require about 24.3 J, 18.4 J, and 15.1 J, respectively, indicating reductions of approximately 66.3%, 55.4%, and 45.7%. Moreover, statistical analysis is performed using a one-way repeated-measures ANOVA followed by Bonferroni-corrected paired comparisons, with significance set at p < 0.05. As indicated by the significance markers in Fig. 15, the proposed method differs significantly from the other controllers, thereby substantiating its superiority in reducing human effort from a statistical perspective. The ASE results in Fig. 16 further support the above findings. Specifically, the proposed method attains average ASE values of approximately 56.3% and 50.1% for the two tasks, respectively, both of which are markedly higher than those of References [13] and [25]. In particular, the corresponding improvements reach about 28.7% and 26.3% over Refrence [25], and 15.2% and 13.9% over Reference [13]. Notably, the ASE values of the proposed method exhibit a more compact distribution across subjects, indicating lower inter-subject variability and greater consistency in assistive performance. Taken together, these results demonstrate that the developed scheme can simultaneously reduce operator burden, improve assistive efficiency, and enhance the maneuverability and coordination capability of the pHRI system.

Fig. 15. Effort of the human operator for (a) circle drawing task and (b) obstacle avoidance task. ‘∗’ indicates a statistically significant difference between the two methods (p < 0.05).

［图中按柱高量得的八名受试者均值（约值，J）——(a) 画圆：CAC 37.5、Ref. [25] 18.9、Ref. [13] 15.6、Proposed 7.4；(b) 避障：CAC 28.8、Ref. [25] 17.9、Ref. [13] 14.7、Proposed 6.8。］

Fig. 16. Assistive efficiency for (a) circle drawing task and (b) obstacle avoidance task.

# IV. CONCLUSION

In this paper, a novel interaction control framework is proposed by integrating output error constraints with adaptive NN approximation to facilitate human operation in diverse pHRI tasks. An adaptive update law is developed based on robot states and interaction forces to effectively compensate for unknown HMI-related dynamics. To ensure robust trajectory tracking, the position controller is constructed based on a predefined-time PPF together with an error transformation mechanism. The uniform ultimate boundedness of the closed-loop system is established through Lyapunov-based analysis. Experimental validation on a ROKAE robot platform demonstrates that the proposed low-level motion controller achieves improved transient and steady-state performance guarantees compared with References [45] and [56], while the high-level interaction strategy exhibits superior interaction compliance and responsiveness relative to References [13] and [25].

The developed scheme also shows potential for extension to human-robot-environment coupled interaction scenarios, where neural adaptive admittance control may support stable robot-environment contact without imposing additional effort on the operator. Nevertheless, substantial variations in environmental geometry, stiffness, and dynamics could challenge the maintenance of desired interaction performance. Consequently, this hypothesis will be examined in our future work.

（附录略）
