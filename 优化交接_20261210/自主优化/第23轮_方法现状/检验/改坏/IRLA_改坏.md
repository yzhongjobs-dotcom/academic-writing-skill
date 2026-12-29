# II. IMPEDANCE AND TRAJECTORY ADAPTATION

## A. Robot Controller

The dynamics of $n-$link joint manipulator are described as

$$M_m\ddot{x} + V_m(\dot{q}, q)\dot{x} + G(q) = u + f_e \tag{1}$$

where $M_m$, $V_m$, $G$ denote the inertia, centrifugal and gravitational matrices, respectively; $x$ denotes the position and $q$ is the joint angle vector, respectively; $u$ is the control input and $f_e$ is the interaction force.

We design control input $u$ as

$$u = u_1 + u_2 \tag{2}$$

The first part $u_1$ is for trajectory tracking for $x_r$. The error signals $e_x = x - x_r, \quad \dot{e}_x = \dot{x} - \dot{x}_r$, and the sliding surface is

$$\epsilon = \dot{e}_x + \Lambda e_x \tag{3}$$

where $\Lambda$ is a diagonal gain matrix. The tracking controller is to guarantee convergence of the tracking error in Section III.

The second part $u_2$ in (2) is to compensate for the environmental dynamics to guarantee interaction performance. The external force can be defined as

$$f_e = -K_E^*(x - x_E) - D_E^*\dot{x} \tag{4}$$

where $K_E^*$ and $D_E^*$ are experienced stiffness and damping matrices, respectively; $x_E$ is the rest position of the environment. In this paper, $K_E^*$, $D_E^*$ are assumed to be unknown and periodic, that is

$$\begin{aligned} K_E^*(t) &= K_E^*(t + T_o) \\ D_E^*(t) &= D_E^*(t + T_o) \end{aligned} \tag{5}$$

where $T_o$ is the task period. The environmental parameters $K_E^*$ and $D_E^*$ in each session are the same. Thus, we can assume that they are periodic in repeatable tasks, such as polishing the surface.

We design $u_2$ in (2) as

$$u_2 = -K_E(x - x_E) - D_E\dot{x} \tag{6}$$

The control objective of $u_2$ is to make $K_E$ and $D_E$ converge to desired $K_E^*$ and $D_E^*$.

## B. Impedance Adaptation

Substituting (6) into the right hand side of system dynamics (1), we have

$$\begin{aligned} M_m\ddot{x} + V_m(\dot{q}, q)\dot{x} + G(q) - u_1 = \tilde{K}_E x + \tilde{D}_E\dot{x} \\ \tilde{K}_E = K_E^* - K_E \quad \tilde{D}_E = D_E^* - D_E \end{aligned} \tag{7}$$

From the above equation, we can see that the control objective is minimization the impedance and tracking errors. The tracking controller designed later is to minimize the tracking error $\epsilon$, and make the left hand side of (7) become 0. Then, a cost function including impedance errors is defined as

$$J_I = \frac{1}{2}\int_{t-T_o}^{t}(\tilde{K}_E^{\mathrm{T}}Q_K^{-1}\tilde{K}_E + \tilde{D}_E^{\mathrm{T}}Q_D^{-1}\tilde{D}_E)d\varsigma \tag{8}$$

where $Q_K$ and $Q_D$ are positive-definite matrices. The updating laws designed to minimize (8) are

$$\begin{aligned} \Delta K_E(t) &= K_E(t) - K_E(t - T_o) \\ &= Q_K[\epsilon(t)x^{\mathrm{T}}(t) - \alpha K_E(t)] \\ \Delta D_E(t) &= D_E(t) - D_E(t - T_o) \\ &= Q_D[\epsilon(t)\dot{x}^{\mathrm{T}}(t) - \alpha D_E(t)] \end{aligned} \tag{9}$$

where $\alpha$ is the decay parameter.

## C. Adaptation of reference Trajectory

