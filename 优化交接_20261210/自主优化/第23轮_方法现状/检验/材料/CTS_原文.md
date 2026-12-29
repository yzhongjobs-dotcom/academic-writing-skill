# II. PRELIMINARLIES AND PROBLEM FORMULATION

## A. Problem Formulation

A typical pHRI in the constrained task space is shown in Fig. 1. The motion of manipulator needs to comply with human motion, and excessive interaction force brings uncomfortable feelings to human. Meanwhile, operational safety should be ensured to avoid unexpected collisions with surroundings out of the constrained region. Our control objective is to design a controller for the manipulator, which can track the shaped virtual trajectory and can simultaneously guarantee that: 1) the end-effector of the manipulator remains in the constrained task space strictly; 2) all error signals are semiglobally uniformly ultimately bounded (SGUUB), which is defined in [Ref-56]; and 3) desired admittance relationship of the manipulator can be achieved under our proposed controller.

[Fig. 1: Typical human–robot interactive scenario in the constrained task space.]

## B. Dynamics Modeling of Manipulator System

The dynamics of an $m$-link manipulator system in the joint space can be described as [Ref-56]

$$\boldsymbol{M}(\boldsymbol{q})\ddot{\boldsymbol{q}} + \boldsymbol{C}(\boldsymbol{q}, \dot{\boldsymbol{q}})\dot{\boldsymbol{q}} + \boldsymbol{g}(\boldsymbol{q}) = \boldsymbol{\tau} - \boldsymbol{\tau}_e \tag{1}$$

where $\boldsymbol{M}(\boldsymbol{q}) \in \mathbb{R}^{m\times m}$ denotes the inertia matrix, $\boldsymbol{C}(\boldsymbol{q}, \dot{\boldsymbol{q}})\dot{\boldsymbol{q}} \in \mathbb{R}^m$ is the Coriolis and centripetal torque, $\boldsymbol{g}(\boldsymbol{q}) \in \mathbb{R}^m$ denotes the gravitational torque, $\boldsymbol{q}, \dot{\boldsymbol{q}}, \ddot{\boldsymbol{q}} \in \mathbb{R}^m$ denote the joint position, velocity, and acceleration vector, respectively, $\boldsymbol{\tau}_e \in \mathbb{R}^m$ denotes the interactive torque from human or contact environment, and $\boldsymbol{\tau} \in \mathbb{R}^m$ denotes the control input to the manipulator system.

The forward kinematic function $\boldsymbol{\Phi}(\boldsymbol{q})$ can map joint angle $\boldsymbol{q}$ to end-effector position $\boldsymbol{x}$ of the manipulator system. Therefore, $\boldsymbol{x} = \boldsymbol{\Phi}(\boldsymbol{q})$ can represent the forward kinematics of the manipulator. Differentiating the forward kinematics with respect to time, we can obtain $\dot{\boldsymbol{x}} = \boldsymbol{J}(\boldsymbol{q})\dot{\boldsymbol{q}}$, where $\boldsymbol{J}(\boldsymbol{q}) \in \mathbb{R}^{n\times m}$ denotes the Jacobian matrix in manipulator system. Based on inverse kinematics, $\dot{\boldsymbol{q}}$ and $\ddot{\boldsymbol{q}}$ can be calculated as follows:

$$\begin{aligned} \dot{\boldsymbol{q}} &= \boldsymbol{J}^{+}(\boldsymbol{q})\dot{\boldsymbol{x}} \\ \ddot{\boldsymbol{q}} &= \dot{\boldsymbol{J}}^{+}(\boldsymbol{q})\dot{\boldsymbol{x}} + \boldsymbol{J}^{+}(\boldsymbol{q})\ddot{\boldsymbol{x}} \end{aligned} \tag{2}$$

