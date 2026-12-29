# II. Modeling Procedure of the Robot and Preliminaries

## A. Kinematics Modeling of the Dual-Arm Robot

As shown in Fig. 1 [Fig. 1: Overlook of the dual-arm robot manipulating an object.], the dual-arm robot is commanded to grasp a common object to follow a reference trajectory. Assume that the end effector of each arm grasps the object rigidly so that no relative motion occurs between the end effectors and the object. Then, the object's position and orientation vector can be calculated by the joint variable of each arm as follows:

$$x = f_{\mathrm{kine}_i}(q_i), \quad i = 1, 2 \tag{1}$$

where $x \in \mathbb{R}^{N_0}$ is the position of the object, $N_0$ is the object's degree of freedom (DOF), $q_i$ denotes the joint angle of the $i$th arm. The subscript "$i$" denotes the "left" and "right" robotic arms. Differentiating (1) with respect to time yields

$$\dot{x} = J_i(q_i, \phi_i)\dot{q}_i \tag{2}$$

where $\phi_i \in \mathbb{R}^{h_i}$ denotes the kinematic parameters of the $i$th arm, and $h_i$ denotes the number of the D–H parameters. $J_i(q_i, \phi_i) \in \mathbb{R}^{N_o \times N_i}$ is the Jacobian matrix, which satisfies the following property.

*Property 1 (see [Ref-12]):* The Jacobian matrix $J_i(q_i, \phi_i)$ can be formulated with a linearly parameterized form as

$$J_i(q_i, \phi_i)\xi_i = R_i(q_i, \xi_i)\phi_i \tag{3}$$

where $R_i(q_i, \xi_i) \in \mathbb{R}^{N_o \times h_i}$ is the regressor matrix of kinematics with respect to $q_i$ and $\xi_i$, and $\xi_i$ is a known vector. Without loss of generality, we assume that $\phi_i$ is bounded by known vectors $\underline{\phi_i}$ and $\overline{\phi_i}$, as $\underline{\phi_i} \ge \phi_i \ge \overline{\phi_i}$, where $\underline{\phi_i}$ and $\overline{\phi_i}$ denote the lower and upper bounds of $\phi_i$, respectively.

From Property 1, we can derive that $J_i(q_i, \phi_i)\xi_i = J_i(q_i, \hat{\phi}_i)\xi_i + J_i(q_i, \tilde{\phi}_i)\xi_i$, where $\phi_i = \hat{\phi}_i + \tilde{\phi}_i$, $\hat{\phi}_i$ is the estimated kinematic parameters and $\tilde{\phi}_i$ is the estimation error. This property is useful in the identification of the kinematic parameters.

## B. Dynamics Modeling of the Dual-Arm Robot

The dynamics model of the $i$th robotic arm is given by the Lagrangian method as follows:

$$H_i(q_i)\ddot{q}_i + D_i(q_i, \dot{q}_i)\dot{q}_i + G_i(q_i) = \tau_i + J_{e_i}^T(q_i)F_{e_i} \tag{4}$$

where $H_i(q_i) \in \mathbb{R}^{N_i \times N_i}$, $D_i(q_i, \dot{q}_i) \in \mathbb{R}^{N_i \times N_i}$, and $G_i(q_i) \in \mathbb{R}^{N_i}$ are the inertial matrix, Coriolis matrix, and gravity term, respectively. $N_i$ denotes the DOF of the $i$th robotic arm. $J_{e_i}^T(q_i)$ is the Jacobian matrix of the $i$th robotic arm, while $\tau_i \in \mathbb{R}^{N_i}$ is the joint torque and $F_{e_i} \in \mathbb{R}^{N_0}$ is the external force exerted at the $i$th end effector. The dynamics of the object can be described as follows:

$$H_o(x)\ddot{x} + D_o(x, \dot{x})\dot{x} + G_o(x) = F_o \tag{5}$$

where $H_o(x) \in \mathbb{R}^{N_0 \times N_0}$ denotes the inertial matrix of the object, $D_o(x, \dot{x}) \in \mathbb{R}^{N_0 \times N_0}$ is the Coriolis and centrifugal matrix, $G_o(x) \in \mathbb{R}^{N_0 \times N_0}$ is the object's gravity term, and $F_o \in \mathbb{R}^{N_0}$ denotes the result force exerted on the object. As shown in Fig. 1, the force $F_o$ can be represented by two force vectors as follows:

$$F_o = -F_{oe_1} - F_{oe_2} \tag{6}$$

where $F_{oe_i} \in \mathbb{R}^{N_0}$ is the interaction force applied by the object on the $i$th end effector. The relationship between $F_{oe_i}$ and $F_{e_i}$ is described as

$$F_{oe_i} = J_{oe_i}^T(x)F_{e_i} \tag{7}$$

where $J_{oe_i}(x) \in \mathbb{R}^{N_0 \times N_0}$ is the manipulated Jacobian matrix from the $i$th manipulator's end effector to the mass center of the object. The force $F_{oe_i}$ can be decomposed into an external force and an internal force, such that

$$F_{oe_i} = f_i + f_{o_i} \tag{8}$$

