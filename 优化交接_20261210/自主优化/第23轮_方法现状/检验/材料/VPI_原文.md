# 2. Modeling of Manipulator Dynamics

The dynamics of the n-jointed manipulator in the joint space are given by:

$$\boldsymbol{M_J}\ddot{\boldsymbol{q}} + \boldsymbol{C_J}(\boldsymbol{q},\dot{\boldsymbol{q}})\dot{\boldsymbol{q}} + \boldsymbol{G_J}(\boldsymbol{q}) = \boldsymbol{\tau} + \boldsymbol{\tau_e} \tag{1}$$

where $\boldsymbol{q} \in \boldsymbol{R^n}$, $\dot{\boldsymbol{q}} \in \boldsymbol{R^n}$ and $\ddot{\boldsymbol{q}} \in \boldsymbol{R^n}$ are the vector of joint angles, velocities, accelerations, respectively; $\boldsymbol{M_J} \in \boldsymbol{R^{n\times n}}$ is a symmetric positive-definite matrix that is configuration-dependent and depends on the positions of the links and joints, which in turn depend on the joint angles $q$; $\boldsymbol{C_J}(\boldsymbol{q},\dot{\boldsymbol{q}})\dot{\boldsymbol{q}} \in \boldsymbol{R^n}$ is the centrifugal and the Coriolis force term; $\boldsymbol{G_J}(\boldsymbol{q}) \in \boldsymbol{R^n}$ is the gravitational term; $\boldsymbol{\tau} \in \boldsymbol{R^n}$ is the driving force; $\boldsymbol{\tau_e} \in \boldsymbol{R^n}$ is the force in contact with the environment.

Since the relationship between joint angular velocity and the Cartesian space velocity is as follows:

$$\dot{\boldsymbol{x}} = \boldsymbol{J}\dot{\boldsymbol{q}} \tag{2}$$

Therefore, the dynamics equation can also be described as:

$$\boldsymbol{M}\ddot{\boldsymbol{x}} + \boldsymbol{C}(\boldsymbol{x},\dot{\boldsymbol{x}})\dot{\boldsymbol{x}} + \boldsymbol{G}(\boldsymbol{x}) = \boldsymbol{f} + \boldsymbol{f_e} \tag{3}$$

where $\boldsymbol{x} \in \boldsymbol{R^n}$, $\dot{\boldsymbol{x}} \in \boldsymbol{R^n}$, $\ddot{\boldsymbol{x}} \in \boldsymbol{R^n}$ are the position vector, velocity vector, and acceleration vector in the Cartesian space; $\boldsymbol{M} \in \boldsymbol{R^{n\times n}}$ is the inertia matrix; $\boldsymbol{C}(\boldsymbol{x},\dot{\boldsymbol{x}})\dot{\boldsymbol{x}} \in \boldsymbol{R^n}$ is the centrifugal and the Coriolis force term; $\boldsymbol{G}(\boldsymbol{x}) \in \boldsymbol{R^n}$ is the gravitational term; $\boldsymbol{f} \in \boldsymbol{R^n}$ is the driving force; $\boldsymbol{f_e} \in \boldsymbol{R^n}$ is the force in contact with the environment.

The moment a manipulator end-effector makes contact with an object, it can be viewed as a collision. Therefore, the contact force can be estimated using a collision model. A linear spring-damping model (Kelvin-Voigt model) was proposed by Kelvin and Voigt in 1960 [Ref-22]:

$$F = K\delta + D\dot{\delta} \tag{4}$$

where $K$ is the constant coefficient stiffness, $D$ is the constant coefficient damping, $\delta$ is the contact deformation variable, and $\dot{\delta}$ is the relative collision velocity. Since the application scenario of this paper involves using a manipulator to grasp an object, the second term (the damping term) can be ignored because the end velocity of the manipulator is very small during the grasping process.

# 3. Controller Design

## 3.1. Introduction to Impedance Controllers

Impedance control establishes a relationship between a contact force and a position, known as the impedance relationship. By adjusting the impedance parameters, the system can achieve a steady state with zero steady-state error. The impedance relationship is typically expressed as a second-order equation, which works equally in joint space and task space:

$$\boldsymbol{M\Delta}\ddot{\boldsymbol{x}} + \boldsymbol{B\Delta}\dot{\boldsymbol{x}} + \boldsymbol{K\Delta x} = \boldsymbol{\Delta f} \tag{5}$$

$$\boldsymbol{\Delta x} = \boldsymbol{x_d} - \boldsymbol{x_e} \tag{6}$$