where $\boldsymbol{x} = [x_1, x_2, \ldots, x_n]^T$ is the position vector of end-effector for manipulators in the task space and $n$ is the dimension of the end-effector coordinates. We consider the manipulators with known forward kinematic function $\boldsymbol{\Phi}(\boldsymbol{q})$ and the Jacobian matrix $\boldsymbol{J}(\boldsymbol{q}) \in \mathbb{R}^{n\times m}$ in this article. $\boldsymbol{J}^{+}(\boldsymbol{q})$ denotes the pseudoinverse matrix of $\boldsymbol{J}(\boldsymbol{q})$. $\boldsymbol{x}, \dot{\boldsymbol{x}}, \ddot{\boldsymbol{x}} \in \mathbb{R}^n$ are position, velocity, and acceleration vectors in the task space, respectively.

Substituting (2) into (1), we can obtain the dynamics of an $n$-dimensional manipulator system in the task space

$$\boldsymbol{M}_x(\boldsymbol{q})\ddot{\boldsymbol{x}} + \boldsymbol{C}_x(\boldsymbol{q}, \dot{\boldsymbol{q}})\dot{\boldsymbol{x}} + \boldsymbol{g}_x(\boldsymbol{q}) = \boldsymbol{f} - \boldsymbol{f}_e \tag{3}$$

where $\boldsymbol{M}_x(\boldsymbol{q}) \in \mathbb{R}^{n\times n}$, $\boldsymbol{C}_x(\boldsymbol{q}, \dot{\boldsymbol{q}}) \in \mathbb{R}^{n\times n}$, and $\boldsymbol{g}_x(\boldsymbol{q}) \in \mathbb{R}^n$ denote the inertia matrix, Coriolis and centripetal matrix, and gravity vector in the task space, respectively. $\boldsymbol{f}_e \in \mathbb{R}^n$ denotes external force, which is 0, when there is no contact between end-effector of manipulator and human or environment, and $\boldsymbol{f} \in \mathbb{R}^n$ denotes the control input to the manipulator. These matrices and vectors can be calculated as follows:

$$\begin{aligned} \boldsymbol{M}_x(\boldsymbol{q}) &= \boldsymbol{J}^{+T}(\boldsymbol{q})\boldsymbol{M}(\boldsymbol{q})\boldsymbol{J}^{+}(\boldsymbol{q}) \\ \boldsymbol{C}_x(\boldsymbol{q}, \dot{\boldsymbol{q}}) &= \boldsymbol{J}^{+T}(\boldsymbol{q})(\boldsymbol{C}(\boldsymbol{q}, \dot{\boldsymbol{q}}) - \boldsymbol{M}(\boldsymbol{q})\boldsymbol{J}^{+}(\boldsymbol{q})\dot{\boldsymbol{J}}(\boldsymbol{q}))\boldsymbol{J}^{+}(\boldsymbol{q}) \\ \boldsymbol{g}_x(\boldsymbol{q}) &= \boldsymbol{J}^{+T}(\boldsymbol{q})\boldsymbol{g}(\boldsymbol{q}) \\ \boldsymbol{f} &= \boldsymbol{J}^{+T}(\boldsymbol{q})\boldsymbol{\tau} \\ \boldsymbol{f}_e &= \boldsymbol{J}^{+T}(\boldsymbol{q})\boldsymbol{\tau}_e. \end{aligned} \tag{4}$$

*Remark 1:* In this article, all the control tasks are designed and achieved in the task space. It will be more convenient to design the controller for pHRI in the task space directly. Therefore, it is necessary to transform the dynamics of a manipulator in the joint space into the dynamics in the task space.

## C. Radial Basis Function Neural Network

RBFNN is commonly utilized to estimate uncertainties in model dynamics, which contains three layers, i.e., the input layer, the hidden layer, and the output layer. RBFNN belongs to linear parameterized NNs, which can be shown as follows [Ref-61]:

$$H_i(\boldsymbol{Z}) = \boldsymbol{W}_i^T\boldsymbol{S}_i(\boldsymbol{Z}), \quad i = 1, 2, \ldots, v \tag{5}$$