where the external forces $f_{oi}$ only contribute to the motion of the object, while the internal forces $f_i$ satisfy $f_1 + f_2 = 0_{[n]}$. The combination of (5), (6), and (8) yields

$$H_o(x)\ddot{x} + D_o(x, \dot{x})\dot{x} + G_o(x) = -f_{o_1} - f_{o_2}. \tag{9}$$

The external force $f_{o_i}$ could be represented as follows [Ref-33]:

$$f_{o_i} = -C_i(t)\Big(H_o(x)\ddot{x} + D_o(x, \dot{x})\dot{x} + G_o(x)\Big) \tag{10}$$

where $C_i(t)$ is a positive-definite $N_0 \times N_0$ diagonal matrix denoting the object load distribution onto the $i$th robotic arm, with $C_1(t) + C_2(t) = I_{N_0}$; $I_{N_0} \in \mathbb{R}^{N_0 \times N_0}$ is an identity matrix. Substituting (9) and (10) into (8), we have

$$f_i = F_{oe_i} - C_i(t)(f_{o_1} + f_{o_2}). \tag{11}$$

Let us combine (4)–(6), (8), (11), and the kinematic equations (1), (2), the dynamics of the $i$th robotic arm could be reformulated as follows:

$$\tau_i = \mathcal{H}_i(q_i)\ddot{q}_i + \mathcal{D}_i(q_i, \dot{q}_i)\dot{q}_i + \mathcal{G}_i(q_i) - J_i^T(q_i, \phi_i)f_i \tag{12}$$

where $\mathcal{H}_i = H_i + C_i\mathcal{H}_o$, $\mathcal{H}_o = J_i^T M_o J_i$, $\mathcal{D}_i = D_i + C_i(H_D + \mathcal{D}_o)$, $\mathcal{D}_o = J_i^T D_o J_i$, $H_D = J_i^T \mathcal{H}_o \dot{J}_i$, $\mathcal{G}_i = G_i + C_i\mathcal{G}_o$, $\mathcal{G}_o = J_i^T G_o$, and $J_{ei} = J_{oe_i}J_i$. To facilitate the analysis, a number of useful properties and assumptions are given as follows.

*Property 2 (see [Ref-7]):* The matrix $2\mathcal{D}_i(q_i, \dot{q}_i) - [\dot{\mathcal{H}}_i(q_i) - \dot{C}_i(t)\mathcal{H}_o(q_i, \dot{q}_i)]$ is skew-symmetric and satisfies that

$$\partial^T\Big\{\big(2\mathcal{D}_i(q_i, \dot{q}_i) - \dot{\mathcal{H}}_i(q_i)\big) - \dot{C}_i(t)\mathcal{H}_o(q_i, \dot{q}_i)\Big\}\partial = 0 \quad \forall \partial$$

*Property 3 (see [Ref-7]):* The term $\dot{C}_i(t)\mathcal{H}_0(q_i)$ is uniformly continuous and bounded by a known constant as

$$\|\dot{C}_i(t)\mathcal{H}_0(q_i)\| \le 2\varrho \quad \forall t \ge 0$$

where $\varrho$ is a positive constant.

*Assumption 1:* The Jacobian matrices of the robotic arms are of full rank during the operation.

*Assumption 2:* The robot grasps the object tightly such that no relative motion or rotation occurs between the object and the grasper. In addition, the rigid object would not be deformed by the applied forces.

*Assumption 3:* The reference task space trajectory $x_d$ and its time derivative $\dot{x}_d$ are continuous and bounded.

## C. Preliminaries

*1) FLS:* The FLS has been widely applied in the control of nonlinear systems by its powerful ability to approximate complex systems and no requirement of *a priori* experience of system dynamics. Considering the unknown nonlinear function $F(z) \in \mathbb{R}^m$, and the measurable scalar input $z \in \mathbb{R}^n$, with $n$ and $m$ being the dimensions of the input and output, respectively, we employ a multi-input multi-output FLS to approximated an unknown nonlinear system $F(z)$ with the following steps [Ref-40].

1) *Fuzzification:* Fuzzification maps a real scalar input $z$ into fuzzy linguistic terms by using membership functions.

2) *Fuzzy IF–THEN rules:* The fuzzy IF–THEN rules are adopted to relate an input set to an output set with the Mamdani min-implication as follows.

   *Rule $l$,* $(l = 1, 2, \ldots, L)$: If $z_1$ is $A_1^l$, $z_2$ is $A_2^l$, $\ldots$, $z_n$ is $A_n^l$, *then*

   $y_1$ is $B_1^l$, $y_2$ is $B_2^l$, $\ldots$, $y_m$ is $B_m^l$, where $z = [z_1, \ldots, z_n] \in \mathbb{R}^n$ and $y = [y_1, \ldots, y_m] \in \mathbb{R}^m$ are the premise variables with respect to the input and output, $A_i^l$ and $B_j^l$ are fuzzy sets, $i = 1, \ldots, n$, $j = 1, \ldots, m$, and $L$ is the number of the rules.

3) *Fuzzy inference engine and defuzzification:* Combining the singleton fuzzifier, sum-product inference, and center-average defuzzifier, the defuzzification can be performed as