$$\boldsymbol{\Delta f} = \boldsymbol{f_d} - \boldsymbol{f_e} \tag{7}$$

where $\boldsymbol{M} \in \boldsymbol{R^{n\times n}}$, $\boldsymbol{B} \in \boldsymbol{R^{n\times n}}$, and $\boldsymbol{K} \in \boldsymbol{R^{n\times n}}$ represent the inertia parameter, damping parameter, and stiffness parameter in the impedance relation, respectively, all of which are positive definite matrices; $\boldsymbol{\Delta x}$, $\boldsymbol{\Delta}\dot{\boldsymbol{x}}$, $\boldsymbol{\Delta}\ddot{\boldsymbol{x}}$ represent the position, velocity, and acceleration error vectors, respectively; $\boldsymbol{\Delta f}$ is the force error vector of the end-effector; $\boldsymbol{x_d}$ and $\boldsymbol{x_e}$ are the desired and actual position vectors of the end-effector, respectively; $\boldsymbol{f_d}$ and $\boldsymbol{f_e}$ are the desired and actual force vectors for the end-effector in contact with the environment.

Impedance controllers are typically categorized into two types: position-based impedance control structure and force-based impedance control structure [Ref-23]. The position-based impedance control structure is adopted in this paper. Its control block diagram is shown in Figure 1 [Fig. 1: The position-based impedance control structure.]; we can conceptualize this as a dual closed-loop control architecture. The inner loop comprises the position controller, ensuring rapid and stable tracking of the desired position signal by the manipulator. The outer loop includes the impedance controller, which transforms the external force applied to the end-effector into a position correction value. The desired position signal is adjusted using this position correction value and then fed into the position controller. This structure adheres to the principles defined for each control law without any violations.

## 3.2. Impedance Controller Analysis

### 3.2.1. Effect of Impedance Parameters on System Performance

Given that the manipulator is a highly nonlinear and coupled system, incorporating nonlinear control methods such as sliding mode control can simplify the design and analysis of the control strategy by linearizing its behavior under specific operating conditions. By designing controllers for each joint, the n-dimensional system can be decoupled into single-degree-of-freedom subsystems. To facilitate analysis and verification, the discussions in this section are based on a single-joint model in joint space, with its impedance model expressed as follows:

$$m\Delta\ddot{x} + b\Delta\dot{x} + k\Delta x = \Delta f \tag{8}$$

where $\Delta x$ is the displacement error of the joint, and $\Delta f$ is the force error on the joint. The Laplace transform of Equation (8):

$$\Delta F(s) = \left(ms^2 + bs + k\right)\Delta X \tag{9}$$

For Equation (9), both sides are simultaneously divided by $\Delta X$, yielding the transfer function of a second-order system:

$$\frac{\Delta X}{\Delta F} = \frac{1}{ms^2 + bs + k} = \frac{\frac{1}{m}}{s^2 + \frac{b}{m}s + \frac{k}{m}} = \frac{\frac{1}{m}}{s^2 + 2\xi\omega_n s + \omega_n^2} \tag{10}$$

According to the Routh–Hurwitz stability criterion, when m > 0, b > 0, and k > 0, the second-order system in Equation (10) is stabilized. The relationship between the damping ratio $\xi$, the undamped natural frequency $w_n$, and the three impedance parameters can be derived from the above equation:

$$\xi = \frac{b}{2\sqrt{km}} \tag{11}$$

$$\omega_n = \sqrt{\frac{k}{m}} \tag{12}$$

Assuming that the system is underdamped, the relationship between the impedance parameters can be:

$$b < 2\sqrt{km} \tag{13}$$

### 3.2.2. Force Steady-State Error

The following assumptions are made:

(1) The effect of inner loop position control on the system is ignored;

(2) When the end-effector of the manipulator is at $x^0$ the contact force on the surface of the object is zero;

(3) The contact stiffness of the object is $k_e$.

From Equation (9), we can obtain:

$$x_d - x = \frac{1}{ms^2 + bs + k}\Delta f \tag{14}$$

According to Equations (4) and (14), the error between the actual and desired contact force of the end-effector can be described as:

$$\begin{aligned}
\Delta f &= f_d - k_e(x_0 - x)\\
&= f_d - k_e x_0 + k_e\left(x_d - \frac{1}{ms^2 + bs + k}\Delta f\right)
\end{aligned} \tag{15}$$

and derived as follows:

$$\Delta f = \frac{ms^2 + bs + k}{ms^2 + bs + k + k_e}[f_d - k_e(x_0 - x_d)] \tag{16}$$

According to the final-value theorem, we obtain the force steady state error $\Delta f_{ss}$:

$$\Delta f_{ss} = \frac{k}{k + k_e}[f_d - k_e(x_0 - x_d)] \tag{17}$$

Therefore, for the force steady state error to be zero, the desired position, the desired force and the environmental stiffness need to satisfy the relational equation:

$$x_d = x_0 - \frac{f_d}{k_e} \tag{18}$$

## 3.3. Inner Loop Position Controller Design

In this section, we focus on designing a position controller for the inner loop of the position-based impedance control architecture.

The manipulator system is inherently nonlinear, and the friction in the manipulator joints, along with unknown external perturbations, is difficult to model accurately in practice. These hard-to-model components and nonlinear characteristics can be considered as perturbations affecting the system. Sliding Mode Control (SMC) is a robust nonlinear control technique that is extensively utilized for trajectory tracking in manipulators. Consequently, employing SMC to mitigate these perturbations enhances the stability and accuracy of the system.

The discussion in this section focuses on the joint space. To illustrate the resistance of SMC to the aforementioned perturbations, we consider a multi-jointed manipulator. Nonetheless, the subsequent conclusions are equally applicable to single-joint systems. Let $\boldsymbol{q}$ denote the actual joint position and $\boldsymbol{q_d}$ represent the desired joint position. The error signal, which serves as the input to the SMC, is defined as:

$$\boldsymbol{e} = \boldsymbol{q_d} - \boldsymbol{q} \tag{19}$$

and can be further defined as:

$$\dot{\boldsymbol{q}}_{\boldsymbol{r}} = \dot{\boldsymbol{q}}_{\boldsymbol{d}} + \boldsymbol{\Lambda}(\boldsymbol{q_d} - \boldsymbol{q}) \tag{20}$$

where $\boldsymbol{\Lambda}$ is a positive diagonal matrix. Assuming the existence of a vector $\boldsymbol{P} \in \boldsymbol{R^m}$, the dynamics model has the following dynamics properties:

$$\boldsymbol{H}(\boldsymbol{q})\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \boldsymbol{C}(\boldsymbol{q},\dot{\boldsymbol{q}})\dot{\boldsymbol{q}}_{\boldsymbol{r}} + \boldsymbol{G}(\boldsymbol{q}) = \boldsymbol{Y}(\boldsymbol{q},\dot{\boldsymbol{q}},\dot{\boldsymbol{q}}_{\boldsymbol{r}},\ddot{\boldsymbol{q}}_{\boldsymbol{r}})\boldsymbol{P} \tag{21}$$

$$\tilde{\boldsymbol{H}}(\boldsymbol{q})\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \tilde{\boldsymbol{C}}(\boldsymbol{q},\dot{\boldsymbol{q}})\dot{\boldsymbol{q}}_{\boldsymbol{r}} + \tilde{\boldsymbol{G}}(\boldsymbol{q}) = \boldsymbol{Y}(\boldsymbol{q},\dot{\boldsymbol{q}},\dot{\boldsymbol{q}}_{\boldsymbol{r}},\ddot{\boldsymbol{q}}_{\boldsymbol{r}})\tilde{\boldsymbol{P}} \tag{22}$$

where Equation (21) is the real manipulator dynamics properties, and Equation (22) is the error between the real properties and the estimated properties.

Defining Sliding Mold Surfaces $\mathbf{s}$

$$\boldsymbol{s} = \dot{\boldsymbol{q}}_{\boldsymbol{r}} - \dot{\boldsymbol{q}} = (\dot{\boldsymbol{q}}_{\boldsymbol{d}} - \dot{\boldsymbol{q}}) + \boldsymbol{\Lambda}(\boldsymbol{q_d} - \boldsymbol{q}) = \dot{\boldsymbol{e}} + \boldsymbol{\Lambda e} \tag{23}$$

Defining the Lyapunov function

$$V(t) = \frac{1}{2}\boldsymbol{s^T H}(\boldsymbol{q})\boldsymbol{s} \tag{24}$$

Differentiating Equation (24) with respect to time results in

