# II. PROBLEM FORMULATION AND MODELING PROCEDURE

## A. Problem Formulation

Consider a bimanual robot grasping a common object; our objective is to design a robot controller such that the manipulated object could track a desired trajectory $x_d$ specified in the task space, as shown in Fig. 1, while simultaneously guarantee the following.

[Fig. 1: Overview of the dual-arm robot manipulated a common object.]

1) The tracking errors fall into the predefined bounds to achieve tailored tracking performances.

2) All the signals in the closed-loop bimanual robot system remain GUUB.

3) The internal forces between the end-effectors and the object converge to a small neighborhood of specified values.

## B. Modeling of the Bimanual Robot

The position and orientation of the manipulated object could be defined by a vector $x \in \mathbb{R}^{N_0}$, where $N_0$ is the object's degree of freedom (DOF). Assume that both arms grasp the object rigidly so that there is no relative motion in between the object and the end-effectors. Then, based on the forward kinematics of robot manipulator, the relations between task space and robot joint space can be calculated in the following manner:

$$x = p_i(q_i), \quad \dot{x} = \dot{p}_i(q_i) = J_i(q_i)\dot{q}_i \tag{1}$$

where $q_i \in \mathbb{R}^{N_i}$ and $\dot{q}_i \in \mathbb{R}^{N_i}$ are vectors of joint variable and joint velocity of the $i$th robotic arm, respectively, and $N_i$ is the DOF of the $i$th robotic arm. $p_i$ is a continuous function, and $J_i(q_i)$ is the Jacobian matrix. The following assumptions are considered to facilitate the modeling procedure of the bimanual robot system.

*Assumption 1:* The dynamics of the robot manipulators are uncertain, while the kinematics is accurately available. The robotic arms are operating away from any singular configurations during the motion.

*Assumption 2:* The rigid object would not be deformed by the exerted forces.

Then, the dynamics of each robot arm are described in the following Lagrangian form:

$$M_i(q_i)\ddot{q}_i + C_i(q_i,\dot{q}_i)\dot{q}_i + G_i(q_i) = \tau_i + J_{e_i}^T(q_i)F_{e_i} \tag{2}$$

where $M_i(q_i) \in \mathbb{R}^{N_i \times N_i}$, $C_i(q_i,\dot{q}_i) \in \mathbb{R}^{N_i \times N_i}$, and $G_i(q_i) \in \mathbb{R}^{N_i}$ are the inertial matrix, Coriolis and centrifugal matrix, and gravity vector, respectively. $J_{e_i}^T(q_i)$ represents the robotic arm's Jacobian matrix, while $\tau_i \in \mathbb{R}^{N_i}$ is the joint torque, and $F_{e_i} \in \mathbb{R}^{N_0}$ is the force vector exerted at end-effector. The dynamics of the object's motion can be described as

$$M_o(x)\ddot{x} + C_o(x,\dot{x})\dot{x} + G_o(x) = F_o \tag{3}$$

where $M_o(x)$, $C_o(x,\dot{x})$, and $G_o(x)$ denote the inertial, Coriolis and centrifugal matrix, and the gravitational vector of manipulated object, respectively, while $F_o \in \mathbb{R}^{N_0}$ is the resulting force given as follows:

$$F_o = -F_{oe_1} - F_{oe_2}, \quad F_{oe_i} = f_i + f_{o_i} \tag{4}$$

where $F_{oe_i}$ is the interaction force applied on the end-effector of the $i$th robotic arm. $F_{oe_i}$ are decomposed into an external force $f_{o_i}$ and an internal force $f_i$, where the external forces $f_{oi}$ derive the motion of the object, and the internal forces $f_i$ cancel with each other and satisfy the constraint $f_1 + f_2 = 0_{[n]}$. Combination of (3) and (4) yields

$$f_i = F_{oe_i} - D_i(t)(f_{o_1} + f_{o_2}) \tag{5}$$