$$y_j(z) = \frac{\sum_{l=1}^{L} \Phi_j^l \prod_{i=1}^{n} \mu_{A_i^l}(z_i)}{\sum_{l=1}^{L} \prod_{i=1}^{n} \mu_{A_i^l}(z_i)} \tag{13}$$

   where $\mu_{A_i^l}(z_i)$ is the membership function of the linguistic variable $A_i^l(z_i)$, and $\Phi_j^l = \max_{y_j(z)\in\mathbb{R}}\{\mu_{B_j^l}(\Phi_l)\}$ is the point at which $\mu_{B_j^l}(\Phi_j^l)$ achieves its maximum value. Let $p_l(z) = \frac{\prod_{i=1}^{n} \mu_{A_i^l}(z_i)}{\sum_{l=1}^{L}\prod_{i=1}^{n} \mu_{A_i^l}(z_i)}$, $P(z) = [p_1(z), p_2(z), \ldots, p_L(z)]^T \in \mathbb{R}^L$, $W_j = [\Phi_j^1, \Phi_j^2, \ldots, \Phi_j^L]^T \in \mathbb{R}^L$, $W = [W_1, W_2, \ldots, W_m] \in \mathbb{R}^{L \times m}$. Then, the FLSs can be rewritten as follows:

$$y(z) = W^T P(z). \tag{14}$$

*Lemma 1 (see [Ref-31]):* Let $f_j(z) \in \mathbb{R}$ be a continuous function defined on a compact set $\Omega_j$; then, for any given constant $\epsilon_j$, there exists an FLS such that

$$\sup_{f_j(z)\in\Omega_j} |f_j(z) - y_j(z)| \le \epsilon_j \tag{15}$$

where $y_j = W_j^T P(z)$.

In terms of Lemma 1, $F(z) = [f_1(z), f_2(z), \ldots, f_m(z)] \in \mathbb{R}^m$ can be formulated as

$$F(z) = W^T P(z) + \varepsilon \tag{16}$$

where $W \in \mathbb{R}^{L \times m}$ is the optimal weight matrix, $P \in \mathbb{R}^L$ is the fuzzy basis vector, $\varepsilon \in \mathbb{R}^m$ is the approximation error, and $L$ is the number of fuzzy rules.

*2) SLA [Ref-41]:* The SLA means that for any bounded trajectory $z$ that remains in a compact set $\Omega$, the unknown function $f(z)$ can be approximated by a limited number of fuzzy rules in a local region (close to the trajectory $z$) as

$$f(z) = W_\xi^{*T} P_\xi(z) + \varepsilon_\xi(z) \tag{17}$$

where $P_\xi(z) = [p_{1_\xi}(z), \ldots, p_{L_\xi}(z)]^T \in \mathbb{R}^{L_\xi}$ denotes a subvector of $P$, with $L_\xi < L$, $|p_{l\xi}| > \varsigma$ with $\varsigma$ being a small positive constant, $W_\xi^* = [W_{j1}^{*T}, \ldots, W_{j\xi}^{*T}]^T$ represents the corresponding weight matrix, and $\varepsilon_\xi$ is the construction error, which satisfies $||\varepsilon_\xi(z) - \varepsilon(z)|| \le \sigma$, with $\sigma$ being a small value.

*3) PPE Condition:* In the parameter estimation, the PE condition is important to ensure the convergence of estimated parameters. The definition of the PE condition could be described as follows.

*Definition 1 (see [Ref-36]):* A vector or matrix $P(t)$ is called persistently excited if there exist two constants $T > 0$ and $\varpi > 0$, such that

$$\int_t^{t+T} P^T(r)P(r)\,dr \ge \varpi I \quad \forall t \ge 0.$$

Note that for FLS, the PE condition is relatively strict and not easy to be satisfied. To relax the PE condition, we introduce a PPE condition for the FLS with the Gaussian membership function, which is established by the following theorem.

*Theorem 1:* Consider a periodic trajectory $Z(t)$, which is continuous on a compact set $\Omega$, and $\dot{Z}(t)$ is bounded. For an FLS $W^T P(Z)$ with $P(Z)$ chosen to be Gaussian fuzzy membership functions, and the centers placed on a regular lattice (large enough to cover the compact set $\Omega$), the regressor subvector $P_\xi(Z(t))$ could satisfy the PE condition.

[Proof omitted]

*Remark 1:* In the previous studies [Ref-39], [Ref-41], [Ref-42], the SLA of the RBF-based neural network was well established, such that the accurate approximation can be achieved by a limited number of neural nodes. This property has been widely employed in the identification of system dynamics such as robotic manipulators [Ref-39], unmanned surface vessels [Ref-42], fault detection system [Ref-43], etc. Inspired by the above discussion, in this paper, we investigate the PPE property of the FLS. We have proved that the PPE condition of FLS holds if the inputs trajectory is periodic, which means that the PPE condition of the FLS could be more easy to satisfy.