Humans tend to exert a constant force according to the stiffness of the object, and this idea leads to trajectory adaptation [Ref-8]. To make a robot have this behavior, the desired force $f_d$ is maintained by adaptation of the trajectory $x_d$, that can be defined as

$$f_d = -K_E^*(x_d - x_E) - D_E^*\dot{x}_d \tag{10}$$

where $x_d$ and $f_d$ are the desired position and interaction force, respectively. Since $K_E^*$ and $D_E^*$ are unknown and periodic, $x_d$ is unknown and periodic. In this paper, the rest position of the environment is assumed to zero, i.e., $x_E = 0$. In the following, we explain how to design the reference trajectory $x_r$ to learn $x_d$. In particular, we define

$$\begin{aligned} \zeta_d &= K_E^* x_d + D_E^*\dot{x}_d \\ \zeta_r &= K_E x_r + D_E\dot{x}_r \end{aligned} \tag{11}$$

with the updating law, which is driven by the measured force error $f_d - f_e$ and thus does not depend on the estimates $K_E$ and $D_E$,

$$\begin{aligned} \Delta\zeta_r(t) &= \zeta_r(t) - \zeta_r(t - T_o) \\ &= \Gamma^{-\mathrm{T}}Q_r[f_d - \zeta_r(t)] \end{aligned} \tag{12}$$

where $Q_r$ is a positive-definite matrix. Then, the adaptation of $x_r$ is

$$\Delta x_r(t) = x_r(t) - x_r(t - T_o) \tag{13}$$

which is calculated by solving

$$\Delta\zeta_r(t) = K_E\Delta x_r + D_E\Delta\dot{x}_r + \Delta K_E x_r + \Delta D_E\dot{x}_r \tag{14}$$

With updating laws (9) and (12), the cost function can be minimized

$$J_F = \frac{1}{2}\int_{t-T_o}^{t}((\zeta_r - \zeta_d)^{\mathrm{T}}Q_r^{\mathrm{T}}(\zeta_r - \zeta_d))d\varsigma \tag{15}$$

# III. CONTROLLER DESIGN

## A. IRL

A nonlinear system is

$$\dot{\chi} = f(\chi) + g(\chi)\mu \tag{16}$$

Assuming that all states of the above system are measurable and stabilizable on $\Omega$, the tracking control objective is defined as the following cost function

$$J(\chi) = \int_{t}^{\infty}(\chi^{\mathrm{T}}Q\chi + \mu^{\mathrm{T}}R\mu)d\tau \tag{17}$$

where $Q$ and $R$ are weight matrices. The derivative form of (17) with respect to time is

$$0 = r(\chi, \mu(\chi)) + \nabla J_\chi^{\mathrm{T}}(f(\chi) + g(\chi)\mu(\chi)) \tag{18}$$

where $r(\chi, \mu(\chi)) = \chi^{\mathrm{T}}Q\chi + \mu^{\mathrm{T}}R\mu$, and $\nabla J_\chi$ is the function gradient. The above equation (18) is also called the Lyapunov function.

The Hamiltonian equation can be defined as

$$H(\chi, \mu, \nabla J) = r(\chi, \mu(\chi)) + \nabla J_\chi^{\mathrm{T}}(f(\chi) + g(\chi)\mu(\chi)) \tag{19}$$

With the optimal $J^*$, one can obtain

$$0 = \min_{\mu\in\Psi(\Omega)}[H(\chi, \mu, \nabla J^*)] \tag{20}$$

There exists the optimal solution of the given HJB problem, that is

$$\mu^*(\chi) = -\frac{1}{2}R^{-1}g^{\mathrm{T}}(\chi)\nabla J^*(\chi) \tag{21}$$

Substituting (21) into Hamiltonian function, the following HJB equation can be expressed by

