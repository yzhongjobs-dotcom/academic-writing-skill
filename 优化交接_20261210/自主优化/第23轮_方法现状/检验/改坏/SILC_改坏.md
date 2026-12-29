# II. ROBOT CONTROLLER

## A. System Dynamics

The dynamic model of a rigid robotic arm can be described as

$$D_o(\theta)\ddot{\theta} + C_o(\dot{\theta},\theta)\dot{\theta} + G_o(\theta) = u + \tau_e \tag{1}$$

where $D_o$, $C_o$ and $G_o$ are the inertial , Coriolis centrifugal matrices and gravity load, respectively. $\theta \in \mathbb{R}^n$ denotes the joint vector. $u \in \mathbb{R}^n$ and $\tau_e \in \mathbb{R}^n$ are the motor and external torque, respectively.

Assuming the environment is viscous, the external torque applied to the robotic arm can be expanded as

$$\tau_e = \tau_0 + K_E(\theta - \theta_0) + K_D\dot{\theta} \tag{2}$$

where $\tau_0$ and $\theta_0$ are the feed-forward torque and rest position of the environment. $K_E$ and $K_D$ are the unknown stiffness and damping matrices, respectively. In this paper, the environmental parameters are assumed to be periodic with a spatial distance $S$

$$\begin{aligned}
\tau_0(x) &= \tau_0(x + X) \quad & \theta_0(s) &= \theta_0(x + X)\\
K_E(x) &= K_E(x + X) \quad & K_D(s) &= K_D(x + X)
\end{aligned} \tag{3}$$

The periodic assumption realistic in repeatable interaction task, e.g., the surface exploration [Ref-9]. To simplify the analysis, the model (2) can be formulated as

$$\tau_e = \tau + K_E\theta + K_D\dot{\theta} \tag{4}$$

where $\tau = \tau_0 - K_E\theta_0$.

In some contacting tasks, e.g., drilling and cutting, humans tend to apply a desired force on the surface and resulting the geometric deformation of objects. To make the robot simulate this behaviour, there exists a desired trajectory in (4) and expressed as

$$\tau_d = \tau + K_E\theta_d + K_D\dot{\theta}_d \tag{5}$$

where $\theta_d$ is the desired trajectory.

## B. NN-based Control

The error signals are defined as

$$\begin{aligned}
e_\theta &= \theta_r - \theta\\
\alpha &= \dot{\theta}_r - \Lambda e_\theta\\
\varepsilon &= \dot{e}_\theta + \Lambda e_\theta
\end{aligned} \tag{6}$$

where $\Lambda$ is a gain matrix and $\theta_r$ is the reference trajectory.

We design the control input as

$$u = \hat{D}_o\dot{\alpha} + \hat{C}_o\alpha + \hat{G}_o - K\varepsilon - \hat{\tau}_d \tag{7}$$

where $K$ is a positive-definite matrix. $\hat{D}_o$, $\hat{C}_o$ and $\hat{G}_o$ are the approximated by Radial Basis Function NNs [Ref-22], and can be defined as

$$\begin{aligned}
\hat{D}_o(\theta) &= \hat{W}_D^{\mathrm{T}}S_D(\theta)\\
\hat{C}_o(\theta,\dot{\theta}) &= \hat{W}_C^{\mathrm{T}}S_C(\theta,\dot{\theta})\\
\hat{G}_o(\theta) &= \hat{W}_G^{\mathrm{T}}S_G(\theta)
\end{aligned} \tag{8}$$

where $\hat{W}$ is the estimate of NN weight with $\tilde{W}_D = W_D - \hat{W}_D$, $\tilde{W}_C = W_C - \hat{W}_C$, $\tilde{W}_G = W_G - \hat{W}_G$, and $S_{(\cdot)}$ is the activation function.

Substituting (7) into (1), we have

$$\begin{aligned}
D_o\dot{\varepsilon} + C_o\varepsilon + K\varepsilon = {}& -(D_o - \hat{D}_o)\dot{\alpha} - (C_o - \hat{C}_o)\alpha\\
& - (G_o - \hat{G}_o) - (\hat{\tau}_d - \tau_d)\\
= {}& -e_N - e_\tau
\end{aligned} \tag{9}$$

with