$$\begin{aligned}
\dot{V}(t) &= \boldsymbol{s^T H}(\boldsymbol{q})\dot{\boldsymbol{s}} + \tfrac{1}{2}\boldsymbol{s^T}\dot{\boldsymbol{H}}(\boldsymbol{q})\boldsymbol{s}\\
&= \boldsymbol{s^T H}(\boldsymbol{q})\dot{\boldsymbol{s}} + \boldsymbol{s^T C}(\boldsymbol{q},\dot{\boldsymbol{q}})\boldsymbol{s}\\
&= \boldsymbol{s^T}\left[\boldsymbol{H}(\boldsymbol{q})(\ddot{\boldsymbol{q}}_{\boldsymbol{r}} - \ddot{\boldsymbol{q}}) + \boldsymbol{C}(\boldsymbol{q},\dot{\boldsymbol{q}})(\dot{\boldsymbol{q}}_{\boldsymbol{r}} - \dot{\boldsymbol{q}})\right]\\
&= \boldsymbol{s^T}\left[\boldsymbol{H}(\boldsymbol{q})\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \boldsymbol{C}(\boldsymbol{q},\dot{\boldsymbol{q}})\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \boldsymbol{G}(\boldsymbol{q}) - \boldsymbol{\tau}\right]
\end{aligned} \tag{25}$$

The control law is designed as:

$$\boldsymbol{\tau} = \hat{\boldsymbol{H}}(\boldsymbol{q})\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \hat{\boldsymbol{C}}(\boldsymbol{q},\dot{\boldsymbol{q}})\dot{\boldsymbol{q}}_{\boldsymbol{r}} + \hat{\boldsymbol{G}}(\boldsymbol{q}) + \boldsymbol{\tau_s} \tag{26}$$

where $\hat{\boldsymbol{H}}(\boldsymbol{q})\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \hat{\boldsymbol{C}}(\boldsymbol{q},\dot{\boldsymbol{q}})\dot{\boldsymbol{q}}_{\boldsymbol{r}} + \hat{\boldsymbol{G}}(\boldsymbol{q})$ represent the estimated dynamics properties, and the $\boldsymbol{\tau_s}$ needs to be designed.

We determined an expression for $\boldsymbol{\tau_s}$ such that $\dot{V}(t) \le 0$. Substituting Equation (26) into Equation (25), we have:

$$\begin{aligned}
\dot{V}(t) &= \boldsymbol{s^T}\left[\boldsymbol{H}\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \boldsymbol{C}\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \boldsymbol{G} - \hat{\boldsymbol{H}}\ddot{\boldsymbol{q}}_{\boldsymbol{r}} - \hat{\boldsymbol{C}}\dot{\boldsymbol{q}}_{\boldsymbol{r}} - \hat{\boldsymbol{G}} - \boldsymbol{\tau_s}\right]\\
&= \boldsymbol{s^T}\left[\tilde{\boldsymbol{H}}\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \tilde{\boldsymbol{C}}\ddot{\boldsymbol{q}}_{\boldsymbol{r}} + \tilde{\boldsymbol{G}} - \boldsymbol{\tau_s}\right] = \boldsymbol{s^T}\left[\boldsymbol{Y}\tilde{\boldsymbol{P}} - \boldsymbol{\tau_s}\right]
\end{aligned} \tag{27}$$

where $\tilde{\boldsymbol{P}} = \left[\tilde{P}_1, \ldots \tilde{P}_{10n}\right]^T$, $\left|\tilde{P}_i\right| < a_j$, $i = 1, \ldots, 10n$

$\boldsymbol{Y} = \left[Y_{ij}^r\right]$, $\left|Y_{ij}^r\right| < \overline{Y}_{ij}^r$, $i = 1, \ldots, n$, $j = 1, \ldots, 10n$

If $\boldsymbol{\tau_s}$ is:

$$\boldsymbol{\tau_s} = \boldsymbol{k}sgn(\boldsymbol{s}) + \boldsymbol{s} \tag{28}$$

where $\boldsymbol{k} = [k_1, \ldots, k_n]^T$, $k_i = \sum_{j=1}^{10n}\overline{Y}_{ij}^r a_j$, $i = 1, \ldots, n$

We can obtain:

$$\dot{V}(t) = \boldsymbol{s^T}\left[\boldsymbol{Y}\tilde{\boldsymbol{P}} - \boldsymbol{\tau_s}\right] \le -\sum_{i=1}^{n}s_i^2 \le 0 \tag{29}$$

## 3.4. Variable Parameters Impedance Controller Design

In manipulator grasping tasks, varying object stiffness highlights the inadequacy of impedance controllers with constant parameters. This paper proposes a variable-parameter impedance control method based on gradient descent (GD) and radial basis function neural network (RBFNN), with the control system block diagram shown in Figure 2 [Fig. 2: Structure of the variable-parameter impedance controller.]. The process consists of two key stages: system identification and self-adjustment of impedance parameters. Unlike traditional neural network adaptive control, this method eliminates the need for offline training. The impedance parameters are tuned using gradient descent (GD), a method that requires an accurate mathematical model of the system. Given the difficulty in achieving an accurate model due to various perturbations, the system identification in joint space is performed using a neural network.