where $D_i(t) \in \mathbb{R}^{N_0 \times N_0}$ is the object load distribution matrix satisfying $D_1(t) + D_2(t) = I_{N_0}$, where $I_{N_0} \in \mathbb{R}^{N_0 \times N_0}$ is an identity matrix.

Combination of (2)–(5) and the kinematic (1) yields a compact form below:

$$\tau_i = \mathcal{M}_i(q_i)\ddot{q}_i + \mathcal{C}_i(q_i,\dot{q}_i)\dot{q}_i + \mathcal{G}_i(q_i) - J_i^T(q_i)f_i \tag{6}$$

where $\mathcal{M}_i = M_i + D_i\mathcal{M}_o$, $\mathcal{M}_o = J_i^T M_o J_i$, $\mathcal{C}_i = C_i + D_i(M_D + \mathcal{C}_o)$, $\mathcal{C}_o = J_i^T C_o J_i$, $M_D = J_i^T\mathcal{M}_o\dot{J}_i$, $\mathcal{G}_i = G_i + D_i\mathcal{G}_o$, $\mathcal{G}_o = J_i^T G_o$. To be self-contained, the fundamental properties of robot manipulator dynamics, which will be used later for control design and analysis, are described below.

*Property 1 [Ref-10]:* The skew-symmetric matrix $2\mathcal{C}_i(q_i,\dot{q}_i) - [\dot{\mathcal{M}}_i(q_i) - \dot{D}_i(t)\mathcal{M}_o(q_i,\dot{q}_i)]$ satisfies that

$$\partial^T\left\{\left(2\mathcal{C}_i(q_i,\dot{q}_i) - \dot{\mathcal{M}}_i(q_i)\right) - \dot{D}_i(t)\mathcal{M}_o(q_i,\dot{q}_i)\right\}\partial = 0, \forall\partial.$$

*Property 2 [Ref-10]:* The matrix $\dot{D}_i(t)\mathcal{M}_0(q_i)$ is bounded and uniformly continuous and satisfies the following inequality:

$$\|\dot{D}_i(t)\mathcal{M}_0(q_i)\| \leq 2\varrho, \quad \forall t \geq 0 \tag{7}$$

where $\varrho$ is a positive constant.

# III. CONTROL DESIGN

Before proceeding to the control design, let us introduce the following tracking error signals:

$$e = x - x_d, \quad z_i = \dot{q}_i - \alpha_i \quad i = 1, 2 \tag{8}$$

where $e = [e_1, e_2, \ldots, e_{N_0}] \in \mathbb{R}^{N_0}$ stands for the position tracking error of the manipulated object, $z_i = [z_{i1}, z_{i2}, \ldots, z_{iN_i}] \in \mathbb{R}^{N_i}$ stand for the velocity tracking error of each robotic arm in joint space, $\alpha_i$ is a virtual controller to be specified in (19), and $x_d$ is the reference trajectory of the manipulated object. Our control strategy is illustrated in Fig. 2.

[Fig. 2: Framework for the bimanual robot controller.]

## A. Specification on Requirement for Tracking Performance

To specify tracking performance, especially transient performance (e.g., overshoot, undershoot, and coverage rate), we construct a series of smoothly decreasing functions $\phi(t) = [\phi_1, \phi_2, \ldots, \phi_{N_0}]$ to shape the motion of the object as

$$\phi_k(t) = (\rho_{0k} - \rho_{\infty k})e^{-a_k t} + \rho_{\infty k} \tag{9}$$

where $\rho_{0k}$, $\rho_{\infty k}$, and $a_k$ $(k = 1, 2, \ldots, N_0)$ are properly chosen positive constants. Let us define $\varphi_{a,k}(t) = -\beta_{1k}\phi_k(t)$ and $\varphi_{b,k}(t) = \beta_{2k}\phi_k(t)$, with positive constants $\beta_{1k}$ and $\beta_{2k}$ to be specified by the designer.

