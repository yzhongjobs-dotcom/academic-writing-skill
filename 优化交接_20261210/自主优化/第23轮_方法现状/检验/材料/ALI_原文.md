# II. Dynamic Model

The subsequent development is motivated by the academic problem illustrated in Fig. 1 [Fig. 1: MSR system is an academic example of an impact between two dynamic systems.]. The dynamic model for the two-link revolute robot depicted in Fig. 1 can be expressed in the joint space as follows:

$$M(q)\ddot{q} + C(q,\dot{q})\dot{q} + h(q) = \tau \tag{1}$$

where $q(t),\dot{q}(t),\ddot{q}(t) \in \mathbb{R}^2$ represent the angular position, the velocity, and the acceleration of the robot links, respectively, $M(q) \in \mathbb{R}^{2\times2}$ represents the uncertain inertia matrix, $C(q,\dot{q}) \in \mathbb{R}^{2\times2}$ represents the uncertain centripetal Coriolis effects, $h(q) \triangleq [h_1(q), h_2(q)]^T \in \mathbb{R}^2$ represents uncertain conservative forces (e.g., gravity), and $\tau(t) \in \mathbb{R}^2$ represents the torque control inputs. The Euclidean position of the endpoint of the second robot link is denoted by $x_r(t) \triangleq [x_{r1}(t), x_{r2}(t)]^T \in \mathbb{R}^2$, which can be related to the joint space through the following kinematic relationship:

$$\dot{x}_r = J(q)\dot{q} \tag{2}$$

where $J(q) \in \mathbb{R}^{2\times2}$ denotes the manipulator Jacobian. The unforced dynamics of the mass–spring system in Fig. 1 is given by

$$m\ddot{x}_m + k_s(x_m - x_0) = 0 \tag{3}$$

where $x_m(t),\dot{x}_m(t),\ddot{x}_m(t) \in \mathbb{R}$ represent the displacement, the velocity, and the acceleration of the unknown mass $m \in \mathbb{R}$, $x_0 \in \mathbb{R}$ represents the initial undisturbed position of the mass, and $k_s \in \mathbb{R}$ represents the unknown stiffness of the spring.

*Assumption 1:* We assume that $x_{r1}(t)$ and $x_m(t)$ can be bounded as follows:

$$\zeta_{x_r} \le x_{r1}(t) \quad x_m(t) \le \zeta_{x_m} \tag{4}$$

where $\zeta_{x_r} \in \mathbb{R}$ is a known constant that is determined by the minimum coordinate of the robot along the $X_1$-axis, and $\zeta_{x_m} \in \mathbb{R}$ is a known positive constant. The lower bound assumption for $x_{r1}(t)$ is based on the geometry of the robot, and the upper bound assumption for $x_m(t)$ is based on the physical fact that the mass is attached by the spring to some object, and the mass will not be able to move past that object.

In the following, the contact model is considered as an elastic contact with finite stiffness. An impact between the second link of the robot and the spring–mass system occurs when $x_{r1}(t) \ge x_m(t)$. The impact will yield equal and opposite force reactions between the robot and the mass–spring system. Specifically, the impact force acting on the mass, represented by $F_m(x_r,x_m) \in \mathbb{R}$, is assumed to have the following form [Ref-18], [Ref-36]:

$$F_m = K_I\Lambda(x_{r1} - x_m) \tag{5}$$

where $K_I \in \mathbb{R}$ represents an unknown positive stiffness constant, and $\Lambda(x_r,x_m) \in \mathbb{R}$ is defined as

$$\Lambda = \begin{cases} 1 & x_{r1} \ge x_m \\ 0 & x_{r1} < x_m. \end{cases} \tag{6}$$

The impact force acting on the robot links produces a torque, denoted by $\tau_d(x_r,x_m,q) \in \mathbb{R}^2$, as follows:

$$\tau_d = K_I\Lambda(x_{r1} - x_m)\begin{bmatrix} l_1\sin(q_1) + l_2\sin(q_2 + q_1) \\ l_2\sin(q_2 + q_1) \end{bmatrix} \tag{7}$$

where $l_1,l_2 \in \mathbb{R}$ denote the robot link lengths. Based on (1), (3), and (5)–(7), the dynamic model for the MSR system can be expressed as follows:

$$\begin{aligned}
M(q)\ddot{q} + C(q,\dot{q})\dot{q} + h(q) - \tau_d &= \tau \\
m\ddot{x}_m + k_s(x_m - x_0) &= F_m.
\end{aligned} \tag{8}$$

