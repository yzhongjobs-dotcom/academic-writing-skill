# II. PRELIMINARIES

To formulate the robot controller, it is important to understand the dynamics of the robot as well as those of the environment. A general second-order model for the motion of a serial robotic manipulator with $n_c (\le 6)$ degrees of freedom (DOF) in the Cartesian space can be described as,

$$\boldsymbol{\Lambda}(\boldsymbol{X})\ddot{\boldsymbol{X}} + \boldsymbol{C}\big(\boldsymbol{X}, \dot{\boldsymbol{X}}\big)\dot{\boldsymbol{X}} + \boldsymbol{g}(\boldsymbol{X}) = \boldsymbol{F}_e + \boldsymbol{F}_m \tag{1}$$

where $\boldsymbol{X} \in \mathbb{R}^{n_c}$ is the Cartesian position of the end-effector, $\boldsymbol{\Lambda}(\boldsymbol{X}) \in \mathbb{R}^{n_c\times n_c}$ is the inertia matrix, $\boldsymbol{C}(\boldsymbol{X}, \dot{\boldsymbol{X}}) \in \mathbb{R}^{n_c\times n_c}$ is the Coriolis and centrifugal matrix, $\boldsymbol{g}(\boldsymbol{X}) \in \mathbb{R}^{n_c}$ is the gravity vector, $\boldsymbol{F}_e \in \mathbb{R}^{n_c}$ is the external force acting on the robot, and $\boldsymbol{F}_m \in \mathbb{R}^{n_c}$ is the force acting on the robot due to the motor torques of the joints which is defined as $\boldsymbol{J}^{-T}\boldsymbol{u}$; $\boldsymbol{J} \in \mathbb{R}^{n_j\times n_c}$ is the Jacobian matrix of the robot and $\boldsymbol{u} \in \mathbb{R}^{n_j}$ is the torque input vector by motors of the joints where $n_j$ is the DOF of the robot in the joint space.

In this scenario, we assume that the robot only interacts with the environment. Therefore, the external force $\boldsymbol{F}_e$ can be considered as the contact force from the environment. We assume that this force is measured by a six-axis force/torque sensor attached to the end-effector and that the environment is continuous, which can be linearly or non-linearly elastic.

# III. PROPOSED VARIABLE IMPEDANCE CONTROLLER

To ensure safety and maintain compliance, we propose a variable impedance controller to control the robot in the $\mathcal{Z}$ direction in the world coordinate frame as,

$$\begin{aligned}\boldsymbol{F}_m = {}& \boldsymbol{\Lambda}(\boldsymbol{X})\ddot{\boldsymbol{X}} + \boldsymbol{C}\big(\boldsymbol{X}, \dot{\boldsymbol{X}}\big)\dot{\boldsymbol{X}} + \boldsymbol{g}(\boldsymbol{X}) \\ & - \boldsymbol{M}\ddot{\boldsymbol{e}} - \boldsymbol{D}\big(\dot{\boldsymbol{F}}_e\big)\boldsymbol{e} - \boldsymbol{K}(\boldsymbol{F}_e)\dot{\boldsymbol{e}} - \boldsymbol{F}_d\end{aligned} \tag{2}$$

where the inertia matrix $\boldsymbol{M} \in \mathbb{R}^{n_c\times n_c}$, damping matrix $\boldsymbol{D}(\dot{\boldsymbol{F}}_e) \in \mathbb{R}^{n_c\times n_c}$, and stiffness matrix $\boldsymbol{K}(\boldsymbol{F}_e) \in \mathbb{R}^{n_c\times n_c}$ are diagonal and positive definite. Here $\boldsymbol{e} \in \mathbb{R}^{n_c}$ represents $\boldsymbol{X} - \boldsymbol{X}_r$ where $\boldsymbol{X}_r \in \mathbb{R}^{n_c}$ is a reference trajectory. $\boldsymbol{F}_d$ is the target desired force of the end-effector contact. For the purpose of this letter, we assume that the motion in the $\mathcal{XY}$ plane is carried out via position control in a pre-defined path. Therefore, from this point onwards, we will discuss the application of FVIC in the $\mathcal{Z}$-direction. Assuming that $\mathcal{Z}$-direction components of $\boldsymbol{M}, \boldsymbol{D}, \boldsymbol{K}, \boldsymbol{F}_e, \boldsymbol{F}_d$ and $\boldsymbol{e}$ are $M, D, K, F, F_d$, and $e$, respectively, from (1) and (2), we obtain the following closed loop dynamics for the $\mathcal{Z}$-direction.

$$M\ddot{e} + D\dot{e} + Ke = \tilde{F} \tag{3}$$

Here, $\tilde{F} = F - F_d$, $e = z - z_r$ where $z$ and $z_r$ are actual and reference positions in $\mathcal{Z}$ direction, $M$ is a positive constant, and $D$ and $K$ are functions of $\dot{F}(t)$ and $F(t)$, respectively.

## A. Stiffness Update

As the primary objective of this proposed method is to maintain safe interaction in uncertainty, we require the robot to exhibit high compliance at high contact forces and high accuracy at low contact forces. Therefore, we design the stiffness variation of the robot using the following sigmoid function, which varies $K(F)$ as a negative saturation function between $K_U$ and $K_L$, where $K_U > K_L > 0$.

$$K\big(F(t)\big) = \begin{cases} K_U - \dfrac{K_U - K_L}{1 + \exp\big(-\mu\big(F(t) - \lambda\big)\big)}, & \text{if } \dot{K}(F(t)) \le \dfrac{2D_L\dot{e}^2}{e^2} \\ K\big(F(t - t_s)\big), & \text{otherwise} \end{cases} \tag{4}$$

Here, $\mu$ and $\lambda$ are positive constants that are selected based on the required stiffness change rate and the desired force. $D_L$ is a positive constant that will determine the lower limit of the damping parameter as defined in Section III-B and $t_s$ is the sampling time. This stiffness parameter variation is visually represented in Fig. 1 (a). For FVIC, the exact equation of the saturation function is insignificant as long as the saturation function is linear in the transition region.

[Fig. 1: Proposed impedance parameter variation according to the contact force: (a) stiffness, (b) damping. $K_U$ and $K_L$ are upper and lower limits of the saturation function defining stiffness, respectively. $D_L$ represents the minimum value of the damping parameter that is required to achieve accurate position tracking under the maximum stiffness value ($K_U$).]

## B. Damping Update

Reducing the stiffness when the contact forces are high can induce oscillations in the contact dynamics. In such cases, inducing overdamping conditions can help stabilize such oscillations. To react to high oscillation situations, the damping parameter $D$ is defined based on the rate of change of force as follows.

$$D\big(\dot{F}(t)\big) = D_L + \beta\dot{F}^2(t) \tag{5}$$

Here, $D_L$ and $\beta$ are positive constants where $D_L$ is the lower limit of the damping parameter. The resulting variation of the damping parameter is presented in Fig. 1 (b). This is different compared to the available damping adaptation methods (e.g., [Ref-16]) in that we use this strictly for maintaining stable in-contact motion by increasing the damping coefficient during high force variations.

## C. Stability Analysis

The stability of the proposed system is ensured by the following theorem.

**Theorem 1:** A robot-environment interaction in which the robot's closed-loop dynamics are defined as (3), and its stiffness and damping parameters are defined as (4) and (5), respectively (including the hard constraint of (4)), is passive with respect to the input-output pair $\langle\tilde{F}, e\rangle$.

[Proof omitted]