*Remark 2:* Theorem 1 shows that for the GFBFs whose centers are close to the periodic trajectory, the PE condition could be relaxed to PPE condition, and hence, the convergence of the estimated weights is more easy to satisfy. On the other hand, for the GFBFs whose centers are far away from the tracking trajectory, the weights are only slightly updated.

# III. Control Design

## A. Control Design for the Closed-Loop Robot System

*Step 1:* Define the tracking error as $e_x = x(t) - x_d(t)$. Taking its differentiation with respect to time, we have

$$\dot{e}_x = \dot{x}(t) - \dot{x}_d(t) = J_i(q_i, \phi_i)\dot{q}_i - \dot{x}_d \tag{18}$$

where $\dot{x} = J_i(q_i, \phi_i)\dot{q}_i$ holds according to (2). Then, an auxiliary controller $\dot{q}_{d_i}$ is designed as follows:

$$\dot{q}_{d_i} = J_i^+(q_i, \hat{\phi}_i)(\dot{x}_d - K_e e_x - \alpha_{f_i}) \tag{19}$$

where $J_i^+(q_i, \hat{\phi}_i)$ is the Moore–Penrose inverse of $J_i(q_i, \hat{\phi}_i)$, $K_e$ is the control gain, $\alpha_{f_i}$ is an auxiliary term defined by $\alpha_{f_i} = \beta_{f_i}\Lambda_{F_i}$, with $\beta_{f_i}$ being a positive constant, and $\Lambda_{F_i}$ is a leakage term, which will be designed later. The combination of (3), (18), and (19) yields

$$\dot{e}_x = -K_e e_x + J_i(q_i, \phi_i)e_{q_i} + R_i(q_i, \dot{q}_{d_i})\tilde{\phi}_i - \alpha_{f_i} \tag{20}$$

where $e_{q_i} = \dot{q}_i - \dot{q}_{d_i}$.

*Step 2:* Substituting (18) and (19) into (12), we have

$$\begin{aligned}
\mathcal{H}_i(q_i)\dot{e}_{q_i} + \mathcal{D}_i(q_i, \dot{q}_i)e_{q_i} = {}& \tau_i - \mathcal{H}_i(q_i)\ddot{q}_{d_i} - \mathcal{D}_i(q_i, \dot{q}_i)\dot{q}_{d_i} \\
& - \mathcal{G}_i(q_i) + J_i(q_i, \phi_i)f_i.
\end{aligned} \tag{21}$$

Let us define

$$F_i(z_i) = \mathcal{H}_i(q_i)\ddot{q}_{d_i} + \mathcal{D}_i(q_i, \dot{q}_i)\dot{q}_{d_i} + \mathcal{G}_i(q_i) \tag{22}$$

where $z_i = [\ddot{q}_{d_i}^T, \dot{q}_{d_i}^T, q_i^T, \dot{q}_i^T]^T$. Since $\mathcal{H}_i(q_i)$, $\mathcal{D}_i(q_i, \dot{q}_i)$, and $\mathcal{G}_i(q_i)$ are not available, we use an FLS to approximate (22) as

$$F_i(z_i) = W_{F_i}^T P_{F_i} + \varepsilon_{F_i} \tag{23}$$

where $W_{F_i} \in \mathbb{R}^{\sigma_{F_i} \times N_i}$ is the optimal FLS weight matrix, and $P_{F_i}(z_i) = [P_{F_{i_1}}(z_i), P_{F_{i_2}}(z_i), \ldots, P_{F_{i\sigma_{F_i}}}(z_i)]^T \in \mathbb{R}^{\sigma_{F_i}}$ is the fuzzy basis vector, $\sigma_{F_i}$ is the number of fuzzy rules, and $\varepsilon_{F_i} \in \mathbb{R}^{N_i}$ is the construction error.

Then, the controller $\tau_i$ can be designed as follows:

$$\begin{aligned}
\boldsymbol{\tau_i} = {}& \hat{F}_i(e_{q_i}) - K_i e_{q_i} - J_i^T(q_i, \hat{\phi}_i)(e_x - K_{f_i}\Lambda_{f_i} + f_{d_i}) \\
& + \Upsilon_i(e_{q_i})
\end{aligned} \tag{24}$$

where $K_i$ is the selected control gain, $\hat{F}_i(z_i) = \hat{W}_{F_i}^T P_{F_i}(z_i)$, and $\hat{W}_{F_i} \in \mathbb{R}^{\sigma_{F_i} \times N_i}$ is the estimation of $W_{F_i}$; $f_{di}$ is the desired internal force. The robust term $\Upsilon_i(e_{q_i})$ is designed as $\Upsilon_i(e_{q_i}) = \begin{cases} -\beta_i \frac{e_{q_i}}{||e_{q_i}||}, & e_{q_i} \ne 0 \\ 0, & \text{otherwise} \end{cases}$, and $\beta_i$ is a selected positive constant. And $\Lambda_{f_i}$ is defined as $\Lambda_{f_i} = \int_0^t \tilde{f}_i dt$; $\tilde{f}_i = f_i - f_{d_i}$. The overall control scheme is shown in Fig. 2 [Fig. 2: Control strategy of the dual-arm robot with uncertain dynamics and kinematics.].