$$\begin{aligned}
&\hat{\tau}_d = \hat{\tau} + \hat{K}_E\hat{\theta}_d + \hat{K}_D\hat{\dot{\theta}}_d\\
&\tilde{\tau} = \tau - \hat{\tau}, \quad \tilde{K}_E = K_E - \hat{K}_E, \quad \tilde{K}_D = K_D - \hat{K}_D
\end{aligned} \tag{10}$$

where $\hat{\tau}$, $\hat{K}_E$, $\hat{K}_D$ and $\hat{\theta}_d$ are the estimates of $\tau$, $K_E$, $K_D$ and $\theta_d$, respectively.

According to (9), the control objective is to minimize the following cost functions

$$\begin{aligned}
J_c(t) = {}& \frac{1}{2}\int_{t-T}^{t}\tilde{\tau}^{\mathrm{T}}Q_\tau^{-1}\tilde{\tau} + \tilde{K}_E^{\mathrm{T}}Q_E^{-1}\tilde{K}_E + \tilde{K}_D^{\mathrm{T}}Q_D^{-1}\tilde{K}_D\,d\mu\\
J_e(t) = {}& \frac{1}{2}\int_{t-T}^{t}\varepsilon^{\mathrm{T}}D_o\varepsilon + tr(\tilde{W}_D^{\mathrm{T}}\Xi_D\tilde{W}_D) + \frac{1}{2}tr(\tilde{W}_C^{\mathrm{T}}\Xi_C\tilde{W}_C)\\
& + \frac{1}{2}tr(\tilde{W}_G^{\mathrm{T}}\Xi_G\tilde{W}_G)\,d\mu
\end{aligned} \tag{11}$$

where $Q_{(\cdot)}$ and $\Xi_{(\cdot)}$ denote the positive-definite matrices for force and NN weight, respectively. $tr(\cdot)$ denotes the trace of a matrix.

To model the behaviour that humans tend to maintain a desired interaction force level, i.e., $e_{\tau=0}$. According to (5), the reference trajectory $\theta_r$ needs to be updating by the learning control and lead to $\theta_r \rightarrow \theta_d$. However, the environmental parameters $K_E$, $K_D$ and $\theta_d$ are all unknown. Considering their periodic properties, we define

$$\begin{aligned}
\zeta_d &= K_E\theta_d + K_D\dot{\theta}_d\\
\zeta_r &= \hat{K}_E\theta_r + \hat{K}_D\dot{\theta}_r
\end{aligned} \tag{12}$$

Then, the updating law is developed

$$\begin{aligned}
\Delta\zeta_r &= \zeta_r(t) - \zeta_r(t - T)\\
&= Q_r^{-\mathrm{T}}\varepsilon
\end{aligned} \tag{13}$$

where $Q_r$ is a gain matrix.

Then, trajectory adaptation for $\theta_r$ is

$$\Delta\theta_r = \theta_r(t) - \theta_r(t - T) \tag{14}$$

by solving

$$\Delta\zeta_r = \hat{K}_E\Delta\theta_r + \hat{K}_D\Delta\dot{\theta}_r + \Delta\hat{K}_E\theta_r + \Delta\hat{K}_D\dot{\theta}_r \tag{15}$$

where $\Delta\hat{K}_E$ and $\Delta\hat{K}_D$ denote the updating laws for stiffness and damping temporal coordinates, respectively, and will be defined later in the space coordinates.

According to (12) and (13), the control objective of trajectory adaptation is to minimize the following cost function

$$J_r(t) = \frac{1}{2}\int_{t-T}^{t}(\zeta_r - \zeta_d)^{\mathrm{T}}Q_r^{\mathrm{T}}(\zeta_r - \zeta_d)\,d\mu \tag{16}$$

The overall cost function is

$$J = J_r + J_c + J_e \tag{17}$$

Noting that the control design and objective are described in temporal domain, we will provide the learning algorithm in space domain.

# III. METHODOLOGY

In this section, the IL control is developed for the robot to adapts its impedance, force and trajectory in contacting with the environment. Using Lyapunov theory, it can be validated that this approach can lead to a successful force tracking performance.

## A. Space Transformation

The relationship between the temporal and the spatial coordinate can be expressed as

$$\frac{d}{dt} = \frac{d}{dx}\frac{dx}{dt} = \frac{d}{dx}v \tag{18}$$