where $\boldsymbol{Z} = [z_1, z_2, \ldots, z_p] \in \mathbb{R}^p$ denotes the input vectors, $p$ is the dimension of $\boldsymbol{Z}$, $v$ is the total number of RBFNN, $\boldsymbol{W}_i = [w_1, w_2, \ldots, w_l]^T \in \mathbb{R}^l$ denotes weight vectors in NNs, $l$ is the number of RBFNN nodes, $\boldsymbol{S}_i(\boldsymbol{Z}) = [s_1(\boldsymbol{Z}), s_2(\boldsymbol{Z}), \ldots, s_l(\boldsymbol{Z})]^T \in \mathbb{R}^l$ denotes the basis functions, and $s_j(\boldsymbol{Z}), j = 1, 2, \ldots, l$ denotes neuron activation functions. RBFNN is a particular network that uses the Gaussian radial basis functions as the basis functions

$$s_j(\boldsymbol{Z}) = \exp\left[\frac{-(\boldsymbol{Z} - \boldsymbol{o}_j)^T(\boldsymbol{Z} - \boldsymbol{o}_j)}{\varsigma_j^2}\right], \quad j = 1, 2, \ldots, l \tag{6}$$

where $\boldsymbol{o}_j = [o_{j1}, o_{j2}, \ldots, o_{jp}]^T$ is the centers of the receptive field and $\varsigma_j$ is the Gaussian function's widths. There exist optimal weights $\boldsymbol{W}_i^*$, which yields

$$H_i(\boldsymbol{Z}) = \boldsymbol{W}_i^{*T}\boldsymbol{S}_i(\boldsymbol{Z}) + \epsilon_i \tag{7}$$

where $\epsilon_i$ is the approximation errors. The ideal weight vectors $\boldsymbol{W}_i^*$ is an artificial quantities for analytical purposes, which is defined as the value of $\boldsymbol{W}_i$ that minimizes $|\epsilon_i|$

$$\boldsymbol{W}_i^* = \arg\min_{\boldsymbol{W}_i \in R^l}\{\sup_{\boldsymbol{Z} \in \Omega_{\boldsymbol{Z}}}|\epsilon_i|\}. \tag{8}$$

## D. Useful Properties, Assumptions, and Lemmas

*Property 1:* The inertia matrices $\boldsymbol{M}(\boldsymbol{q})$ and $\boldsymbol{M}_x(\boldsymbol{q})$ are symmetric positive definite [Ref-56].

*Property 2:* The matrix $\dot{\boldsymbol{M}}_x(\boldsymbol{q}) - 2\boldsymbol{C}_x(\boldsymbol{q}, \dot{\boldsymbol{q}})$ is skew symmetric [Ref-56].

*Assumption 1:* For the desired trajectory vectors $\boldsymbol{x}_d = [x_{d_1}, x_{d_2}, \ldots, x_{d_n}]^T$ and constraints $k_{c_i}, i = 1, 2, \ldots, n$, there exist positive constants $k_{d_i}, i = 1, 2, \ldots, n$, such that $|x_{d_i}| \le k_{d_i} < k_{c_i} \forall t \ge 0$.

*Assumption 2:* There exists a positive constant $\bar{f}_e$ such that $\|\boldsymbol{f}_e\| \le \bar{f}_e \forall t \ge 0$ [Ref-56].

*Lemma 1 [Ref-62]:* For any constants $k_{c_i},\ i = 1, 2, \ldots, n$, let $\chi := \{\boldsymbol{x} \in \mathbb{R}^n : |x_i(t)| < k_{c_i},\ i = 1, 2, \ldots, n, t \ge 0\} \subset \mathbb{R}^n$ and $\aleph := \mathbb{R}^l \times \chi \subset \mathbb{R}^{l+n}$ be open sets. Then, consider the system as follows:

$$\dot{\eta} = h(t, \eta) \tag{9}$$