Substituting (23) and (24) into (21), the closed-loop error dynamics of the dual-arm robot can be rewritten as

$$\begin{aligned}
&\mathcal{H}_i(q_i)\dot{e}_{q_i} + \mathcal{D}_i(q_i, \dot{q}_i)e_{q_i} = -K_i e_{q_i} - J_i^T(q_i, \hat{\phi}_i)e_x \\
&+ \Upsilon_i(e_{q_i}) + J_i^T(q_i, \phi_i)f_i - J_i^T(q_i, \hat{\phi}_i)(f_{d_i} - K_{f_i}\Lambda_{f_i}) \\
&+ \varepsilon_{F_i} + \tilde{W}_{F_i}^T S_{F_i}(z_i)
\end{aligned} \tag{25}$$

where $\tilde{W}_{F_i} = \hat{W}_{F_i} - W_{F_i}$.

## B. FT Kinematic Parameter Estimation Design

In this section, we will preform the parameter estimation design of the unknown system parameters.

*1) Finite-Time Convergence Parameter Adaptation (FCPA) Design of the Kinematic Parameters:* In order to derive the parameter estimation of $\hat{\phi}_i$, we define an auxiliary matrix $\mathcal{U}_i \in \mathbb{R}^{h_i \times h_i}$ and two vectors $\mathcal{T}_i \in \mathbb{R}^{N_i}$, $\mathcal{P}_i \in \mathbb{R}^{N_i}$ as

$$\begin{cases}
\dot{\mathcal{U}}_i = -\zeta_i\mathcal{U}_i + R_i(q_i, \dot{q}_i)^T R_i(q_i, \dot{q}_i), & \mathcal{U}_i(0) = 0 \\
\dot{\mathcal{T}}_i = -\zeta_i\mathcal{T}_i + R_i(q_i, \dot{q}_i)^T \dot{x}, & \mathcal{T}_i(0) = 0 \\
\mathcal{P}_i = \mathcal{T}_i - \mathcal{U}_i\hat{\phi}_i
\end{cases} \tag{26}$$

where $\zeta_i$ is a positive constant that introduces a forgetting factor for the filter matrix, which can be designed to make a tradeoff of the robustness and the convergence rate.

By integrating on both sides of (26) with respect to time, the solution of $\mathcal{U}_i$ and $\mathcal{T}_i$ can be derived as

$$\begin{cases}
\mathcal{U}_i(t) = \int_0^t e^{-\zeta_i(t-r)} R_i(q_i(r), \dot{q}_i(r))^T R_i(q_i(r), \dot{q}_i(r))dr \\
\mathcal{T}_i(t) = \int_0^t e^{-\zeta_i(t-r)} R_i(q_i(r), \dot{q}_i(r))^T \dot{x}(r)dr.
\end{cases} \tag{27}$$

*Remark 3:* From the analysis in Section II, we have $\dot{x} = R(q_i, \dot{q}_i)\phi_i$. Comparing the structure between $\mathcal{T}_i$ and $\mathcal{U}_i$ in (27), we can derive that $\mathcal{T}_i = \mathcal{U}_i\phi_i$. Then, $\mathcal{P}_i$ can be represented by $\mathcal{P}_i = \mathcal{U}_i\phi_i - \mathcal{U}_i\hat{\phi}_i = \mathcal{U}_i\tilde{\phi}_i$. In this sense, the term $\mathcal{P}_i$ contains the information of estimation error of $\phi_i$. This is important to improve the estimation performance.

Then, the updating law for $\hat{\phi}_i$ is designed by using the following projection algorithm:

$$(\dot{\hat{\phi}}_i)_k = \begin{cases}
-\lambda_i\Big(R_i^T(q_i, \dot{q}_{d_i})e_x + \kappa_i\frac{\mathcal{U}_i^T\mathcal{P}_i}{||\mathcal{P}_i||} + \mathcal{N}_i\Big)_k, \\
\text{if} \quad (\underline{\phi}_i)_k \le (\hat{\phi}_i)_k \le (\overline{\phi}_i)_k \\
\text{or if} \quad (\hat{\phi}_i)_k = (\underline{\phi}_i)_k \quad \text{and} \quad (\phi_{i_F})_k \le 0 \\
\text{or if} \quad (\hat{\phi}_i)_k = (\overline{\phi}_i)_k \quad \text{and} \quad (\phi_{i_F})_k \ge 0 \\
0, \qquad \text{otherwise}
\end{cases} \tag{28}$$

where $\lambda_i$ and $\kappa_i$ are positive constants to be specified by the designer, $(\cdot)_k$ denotes the $k$th element of the vector $(\cdot)$, $\mathcal{N}_i$ is a leakage term which will be designed later, $\phi_{i_F} = -R_i^T(q_i, \dot{q}_{d_i})e_x - \kappa_i\frac{\mathcal{U}_i^T\mathcal{P}_i}{||\mathcal{P}_i||} - \mathcal{N}_i$, and $\overline{\phi}_i$ and $\underline{\phi}_i$ are the known lower and upper bounds of the real value of $\phi_i$, respectively.