After premultiplying the robot dynamics by the inverse of the Jacobian transpose and utilizing (2), the dynamics in (8) can be rewritten as

$$\bar{M}(x_r)\ddot{x}_r + \bar{C}(x_r,\dot{x}_r)\dot{x}_r + \bar{h}(x_r) + \begin{bmatrix} F_m \\ 0 \end{bmatrix} = F \tag{9}$$

$$m\ddot{x}_m + k_s(x_m - x_0) = F_m \tag{10}$$

where $F(t) \triangleq J^{-T}(q)\tau(t) \in \mathbb{R}^2$ denotes the manipulator force. The dynamic model in (9) exhibits the following properties that will be utilized in the subsequent analysis.

*Assumption 2:* During the subsequent control development, we assume that the minimum singular value of $J(q)$ is greater than a known small positive constant $\delta > 0$, such that $\max\{\|J^{-1}(q)\|\}$ is known *a priori*, and hence, all kinematic singularities are always avoided.

*Assumption 3:* We assume that the mass of the mass–spring system can be upper and lower bounded as

$$m_l < m < m_u$$

where $m_l,m_u \in \mathbb{R}$ denote known positive bounding constants. The unknown stiffness constants $K_I$ and $k_s$ are also assumed to be bounded as follows:

$$\underline{\zeta}_K < K_I < \overline{\zeta}_K \qquad \underline{\zeta}_{k_s} < k_s < \overline{\zeta}_{k_s} \tag{11}$$

where $\underline{\zeta}_K,\overline{\zeta}_K,\underline{\zeta}_{k_s},\overline{\zeta}_{k_s} \in \mathbb{R}$ denote known positive bounding constants.

*Property 1:* The inertia matrix $\bar{M}(x_r)$ is symmetric, positive definite, and can be lower and upper bounded as follows [Ref-38], [Ref-39]:

$$a_1\|\xi\|^2 \le \xi^T\bar{M}\xi \le a_2\|\xi\|^2, \quad \forall\xi \in \mathbb{R}^2$$

where $a_1,a_2 \in \mathbb{R}$ are positive constants.

*Property 2:* The following skew-symmetric relationship is satisfied [Ref-38], [Ref-39]:

$$\xi^T\left(\frac{1}{2},\dot{\bar{M}}(x_r) - \bar{C}(x_r,\dot{x}_r)\right)\xi = 0, \quad \forall\xi \in \mathbb{R}^2. \tag{12}$$

*Property 3:* The robot dynamics given in (9) can be linearly parameterized as follows [Ref-38], [Ref-39]:

$$Y(x_r,\dot{x}_r,\ddot{x}_r)\theta = \bar{M}(x_r)\ddot{x}_r + \bar{C}(x_r,\dot{x}_r)\dot{x}_r + \bar{h}(x_r) + \begin{bmatrix} F_m \\ 0 \end{bmatrix}$$

where $\theta \in \mathbb{R}^p$ contains the constant unknown system parameters, and $Y(x_r,\dot{x}_r,\ddot{x}_r) \in \mathbb{R}^{2\times p}$ denotes the known regression matrix.

# III. Control Development

As previously stated, the control objective is defined as the desire to enable a robot to collide with an unactuated system and regulate the resulting coupled MSR system to a desired compressed state despite parametric uncertainty (i.e., unknown masses and stiffness) throughout the MSR system. To achieve this objective, the control development is based on integrator backstepping [Ref-37] to design a desired robot trajectory as a virtual control input to the mass–spring system. The desired robot trajectory is designed based on a Lyapunov analysis that includes the dynamics of the impact collision and the coupled motion of the MSR system. A force control input (that can be related to the actual robot joint torque inputs) is then designed to asymptotically eliminate the mismatch between the time-varying desired robot trajectory and the actual trajectory. As is typical with integrator backstepping methods, the force controller depends on the time derivative of the desired robot trajectory (i.e., the virtual control input to the mass–spring system). Taking the derivative of the desired trajectory could lead to unmeasurable higher order terms (i.e., acceleration). The subsequent development exploits the hyperbolic filter structure developed in [Ref-40] and [Ref-41] to overcome the problem of injecting higher order terms in the controller and to facilitate the development of sufficient gain conditions used in the subsequent stability analysis.

## A. Control Objective

The control objective is to regulate the states of an uncertain dynamic system (i.e., a two-link planar robot) that has an impact collision with another uncertain dynamic system (i.e., a mass–spring). A regulation error, denoted by $e(t) \in \mathbb{R}^3$, is defined to quantify this objective as