*Remark 1:* The functions $\varphi_{a,k}(t)$ and $\varphi_{b,k}(t)$ specify the tracking transient response, i.e., the exponential term $a_k$ regulates the required convergence rate of tracking errors, $\beta_{1k}\rho_{0k}$ and $-\beta_{2k}\rho_{0k}$ define the maximum overshoot and undershoot, and $-\beta_{1k}\rho_{\infty k}$ and $\beta_{2k}\rho_{\infty k}$ regulate the bounds of the steady errors, as shown in Fig. 3. This implies that we are able to regulate both transient and steady-state performance by properly choosing parameters $\beta_{1k}$, $\beta_{2k}$, $\rho_{0k}$, $\rho_{\infty k}$, and $a_k$.

[Fig. 3: Relationship between the tracking error $e_k(t)$ and the performance function.]

The following coordinate transformation of tracking errors will be used in the later design:

$$\begin{aligned}
\xi_a &= \left[\frac{e_1}{\varphi_{a,1}}, \ldots, \frac{e_{N_0}}{\varphi_{a,N_0}}\right]^T \quad \xi_b = \left[\frac{e_1}{\varphi_{b,1}}, \ldots, \frac{e_{N_0}}{\varphi_{b,N_0}}\right]^T \\
\xi_k &= h_k(e_k)\xi_{b,k} + (1 - h_k(e_k))\xi_{a,k}
\end{aligned} \tag{10}$$

where $\xi_{a,k}$ and $\xi_{b,k}$ are the $k$th element of the vectors $\xi_a$ and $\xi_b$, respectively, and $h_k(e_k)$ is defined as

$$h_k(e_k) = \begin{cases} 1, & e_k \geq 0 \\ 0, & \text{otherwise.} \end{cases} \tag{11}$$

## B. Controller Design Using BLF and Backstepping

Inspired by the work [Ref-40], an asymmetric time-varying barrier function is constructed for the $i$th robotic arm as

$$V_{i1} = \sum_{k=1}^{N_0}\left(\frac{h_k}{2}\ln\frac{1}{1 - \xi_{b,k}^2} + \frac{1 - h_k}{2}\ln\frac{1}{1 - \xi_{a,k}^2}\right). \tag{12}$$

The differentiation of (12) with respect to time gives us

$$\dot{V}_{i1} = \sum_{k=1}^{N_0}\left(\frac{h_k}{1 - \xi_{b,k}^2}\xi_{b,k}\dot{\xi}_{b,k} + \frac{1 - h_k}{1 - \xi_{a,k}^2}\xi_{a,k}\dot{\xi}_{a,k}\right). \tag{13}$$

According to definitions of $\xi_{a,k}$ and $\xi_{b,k}$, and substituting (8) into (13), we have

$$\begin{aligned}
\dot{V}_{i1} = {}& \sum_{k=1}^{N_0}\left(\frac{\xi_k^2}{(1 - \xi_k^2)e_k}\dot{e}_k\right) \\
& + \sum_{k=1}^{N_0}\left(\frac{(1 - h_k)\xi_{a,k}^2}{(1 - \xi_{a,k}^2)}\frac{\dot{\varphi}_{a,k}}{\varphi_{a,k}} + \frac{h_k\xi_{b,k}^2}{(1 - \xi_{b,k}^2)}\frac{\dot{\varphi}_{b,k}}{\varphi_{b,k}}\right).
\end{aligned} \tag{14}$$

Then, by defining a transient control vector

$$P = \left[\frac{\xi_1^2}{(1 - \xi_1^2)e_1}, \frac{\xi_2^2}{(1 - \xi_2^2)e_2}, \ldots, \frac{\xi_{N_0}^2}{(1 - \xi_{N_0}^2)e_{N_0}}\right]^T \tag{15}$$

and substituting it into (14), we rewrite $\dot{V}_{i1}$ as follows:

$$\dot{V}_{i1} = P^T\dot{e} + \sum_{k=1}^{N_0}\left(\frac{(1 - h_k)\xi_{a,k}^2}{(1 - \xi_{a,k}^2)}\frac{\dot{\varphi}_{a,k}}{\varphi_{a,k}} + \frac{h_k\xi_{b,k}^2}{(1 - \xi_{b,k}^2)}\frac{\dot{\varphi}_{b,k}}{\varphi_{b,k}}\right). \tag{16}$$

Note that the relation between $\dot{x}$ and $\dot{q}_i$ as specified in (1) always hold. According to the definitions of $e$ and $z_i$ in (8), we have

$$\dot{e} = J_i(q)(z_i + \alpha_i) - \dot{x}_d, \quad i = 1, 2. \tag{17}$$

Substituting (17) into (16) yields

$$\begin{aligned}
\dot{V}_{i1} = {}& P^T(J_i(q)(z_i + \alpha_i) - \dot{x}_d) \\
& + \sum_{k=1}^{N_0}\left(\frac{(1 - h_k)\xi_{a,k}^2}{(1 - \xi_{a,k}^2)}\frac{\dot{\varphi}_{a,k}}{\varphi_{a,k}} + \frac{h_k\xi_{b,k}^2}{(1 - \xi_{b,k}^2)}\frac{\dot{\varphi}_{b,k}}{\varphi_{b,k}}\right).
\end{aligned} \tag{18}$$

Then, let us design a virtual controller $\alpha_i$ as

$$\alpha_i = J_i^+(q)\left(\dot{x}_d - K_1 e - \sigma(t)e\right) \tag{19}$$

where $J_i^+(q_i)$ is the Moore–Penrose inverse of $J_i(q_i)$, $K_1 = \mathrm{diag}\{k_{11}, k_{12}, \ldots, k_{1N_0}\}$, with $k_{1_k}$ being positive constants. And $\sigma(t) = \mathrm{diag}\{\sigma_1(t), \sigma_2(t), \ldots, \sigma_{N_0}(t)\}$ with $\sigma_k(t) = \sqrt{(\frac{\dot{\varphi}_{a,k}}{\varphi_{a,k}})^2 + (\frac{\dot{\varphi}_{b,k}}{\varphi_{b,k}})^2 + k_a}$, where $k_a$ selected as a positive parameter that ensures the boundedness of $\dot{\alpha}_i$ when $\dot{\varphi}_{a,k}(t)$ and $\dot{\varphi}_{b,k}(t)$ are zero. Substituting (19) into (18) yields

$$\begin{aligned}
\dot{V}_{i1} = {}& P^T J_i(q)z_i - P^T(K_1 e + \sigma(t)e) \\
& + \sum_{k=1}^{N_0}\left(\frac{h_k\xi_{b,k}^2}{(1 - \xi_{b,k}^2)}\left(\frac{\dot{\varphi}_{b,k}}{\varphi_{b,k}}\right) + \frac{(1 - h_k)\xi_{a,k}^2}{(1 - \xi_{a,k}^2)}\left(\frac{\dot{\varphi}_{a,k}}{\varphi_{a,k}}\right)\right).
\end{aligned} \tag{20}$$

Note that the following inequality holds:

$$\sigma_k(t) - h_k\frac{\dot{\varphi}_{a,k}}{\varphi_{a,k}} - (1 - h_k)\frac{\dot{\varphi}_{b,k}}{\varphi_{b,k}} \geq 0. \tag{21}$$

Using the definition of $P$ in (15) and in terms of (21), (20) can be rewritten as

$$\dot{V}_{i1} \leq -\sum_{k=1}^{N_0}k_{1_k}\frac{\xi_k^2}{(1 - \xi_k^2)} + P^T J_i(q)z_i. \tag{22}$$

## C. Global Adaptive NN (GANN) Control

### 1) Radial Basis Function Neural Network (RBFNN) [Ref-42]:

In this paper, the following RBFNNs are used to approximate a continuous vector function $F(Z) = [f_1(Z), f_2(Z), \ldots, f_n(Z)]^T \in \mathbb{R}^n$,

$$\hat{F}(Z) = \hat{W}^T S(Z) \tag{23}$$

where $\hat{F}(Z) \in \mathbb{R}^n$ is the estimate of $F(Z)$, $Z \in \Omega_Z \subset \mathbb{R}^q$ is NN inputs vector, and $q$ denotes the demonstration of the input; $\hat{W} = [\hat{W}_1, \hat{W}_2, \ldots, \hat{W}_n] \in \mathbb{R}^{n \times l}$ is the estimation of NN optimal weight matrix $W^*$, and $l$ is the number of NN nodes. $S(Z) = [s_1(Z), s_2(Z), \ldots, s_l(Z)]^T \in \mathbb{R}^l$ is the regressor vector, with $s_i(\cdot)$ being a radial basis function. In general, the most commonly used Gaussian radial basis functions are employed as follows:

$$s_i(\|Z - \mu_i\|) = \exp\left[\frac{-(Z - \mu_i)^T(Z - \mu_i)}{\vartheta_i^2}\right] \tag{24}$$

where $\mu_i$ $(i = 1, \ldots, l)$ are distinct points in state space, $\mu_i = [\mu_{i1}, \mu_{i2}, \ldots, \mu_{iq}]^T$ is the center of the neural and $\vartheta_i$ is the Gaussian function's width. It has been established that, with sufficiently large node number, an arbitrary continuous function $F(Z)$ can be approximated by the RBFNN (23) over a compact set $\Omega_Z$ as

$$F(Z) = W^{*T}S(Z) + \varepsilon(Z) \;\; \forall Z \in \Omega_Z \tag{25}$$

where $W^*$ is an ideal constant weight vector, and $\varepsilon(Z) \in \mathbb{R}^n$ is the approximation error. There exist ideal weight vector $W^*$ such that $|\varepsilon(Z)| < \varepsilon^*$ with constant $\varepsilon^* > 0$ for all $Z \in \Omega_Z$.

### 2) Global NN Control Design:

Let us define a positive Lyapunov function as

$$V_{i2} = V_{i1} + \frac{1}{2}z_i^T\mathcal{M}_i z_i. \tag{26}$$

Substituting (6) and (8) into its derivative, and considering Properties 1 and 2, we can derive from (26) that

$$\begin{aligned}
\dot{V}_{i2} \leq {}& \dot{V}_{i1} + \varrho_i z_i^T z_i \\
& + z_i^T(\tau_i - \mathcal{M}\dot{\alpha}_i - \mathcal{C}_i\alpha_i - \mathcal{G}_i + J_i^T(q_i)f_i)
\end{aligned} \tag{27}$$

where $\mathcal{M}_i$, $\mathcal{G}_i$, and $\mathcal{C}_i$ are abbreviations of $\mathcal{M}_i(q)$, $\mathcal{G}_i(q)$, and $\mathcal{C}_i(q,\dot{q})$, respectively, and $\varrho_i$ is a positive constant specified in (7).

Considering the dynamics of robot in (6), we reformulate it by using a function vector $F_i(Z_i) \in \mathbb{R}^{N_i}$ as

$$F_i(Z_i) = -(\mathcal{M}\dot{\alpha}_i + \mathcal{C}_i\alpha_i + \mathcal{G}_i) \tag{28}$$

where $F_i(Z_i) = [f_{i,1}(Z_i), f_{i,2}(Z_i), \ldots, f_{i,N_i}(Z_i)]^T$, $Z_i = [q_i^T, \dot{q}_i^T, \alpha_i^T, \dot{\alpha}_i^T]^T \in \mathbb{R}^{\nu_i}$, with $\nu_i = 4N_i$. It should be noted that, for the functions $f_{i,j}(Z_i) \in \mathbb{R}$, $j = 1, 2, \ldots, N_i$, there exist known bounded nonnegative smooth functions $f_{i,j}^U(Z_i)$ such that $|f_{i,j}(Z_i)| \leq f_{i,j}^U(Z_i), \forall Z \in \mathbb{R}^{\nu_i}$.