*2) FCPA Design of the FLS Weights:* In order to achieve the FT estimation of the FLS weight parameters without using the joint acceleration $\ddot{q}_i$, the following functions have been designed:

$$\begin{cases}
\Xi_i(z_{c_i}) = \mathcal{H}_i e_{q_i} \\
\Psi_i(z_{d_i}) = -\dot{\mathcal{H}}_i e_{q_i} + \mathcal{D}_i(q_i, \dot{q}_i)e_{q_i} - J_i^T(q_i, \phi_i)f_i
\end{cases} \tag{29}$$

where $z_{c_i} = [q_i^T, \dot{q}_i^T, \dot{q}_{d_i}^T]^T$, $z_{d_i} = [q_i^T, \dot{q}_i^T, \dot{q}_{d_i}^T, f_i^T]^T$. By combining (22) and (29), and considering that $\dot{\Xi}(z_{c_i}) = \mathcal{H}_i\dot{e}_{q_i} + \dot{\mathcal{H}}_i e_{q_i}$, the closed-loop dual-arm robot system (12) can be represented as

$$F_i(z_i) + \dot{\Xi}_i(z_{c_i}) + \Psi_i(z_{d_i}) = \tau_i. \tag{30}$$

Since $\Xi_i(z_{c_i})$ and $\Psi_i(z_{d_i})$ are not available, the following FLS is constructed for $\Xi_i$ and $\Psi_i$ as

$$\begin{cases}
\Xi_i(z_{c_i}) = W_{\Xi_i}^T P_{\Xi_i} + \varepsilon_{\Xi_i} \\
\Psi_i(z_{d_i}) = W_{\Psi_i}^T P_{\Psi_i} + \varepsilon_{\Psi_i}
\end{cases} \tag{31}$$

where $W_{\Xi_i} \in \mathbb{R}^{\sigma_\Xi \times N_i}$ and $W_{\Psi_i} \in \mathbb{R}^{\sigma_{\Psi_i} \times N_i}$ are the optimal weight matrices, $P_{\Xi_i} \in \mathbb{R}^{\sigma_{\Xi_i}}$ and $P_{\Psi_i} \in \mathbb{R}^{\sigma_{\Psi_i}}$ are the fuzzy basis vectors, and $\varepsilon_{\Psi_i}$ and $\varepsilon_{\Xi_i}$ are the construction errors.

Inspired by the work in [Ref-36], we introduce a stable linear filter $(\cdot)_f = \frac{1}{b_i s + 1}(\cdot)$, $b_i > 0$ on both sides of (30) as follows:

$$\begin{aligned}
F_{if}(z_i) + \dot{\Xi}_{if}(z_{c_i}) + \Psi_{if}(z_{d_i}) = {}& W_{F_i}^T P_{F_i f} + W_{\Xi_i}^T \dot{P}_{\Xi_i f} \\
& + W_{\Psi_i}^T P_{\Psi_i f} + \varepsilon_{F_i f} + \dot{\varepsilon}_{\Xi_i f} + \varepsilon_{\Psi_i f} = \tau_{if}
\end{aligned} \tag{32}$$

where $P_{F_i f} \in \mathbb{R}^{\sigma_{F_i}}$, $P_{\Xi_i f} \in \mathbb{R}^{\sigma_{\Xi_i}}$, $P_{\Psi_i f} \in \mathbb{R}^{\sigma_{\Psi_i}}$, $\varepsilon_{F_i f} \in \mathbb{R}^{N_i}$, $\varepsilon_{\Xi_i f} \in \mathbb{R}^{N_i}$, $\varepsilon_{\Psi_i f} \in \mathbb{R}^{N_i}$, and $\tau_{if} \in \mathbb{R}^{N_i}$ are the filtered version of $P_{\Xi_i}$, $P_{\Psi_i}$, $P_{F_i}$, $\varepsilon_{F_i}$, $\varepsilon_{\Xi_i}$, $\varepsilon_{\Psi_i}$, and $\tau_i$, respectively, and given as follows:

$$\begin{cases}
b_i\dot{P}_{F_i f} + P_{F_i f} = P_{F_i} & b_i\dot{\varepsilon}_{F_i f} + \varepsilon_{F_i f} = \varepsilon_{F_i} \\
b_i\dot{P}_{\Xi_i f} + P_{\Xi_i f} = P_{\Xi_i} & b_i\dot{P}_{\Psi_i f} + P_{\Psi_i f} = P_{\Psi_i} \\
b_i\dot{\varepsilon}_{\Xi_i f} + \varepsilon_{\Xi_i f} = \varepsilon_{\Xi_i} & b_i\dot{\varepsilon}_{\Psi_i f} + \varepsilon_{\Psi_i f} = \varepsilon_{\Psi_i} \\
b_i\dot{\tau}_{if} + \tau_{if} = \tau_i
\end{cases} \tag{33}$$

where $b_i$ is a positive constant, $P_{F_i}(0) = 0$, $\varepsilon_{F_i}(0) = 0$, $P_{\Xi_i f}(0) = 0$, $P_{\Psi_i f}(0) = 0$, $\varepsilon_{\Xi_i f}(0) = 0$, $\varepsilon_{\Psi_i f}(0) = 0$, and $\tau_i(0) = 0$. Then, the filtered dynamics can be rewritten as