where $\eta := [\omega, x]^T \in \aleph$ and $h : \mathbb{R}_+ \times \aleph \to \mathbb{R}^{l+n}$ is piecewise continuous in $t$ and locally Lipschitz in $\eta$ uniformly in $t$, on $\mathbb{R}_+ \times \aleph$. Let $\chi_i := \{x_i \in \mathbb{R} : |x_i(t)| < k_{c_i},\ i = 1, 2, \ldots, n, t \ge 0\} \subset \mathbb{R}$. Suppose that there exist functions $U : \mathbb{R}^l \to \mathbb{R}_+$ and $V_i : \chi_i \to \mathbb{R}_+, i = 1, 2, \ldots, n$ continuously differentiable and positive definite in their respective domains, such that

$$V_i \to \infty \ \ as \ \ |x_i| \to k_{c_i} \tag{10}$$

$$\gamma_1(\|\omega\|) \le U(\omega) \le \gamma_2(\|\omega\|) \tag{11}$$

where $\gamma_1$ and $\gamma_2$ are class $K_\infty$ functions. Let $V(\eta) := \sum_{i=1}^{n} V_i(x_i) + U(\omega)$ and $x_i(0) \in \chi$. If the inequality holds

$$\dot{V} = \frac{\partial V}{\partial \eta} \le -\mu V + C \tag{12}$$

in the set $\boldsymbol{x} \in \chi$, where $\mu$ and $C$ are positive constants, then $\boldsymbol{x}(t) \in \chi\ \forall t \in [0, \infty)$.

*Lemma 2:* For ensuring the output of system remaining in the constrained task space, we introduce IBLF candidate as

$$V = \sum_{i=1}^{n} V_i = \sum_{i=1}^{n}\int_0^{z_i}\frac{\rho k_{c_i}^2}{k_{c_i}^2 - (\rho + \varpi_i)^2}d\rho \tag{13}$$

where $z_i = x_i - \varpi_i$, and $\varpi_i$ is a continuously differentiable function satisfying $|\varpi_i| < k_{c_i}, i = 1, 2, \ldots, n$. It is known that $V$ is a continuously positive differentiable functions over the set $\{|x_i| < k_{c_i}\}$. As for $|x_i| < k_{c_i}, i = 1, 2, \ldots, n$, there is

$$\frac{z_i^2}{2} \le V_i \le \frac{k_{c_i}^2 z_i^2}{k_{c_i}^2 - x_i^2}. \tag{14}$$

[Proof omitted]

# III. CONTROL DESIGN

## A. Constrained Space and Reference Trajectory Shaping

To ensure interaction safety, the end-effector of the manipulator system should remain within the constrained task space all the time. We first shape the reference trajectory to ensure the reference trajectory within the constrained task space subjectively. In order to obtain the reference trajectory $\boldsymbol{x}_r$, we first consider a desired admittance model in the task space as follows:

$$\boldsymbol{M}_d\ddot{\tilde{\boldsymbol{x}}} + \boldsymbol{D}_d\dot{\tilde{\boldsymbol{x}}} + \boldsymbol{K}_d\tilde{\boldsymbol{x}} = \boldsymbol{f}_e \tag{22}$$

where $\tilde{\boldsymbol{x}} = \bar{\boldsymbol{x}}_r - \boldsymbol{x}_d$, $\bar{\boldsymbol{x}}_r$ is an intermediate variable vector, and $\boldsymbol{x}_d$ is the desired trajectory vector. $\boldsymbol{M}_d, \boldsymbol{D}_d$, and $\boldsymbol{K}_d$ are the desired inertia, damper, and stiffness matrices of the desired admittance model, respectively. $\bar{\boldsymbol{x}}_r$ can be obtained when $\boldsymbol{K}_d, \boldsymbol{D}_d, \boldsymbol{M}_d$, and $\boldsymbol{x}_d$ are available and $\boldsymbol{f}_e$ can be online measured. For simplicity, we decompose the admittance model into each dimension in the task space, and $\bar{x}_{r_i}$ can be obtained from the admittance model equation