Applying RBFNN described in Section III-C, we see that over a compact set $\Omega_{i1}$

$$\hat{F}_i(Z_i) = \hat{W}_i^T S_i(Z_i) + \varepsilon_i \tag{29}$$

where $\hat{W}_i = [\hat{W}_{i,1}, \hat{W}_{i,2}, \ldots, \hat{W}_{i,N_i}]^T \in \mathbb{R}^{l_i \times N_i}$ is the estimation of optimal neural weight matrix $W_i^*$, and $\hat{W}_{i,j} = [\hat{\omega}_{i,j1}, \hat{\omega}_{i,j1}, \ldots, \hat{\omega}_{i,jl_i}] \in \mathbb{R}^{l_i}$, $S_i(Z_i) \in \mathbb{R}^{l_i}$ is the basis vector function, with $l_i$ being the NN node number, and $\varepsilon_i$ is the NN construction error satisfying $|\varepsilon_i| < \bar{\varepsilon}_i$.

Prior to proceeding to the control design, let us introduce a set of smooth switching functions $Q_i(Z_i) \in \mathbb{R}^{N_i \times N_i}$ as

$$Q_i(Z_i) = \mathrm{diag}\Big(M_{i1}(Z_i), M_{i2}(Z_i), \ldots, M_{iN_i}(Z_i)\Big) \tag{30}$$

where $M_{ij}(Z_i) = \prod_{c=1}^{\nu_i} m(z_{ic})$, and $m(z_{ic})$ is designed as

$$m(z_{ic}) = \begin{cases}
1, & |z_{ic}| < d_{1,ic} \\
\frac{d_{2,ic}^2 - z_{ic}^2}{d_{2,ic}^2 - d_{1,ic}^2}e^{\left(\frac{z_{ic}^2 - d_{1,ic}^2}{\omega_i\left(d_{2,ic}^2 - d_{1,ic}^2\right)}\right)^2}, & \text{otherwise} \\
0, & |z_{ic}| > d_{2,ic}
\end{cases} \tag{31}$$

where $d_{1,ic}$ and $d_{2,ic}$ are positive constants satisfying $0 < d_{1,ic} < d_{2,ic}$, and $\omega_i$ are positive constants with $\omega_i \geq 1$.

*Remark 2:* The switching function $m(\cdot)$ is scaled to $m(\cdot) = 1$ in the compact set $\Omega_1$ and $m(\cdot) = 0$ outside the domain $\Omega_2$, as shown in Fig. 4. Therefore, by scaling the NN output to zero outside $\Omega_2$, the switching function extends the compact set on which the approximation (25) holds to the whole space $\mathbb{R}^{\nu_i}$, and the adaptive NN control remains effective when the NN inputs leave the neural active region.

[Fig. 4: Global tracking performance.]

Then, the adaptive global NN robot control law is designed as

$$\begin{aligned}
\tau_i = {}& -K_{2i}z_i - J_i^T(q_i)P - J_i^T(q_i)f_{d_i} - Q_i(Z_i)\Phi_i^a \\
& - (1 - Q_i(Z_i))\Phi_i^b
\end{aligned} \tag{32}$$

where $K_{2i} = \mathrm{diag}\{k_{2,i1}, k_{2,i2}, \ldots, k_{2,iN_i}\}$ is an designed positive definite diagonal matrix, $f_{di}$ is the desired internal force, and $P$ is the transient controller specified in (15). $\Phi_i^a$ and $\Phi_i^b$ are designed as