$$e = [\, e_m \quad e_r^T \,]^T$$

where $e_r(t) \triangleq [e_{r1}, e_{r2}]^T \in \mathbb{R}^2$ and $e_m(t) \in \mathbb{R}$ denote the regulation error for the endpoint of the second link of the robot and mass–spring system (see Fig. 1), respectively, and are defined as follows:

$$e_r = x_{rd} - x_r \quad e_m = x_{md} - x_m. \tag{13}$$

In (13), $x_{md} \in \mathbb{R}$ denotes the constant known desired position of the mass, and $x_{rd}(t) \triangleq [x_{rd1}(t), x_{rd2}]^T \in \mathbb{R}^2$ denotes the desired position of the endpoint of the second link of the robot. The subsequent development is based on the assumption that $q(t)$, $\dot{q}(t)$, $x_m(t)$, and $\dot{x}_m(t)$ are measurable, and that $x_r(t)$ and $\dot{x}_r(t)$ can be obtained from $q(t)$ and $\dot{q}(t)$. To facilitate the subsequent control design and stability analysis, filtered tracking errors, denoted by $\eta_m(t) \in \mathbb{R}$ and $r_r(t) \in \mathbb{R}^2$, are defined as follows [Ref-40], [Ref-41]:

$$\begin{aligned}
\eta_m &= \dot{e}_m + \alpha_1\tanh(e_m) + \alpha_2\tanh(e_f) \\
r_r &= \dot{e}_r + \alpha e_r
\end{aligned} \tag{14}$$

where $\alpha,\alpha_1,\alpha_2 \in \mathbb{R}$ are positive constant gains, and $e_f(t) \in \mathbb{R}$ is designed as follows [Ref-40], [Ref-41]:

$$\dot{e}_f = -\alpha_3\tanh(e_f) + \alpha_2\tanh(e_m) - k_1\cosh^2(e_f)\eta_m \tag{15}$$

where $k_1 \in \mathbb{R}$ is a positive constant control gain, and $\alpha_3 \in \mathbb{R}$ is a positive constant filter gain. The filtered tracking error $r_r(t)$ is introduced to reduce the terms in the Lyapunov analysis [i.e., $r_r(t)$ can be used in lieu of including $e_r(t)$ and $\dot{e}_r(t)$]. The filtered tracking error $\eta_m(t)$ and the auxiliary signal $e_f(t)$ are introduced to eliminate dependence on acceleration in the subsequently designed force controller [Ref-42].

## B. Closed-Loop Error System

By taking the time derivative of $m\eta_m(t)$ and utilizing (5), (10), (13), and (14), the following open-loop error system can be obtained:

$$\begin{aligned}
m\dot{\eta}_m = {} & Y_d\theta_d - K_I\Lambda(x_{r1} - x_m) \\
& + \alpha_2m\cosh^{-2}(e_f)\dot{e}_f + \alpha_1m\cosh^{-2}(e_m)\dot{e}_m.
\end{aligned} \tag{16}$$

In (16), $Y_d(x_m) = (x_m - x_o)$ and $\theta_d = k_s$. To facilitate the subsequent analysis, the following notation is introduced [Ref-40]:

$$\begin{aligned}
Y_d\theta_d &= Y_dK_IK_I^{-1}\theta_d = Y_{dk}\theta_{dk} \\
&= K_I(x_m - x_o)\begin{bmatrix} k_s \\ K_I \end{bmatrix}.
\end{aligned} \tag{17}$$

After using (14) and (15), the expression in (16) can be rewritten as follows:

$$\begin{aligned}
m\dot{\eta}_m = {} & Y_d\theta_d + K_I(x_{rd1} - \Lambda x_{r1}) \\
& + K_I\Lambda x_m - K_Ix_{rd1} + \chi - \alpha_2mk_1\eta_m
\end{aligned} \tag{18}$$

where $\chi(e_m,e_f,\eta_m,t) \in \mathbb{R}$ is an auxiliary term defined as

$$\begin{aligned}
\chi = {} & \alpha_1m\cosh^{-2}(e_m)\left(\eta_m - \alpha_1\tanh(e_m)\right) \\
& - \alpha_1\alpha_2m\cosh^{-2}(e_m)\tanh(e_f) \\
& + \alpha_2m\cosh^{-2}(e_f)\left(-\alpha_3\tanh(e_f)\right) \\
& + \alpha_2m\cosh^{-2}(e_f)\left(\alpha_2\tanh(e_m)\right).
\end{aligned} \tag{19}$$