$$\begin{aligned} & 0 = \chi^{\mathrm{T}}Q\chi + (\nabla J_\chi^*)^{\mathrm{T}}f(\chi) - \frac{1}{4}(\nabla J_\chi^*)^{\mathrm{T}}g(\chi)R^{-1}g^{\mathrm{T}}(\chi)(\nabla J_\chi^*)^{\mathrm{T}} \\ & J^*(0) = 0 \end{aligned} \tag{22}$$

As we can see, the analytical solution of HJB in (22) is difficult to obtain, as the complete information of the system dynamics $(f(\chi), g(\chi))$ is required. To solve this problem, the PI iteration algorithm with partial system dynamics is proposed [Ref-17], and summarized in **Algorithm 1**.

---

**Algorithm 1** PI Solution for nonlinear system

1: Choose an admissible control $\mu_0 \in \Psi(\Omega)$, and $\chi(t+T_c) \in \Omega$. Repeat the following two steps until convergence.

2: (policy evaluation) Solving the Lyapunov equation using

$$\begin{aligned} & J(\chi(t)) = \int_{t}^{t+T_c}(\chi^{\mathrm{T}}Q\chi + \mu_i^{\mathrm{T}}R\mu_i)d\tau + J(\chi(t+T_c)), \\ & \text{with } J(0) = 0 \end{aligned} \tag{23}$$

3: (policy improvement)

$$\mu_{i+1} = \underset{\mu\in\Psi(\Omega)}{\arg\min}[H(\chi, \mu, \nabla J_{\mu_i})] \tag{24}$$

with the explicit form

$$\mu_{i+1} = -\frac{1}{2}R^{-1}g^{\mathrm{T}}(\chi)\nabla J_{\mu_i} \tag{25}$$

4: $i \leftarrow i + 1$.

---

It should be noted that the trajectory adaptation in (13) is discussed in Cartesian space, before the controller design, we first use closed-loop-inverse-kinematics (CLIK) [Ref-18] to map the signal $x_r$ to $q_r$ in joint space.

## B. Augmented System

Define the error signal as

$$e_q = q - q_d \tag{26}$$

where $q_d$ is the desired angle. The sliding model surface $z_q$ is defined as

$$z_q = \Lambda e_q + \dot{e}_q \tag{27}$$

From (26) and (27), we can obtain

$$\dot{q} = z_q - \Lambda e_q + \dot{q}_d \tag{28}$$

Substituting (28) into the left hand side of (7), we have

$$\begin{aligned} \dot{z} = & -M_m^{-1}V_m(\dot{q}_d - \Lambda e + z) - M_m^{-1}G \\ & - \ddot{q}_d + \Lambda\dot{e} + M_m^{-1}u_1 \end{aligned} \tag{29}$$

By defining the state as $\chi = [e_q, z_q]^{\mathrm{T}}$, we obtain the augmented system

$$\begin{aligned} \dot{\chi} &= f(\chi) + g(\chi)u_1 \\ y &= C_r\chi \end{aligned} \tag{30}$$

with

$$\begin{aligned} f(\chi) &= \begin{bmatrix} e_q - \Lambda z_q, \\ -M_m^{-1}V_m(\dot{q}_d - \Lambda e_q + z_q) - M_m^{-1}G \\ -\ddot{q}_d + \Lambda\dot{e}_q \end{bmatrix} \\ g(\chi) &= \begin{bmatrix} 0 \\ M_m^{-1} \end{bmatrix} \\ C_r &= \begin{bmatrix} I & 0 \\ 0 & I \end{bmatrix} \end{aligned} \tag{31}$$

where $I$ is the identity matrix.

## C. NNs Approximation Solution

To solve the Lyapunov equation (23), a type of NNs will be employed to approximate $J(\chi)$. With its universal approximation ability [Ref-19], the function $J(\chi)$ can be approximated by

$$J_L^{\mu_i}(\chi) = \sum_{i=1}^{L}w_i\psi_i(\chi) = \mathbf{W}_L^{\mathrm{T}}\varphi_L(\chi) \tag{32}$$