$$\Phi_i^a = \hat{F}_i(Z_i), \quad \Phi_i^b = F_i^U(Z_i)\Gamma_i\left(\frac{F_i^U(Z_i)z_i}{\varpi}\right) \tag{33}$$

where $\hat{F}_i$ is the estimate of $F_i$, and $F_i^U = \mathrm{diag}\{f_{i,1}^U(Z_i), f_{i,2}^U(Z_i), \ldots, f_{i,N_i}^U(Z_i)\}$, $\Gamma_i(\frac{F_i^U(Z_i)z_i}{\varpi}) = [\tanh(\frac{F_i(Z_i)z_{i1}}{\varpi}), \tanh(\frac{F_i(Z_i)z_{i2}}{\varpi}), \ldots, \tanh(\frac{F_i(Z_i)z_{iN_i}}{\varpi})]^T$, with $\varpi$ being a positive parameter.

The NN weight adaptive law is designed as

$$\dot{\hat{W}}_i = \Theta_i(Q_i(Z_i)S(Z_i)z_i - \gamma_i\hat{W}_i) \tag{34}$$

where $\Theta_i$ is a positive-definite matrix, and $\gamma_i$ is a positive constant.

*Remark 3:* The controller proposed in (32) consists of an adaptive NN controller $\Phi_i^a$ and an extra robust controller $\Phi_i^a$. When the tracking runs in the NN active domain $\Omega_1$, the term $\Phi_i^a$ plays a decisive role; once the NN runs out of the $\Omega_2$, the extra robust term $\Phi_i^b$ compensates for the approximation error left by $\Phi_i^a$ and will pull the state back. If the NN runs in the domain between the $\Omega_2$ and $\Omega_1$, both terms work and will pull the state back to the compact set $\Omega_1$.

Consider the following Lyapunov function:

$$V_i = V_{i2} + \frac{1}{2}\sum_{j=1}^{N_i}\tilde{W}_{i,j}^T\Theta_i^{-1}\tilde{W}_{i,j} \tag{35}$$

where $\tilde{(*)} = \hat{(*)} - (*)$. Taking the derivative of (35) along time, and considering the control law (32) and the adaptive law (34), yields

$$\begin{aligned}
\dot{V}_i = {}& \dot{V}_{i1} + z_i^T\Big(-K_{2i}z_i + \varrho_i z_i - J_i^T(q_i)P + J_i^T(q_i)\tilde{f}_i\Big) \\
& + z_i^T\Big(-Q_i(Z_i)\Phi_i^a - (I - Q_i(Z_i))\Phi_i^b + F_i(Z_i)\Big) \\
& + \sum_{j=1}^{N_i}\tilde{W}_{i,j}^T\Theta_i^{-1}\dot{\hat{W}}_{i,j}
\end{aligned} \tag{36}$$

where $\tilde{f}_i = f_i - f_{di}$. Substituting (29), (33), and (34) into (36), we have

$$\begin{aligned}
\dot{V}_i \leq {}& \dot{V}_{i1} + z_i^T(-K_{2i}z_i - J_i^T(q_i)P + J_i^T(q_i)\tilde{f}_i + \varrho_i z_i) \\
& + \sum_{j=1}^{N_i}\left(z_{ij}f_{i,j}^U - z_{ij}f_{i,j}^U\tanh\left(\frac{z_{ij}f_{i,j}^U}{\varpi}\right)\right) \\
& + \sum_{j=1}^{N_i}\left(-\gamma_i\tilde{W}_{i,j}^T(W_{ij}^* + \tilde{W}_{i,j}) + z_{ij}\varepsilon_{ij}\right).
\end{aligned} \tag{37}$$

Note that the following inequalities hold in terms of Young's inequality:

$$\begin{aligned}
-\tilde{W}_{i,j}^T(W_{ij}^* + \tilde{W}_{i,j}) &\leq -\frac{1}{2}||\tilde{W}_{i,j}||^2 + \frac{1}{2}||W_{i,j}{}^*||^2 \\
z_{ij}\varepsilon_{ij} &\leq \frac{1}{2}z_{ij}^2 + \frac{1}{2}\varepsilon_{ij}^2.
\end{aligned} \tag{38}$$

