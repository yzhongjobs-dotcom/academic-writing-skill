# 2. Preliminaries

## 2.1. System description of redundant robots

The robot system studied in this paper is a n DOF redundant robot manipulator while the workspace of the manipulator is m dimensional with $m<n$. Through the well known forward kinematic equation, the relationship between end-effector velocity and joints velocity can be derived as follows

$$\dot{x}=J(q)\dot{q} \tag{1}$$

where $q\in\mathbb{R}^n$ and $\dot{q}\in\mathbb{R}^n$ denote the joint position and its first order derivative, respectively, $\dot{x}$ denotes the velocity of the end-effector, while $J(q)\in\mathbb{R}^{m\times n}$ denotes the Jacobian matrix of the robot.

For a redundant manipulator, the inverse solution of joint velocity is not unique due to the joint redundancy.

A general inverse solution of (1) can be expressed as follows,

$$\dot{q}=J^{\#}(q)\dot{x}+N\xi \tag{2}$$

where $J^{\#}(q)\in\mathbb{R}^{n\times m}$ is a generalized inverse satisfying $J=JJ^{\#}J$, $N=I-J^{\#}J$, and $\xi\in\mathbb{R}^n$ is an arbitrarily selected vector. Note that there are many kinds of generalized inverse $J^{\#}(q)$, and one choice is the weighted generalized-inverse as below [Ref-17]

$$J^{\#}=W_J^{-1}J^T(JW_J^{-1}J^T)^{-1} \tag{3}$$

with $W_J\in\mathbb{R}^{n\times n}$ being a selected weighting matrix.

Note that the rank of the null space matrix $N$ is $r=n-m$ which means $N$ is not of full rank and this may cause degradation of the control performance [Ref-19]. To deal with this problem, an auxiliary velocity vector $\vartheta$ is introduced by using a joint space decomposition algorithm as follows,

$$\dot{q}_n=N\xi=Z(q)\vartheta \tag{4}$$

where $\dot{q}_n$ is defined in (2), which denotes the null motion, $Z(q)$ is a $n\times r$ matrix, which is of full column rank and chosen to satisfy $J(q)Z(q)=\mathbf{0}$, while $\vartheta\in\mathbb{R}^r$ is a minimal null-space velocity vector [Ref-19].

To obtain the relation between the null-space velocity $\vartheta$ and joint velocity $\dot{q}$, the generalized inverse is employed as below,

$$\vartheta=Z^{\#}(q)\dot{q} \tag{5}$$

where $Z^{\#}\in\mathbb{R}^{r\times n}$ is a weighted generalized inverse matrix of $Z$, which is defined by

$$Z^{\#}=(Z^TW_ZZ)^{-1}Z^TW_Z \tag{6}$$

with $W_Z\in\mathbb{R}^{n\times n}$ being a weighting matrix.

Until now, the inverse kinematics can be represented by combining (2) and (4) as $\dot{q}=J^{\#}(q)\dot{x}+Z(q)\vartheta$. In addition to the kinematics, the robot dynamics can be formulated by using Lagrangian method,

$$M(q)\ddot{q}+C(q,\dot{q})\dot{q}+G(q)+\tau_e=\tau \tag{7}$$

where $M(q)\in\mathbb{R}^{n\times n}$ is the inertia/mass matrix, $C(q,\dot{q})\in\mathbb{R}^{n\times n}$ and $G(q)\in\mathbb{R}^n$ denote Coriolis and centrifugal matrix and gravity term, respectively. $\tau_e\in\mathbb{R}^n$ is external joint torque while $\tau\in\mathbb{R}^n$ is the joint driving torque. Note that in a human-robot interaction scenario, the external torque $\tau_e$ applied on the joint may be caused by two kinds of forces, i.e., an interaction force $f_e\in\mathbb{R}^m$ applied on the end-effector and an interactive contact force $f_i\in\mathbb{R}^m$ applied on the links, which are depicted in Fig. 1. Here, $\tau_e$ can be represented as a net torque as below [Ref-40]

[Fig. 1: A robot interacts with an environment.]

$$\tau_e=J^T(q)f_e+\sum_{i=1}^{k}J_i^T(q)f_i \tag{8}$$

where $f_i$ denotes the $i$th interactive contact force at robot body, and $J_i$ is the manipulator Jacobian matrix associated with $i$th contact force.

## 2.2. Impedance control

Assume that the robot end-effector is contacting with the environment, for example, a vertical bar connecting with a mass-damping-spring model as depicted in Fig. 1,

$$M_e(t)\ddot{x}(t)+C_e(t)\dot{x}(t)+G_e(t)x(t)=f_e(t) \tag{9}$$

where $M_e\in\mathbb{R}^{m\times m}$, $C_e\in\mathbb{R}^{m\times m}$ and $G_e\in\mathbb{R}^m$ are the inertia matrix, damping matrix and stiffness matrix, respectively, the subscript $e$ denotes the 'environment' and $f_e(t)$ is the force applied on the end-effector. Note the above model is often used to describe the environment in interaction scenarios, e.g., an elastic ball [Ref-8] or a human limb in human-robot interactions [Ref-1]. Also, note that the model is unknown in a real implementation and it is only used for analysis.

In order to control the robot to interact with the environment, a Cartesian impedance control model is considered as follows

$$M_d(\ddot{x}_d-\ddot{x}_r)+C_d(q,\dot{q})(\dot{x}_d-\dot{x}_r)+G_d(q)(x_d-x_r)=f_e(t) \tag{10}$$

where $M_d\in\mathbb{R}^{m\times m}$ is a selected inertia matrix, $C_d\in\mathbb{R}^{m\times m}$ is a selected damping matrix and $G_d\in\mathbb{R}^m$ is a selected stiffness matrix, $x_d\in\mathbb{R}^m$ is the desired end-effector trajectory, while $\dot{x}_d\in\mathbb{R}^m$ and $\ddot{x}_d\in\mathbb{R}^m$ are the desired velocity and acceleration, respectively. $x_r\in\mathbb{R}^m$ is a reference trajectory in Cartesian Space, $\dot{x}_r\in\mathbb{R}^m$ and $\ddot{x}_r\in\mathbb{R}^m$ are the first and second order derivatives of $x_r$, respectively.

Generally, if the environmental parameters are known accurately, we can obtain the reference trajectory $x_r$ directly from the impedance model (10). However, it is extremely hard to acquire an accurate environmental model in some practical scenarios, e.g., human limbs. Without suitable parameters, the reference trajectory $x_r$ can not be generated appropriately, so the interaction with the unknown environment may fail. In this regard, a learning mechanism is necessary to find the robot's impedance parameters $M_d(t)$, $C_d(t)$ and $G_d(t)$ for obtaining desired interaction performance.

## 2.3. Impedance learning scheme

**Lemma 1.** *Let us consider a linear time-varying system as below [Ref-41]*

$$\begin{aligned}\dot{\zeta}(t)&=\mathcal{A}(t)\zeta(t)+\mathcal{B}(t)u(t)\\ r(t)&=\mathcal{C}(t)\zeta(t)\end{aligned} \tag{11}$$

*where $\zeta(t)$ is a state space vector, $u(t)$ is the input of the system, $\mathcal{A}(t)$, $\mathcal{B}(t)$ and $\mathcal{C}(t)$ are time-varying parametric matrices. The control input is chosen to update iteratively as*

$$u^k(t)=u^{k-1}(t)+\boldsymbol{\lambda}[\dot{r}_d(t)-\dot{r}^k(t)] \tag{12}$$

*where $k$ denotes the iteration step, $r_d(t)$ is the desired output and $\boldsymbol{\lambda}\in\mathbb{R}$ is a parameter satisfying $||I-\lambda\mathcal{B}(t)\mathcal{C}(t)||_\infty<1$, with $I$ being an identity matrix of a proper dimension.*

*If the initial condition is chosen to $r^k(0)=r_d(0)$ with $\det|\mathcal{C}(t)\mathcal{B}(t)|\neq 0$, then we can conclude from [Ref-41] that the system (11) is convergent with $r^k(t)\to r_d(t)$ uniformly in the period $t\in[0,t_f]$ with $k\to\infty$, where $t_f$ is the iteration period.*

To employ the above betterment scheme to learn the impedance parameters, a cost function $\aleph\in\mathbb{R}$ is designed to evaluate the performance of the impedance control. An example of the cost function can be selected as a combination of position tracking errors and interaction forces to regulate the interaction performance.

To make the environmental dynamics (9) be coherent with the linear system form in (11), the environment model (9) can be rewritten as below

$$\begin{aligned}\begin{bmatrix}\dot{\delta}_1\\ \dot{\delta}_2\\ \dot{\delta}_3\end{bmatrix}=&\begin{bmatrix}0 & I & 0\\ -M_e^{-1}(t)G_e(t) & -M_e^{-1}(t)C_e(t) & 0\\ 0 & 0 & 0\end{bmatrix}\\ &\times\begin{bmatrix}\delta_1\\ \delta_2\\ \delta_3\end{bmatrix}+\begin{bmatrix}0\\ -M_e^{-1}\\ I\end{bmatrix}f_e(t)\end{aligned} \tag{13}$$

where $\delta_1(t)=x(t)$, $\delta_2(t)=\dot{x}(t)$ and $\delta_3(t)=\int_0^t f_e(r)dr$. More compactly, the above equation can be rewritten as

$$\begin{aligned}\dot{\zeta}(t)&=\mathcal{A}\zeta(t)+\mathcal{B}f_e(t)\\ r(t)&=\mathcal{C}(t)\zeta(t)\end{aligned} \tag{14}$$

where $\zeta=\begin{bmatrix}\delta_1\\ \delta_2\\ \delta_3\end{bmatrix}$, $\mathcal{B}=\begin{bmatrix}0\\ -M_e^{-1}\\ I\end{bmatrix}$ and $\mathcal{A}=\begin{bmatrix}0 & I & 0\\ -M_e^{-1}(t)G_e(t) & -M_e^{-1}(t)C_e(t) & 0\\ 0 & 0 & 0\end{bmatrix}$. $\mathcal{C}$ is a mapping matrix, which is designed according the requirement of the task.

According to (12), the desired interaction force $f_e(t)$ in (14) should be updated by

$$f_e^k(t)=f_e^{k-1}(t)-\lambda(\dot{r}^k(t)-\dot{r}_d(t)) \tag{15}$$

where $\lambda$ is the gain parameter defined in (12), which guarantees $\dot{r}^k(t)\to\dot{r}_d(t)$ when $k\to\infty$. In this way, the error between $r^k(t)$ and $r_d(t)$ can be reduced by iteratively updating $f_e$ in terms of Lemma 1. And it can further converge to zero if $r^k(0)$ equal to $r_d(0)$.

To achieve this objective, here we design a cost function $\boldsymbol{\theta}=||r(t)-r_d(t)||_2\in\mathbb{R}$, where $||\cdot||_2$ is the 2-norm. Then the iterative law can be designed as

$$f_e^k(t)=f_e^{k-1}(t)-\alpha(\partial\boldsymbol{\theta}^k(t)/\partial f_e^k(t))^T \tag{16}$$

where $\alpha\in\mathbb{R}$ is a selected learning rate. Comparing with (15) and (16), we have

$$\alpha(\partial\boldsymbol{\theta}^k(t)/\partial f_e^k(t))^T=\lambda(\dot{r}^k(t)-\dot{r}_d(t)) \tag{17}$$

This equation gives the relationship between the designed cost function $\boldsymbol{\theta}$ and the output error of $\dot{r}^k$. Also, the partial derivative of (10) with respect to $f_e$ yields

$$\frac{\partial f_e^k(t)^T}{\partial C_d^k(t)}=\dot{e}_x^k,\quad \frac{\partial f_e^k(t)^T}{\partial G_d^k(t)}=e_x^k \tag{18}$$

where $e_x=x_d-x_r$.

Based on the above two equations, here we can design the learning law of the impedance parameters as follows

$$\begin{aligned}
C_d^k&=C_d^{k-1}(t)-\alpha_C'\left(\frac{\partial\boldsymbol{\theta}^k(t)}{\partial C_d^k(t)}\right)^T\\
&=C_d^{k-1}(t)-\alpha_C'\left(\frac{\partial f^k(t)}{\partial C_d^k(t)}\right)^T\left(\frac{\partial\boldsymbol{\theta}^k(t)}{\partial f^k(t)}\right)^T\\
&=C_d^{k-1}(t)-\alpha_C\dot{e}_x^k(\dot{r}^k(t)-\dot{r}_d(t))\\
G_d^k&=G_d^{k-1}(t)-\alpha_G'\left(\frac{\partial\boldsymbol{\theta}^k(t)}{\partial G_d^k(t)}\right)^T\\
&=G_d^{k-1}(t)-\alpha_G'\left(\frac{\partial f^k(t)}{\partial G_d^k(t)}\right)^T\left(\frac{\partial\boldsymbol{\theta}^k(t)}{\partial f^k(t)}\right)^T\\
&=G_d^{k-1}(t)-\alpha_G e_x^k(\dot{r}^k(t)-\dot{r}_d(t))
\end{aligned} \tag{19}$$

where $\alpha_C=\lambda\alpha_C'/\alpha\in\mathbb{R}$, $\alpha_G=\lambda\alpha_G'/\alpha\in\mathbb{R}$, with $\alpha_C'$ and $\alpha_G'$ being the designed learning rates.

**Remark 1.** The adaptation of impedance parameters in (19) is designed to iteratively adjust the interaction force towards a direction that the cost function $\boldsymbol{\theta}$ can be gradually reduced. Note that in this paper, we only update the parameters $C_d$ and $G_d$, while $M_d$ is chosen as the apparent inertia since an arbitrary $M_d$ may lead to instability of the system.

**Remark 2.** The designed cost function $\boldsymbol{\theta}=||r(t)-r_d(t)||_2$ plays a role to keep the balance between $f_e$ and $e_x$ by updating the impedance parameters. For instance, if we select the cost function as $\boldsymbol{\theta}=||ae_x-b\int_0^t e_f(s)ds||_2$, $e_f=f_e-f_d$ with $f_d$ being the desired interaction force, while $a$ and $b$ are positive constants, the adaptation is to find a balance between $e_x$ and $\int_0^t e_f(s)ds$ and to make $\boldsymbol{\theta}$ as small as possible. In this respect, the learning algorithm is to provide a stable adaptation of the reference trajectory, to make the interaction force become smaller. However, if the robot end-effector is in contact with an environment surface, there will be always a counterforce applied on the robot, thus the interactive force may not converge to zero.

# 3. Control design for the redundant robot

## 3.1. Control objective

Through the impedance learning in the last section, a group of impedance parameters $M_d$, $C_d$ and $G_d$ can be obtained and the reference trajectory $x_r$, $\dot{x}_r$ and $\ddot{x}_r$ can be calculated from the impedance model (10).

Note that for a redundant robot, the inverse solution of joint velocity is not unique since the DOF of the task space is less than the DOF of joints. In other words, we have multiple solutions of the joint velocity. In this paper, we develop a multi-hierarchy robot motion controller by employing the null space projection. The control framework of the proposed controller is illustrated in Fig. 2. There are mainly two components of the controller, i.e., an outer loop impedance learning controller which responses for learning appropriate impedance parameters, and an inner loop robot motion controller which is able to control the robot with multi-priority tasks. Specifically, the objectives of the robot motion control are twofold:

[Fig. 2: Control block of the overall system.]

(i) Design a first-priority controller to track a predefined trajectory $x_r$ in the task space with learned impedance parameters, such that desired impedance behaviours of the end-effector could be achieved.

(ii) Design a second-priority controller in the null space of the main task to provide compliant joint motion under interactive contact force.

## 3.2. Extended velocity and decoupled dynamics

From Eqs. (2) and (4), the joints' motion is composed of two components, corresponding to the task space velocity and the null space velocity. For ease of the system analysis, an extended velocity vector $\dot{x}_e$ is introduced by including both the task velocity and null space velocity as

$$\dot{x}_e=\begin{bmatrix}\dot{x}\\ \vartheta\end{bmatrix}=J_e\dot{q}=\begin{bmatrix}J(q)\\ Z^{\#}(q)\end{bmatrix}\dot{q} \tag{20}$$

where $J_e(q)=\begin{bmatrix}J(q)\\ Z^{\#}(q)\end{bmatrix}$. Let $J_e^{\#}(q)$ be the generalized inverse of $J_e(q)$ with $J_e^{\#T}(q)=\begin{bmatrix}J^{\#T}(q)\\ Z^T(q)\end{bmatrix}$. It is trivial to have $J_e^{\#}(q)J_e=I$ and $J_eJ_e^{\#}(q)J_e=J_e$.

From the Eq. (20), the mapping between $\dot{x}_e$ and $\dot{q}$ is obtained. The time derivative of (20) yields $\ddot{x}_e=J_e\ddot{q}+\dot{J}_e\dot{q}$. Then, we can decouple the dynamics of the robot (7) into two subsystems, i.e., the task space dynamics and the null space dynamics.

Premultiplying $J_e^{\#T}$ on both sides of (7), and taking $\dot{q}=J^{\#}\dot{x}+Z(q)\vartheta$ into consideration, we can reformulate the system as below

$$\begin{aligned}J_e^{\#T}\tau=&\;\Xi_e(q)\ddot{x}_e+\eta_e(q,\dot{q})\dot{x}_e+J_e^{\#T}G(q)\\ &+J_e^{\#T}\tau_e\end{aligned} \tag{21}$$

where

$$\begin{aligned}\Xi_e&=J_e^{\#T}MJ_e^{\#}=\begin{bmatrix}J^{\#T}MJ^{\#} & J^{\#T}MZ\\ ZMJ^{\#} & Z^TMZ\end{bmatrix}\\ \eta_e&=\begin{bmatrix}\eta_{11} & \eta_{12}\\ \eta_{21} & \eta_{22}\end{bmatrix}\end{aligned} \tag{22}$$

with

$$\begin{aligned}
\eta_{11}(q,\dot{q})&=(J^{\#T}C(q,\dot{q})-J^{\#T}MJ^{\#}\dot{J})J^{\#}\\
\eta_{12}(q,\dot{q})&=(J^{\#T}C(q,\dot{q})-J^{\#T}MJ^{\#}\dot{J})Z\\
\eta_{21}(q,\dot{q})&=(Z^TC(q,\dot{q})-Z^TMZ\dot{Z}^{\#})Z\\
\eta_{22}(q,\dot{q})&=(Z^TC(q,\dot{q})-Z^TMZ\dot{Z}^{\#})J^{\#}
\end{aligned}$$

Note that in (22), the matrix $\Xi_e$ is not diagonal, thus the off-diagonal terms are coupled. To control the motion of the task space and null space independently, we need to properly address these terms. Inspired by the work in [Ref-18], an inertia-weighted generalized inverse is introduced by selecting $W_J=W_Z=M$ in (3) and (5), such that

$$\begin{cases}J^{\#}=M^{-1}J^T(JM^{-1}J^T)^{-1}\\ Z^{\#}=(Z^TMZ)^{-1}Z^TM\end{cases} \tag{23}$$

Note $J(q)Z(q)=0$ according to (4), then we have $J^{\#T}MZ=ZMJ^{\#}=0$. Thus, $\Xi_e$ becomes

$$\Xi_e=\begin{bmatrix}J^{\#T}MJ^{\#} & 0\\ 0 & Z^TMZ\end{bmatrix} \tag{24}$$

From (24) we can see that $\Xi_e$ is a block diagonal matrix. Thus the dynamics of task space motion and null motion are decoupled in the acceleration level. Then controllers for the two subsystems can be designed individually.

Let us define $\Xi_x=J_e^{\#T}MJ_e^{\#}=(JM^{-1}J^T)^{-1}$ and $\Xi_\vartheta=Z^TMZ$, then the force control terms can be rewritten as bellow,

$$\begin{cases}F_x=\Xi_x\ddot{x}_c+\eta_x+g_x(q)+J^{\#T}\tau_e\\ F_\vartheta=\Xi_\vartheta\dot{\vartheta}_c+\eta_\vartheta+g_\vartheta(q)\end{cases} \tag{25}$$

where $F_x$ denotes the task space control force, $F_\vartheta$ denotes the null space control force with $\begin{bmatrix}F_x\\ F_\vartheta\end{bmatrix}=J_e^{\#T}\tau=\begin{bmatrix}J^{\#T}\\ Z^T\end{bmatrix}\tau$, $\ddot{x}_c$, $\dot{\vartheta}_c$ are commanded acceleration trajectories which will be designed later, $\eta_x=\eta_{11}\dot{x}+\eta_{12}Z^{\#}\dot{q}$, $\eta_\vartheta=\eta_{21}\dot{x}+\eta_{22}Z^{\#}\dot{q}$, $g_x(q)=J^{\#T}G(q)$, $g_\vartheta(q)=Z^TG(q)$.

## 3.3. Controller design for the task space motion

As discussed above, the control goal of the task space motion is to follow a predefined trajectory. Prior to the controller design, error signals are designed as below

$$e=x-x_r \tag{26}$$

$$z=\dot{x}-\dot{x}_s \tag{27}$$

where $\dot{x}_s=\dot{x}_r+K_ae$ with $K_a$ being a positive definite matrix.

The acceleration command $x_c$ is defined as below,

$$\ddot{x}_c=\ddot{x}_s-\Xi_x^{-1}(K_p+\eta_x)z \tag{28}$$

where $K_p$ is a positive definite matrix. Here, $\eta_x$ is introduced to deal with the Coriolis and centrifugal force of the task space.

Substituting (28) into (25), we have the following task space control law

$$F_x=\Xi_x(\ddot{x}_s-\Xi_x^{-1}(K_p+\eta_x)z)+\eta_x+g_x(q)+J^{\#T}\tau_e \tag{29}$$

However, $\tau_e$ may not be available due to the lack of the sensors, which will resulted in the degradation of the control performance. To compensate for the external disturbances and improve the tracking performance, an adaptive disturbance observer $\hat{\tau}_e$ is developed to replace $\tau_e$ in (29). Moreover, the adaptation law is designed as below [Ref-42],

$$\dot{\hat{\tau}}_e=\Gamma^{-1}J^{\#}z \tag{30}$$

where $\Gamma$ is a designed positive definite matrix.

**Remark 3.** Note that the task space tracking errors caused by the interaction forces can also be eliminated by choosing a high gain controller, but this may often lead to oscillation phenomenon. Through estimation of the disturbance, the adaptive disturbance observer can be a more effective method to reduce the tracking errors.

Combining (21) and (29), we can obtain the error dynamics in the task space as below

$$\Xi_x\dot{z}=-(K_p+\eta_x)z+J^{\#T}\tilde{\tau}_e \tag{31}$$

where $\tilde{\tau}_e=\tau_e-\hat{\tau}_e$.

## 3.4. Controller design for the null space motion

In order to accomplish the second control objective, namely, to guarantee a compliant joint motion without affecting the main task when interactive contact forces are acted on the robot, the null space acceleration command is chosen as below

$$\dot{\vartheta}_c=\dot{\vartheta}_d+\Xi_\vartheta^{-1}((K_v+\eta_\vartheta)\tilde{\vartheta}+Z^TK_\phi\tilde{q}) \tag{32}$$

where $\vartheta_d\in\mathbb{R}^r$ is the desired null motion, $\tilde{\vartheta}=\vartheta-\vartheta_d$, $K_v\in\mathbb{R}^{r\times r}$ and $K_\phi\in\mathbb{R}^{n\times n}$ are selected gain matrices, and $\eta_\vartheta$ is designed to deal with the Coriolis and centrifugal torque in the null space.

Substituting (32) into (25), we have

$$\begin{aligned}F_\vartheta&=\Xi_\vartheta(\dot{\vartheta}_d+\Xi_\vartheta^{-1}((K_v+\eta_\vartheta)\tilde{\vartheta}+Z^TK_\phi\tilde{q}))+\eta_\vartheta+g_\vartheta(q)\\ &=\Xi_\vartheta\dot{\vartheta}_d+(K_v+\eta_\vartheta)\tilde{\vartheta}+Z^TK_\phi\tilde{q}+\eta_\vartheta+g_\vartheta(q)\end{aligned} \tag{33}$$

Then the closed-loop dynamics of the robot can be derived based on (21) and (33) as

$$\Xi_\vartheta\dot{\tilde{\vartheta}}+(K_v+\eta_\vartheta)\tilde{\vartheta}+Z^TK_\phi\tilde{q}=Z^T\tau_e \tag{34}$$

We can see from (34) that, although $\Xi_\vartheta$ and $\eta_\vartheta$ are reserved by the robot dynamics, the impedance behaviour of the null space motion can be preserved by selecting proper $K_v$ and $K_\phi$. Note that the external force $\tau_e$ in (8) is composed by two parts, i.e., $\tau_{e1}=J^T(q)f_e$ and $\tau_{e2}=\sum_{i=1}^{k}J_i^T(q)f_i$. By multiplying $Z^T(q)$ on both sides of $\tau_{e1}$ and considering $JZ=0$, we can obtain $Z^T(q)\tau_{e1}=Z^T(q)J^T(q)f_e=0$. This implies that the force applied in the main task space will not transfer to the null space.

**Remark 4.** To achieve an appropriate null space motion, the desired null space velocity should be specified. A possible choice is to set the desired null space velocity as zero to allow the robot to maintain the initial configuration. More commonly null space motions can be obtained using an optimization method with specified performance criterion, such as maximized manipulatability or minimized joint effort [Ref-43].

Combining the control commands in (31) and (33) with the definitions of $F_x$ and $F_\vartheta$ in (25), we can rewrite the control torque as

$$\tau=\tau_t+\tau_n \tag{35}$$

with

$$\begin{aligned}\tau_t&=J^T\Big(\Xi_x(\ddot{x}_s-\Xi_x^{-1}(K_p+\eta_x)z)+\eta_x+g_x(q)+J^{\#T}\hat{\tau}_e\Big)\\ \tau_n&=Z^{\#T}\Big(\Xi_\vartheta\dot{\vartheta}_d+(K_v+\eta_\vartheta)\tilde{\vartheta}+Z^TK_\phi\tilde{q}+\eta_\vartheta+g_\vartheta(q)\Big)\end{aligned} \tag{36}$$

From the above analysis, we can see that the control torque consists of two parts, which are responsible for controlling the task space motion and the null space motion. The control block of the overall system is depicted as shown in Fig. 2.

## 3.5. Stability analysis

To prove the stability of the hierarchical control framework, a conditional stability analysis was performed in previous studies [Ref-43,Ref-44]. In this section, the stability proof is performed based on the conditional stability and the following theorem is presented.

**Theorem 1.** *Given a redundant robot with the dynamics described in (7) and under an assumption of constant (or slowly time-varying) unknown external torque, the control laws proposed in (29), (33) and (35), and the adaptive law in (30) can guarantee the tracking control of the desired task space trajectory $x_r$ under the interaction forces, while providing a complaint behaviour of null motion in joint space when interactive contact forces are acted on the robot body.*

[Proof omitted]

**Remark 5.** With the above stability analysis, it is possible to prove asymptotic convergence to zero of the task-space error and the force estimation error. However, this requires the external torque applied on robot body to be a slowly time-varying vector, which may be not easy to achieve in a real experimental environment condition. Nevertheless, the stable tracking performance can still be guaranteed in a smaller neighbourhood around zero of the tracking errors as long as the external force $\tau_e$ is bounded [Ref-46].