$$\tau_{if} = W_i^T S_i(Z_i) + \varepsilon_i \tag{34}$$

where $W_i = [W_{F_i}^T, \psi_i^T]^T \in \mathbb{R}^{\sigma_i \times N_i}$ and $\psi_i = [W_{\Xi_i}^T, W_{\Psi_i}^T]^T \in \mathbb{R}^{\sigma_{Y_i} \times N_i}$ are the optimal weight matrices of the FLS, $S_i(Z_i) = [P_{F_{if}}^T(z_i), P_{Y_i}^T(c_i)]^T \in \mathbb{R}^{\sigma_i}$, and $P_{Y_i}(c_i) = [\frac{P_{\Xi_i}^T - P_{\Xi_i f}^T}{b_i}, P_{\Psi_i f}^T]^T \in \mathbb{R}^{\sigma_{Y_i}}$ is the fuzzy basis function, $\sigma_i = \sigma_{F_i} + \sigma_{Y_i}$ with $\sigma_{Y_i}$ being the number of fuzzy rules; $\varepsilon_i = \varepsilon_{F_{if}} + \varepsilon_{Y_i} \in \mathbb{R}^{N_i}$ and $\varepsilon_{Y_i} = \frac{\varepsilon_{\Xi_i} - \varepsilon_{\Xi_i f}}{b_i} + \varepsilon_{\Psi_i f} \in \mathbb{R}^{\Psi_i}$ are the approximation errors. To derive the parameter estimation of $W_i$, we design the auxiliary filter matrices $\mathcal{L}_i \in \mathbb{R}^{\sigma_{Y_i} \times \sigma_{Y_i}}$, $\mathcal{Q}_i \in \mathbb{R}^{\sigma_{Y_i} \times N_i}$, and $\mathcal{V}_i \in \mathbb{R}^{\sigma_{Y_i} \times N_i}$ as

$$\begin{cases}
\dot{\mathcal{L}}_i = -\delta_i\mathcal{L}_i + S_i(z_i)S_i^T(z_i), & \mathcal{L}_i(0) = 0 \\
\dot{\mathcal{Q}}_i = -\delta_i\mathcal{Q}_i + S_i(z_i)\tau_{if}^T, & \mathcal{Q}_i(0) = 0 \\
\mathcal{V}_i = \mathcal{L}_i\hat{W}_i - \mathcal{Q}_i
\end{cases} \tag{35}$$

where $\delta_i$ is a positive constant. The solutions of $\mathcal{L}_i$ and $\mathcal{Q}_i$ are derived by integrating on both sides of (35) as

$$\begin{cases}
\mathcal{L}_i(t) = \int_0^t e^{-\delta_i(t-r)} S_i(z_i(r))S_i(z_i(r))^T dr \\
\mathcal{Q}_i(t) = \int_0^t e^{-\delta_i(t-r)} S_i(z_i(r))^T \tau_i dr.
\end{cases} \tag{36}$$

From the definition of $\mathcal{V}_i$, $\mathcal{L}_i$, and $\mathcal{Q}_i$ in (35) and (36), we have

$$\mathcal{V}_i = \mathcal{L}_i\hat{W}_i - \mathcal{L}_i W_i + \chi_i = \mathcal{L}_i\tilde{W}_i + \chi_i \tag{37}$$

where $\chi_i = -\int_0^t \exp(-\delta_i(t-r))S_i(z_i(r))\varepsilon_i(r)dr$. Since $\varepsilon_i$ and the basis function $S_i(z_i)$ are bounded, the $\chi_i$ is also bounded and satisfies that $\chi_i \le \bar{\chi}_i$, where $\bar{\chi}_i$ is the upper bound of $\chi_i$. Then, the FLS weight updating law $\dot{\hat{W}}_i$ is designed as follows:

$$\dot{\hat{W}}_i = -\Gamma_i\left(M_i S_{F_i}(z_i)e_{q_i}^T + \gamma_i\frac{\mathcal{L}_i^T\mathcal{V}_i}{||\mathcal{V}_i||}\right) \tag{38}$$

where $M_i = \begin{bmatrix} I_{\sigma_{F_i} \times \sigma_{F_i}} \\ 0_{\sigma_{Y_i} \times \sigma_{F_i}} \end{bmatrix}$ and $\gamma_i$ is a positive constant.

## C. Stability Analysis

The stability analysis of the proposed control algorithm is established by the following theorem.

*Theorem 2:* Consider the dual-arm robot system grasping a common object in (12). Assume that the regressor matrices $R_i(q_i, \dot{q}_i)$ and $P_i(Z_i)$ satisfy the PE condition. Then, the adaptive control input $\tau_{d_i}$ developed in (24) with the auxiliary controllers $\dot{q}_{d_i}$ in (19), as well as the parameter adaptation law (28) and the FLS weight adaptation law in (38), can guarantee that all the signals in the closed-loop system are uniformly ultimately bounded, the tracking error $e_x$ converges to a small residual set around zero, and the estimate error $\tilde{\phi}_i$ and $\tilde{W}_i$ could converge to a small neighborhood around zero.