And the following inequality holds for any $\varpi > 0$ and $z \in \mathbb{R}$:

$$0 \leq |z| - z\tanh\left(\frac{z}{\varpi}\right) \leq \kappa\varpi \tag{39}$$

where $\kappa$ is a constant satisfying $\kappa = e^{-(\kappa+1)}$, i.e., $\kappa = 0.2785$.

Substituting (22), (38), and (39) into (37), we have

$$\begin{aligned}
\dot{V}_i \leq {}& -\sum_{k=1}^{N_0}k_{1j}\frac{\xi_k^2}{(1 - \xi_k^2)} + \Big(\dot{e} + (K_1 + \sigma)e\Big)^T\tilde{f}_i \\
& + \sum_{j=1}^{N_i}\left(-\left(k_{2,ij} - \varrho_i - \frac{1}{2}\right)z_{ij}^2 - \frac{1}{2}\gamma_i|||\tilde{W}_{i,j}||^2\right) \\
& + \sum_{j=1}^{N_i}\left(\frac{1}{2}\gamma_i||W_{i,j}{}^*||^2 + \frac{1}{2}\varepsilon_{ij}^2 + \kappa\varpi\right).
\end{aligned} \tag{40}$$

Then, taking the Lyapunov function $V = V_1 + V_2$ and considering the property of internal forces, we have

$$\begin{aligned}
\dot{V} = {}& \dot{V}_1 + \dot{V}_2 \leq \sum_{k=1}^{N_0}\left(-2k_{1_k}\ln\frac{1}{(1 - \xi_k^2)}\right) \\
& + \sum_{i=1}^{2}\sum_{j=1}^{N_i}\left(-k_{c,ij}z_{ij}^2 - \frac{1}{2}\gamma_i|||\tilde{W}_{i,j}||^2\right) \\
& + \sum_{i=1}^{2}\sum_{j=1}^{N_i}\left(\frac{1}{2}\gamma_i||W_{i,j}{}^*||^2 + \frac{1}{2}\varepsilon_{ij}^2 + \kappa\varpi\right)
\end{aligned} \tag{41}$$

where $k_{c,ij} = k_{2,ij} - \varrho_i - \frac{1}{2}$, and the fact $\frac{\xi_k^2}{(1-\xi_k^2)} \geq \ln\frac{1}{(1-\xi_k^2)}$, $\forall|\xi_k| < 1$ has been used.

## D. Stability Analysis

*Theorem 1:* Consider the bimanual robot system in (6), together with the virtual controllers $\alpha_i$ in (19), the control law (32), the adaptation law in (34), and the performance functions in (9). Given initial conditions $e_k$ satisfy $\varphi_{a,k}(0) < e_k(0) < \varphi_{b,k}(0)$, the proposed adaptive control scheme can guarantee the following.

1) The tracking error $e$ are bounded by the predefined function $\varphi_{aj}$.

2) All the tracking signals in the closed-loop system are uniformly ultimately bounded.

3) The tracking error $e$ converges to a small neighborhood of zero.

[Proof omitted]

*Remark 4:* The designed matrices $K_1$ and $K_{c_i}$ in the controller can be chosen simply as positive-definite diagonal matrices. The gains in the NN adaptive law $\Theta_i$ and $\gamma_i$ should be positive. And in terms of (44), if the gains $K_1$, $K_{2_i}$, and $\gamma_i$ are chosen to be relatively small, while $\Theta_i$ chosen relatively large, then the amplitude of tracking error could be made smaller.

*Theorem 2:* The proposed global adaptive NN controller (32) also guarantees that the error of the internal force $\tilde{f}_i$ converges to a small neighborhood of the origin.

[Proof omitted]