The motivation for the introduction of the filter signals $\eta_m(t)$ and $e_f(t)$ and the selective grouping of the terms in (19) allow the development of the following linear inequality (versus a quadratic inequality):

$$|\chi| \le \zeta_1\|z\| \tag{20}$$

where $\zeta_1 \in \mathbb{R}$ is a positive bounding constant, and $z(t) \in \mathbb{R}^3$ is defined as follows:

$$z = [\, \eta_m \quad \tanh(e_m) \quad \tanh(e_f) \,]. \tag{21}$$

That is, the use of hyperbolic functions in the development of $\eta_m(t)$ and $e_f(t)$ allows the linear inequality in (20) to be developed; without the hyperbolic functions, the bound would be quadratic. Feedback terms in the controller can be used to damp out terms that are bounded by a linear function of the states without restricting the domain of the stability result as demonstrated in the subsequent stability analysis. If the hyperbolic terms had not been used in the filter structure, the bound in (20) would have been quadratic, potentially limiting the domain of the stability result (i.e., a semiglobal result).

Based on (18) and the subsequent stability analysis, the desired robot link position is designed as follows:

$$\begin{aligned}
x_{rd1} = {} & Y_d\hat{\theta}_{dk} + x_m + k_2\tanh(e_m) \\
& - k_1k_2\cosh^2(e_f)\tanh(e_f) \\
x_{rd2} = {} & \varepsilon.
\end{aligned} \tag{22}$$

In (22), $\varepsilon \in \mathbb{R}$ is an appropriate positive constant (i.e., $\varepsilon$ is selected, so the robot will impact the mass–spring system in the vertical direction), $k_2 \in \mathbb{R}$ is a positive constant control gain, and the control gain $k_1 \in \mathbb{R}$ is defined as

$$k_1 = \frac{1}{m_l}\left(3 + k_{n1}\zeta_1^2\right) \tag{23}$$

where $k_{n1} \in \mathbb{R}$ is a positive constant nonlinear damping gain. The parameter estimate $\hat{\theta}_{dk}(t) \in \mathbb{R}$ in (22) is generated by the adaptive update law, i.e.,

$$\dot{\hat{\theta}}_{dk} = \mathrm{proj}(\Gamma Y_d\eta_m). \tag{24}$$

In (24), $\Gamma \in \mathbb{R}$ is a positive constant, and $\mathrm{proj}(\cdot)$ denotes a sufficiently smooth projection algorithm [Ref-43] utilized to guarantee that $\hat{\theta}_{dk}(t)$ can be bounded as follows:

$$\underline{\theta}_{dk} \le \hat{\theta}_{dk} \le \bar{\theta}_{dk} \tag{25}$$

where $\underline{\theta}_{dk}$, $\bar{\theta}_{dk} \in \mathbb{R}$ denote known constant lower and upper bounds for $\theta_{dk}(t)$, respectively.

After substituting (22) into (18), the closed-loop error system for $\eta_m(t)$ can be obtained as follows:

$$\begin{aligned}
m\dot{\eta}_m = {} & K_I(x_{rd1} - \Lambda x_{r1}) + K_I(\Lambda x_m - x_m) \\
& + K_Ik_1k_2\cosh^2(e_f)\tanh(e_f) + Y_{dk}\tilde{\theta}_{dk} \\
& - K_Ik_2\tanh(e_m) + \chi - \alpha_2mk_1\eta_m.
\end{aligned} \tag{26}$$

In (26), the parameter estimation error $\tilde{\theta}_{dk}(t) \in \mathbb{R}$ is defined as

$$\tilde{\theta}_{dk} = \theta_{dk} - \hat{\theta}_{dk}.$$

The open-loop robot error system can be obtained by taking the time derivative of $r_r(t)$ and premultiplying by the robot inertia matrix as follows:

$$\bar{M}\dot{r}_r = Y_r\theta_r - \bar{C}r_r - F \tag{27}$$

where (9), (13), and (14) were utilized, and

$$\begin{aligned}
Y_r\theta_r = {} & \bar{M}\ddot{x}_{rd} + \alpha\bar{M}\dot{e}_r + \bar{h} + \bar{C}\dot{x}_{rd} \\
& + \alpha\bar{C}x_{rd} + \begin{bmatrix} K_I\Lambda(x_{r1} - x_m) \\ 0 \end{bmatrix} - \alpha\bar{C}x_r
\end{aligned} \tag{28}$$