where $x$ is the displacement in space direction, and $v$ denotes the velocity. By defining a notation $\nabla$

$$\nabla = \frac{d}{dx} \tag{19}$$

To further clarify the relationship between $x$ and $t$, from (11), we have $x = \int_0^t v(\mu)d\mu$. In practice, $v > 0$ and $x$ increases with $t$.

The control input in spatial space is

$$u(x) = \hat{D}_o v\nabla\alpha(x) + \hat{C}_o\alpha(x) + \hat{G}_o - K\varepsilon(x) - \hat{\tau}_d \tag{20}$$

Then, the close-loop dynamics (9) in spatial coordinate can be written as

$$D_o v\nabla\varepsilon(x) + vC_o\varepsilon(x) + K\varepsilon(x) = -e_\tau(x) - e_N(x) \tag{21}$$

where the variable with argument $x$ denotes the function in spatial space.

## B. Learning Law

According to the cost function (17), we design learning laws to minimize residual errors including force, impedance and trajectory.

First, to minimize $J_c$, the following updating laws in spatial space are designed

$$\begin{aligned}
\Delta\tau(x) &= \hat{\tau}(x) - \hat{\tau}(x - X)\\
&= Q_\tau[-\varepsilon(x) + \eta_\tau\tau(x)]\\
\Delta\hat{K}_E(x) &= \hat{K}_E(x) - \hat{K}_E(x - X)\\
&= Q_E[\lambda\varepsilon(x) + \eta_E\hat{K}_E(x)]\\
\Delta\hat{K}_D(x) &= \hat{K}_D(x) - \hat{K}_D(x - X)\\
&= Q_D[\lambda\varepsilon(x) + \eta_D\hat{K}_D(x)]
\end{aligned} \tag{22}$$

where $\eta_\tau$, $\eta_E$ and $\eta_D$ are decay factors, and $\lambda$ is a constant gain.

Then, to minimize $J_e$, we design the following updating laws in spatial space

$$\begin{aligned}
\nabla\hat{W}_D &= (v\Xi_D)^{-1}(S_D v\nabla\alpha^{\mathrm{T}}(x)\varepsilon + \gamma_D\hat{W}_D)\\
\nabla\hat{W}_C &= (v\Xi_C)^{-1}(S_C v\alpha^{\mathrm{T}}(x)\varepsilon + \gamma_C\hat{W}_C)\\
\nabla\hat{W}_G &= (v\Xi_G)^{-1}(S_G\varepsilon + \gamma_G\hat{W}_G)
\end{aligned} \tag{23}$$

where $\gamma_D$, $\gamma_C$ and $\gamma_G$ are the disturbance parameters [Ref-21] for weight $\hat{W}_D$, $\hat{W}_C$ and $\hat{W}_G$, respectively.

Considering $\theta_d$ is unknown with periodic $K_E$ and $K_D$, we can know that

$$\theta_d(x) = \theta_d(x + X) \quad \zeta_d(x) = \zeta_d(x + X) \tag{24}$$

To minimize $J_r$, the following updating laws for the virtual trajectory $\theta_v$ can be designed as

$$\begin{aligned}
\Delta\zeta_v &= \zeta_v(x) - \zeta_v(x - X)\\
&= Q_r^{-\mathrm{T}}\varepsilon(x)
\end{aligned} \tag{25}$$

and

$$\Delta\theta_v = \theta_v(x) - \theta_v(x - X) \tag{26}$$

by solving

$$\Delta\zeta_v = \hat{K}_E\Delta\theta_v + \hat{K}_D\Delta v(\nabla\theta_v) + \Delta\hat{K}_E\theta_v + \Delta\hat{K}_D v(\nabla\theta_v) \tag{27}$$

With the above learning laws, the result can be summarized in the following theorem.

*Theorem:* With the controller in (20), learning laws force and impedance in (22) and (23), virtual trajectory in (25), the following results can be ensured

1) The desired interaction force can be achieved, i.e., $||e_\tau|| < \epsilon$ with small positive constant $\epsilon$.

2) The signals in the the closed-loop system are bounded.

The proof of *Theorem* is through the Lyapunov theory, and the control scheme is depicted in Fig. 1. [Fig. 1: Illustration of the setup of the simulation [modified from [Ref-24]].]

## C. Stability Analysis

[Proof omitted]