where $\psi_i(\cdot)$ is the activation function of NNs; $w_i$ is the weight of the output layer; $\mathbf{W}_L$ and $\varphi_L$ are the corresponding vectors of weight and activation functions, respectively.

With NNs approximation function (32), Eq. (23) can be rewritten as

$$\begin{aligned} \mathbf{W}_L^{\mathrm{T}}\varphi_L(\chi(t)) = & \int_{t}^{t+T_c}(\chi^{\mathrm{T}}Q\chi + \mu_i^{\mathrm{T}}R\mu_i)d\tau \\ & + \mathbf{W}_L^{\mathrm{T}}\varphi_L(\chi(t+T_c)) \end{aligned} \tag{33}$$

where $T_c$ is the sampling interval, and the residual error is

$$\begin{aligned} \varrho_L^{\mu_i} = & \int_{t}^{t+T_c}(\chi^{\mathrm{T}}Q\chi + \mu_i^{\mathrm{T}}R\mu_i)d\tau \\ & + \mathbf{W}_L^{\mathrm{T}}[\varphi_L(\chi(t+T_c)) - \varphi_L(\chi(t))] \end{aligned} \tag{34}$$

In the sense of the least-squares, updating the parameters of NNs is to minimize the following function as

$$R_s = \int_{\Omega}\varrho_L^{\mu_i}(\chi, T_c)\varrho_L^{\mu_i}(\chi, T_c)d\chi \tag{35}$$

which amounts to $\int_{\Omega}\frac{d\varrho_L^{\mu_i}(\chi, T_c)}{d\mathbf{W}}\varrho_L^{\mu_i}(\chi, T_c)d\chi = 0$. Applying inner product, we have

$$\left\langle \frac{d\varrho_L^{\mu_i}(\chi, T_c)}{d\mathbf{W}}, \varrho_L^{\mu_i}(\chi, T_c) \right\rangle = 0 \tag{36}$$

with explicit form

$$\begin{aligned} & \left\langle [\varphi_L(\chi(t+T_c)) - \varphi_L(\chi(t))], \int_{t}^{t+T_c}r(\chi, \mu(\chi))d\tau \right\rangle \\ & + \langle [\varphi_L(\chi(t+T_c)) - \varphi_L(\chi(t))], [\varphi_L(\chi(t+T_c)) \\ & - \varphi_L(\chi(t))]^{\mathrm{T}} \rangle_\Omega \times \mathbf{W}_L = 0 \end{aligned} \tag{37}$$

Denoting

$$\begin{aligned} \Theta = & \langle [\varphi_L(\chi(t+T_c)) - \varphi_L(\chi(t))], \\ & [\varphi_L(\chi(t+T_c)) - \varphi_L(\chi(t))]^{\mathrm{T}} \rangle \end{aligned} \tag{38}$$

then, we have

$$\mathbf{W}_L = -\Theta^{-1}\left\langle [\varphi_L(\chi(t+T_c)) - \varphi_L(\chi(t))], \int_{t}^{t+T_c}r(\chi, \mu(\chi))d\tau \right\rangle_\Omega \tag{39}$$

After calculation of $J_L^{\mu_i}$, the optimal solution in (21) can be described as

$$\mu^{i+1}(\chi) = -\frac{1}{2}R^{-1}g^{\mathrm{T}}(\chi)\nabla\varphi_L^{\mathrm{T}}(\chi)\mathbf{W}_L \tag{40}$$

In RL method, Eq. (40) can be viewed as the output of the actor NN, which has the same weight as the critic NN weight in our implementation. The convergence of the $J_L^{\mu_i}(\chi)$ is given in [Ref-17].

*Theorem 1:* With the system dynamics in (1) and force model in (4), controller design in (6) and (40), and updating laws in (9) and (12), the tracking error $\epsilon$ can converge to a small neighbourhood of zero and the impedance errors $\tilde{K}_E$ and $\tilde{D}_E$ are bounded.

[Proof omitted]