where $Y_r(x_r,\dot{x}_r,x_m,\dot{x}_m,e_f,\eta_m,t) \in \mathbb{R}^{2\times P}$ denotes a known regression matrix, and $\theta_r \in \mathbb{R}^P$ denotes an unknown constant parameter vector. See Appendix A for a linearly parameterizable expression for $\bar{M}(x_r)\ddot{x}_{rd}(t)$ that does not depend on acceleration terms. Based on (27) and the subsequent stability analysis, the robot force control input is designed as follows:

$$F = Y_r\hat{\theta}_r + e_r + k_3r_r \tag{29}$$

where $k_3 \in \mathbb{R}$ is a positive constant control gain, and $\hat{\theta}_r(t) \in \mathbb{R}^P$ is an estimate for $\theta_r$ generated by the following adaptive update law:

$$\dot{\hat{\theta}}_r = \mathrm{proj}\left(\Gamma_rY_r^Tr_r\right). \tag{30}$$

In (30), $\Gamma_r \in \mathbb{R}^{P\times P}$ is a positive-definite constant diagonal adaptation gain matrix, and $\mathrm{proj}(\cdot)$ denotes a projection algorithm utilized to guarantee that the $i$th element of $\hat{\theta}_r(t)$ can be bounded as follows:

$$\underline{\theta}_{ri} \le \hat{\theta}_{ri} \le \bar{\theta}_{ri}$$

where $\underline{\theta}_{ri}$, $\bar{\theta}_{ri} \in \mathbb{R}$ denote known constant lower and upper bounds for each element of $\theta_r(t)$, respectively.

The closed-loop error system for $r_r(t)$ can be obtained after substituting (29) into (27) as follows:

$$\bar{M}\dot{r}_r = Y_r\tilde{\theta}_r - k_3r_r - \bar{C}r_r - e_r. \tag{31}$$

In (31), the parameter estimation error $\tilde{\theta}_r(t) \in \mathbb{R}^P$ is defined as

$$\tilde{\theta}_r = \theta_r - \hat{\theta}_r. \tag{32}$$

*Remark 1:* Based on (29), the control torque input can be expressed as follows:

$$\tau = J^T(Y_r\hat{\theta}_r + e_r + k_3r_r) \tag{33}$$

where $J(q)$ denotes the manipulator Jacobian introduced in (2).

# IV. Stability Analysis

*Theorem:* The controller given by (22), (24), (29), and (30) ensures asymptotic regulation of the MSR system in the sense that the mass–spring system converges to the desired set point, and the robot links converge to the desired trajectory as follows:

$$|e_m(t)| \to 0 \quad \|e_r(t)\| \to 0, \qquad \text{as } t \to \infty$$

provided that $k_1$, $k_2$, and $k_{n1}$ are selected sufficiently large (see Appendix B), and the following sufficient gain condition is satisfied:

$$\alpha_2 > \max\left\{\frac{1}{\alpha}, \left(\zeta_{x_m} + |\zeta_{x_r}|\right)^2\right\}\frac{\overline{\zeta}_K^2}{4} \tag{34}$$

where $\zeta_{x_m}$, $\zeta_{x_r}$, $\overline{\zeta}_K$, and $\alpha$ are defined in (4), (11), and (14), respectively.

[Proof omitted]

*Remark 2:* The sufficient gain condition in (34) indicates that as $K_I$ becomes infinitely large, $\alpha_2$ must also grow infinitely large. See the classic discussion on this issue given in [Ref-44]. In this result, we only consider contact with surfaces with finite $K_I$. In the experimental results for this paper, the actual values for $\alpha_2$ were selected much lower than the *sufficient* condition in (34) indicates, as is typical in nonlinear control designs.

*Remark 3:* As is typical in the literature, the controller developed in (22), (24), (29), and (30) is based on the underlying assumption that arbitrarily large (but finite) control authority is available. A potential disadvantage of the controller is that the gain conditions developed in Appendix B and in (34) indicate that $k_{n1}$, $k_2$, and $\alpha_2$, respectively, should be selected sufficiently large. As demonstrated by the subsequent experimental results, the gains may be selected much lower in practice (i.e., the gain conditions are the result of a conservative Lyapunov analysis). However, the subsequent experimental section also illustrates that even when the gain conditions are violated, large initial conditions and a high stiffness coefficient result in a high-gain controller that initially saturates the actuators. The control torque in the experiment was artificially saturated to reduce the magnitude of the impact to protect a capacitance probe from contact by excessive bending of the aluminum rod/spring assembly. Research that can limit the required control torque for systems that undergo an impact collision seems to be an interesting open problem.