[Proof omitted]

Theorem 2 shows that the tracking error $e_{q_i}$ could converge to a small neighborhood of zero. For the estimated parameters $\hat{W}_i$, however, they may not converge to their optimal values since the PE condition of the FLS is not easy to satisfy. According to SLA in (17), the FLS in (23) and (31) can be expressed using localized Gaussian fuzzy basis functions as

$$\begin{cases}
F_{ij\xi}(z_i) = W_{F_{ij\xi}}^T P_{F_{ij\xi}} + \varepsilon_{F_{ij\xi}} \\
\Xi_{ij\xi}(z_{c_i}) = W_{\Xi_{ij\xi}}^T P_{\Xi_{ij\xi}} + \varepsilon_{\Xi_{ij\xi}} \\
\Psi_{ij\xi}(z_{d_i}) = W_{\Psi_{ij\xi}}^T P_{\Psi_{ij\xi}} + \varepsilon_{\Psi_{ij\xi}}
\end{cases} \tag{58}$$

where $P(\cdot)_{ij\xi}$ and $W(\cdot)_{ij\xi}$ are the subvectors of $P_{(\cdot)}$ and $W_{(\cdot)}$, whose centers are close to the reference trajectory $\varphi_{i\xi} = \{z_{i\xi}, z_{c_i\xi}, z_{d_i\xi}\}$. Then, (34) can be rewritten as $\tau_{ij} = W_{ij\xi}^T P_{ij\xi}(Z_i) + \varepsilon_{ij\xi}$, where $W_{ij\xi} = [W_{F_{ij\xi}}^T, W_{\Xi_{ij\xi}}^T, W_{\Psi_{ij\xi}}^T]^T$ and $P_{ij\xi}(Z_i) = [P_{F_{ijf}\xi}^T, (P_{\Xi_{ij}\xi}^T - P_{\Xi_{ijf}\xi}^T)/2, P_{\Psi_{ijf}\xi}^T]^T$. Since the elements in $P(\cdot)_{ij\xi}$ are activated, we can obtain that the regressors $P_{F_{ij}\xi}$, $P_{\Xi_{ij}\xi}$, $P_{\Psi_{ij}\xi}$, and $P_{ij\xi}$ satisfy the PE condition. For the subvector of FLS weight $\hat{W}_{ij\xi}$, its adaptation law can be designed as

$$\dot{\hat{W}}_{ij\xi} = -\Gamma_{ij\xi}\left(P_{F_{ij\xi}}e_{q_{ij}}^T + \gamma_i\frac{\mathcal{L}_{ij\xi}^T\mathcal{V}_{ij\xi}}{||\mathcal{V}_{ij\xi}||}\right) \tag{59}$$

where $P_{F_{ij\xi}}$, $\mathcal{V}_{ij\xi}$, and $\mathcal{L}_{ij\xi}$ are elements of the "subvector" version of $P_{F_i}$, $\mathcal{V}_i$, and $\mathcal{L}_i$. Similar to (35) and (36), we have

$$\begin{aligned}
\mathcal{L}_{ij\xi}(t) &= \int_0^t e^{-\delta_i(t-r)} P_{ij\xi}(Z_i(r))P_{ij\xi}^T(Z_i(r))dr \\
\mathcal{Q}_{ij\xi}(t) &= \int_0^t e^{-\delta_i(t-r)} P_{ij\xi}^T(Z_i(r))\tau_{ij}dr \\
\mathcal{V}_{ij\xi}(t) &= \mathcal{L}_{ij\xi}\tilde{W}_{ij\xi} + \chi_{ij\xi}
\end{aligned} \tag{60}$$

where $\chi_{ij\xi} = -\int_0^t \exp(-\delta_i(t-r))P_{ij\xi}(Z_i(r))\varepsilon_{ij\xi}(r)dr$.

*Theorem 3:* Consider the dual-arm robot system in (12) and provide the auxiliary controllers $\dot{q}_{d_i}$ in (20). Then, for any recurrent trajectory $\varphi_\xi(Z_i)$ starting from the initial condition $Z_i(0) \in \Omega_0$ (where $\Omega_0$ is a properly chosen compact set), the adaptive control input $\tau_i$ developed in (24) with the parameter adaptation law in (28) and the FLS weight adaptation law in (59) can guarantee that the tracking error $e_x$ exponentially converges to a small residual set around zero in FT, the estimation error $\tilde{\phi}_1$, $\tilde{\phi}_2$, could converge to a small neighborhood around zero in FT, and the estimated parameters $\hat{W}_i$ converge to small neighborhoods of their optimal values in FT.

[Proof omitted]

*Remark 4:* Note that for parameter estimation, the PE (or PPE) condition should be fulfilled to guarantee the convergence of the estimation errors. Also, in practical robot control implementations, some unknown factors such as friction, actuator nonlinearities, nonrigid grasping, and external disturbances may exist. These factors could affect the parameter estimation performance and may degrade the control performance. Further investigation together with experimental studies shall be made in our future work.