$$K_{m_i}\ddot{\tilde{x}}_i + K_{d_i}\dot{\tilde{x}}_i + K_{k_i}\tilde{x}_i = f_{e_i}, \quad i = 1, 2, 3 \tag{23}$$

where $K_{m_i}, K_{d_i}$, and $K_{k_i}$ are positive constants to guarantee the desired admittance relationship at the end-effector and $\tilde{x}_i = \bar{x}_{r_i} - x_{d_i}$. For ensuring the reference trajectory remaining in the constrained region, we obtain $x_{r_i}$ by a soft saturation function as follows:

$$x_{r_i} = \begin{cases} \bar{x}_{r_i}, & \text{if } |\bar{x}_{r_i}| \le \eta k_{c_i} \\ -\theta_i(1 - e^{(\bar{x}_{r_i} + \eta k_{c_i})/\theta_i}) - \eta k_{c_i}, & \text{if } \bar{x}_{r_i} < -\eta k_{c_i} \\ \theta_i(1 - e^{(\eta k_{c_i} - \bar{x}_{r_i})/\theta_i}) + \eta k_{c_i}, & \text{if } \bar{x}_{r_i} > \eta k_{c_i} \end{cases} \tag{24}$$

where $i = 1, 2, 3$, $\theta_i = (1 - \eta)k_{c_i}$, and $\eta$ $(0 \ll \eta < 1)$ is a constant very close to 1 and selected to satisfy

$$|x_{d_i}(t)| \le k_{d_i} < \eta k_{c_i} \quad \forall t \ge 0 \tag{25}$$

where $k_{d_i}$ and $k_{c_i}$ are defined in Assumption 1. It is obvious that the soft saturation function ensures $x_{r_i}$ be twice differentiable and constrained in the task space. The soft saturation function ensures that the subjective mobile intention of robotic manipulator $x_{r_i}$ never goes beyond the constrained boundary, and the constraint is preliminarily implemented in path planning. If $x_i$ tracks $x_{r_i}$ precisely, the constraints are never violated, and the admittance relationship can be achieved in the constrained task space.

## B. Control Design With Output Constraint

Because human motion intention is uncertain within the constrained space during pHRI, only reference trajectory shaping cannot ensure the end-effector of robotic manipulators within the constrained space. Besides, unsatisfactory tracking performance under controller will cause large overshoot, which results in that the output of manipulator system is over constraints. Therefore, based on the reference trajectory shaping via constructing soft saturation function, other effective methods on constraining system output should be employed in controller design. In this work, IBLF is developed to ensure the output remaining in the predefined task space. To facilitate the analysis and explanation, we define $\boldsymbol{x}_1 = \boldsymbol{x}$ and $\boldsymbol{x}_2 = \dot{\boldsymbol{x}}$. The dynamics of manipulator system (3) can be rewritten in state-space form as follows:

$$\begin{aligned} \dot{\boldsymbol{x}}_1 &= \boldsymbol{x}_2 \\ \dot{\boldsymbol{x}}_2 &= \boldsymbol{M}_x(\boldsymbol{q})^{-1}(\boldsymbol{f} - \boldsymbol{f}_e - \boldsymbol{g}_x(\boldsymbol{q}) - \boldsymbol{C}_x(\boldsymbol{q}, \dot{\boldsymbol{q}})\boldsymbol{x}_2). \end{aligned} \tag{26}$$

We define error variables $\boldsymbol{z}_1$ and $\boldsymbol{z}_2$ as follows:

$$\begin{aligned} \boldsymbol{z}_1 &= \boldsymbol{x}_1 - \boldsymbol{x}_r \\ \boldsymbol{z}_2 &= \boldsymbol{x}_2 - \boldsymbol{\alpha} \end{aligned} \tag{27}$$