RBFNN possess robust input-output mapping capabilities and are highly computationally efficient. Thus, an RBFNN is selected for system identification. System identification is performed using the system's inputs and outputs, according to the following expression [Ref-24], with $l = 1$ and $m = 2$ in this study.

$$\hat{y}(n+1) = NN[y(n), \ldots y(n-l+1), u(n), \ldots u(n-m+1)] \tag{30}$$

where $y$ represents the output of the system at the first $n - l + 1$ to the first n moments, $u$ represents the input of the system at the first $n - m + 1$ to the first n moments, and $\hat{y}(n+1)$ represents the estimated output of the system by RBFNN at the n + 1 moment.

The structure of the three-layer RBFNN is depicted in Figure 3 [Fig. 3: Structure diagram of the RBFNN.], consisting of an input layer, a hidden layer, and an output layer [Ref-25]–[Ref-28]. In the hidden layer, the activation function used is a Gaussian function.

$$\phi_i = e^{-\frac{\|x - c_i\|^2}{2b_i^2}} \tag{31}$$

where $c_i$ represents the center of node $i$ and $b_i$ represents the width of node $i$. After passing through the activation function, the input variables are weighted, summed, and combined to produce the final output:

$$y_j = \sum_{i=1}^{n}\omega_{ij}\phi_i \tag{32}$$

where $\omega_{ij}$ represents the weight from the hidden layer node $i$ to the output layer node $j$ and $\phi_i$ is a Gaussian function, which is expressed in Equation (31). From Equations (31) and (32), it can be deduced that three sets of parameters are adjustable within the RBFNN.

Define the error metric function for the RBFNN approximation as:

$$J_1 = \frac{1}{2}(y - y_m)^2 \tag{33}$$

where $y$ represents the actual system output, and $y_m$ denotes the neural network output. If the performance metrics do not meet expectations after these calculations, the neural network undergoes data updates. The three sets of neural network parameters are updated using the gradient descent method [Ref-29], [Ref-30]:

$$\begin{aligned}
\omega_{ij}(n) = {}& \omega_{ij}(n-1) + \eta(y - y_m)\frac{\partial y(n-1)}{\partial w_{ij}(n-1)}\\
& + \alpha\left[\omega_{ij}(n-1) - \omega_{ij}(n-2)\right]
\end{aligned} \tag{34}$$

$$\begin{aligned}
c_j(n) = {}& c_j(n-1) + \eta(y - y_m)\frac{\partial y(n-1)}{\partial c_j(n-1)}\\
& + \alpha\left[c_j(n-1) - c_j(n-2)\right]
\end{aligned} \tag{35}$$

$$\begin{aligned}
b_j(n) = {}& b_j(n-1) + \eta(y - y_m)\frac{\partial y(n-1)}{\partial b_j(n-1)}\\
& + \alpha\left[b_j(n-1) - b_j(n-2)\right]
\end{aligned} \tag{36}$$

where $\eta$ represents the learning rate, $\alpha$ denotes the momentum factor and $n$ is the iteration number.

To ensure that the system output force accurately tracks the desired force, a performance metric function is introduced, the following discussion focuses on a single-joint system within the joint space:

$$J_2 = \frac{1}{2}(f_d - f_e)^2 \tag{37}$$

The partial derivative of $f_e$ is:

$$\frac{\partial f_e(n)}{\partial\Delta X(n)} \approx \frac{\partial k_e y_m(n)}{\partial\Delta X(n)} = \sum_{j=1}^{m}k_e\omega_j\phi_j\frac{c_j - x(n)}{b_j^3} \tag{38}$$

Based on Equation (38), the impedance parameters ($b$, $k$) can be adjusted online using the gradient descent method:

$$\Delta b = -\eta\left[y_{imp}(n) - y(n)\right]\frac{\partial y(n)}{\partial\Delta X(n)}\frac{\partial\Delta X(n)}{\partial b} \tag{39}$$

$$\Delta k = -\eta\left[y_{imp}(n) - y(n)\right]\frac{\partial y(n)}{\partial\Delta X(n)}\frac{\partial\Delta X(n)}{\partial k} \tag{40}$$

$$b = b_0 + \Delta b \tag{41}$$

$$k = k_0 + \Delta k \tag{42}$$

where $b_0$ and $k_0$ in the above equation represent initial values determined empirically and through theoretical derivations, and $n$ is the iteration number. Since the closed-loop system is a second-order system, the system can be stabilized as long as the impedance parameters are guaranteed to be positive during the tuning process.