where $\boldsymbol{z}_1 = [z_{1_1}, z_{1_2}, \ldots, z_{1_n}]^T$, $\boldsymbol{z}_2 = [z_{2_1}, z_{2_2}, \ldots, z_{2_n}]^T$, and $\boldsymbol{\alpha} = [\alpha_1, \alpha_2, \ldots, \alpha_n]^T$ denotes the virtual control variable vectors.

One of control objectives is to maintain system output $\boldsymbol{x}_1$ be constrained in the constrained region, namely, $|x_{1_i}| < k_{c_i}, i = 1, 2, 3$. To avoid violating constraints, we consider IBLF candidate as follows:

$$V_1 = \sum_{i=1}^{n}\int_0^{z_{1_i}}\frac{\rho k_{c_i}^2}{k_{c_i}^2 - (\rho + x_{r_i})^2}d\rho. \tag{28}$$

The time derivative of $V_1$ yields

$$\dot{V}_1 = \sum_{i=1}^{n}\frac{z_{1_i}k_{c_i}^2}{k_{c_i}^2 - x_{1_i}^2}\dot{z}_{1_i} + \sum_{i=1}^{n}\frac{\partial V_1}{\partial x_{r_i}}\dot{x}_{r_i} \tag{29}$$

where

$$\frac{\partial V_1}{\partial x_{r_i}} = z_{1_i}\left(\frac{k_{c_i}^2}{k_{c_i}^2 - x_{1_i}^2} - \lambda_i\right) \tag{30}$$

$$\lambda_i = \frac{k_{c_i}}{2z_{1_i}}\ln\frac{(k_{c_i} + z_{1_i} + x_{r_i})(k_{c_i} - x_{r_i})}{(k_{c_i} - z_{1_i} - x_{r_i})(k_{c_i} + x_{r_i})}. \tag{31}$$

*Remark 2:* In (31)

$$\lim_{z_{1_i}\to 0}\frac{k_{c_i}}{2z_{1_i}}\ln\frac{(k_{c_i} + z_{1_i} + x_{r_i})(k_{c_i} - x_{r_i})}{(k_{c_i} - z_{1_i} - x_{r_i})(k_{c_i} + x_{r_i})} = \frac{k_{c_i}^2}{k_{c_i}^2 - x_{r_i}^2}.$$

Therefore, the singularity for this term will not happen.

We design the virtual control variable $\alpha_i$ as follows:

$$\alpha_i = -k_i z_{1_i} + \frac{\left(k_{c_i}^2 - x_{1_i}^2\right)\dot{x}_{r_i}\lambda_i}{k_{c_i}^2} \tag{32}$$

where $k_i, i = 1, 2, \ldots, n$ are positive constants. Substituting (32) into (29), we can get

$$\dot{V}_1 = -\sum_{i=1}^{n}\frac{k_i z_{1_i}^2 k_{c_i}^2}{k_{c_i}^2 - x_{1_i}^2} + \sum_{i=1}^{n}\frac{z_{1_i}z_{2_i}k_{c_i}^2}{k_{c_i}^2 - x_{1_i}^2}. \tag{33}$$

Then, we design $V_2$ as follows:

$$V_2 = V_1 + \frac{1}{2}\boldsymbol{z}_2^T\boldsymbol{M}_x(\boldsymbol{q})\boldsymbol{z}_2 \tag{34}$$

the derivative with time of $V_2$ is

$$\begin{aligned} \dot{V}_2 &= \dot{V}_1 + \boldsymbol{z}_2^T\boldsymbol{M}_x(\boldsymbol{q})\dot{\boldsymbol{z}}_2 + \frac{1}{2}\boldsymbol{z}_2^T\dot{\boldsymbol{M}}_x(\boldsymbol{q})\boldsymbol{z}_2 \\ &= -\sum_{i=1}^{n}\frac{k_i z_{1_i}^2 k_{c_i}^2}{k_{c_i}^2 - x_{1_i}^2} + \sum_{i=1}^{n}\frac{z_{1_i}z_{2_i}k_{c_i}^2}{k_{c_i}^2 - x_{1_i}^2} \\ &\quad + \boldsymbol{z}_2^T(\boldsymbol{f} - \boldsymbol{f}_e - \boldsymbol{g}_x(\boldsymbol{q}) - \boldsymbol{C}_x(\boldsymbol{q}, \dot{\boldsymbol{q}})\boldsymbol{x}_2 \\ &\quad - \boldsymbol{M}_x(\boldsymbol{q})\dot{\boldsymbol{\alpha}}) + \frac{1}{2}\boldsymbol{z}_2^T\dot{\boldsymbol{M}}_x(\boldsymbol{q})\boldsymbol{z}_2 \end{aligned} \tag{35}$$

and design the control input $\boldsymbol{f} = \boldsymbol{f}_m$ as follows:

$$\begin{aligned} \boldsymbol{f}_m = &-\begin{pmatrix} \dfrac{z_{1_1}k_{c_1}^2}{k_{c_1}^2 - x_{1_1}^2} \\ \dfrac{z_{1_2}k_{c_2}^2}{k_{c_2}^2 - x_{1_2}^2} \\ \vdots \\ \dfrac{z_{1_n}k_{c_n}^2}{k_{c_n}^2 - x_{1_n}^2} \end{pmatrix} - \boldsymbol{K}_2\boldsymbol{z}_2 + \boldsymbol{f}_e + \boldsymbol{g}_x(\boldsymbol{q}) \\ &+ \boldsymbol{C}_x(\boldsymbol{q}, \dot{\boldsymbol{q}})\boldsymbol{\alpha} + \boldsymbol{M}_x(\boldsymbol{q})\dot{\boldsymbol{\alpha}} \end{aligned} \tag{36}$$

where the positive gain matrix $\boldsymbol{K}_2 > 0$. The model-based controller can ensure that $\boldsymbol{z}_1$ and $\boldsymbol{z}_2$ will converge to zero and $\boldsymbol{x}_1$ can remain in the predefined constrained space. The proof of stability is given in Appendix A. From the engineering point of view, the model-based control input (36) cannot be designed in practical applications [Ref-56]. To address the uncertainty issue in the dynamic model, RBFNN is utilized to approximate uncertainties of manipulators. RBFNN can improve the tracking precision when the manipulator system tracks $\boldsymbol{x}_r$. An adaptive NN control input is proposed as follows:

$$f = -\begin{pmatrix} \dfrac{z_{1_1}k_{c_1}^2}{k_{c_1}^2 - x_{1_1}^2} \\ \dfrac{z_{1_2}k_{c_2}^2}{k_{c_2}^2 - x_{1_2}^2} \\ \vdots \\ \dfrac{z_{1_n}k_{c_n}^2}{k_{c_n}^2 - x_{1_n}^2} \end{pmatrix} - \boldsymbol{K}_2\boldsymbol{z}_2 + \boldsymbol{f}_e + \hat{\boldsymbol{W}}^T\boldsymbol{S}(\boldsymbol{Z}) \tag{37}$$

where $\hat{\boldsymbol{W}}$ is the estimated weight of RBFNN, $\boldsymbol{S}(\boldsymbol{Z})$ denotes the basis function, and $\boldsymbol{Z} = [\boldsymbol{q}^T, \dot{\boldsymbol{q}}^T, \boldsymbol{\alpha}^T, \dot{\boldsymbol{\alpha}}^T]^T$ is the input variable. The adaptive updating laws are designed as follows:

$$\dot{\hat{\boldsymbol{W}}}_i = -\boldsymbol{\Gamma}_i(\boldsymbol{S}_i(\boldsymbol{Z})z_{2_i} + \varphi_i\hat{\boldsymbol{W}}_i) \tag{38}$$

where $\boldsymbol{\Gamma}_i, i = 1, 2, \ldots, n$ are positive definite symmetric matrices and $\varphi_i$ are small positive constants. $\hat{\boldsymbol{W}}^T\boldsymbol{S}(\boldsymbol{Z})$ is used to estimate $\boldsymbol{W}^{*T}\boldsymbol{S}(\boldsymbol{Z})$, which is defined as follows:

$$\boldsymbol{W}^{*T}\boldsymbol{S}(\boldsymbol{Z}) = \boldsymbol{g}_x(\boldsymbol{q}) + \boldsymbol{C}_x(\boldsymbol{q}, \dot{\boldsymbol{q}})\boldsymbol{\alpha} + \boldsymbol{M}_x(\boldsymbol{q})\dot{\boldsymbol{\alpha}} - \boldsymbol{\epsilon} \tag{39}$$

where $\boldsymbol{\epsilon}$ is approximation error and $\boldsymbol{W}^*$ is the optimal weight of RBFNN. The $\tilde{\boldsymbol{W}} = \hat{\boldsymbol{W}} - \boldsymbol{W}^*$ denotes the error of weight. The adaptive NN controller with the adaptation law can ensure that $z_{1_i}, \boldsymbol{z}_2$, and $\tilde{\boldsymbol{W}}_i$ are SGUUB [Ref-56] and $x_{1_i}$ can remain in the constrained task space. The analysis of stability is carried out by a new BLF candidate $V_3 = V_2 + (1/2)\sum_{i=1}^{n}\tilde{\boldsymbol{W}}_i^T\boldsymbol{\Gamma}_i^{-1}\tilde{\boldsymbol{W}}_i$. The proof of stability is given in Appendix B.

*Theorem 1:* For the manipulator system, given the initial conditions are bounded, the proposed controller (37) with adaptive law (38) ensures that $z_{1_i}, \boldsymbol{z}_2$, and $\tilde{\boldsymbol{W}}_i$ are SGUUB [Ref-56] and $x_{1_i}$ can remain in the constrained task space. The closed-loop error signals will remain within the compact sets $\boldsymbol{\Omega}_{z_1}$, $\boldsymbol{\Omega}_{z_2}$, and $\boldsymbol{\Omega}_{\tilde{W}}$, respectively, and defined by

$$\boldsymbol{\Omega}_{z_1} = \left\{\boldsymbol{z}_1 \in \mathbb{R}^n \mid |z_{1_i}| \le \sqrt{H}, i = 1, 2, \ldots, n\right\} \tag{40}$$

$$\boldsymbol{\Omega}_{z_2} = \left\{\boldsymbol{z}_2 \in \mathbb{R}^n \mid \|\boldsymbol{z}_2\| \le \sqrt{\frac{H}{\lambda_{\min}(\boldsymbol{M}_x(\boldsymbol{q}))}}\right\} \tag{41}$$

$$\boldsymbol{\Omega}_{\tilde{W}} = \left\{\tilde{\boldsymbol{W}} \in \mathbb{R}^{l\times n} \mid \|\tilde{\boldsymbol{W}}\| \le \sqrt{\frac{H}{\lambda_{\min}(\boldsymbol{\Gamma}^{-1})}}\right\} \tag{42}$$

where $H = 2(V_3(0) + C_3/\mu_3)$. $C_3$ and $\mu_3$ are given in (51). The proof of convergence is given in Appendix C.

*Remark 3:* The proposed control architecture is shown in Fig. 2. Under our proposed controller, the control objective is achieved that the manipulator can track the shaped virtual trajectory precisely in the task space via the NN learning approach, and all error signals are SGUUB, which means that the desired admittance relationship of a manipulator can be achieved. On the other hand, the controller simultaneously guarantees that the end-effector of the manipulator system remains in the constrained task space strictly by virtual trajectory shaping and IBLF method.

[Fig. 2: Control architecture.]
