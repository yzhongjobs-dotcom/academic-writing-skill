# II. Problem Formulation and Preliminaries

## A. Problem Formulation

Generally, the dynamic equation of an $n$-DOF (degree of freedom) robot is described as

$$M(q)\ddot{q} + C(q, \dot{q})\dot{q} + G(q) = \tau \tag{1}$$

where $q, \dot{q}, \ddot{q} \in R^n$ can be, respectively, expressed as the vectors of joint position, velocity, and acceleration. The terms $M(q), C(q, \dot{q}) \in R^{n \times n}$, and $G(q) \in R^n$, respectively, denote the inertia matrix, Coriolis and centripetal torque matrix, and gravity vector. $\tau \in R^n$ is the control torque applied to the joints.

The objective of the controller design is to make the joint position $q$ in (1) track the desired trajectory $q_d$ with fixed-time convergence regardless of the initial conditions. Meanwhile, the output constraints should not be violated during the control operation. Moreover, when the system inputs are not within the NN's approximation domain, the global stability of the closed-loop system should be guaranteed. The controller design strategy is demonstrated in Fig. 1.

[Fig. 1: Framework for the global fixed-time NN robot controller.]

## B. Preliminaries

*Property 1 ([Ref-25]):* The term $M(q)$ is a symmetric and positive definite matrix. And the term $\dot{M}(q) - 2C(q, \dot{q})$ is a skew symmetric matrix which satisfies that $\iota^T(\dot{M}(q) - 2C(q, \dot{q}))\iota = 0, \forall \iota \in R^n$.

*Assumption 1:* The desired trajectory $q_d$ is bounded. The first-order derivative of $q_d$ exists and is continuous. Moreover, $\dot{q}_d$ is also bounded.

*Lemma 1 ([Ref-26]):* For a general Lyapunov function $V(x)$, when the following inequality exists: $\dot{V}(x) \leq -\eta_1 V^{\rho_1}(x) - \beta_1 V^{\rho_2}(x) + a_1$, where $a_1$ is a positive constant and the parameters $\rho_1 \in (0, 1)$, $\rho_2 \in (1, \infty)$, the system $\dot{x}(t) = f(x)$ can be seen as practical fixed-time stable. And the residual set of the system is

$$\Omega_1 = \left\{ x | V \leq \min\left( [a_1/(\eta_1(1-\theta))]^{1/\rho_1}, [a_1/(\beta_1(1-\theta))]^{1/\rho_2} \right) \right\}$$

where $\theta$ represents a positive constant satisfying that $\theta \in (0, 1)$. The convergence time of the system is $T \leq T_{\max} = \frac{1}{\eta_1\theta(1-\rho_1)} + \frac{1}{\beta_1\theta(\rho_2-1)}$.

*Lemma 2 ([Ref-27]):* The following inequalities hold for any $r_i \in R$ and $p \in R^+$:

$$\sum_{i=1}^{n} |r_i|^p \geq \left( \sum_{i=1}^{n} |r_i| \right)^p, 0 < p \leq 1 \tag{2}$$

$$\sum_{i=1}^{n} |r_i|^p \geq n^{1-p} \left( \sum_{i=1}^{n} |r_i| \right)^p, p > 1. \tag{3}$$

*Lemma 3 ([Ref-28]):* For any $y \in R$ and $\varpi \in R^+$, the following inequality holds:

$$0 \leq |y| - y\tanh\left(\frac{y}{\varpi}\right) \leq c\varpi \tag{4}$$

where $c$ is a positive constant satisfying that $c = e^{-(c+1)}$, i.e., $c = 0.2785$.

*Remark 1 ([Ref-29]):* A novel function is defined as follows for any $\mu \in R$:

$$sig^b(\mu) = |\mu|^b \mathrm{sign}(\mu) \tag{5}$$

where $b$ is a positive constant and $\mathrm{sign}(\cdot)$ can be seen as the signum function.

*Radial Basis Function Neural Network ([Ref-30]):* In our work, the RBFNN has been employed to compensate for unknown system function $f(Z) : R^u \rightarrow R$ in the controller design

$$\hat{f}(Z) = \sum_{i=1}^{N_0} \hat{w}_i s_i(Z) = \hat{W}^T S(Z) \tag{6}$$

where $Z \in \Omega_{Z_0} \subset R^u$ and $u$ represent the NN input vector and its dimension, respectively. The term $\hat{W} \in R^{N_0}$ denotes the estimation of the optimal constant weight vector $W^*$. $N_0$ denotes the number of the selected NN nodes. The term $S(Z) = [s_1(Z), s_2(Z), \ldots, s_{N_0}(Z)]^T \in R^{N_0}$ represents the regression vector, with $s_i(Z)$ being selected as a general radial basis function as follows:

$$s_i(Z, \upsilon_i) = \exp\left[ \frac{-(Z - \upsilon_i)^T(Z - \upsilon_i)}{\sigma_i^2} \right] \tag{7}$$

where $\upsilon_i \in R^u$ and $\sigma_i \in R$, respectively, denote the center vector and the positive width parameter of the $i$th NN node. The RBFNN in (6) can approximate the continuous function $f(Z) : R^u \rightarrow R$ to arbitrary accuracy as long as the node number is sufficiently large over the compact set $\Omega_{Z_0}$

$$f(Z) = W^{*T} S(Z) + \varepsilon(Z), \quad \forall Z \in \Omega_{Z_0} \in R^u \tag{8}$$

where $\varepsilon(Z)$ denotes the approximation error of the NN. And $\varepsilon(Z)$ is bounded by a positive constant $\bar{\varepsilon}$, i.e., $|\varepsilon(Z)| \leq \bar{\varepsilon}$ for all $Z \in \Omega_{Z_0}$. The ideal weight vector $W^*$ is the term that minimizes $\varepsilon(Z)$ for all $Z \in \Omega_{Z_0}$, i.e.,

$$W^* = \arg\min_{W \in R^{N_0}} \left\{ \sup_{Z \in \Omega_{Z_0}} \left| f(Z) - \hat{W}^T S(Z) \right| \right\}. \tag{9}$$

# III. Control Design

Before the controller design, the tracking error signals of the robot manipulator can be defined as follows:

$$e = q - q_d \quad z = \dot{q} - \alpha \tag{10}$$

where $e = [e_1, e_2, \ldots, e_n]^T \in R^n$ and $z = [z_1, z_2, \ldots, z_n]^T \in R^n$ represent the position tracking error vector and the velocity tracking error vector of the robot manipulator, respectively. The vectors $q \in R^n$ and $q_d \in R^n$ represent the actual trajectory and desired trajectory for the joints, respectively. And $\alpha = [\alpha_1, \alpha_2, \ldots, \alpha_n]^T \in R^n$ is the virtual control vector which will be designed later.

## A. Requirement for Transient Performance

The boundary functions $\xi_{1i}$ and $\xi_{2i}$ are constructed to constrain the tracking error $e_i$ in different directions as follows:

$$\xi_{1i} = -\left[ (\phi_{0,1i} - \phi_{\infty,1i})e^{-l_{1i}t} + \phi_{\infty,1i} \right] \tag{11}$$

$$\xi_{2i} = (\phi_{0,2i} - \phi_{\infty,2i})e^{-l_{2i}t} + \phi_{\infty,2i} \tag{12}$$

where $\phi_{0,ji}, \phi_{\infty,ji}, l_{ji}$ $(i = 1, 2, \ldots, n, j = 1, 2)$ are proper positive constants.

*Remark 2:* The functions $\xi_{2i}$ and $\xi_{1i}$ are, respectively, defined as the upper and lower bounds of the error $e_i$ where $e_i = q_i - q_{di}$, i.e., the tracking error $e_i$ should be constrained in the range $\xi_{1i} < e_i < \xi_{2i}$. From (11), (12), and the monotonicity of the exponential function, we can specify the transient and steady-state tracking performance by properly selecting the parameters $\phi_{0,ji}, \phi_{\infty,ji}, l_{ji}$ $(i = 1, 2, \ldots, n, j = 1, 2)$.

## B. Global NN Controller Design Involving BLF

The following coordinate transformation is applied on the tracking error vector $e$:

$$\varphi_a = \left[ \frac{e_1}{\xi_{11}}, \frac{e_2}{\xi_{12}}, \ldots, \frac{e_n}{\xi_{1n}} \right]^T \tag{13}$$

$$\varphi_b = \left[ \frac{e_1}{\xi_{21}}, \frac{e_2}{\xi_{22}}, \ldots, \frac{e_n}{\xi_{2n}} \right]^T. \tag{14}$$

Then a new vector $\varphi$ is defined as $\varphi = [\varphi_1, \varphi_2, , \ldots, \varphi_n]^T$ where

$$\varphi_i = h_i(e_i)\varphi_{bi} + (1 - h_i(e_i))\varphi_{ai}, \quad i = 1, 2, \ldots, n. \tag{15}$$

The terms $\varphi_{ai}$ and $\varphi_{bi}$ in (15) are the $i$th elements of the vectors $\varphi_a$ and $\varphi_b$, respectively. And $h_i(e_i)$ is a function that can be defined as follows:

$$h_i(e_i) = \begin{cases} 1 & e_i \geq 0 \\ 0 & e_i < 0 \end{cases}. \tag{16}$$

Inspired by [Ref-31], an asymmetric candidate BLF can be constructed as follows:

$$V_1 = \sum_{i=1}^{n} \left( \frac{h_i}{2} \ln \frac{1}{1 - \varphi_{bi}^2} + \frac{1 - h_i}{2} \ln \frac{1}{1 - \varphi_{ai}^2} \right) \tag{17}$$

where the initial value of $e_i$ satisfies that $\xi_{1i}(0) < e_i(0) < \xi_{2i}(0)$.

Taking the derivative of (17), we can get

$$\dot{V}_1 = \sum_{i=1}^{n} \left[ h_i \frac{1}{1 - \varphi_{bi}^2} \varphi_{bi}\dot{\varphi}_{bi} + (1 - h_i) \frac{1}{1 - \varphi_{ai}^2} \varphi_{ai}\dot{\varphi}_{ai} \right]. \tag{18}$$

From (13) and (14), we can get that

$$\dot{\varphi}_{ai} = \frac{\dot{e}_i \xi_{1i} - e_i \dot{\xi}_{1i}}{\xi_{1i}^2} \quad \dot{\varphi}_{bi} = \frac{\dot{e}_i \xi_{2i} - e_i \dot{\xi}_{2i}}{\xi_{2i}^2}. \tag{19}$$

Substituting (10) and (19) into (18), we have

$$\begin{aligned} \dot{V}_1 = &\sum_{i=1}^{n} \left[ \frac{h_i \varphi_{bi}}{(1 - \varphi_{bi}^2)\xi_{2i}} \left( z_i + \alpha_i - \dot{q}_{di} - e_i \frac{\dot{\xi}_{2i}}{\xi_{2i}} \right) \right] \\ &+ \sum_{i=1}^{n} \left[ \frac{(1 - h_i)\varphi_{ai}}{(1 - \varphi_{ai}^2)\xi_{1i}} \left( z_i + \alpha_i - \dot{q}_{di} - e_i \frac{\dot{\xi}_{1i}}{\xi_{1i}} \right) \right]. \end{aligned} \tag{20}$$

Then the virtual controller $\alpha_i$ can be designed as

$$\begin{aligned} \alpha_i = {}& \dot{q}_{di} - k_{1i}e_i - \frac{h_i k_{2i}\varphi_{bi}^2 e_i}{1 - \varphi_{bi}^2} - \frac{(1 - h_i)k_{2i}\varphi_{ai}^2 e_i}{1 - \varphi_{ai}^2} \\ &- h_i k_{3i} \left( \frac{1}{2}e_i^2 + \frac{1}{2}\xi_{2i}^2 \right)^{\frac{1}{2}} (1 - \varphi_{bi}^2)^{\frac{1}{4}} - \delta_i e_i \\ &+ (1 - h_i) k_{3i} \left( \frac{1}{2}e_i^2 + \frac{1}{2}\xi_{1i}^2 \right)^{\frac{1}{2}} (1 - \varphi_{ai}^2)^{\frac{1}{4}} \end{aligned} \tag{21}$$

where

$$\delta_i = \sqrt{\left( \frac{\dot{\xi}_{1i}}{\xi_{1i}} \right)^2 + \left( \frac{\dot{\xi}_{2i}}{\xi_{2i}} \right)^2 + k_{ai}} \tag{22}$$

and $k_{1i}$, $k_{2i}$, $k_{3i}$, and $k_{ai}$ are all proper positive constants. The term $k_{ai}$ is selected to ensure the boundedness of $\dot{\alpha}_i$ when $\dot{\xi}_{1i} = \dot{\xi}_{2i} = 0$.

Substituting (21) into (20), we have

$$\begin{aligned} \dot{V}_1 = &\sum_{i=1}^{n} \left[ \left( \frac{h_i e_i}{\left(1 - \frac{e_i^2}{\xi_{2i}^2}\right)\xi_{2i}^2} + \frac{(1 - h_i)e_i}{\left(1 - \frac{e_i^2}{\xi_{1i}^2}\right)\xi_{1i}^2} \right) z_i \right] \\ &- \sum_{i=1}^{n} \left[ \frac{k_{1i}h_i e_i^2}{\left(1 - \frac{e_i^2}{\xi_{2i}^2}\right)\xi_{2i}^2} + \frac{(1 - h_i)k_{1i}e_i^2}{\left(1 - \frac{e_i^2}{\xi_{1i}^2}\right)\xi_{1i}^2} \right] \\ &- \sum_{i=1}^{n} \left[ \frac{k_{2i}h_i^2\varphi_{bi}^4}{\left(1 - \varphi_{bi}^2\right)^2} + \frac{(1 - h_i)^2 k_{2i}\varphi_{ai}^4}{\left(1 - \varphi_{ai}^2\right)^2} \right] \\ &- \sum_{i=1}^{n} \left[ \frac{k_{3i}h_i^2\varphi_{bi}\sqrt{\frac{1}{2}e_i^2 + \frac{1}{2}\xi_{2i}^2}}{\left(1 - \varphi_{bi}^2\right)^{\frac{3}{4}}\xi_{2i}} \right] \\ &+ \sum_{i=1}^{n} \left[ \frac{k_{3i}(1 - h_i)^2\varphi_{ai}\sqrt{\frac{1}{2}e_i^2 + \frac{1}{2}\xi_{1i}^2}}{\left(1 - \varphi_{ai}^2\right)^{\frac{3}{4}}\xi_{1i}} \right] \\ &- \sum_{i=1}^{n} \left[ \frac{h_i\varphi_{bi}^2}{(1 - \varphi_{bi}^2)} \left( \delta_i + \frac{\dot{\xi}_{2i}}{\xi_{2i}} \right) + \frac{(1 - h_i)\varphi_{ai}^2}{(1 - \varphi_{ai}^2)} \left( \delta_i + \frac{\dot{\xi}_{1i}}{\xi_{1i}} \right) \right] \end{aligned} \tag{23}$$

where $h_i(1 - h_i) = 0$ has been used for the above derivation.

When $e_i \geq 0$, from (12) and (14), we have

$$-\sum_{i=1}^{n} \frac{k_{3i}h_i^2\varphi_{bi}\sqrt{\frac{1}{2}e_i^2 + \frac{1}{2}\xi_{2i}^2}}{\left(1 - \varphi_{bi}^2\right)^{\frac{3}{4}}\xi_{2i}} \leq -\sum_{i=1}^{n} \frac{k_{3i}h_i^2\left(\varphi_{bi}^2\right)^{\frac{3}{4}}}{\left(1 - \varphi_{bi}^2\right)^{\frac{3}{4}}}. \tag{24}$$

When $e_i < 0$, from (11) and (13), we have

$$\sum_{i=1}^{n} \frac{k_{3i}(1 - h_i)^2\varphi_{ai}\sqrt{\frac{1}{2}e_i^2 + \frac{1}{2}\xi_{1i}^2}}{\left(1 - \varphi_{ai}^2\right)^{\frac{3}{4}}\xi_{1i}} \leq -\sum_{i=1}^{n} \frac{k_{3i}(1 - h_i)^2\left(\varphi_{ai}^2\right)^{\frac{3}{4}}}{\left(1 - \varphi_{ai}^2\right)^{\frac{3}{4}}}. \tag{25}$$

By (22), we can obtain the following inequalities:

$$\delta_i + \frac{\dot{\xi}_{2i}}{\xi_{2i}} \geq 0 \qquad \delta_i + \frac{\dot{\xi}_{1i}}{\xi_{1i}} \geq 0. \tag{26}$$

Substituting (15), (24), (25), and (26) into (23), we can get that

$$\dot{V}_1 \leq \sum_{i=1}^{n} \left[ -\frac{k_{1i}\varphi_i^2}{1 - \varphi_i^2} - \frac{k_{2i}(\varphi_i^2)^2}{(1 - \varphi_i^2)^2} - \frac{k_{3i}(\varphi_i^2)^{\frac{3}{4}}}{(1 - \varphi_i^2)^{\frac{3}{4}}} + \varsigma_i e_i z_i \right] \tag{27}$$

where

$$\varsigma_i = \frac{h_i}{\xi_{2i}^2 - e_i^2} + \frac{1 - h_i}{\xi_{1i}^2 - e_i^2}. \tag{28}$$

Then a candidate Lyapunov function can be constructed as follows:

$$V_2 = V_1 + \frac{1}{2}z^T M z. \tag{29}$$

Taking the derivative of (29) combined with (1), (10), and Property 1, we have

$$\dot{V}_2 = \dot{V}_1 + z^T(\tau - C\alpha - G - M\dot{\alpha}) \tag{30}$$

where $M$, $C$, and $G$ represent the abbreviation of $M(q)$, $C(q, \dot{q})$, and $G(q)$, respectively. The unknown vector which will be approximated by the RBFNNs is defined as

$$F(Z) = -M\dot{\alpha} - C\alpha - G \tag{31}$$

where $F(Z) = [f_1(Z), f_2(Z), \ldots, f_n(Z)]^T$. And the input vector can be defined as $Z = [q^T, \dot{q}^T, \alpha^T, \dot{\alpha}^T]^T \in R^{4n}$. It should be noted that the unknown function $f_i(Z)$ approximated by the NN is upper bounded by a known nonnegative smooth function $\bar{f}_i(Z)$ such that $|f_i(Z)| \leq \bar{f}_i(Z)$ $\forall Z \in R^{4n}$.

Substituting (31) into (30), we can obtain that

$$\dot{V}_2 = \dot{V}_1 + z^T[\tau + F(Z)]. \tag{32}$$

Then the RBFNNs can be applied to approximate the items $f_i(Z), i = 1, 2, \ldots, n$, respectively, as follows:

$$\begin{aligned} \hat{f}_i(Z) &= \hat{W}_i^T S_i(Z) \\ f_i(Z) &= W_i^{*T} S_i(Z) + \varepsilon_i \end{aligned} \tag{33}$$

where $W_i^{*T} \in R^{N_{0i}}$ and $\hat{W}_i^T \in R^{N_{0i}}$ are the optimal NN weight vector and the estimation of $W_i^{*T}$, respectively. $N_{0i}$ represents the node number of the $i$th NN. $S_i(Z) \in R^{N_{0i}}$ represents the basis function vector. The term $\varepsilon_i \in R$ represents the estimation error of the $i$th NN which is bounded by $\varepsilon_i < \bar{\varepsilon}_i$.

To extend SGUUB of the traditional NNs to GUUB, the following function can be defined:

$$\gamma_i(e_i) = \begin{cases} 1 & |e_i| < d_{1i} \\ \frac{d_{2i}^2 - e_i^2}{d_{2i}^2 - d_{1i}^2} e^{\left( \frac{e_i^2 - d_{1i}^2}{\varkappa_i\left(d_{2i}^2 - d_{1i}^2\right)} \right)^2} & d_{1i} \leq |e_i| \leq d_{2i} \\ 0 & |e_i| > d_{2i} \end{cases} \tag{34}$$

where $d_{1i}$ and $d_{2i}$ are all positive constants that satisfy $d_{1i} < d_{2i}$. The parameters $\varkappa_i$ are the positive constants with $\varkappa_i \geq 1$.

Then the global NN controller can be designed as follows:

$$\begin{aligned} \tau_i = &- k_{4i}z_i - \varsigma_i e_i - \gamma_i(e_i)\hat{f}_i - (1 - \gamma_i(e_i))\bar{f}_i \tanh\left( \frac{z_i \bar{f}_i}{\varpi_i} \right) \\ &- k_{5i}z_i^3 - k_{6i}\mathrm{sig}^{0.5}(z_i) \end{aligned} \tag{35}$$

where $k_{4i}$, $k_{5i}$, $k_{6i}$, and $\varpi_i$ are all proper positive constants satisfying that $k_{4i} > \frac{1}{2}$, $k_{5i} > \frac{1}{2}$. The term $\mathrm{sig}^{0.5}(z_i)$ has the meaning shown in Remark 1.

The adaptive law for the NN weight is designed as

$$\dot{\hat{W}}_i = Q_i\left( \gamma_i z_i S_i(Z) - m_i \hat{W}_i \right) \tag{36}$$

where $Q_i$ is a positive definitive diagonal matrix. The parameter $m_i$ is a positive constant.

*Remark 3:* From Fig. 2 , we can know that when $e_i$ runs in the NN approximation domain $\Omega_{1i}$, the robust item $(1 - \gamma_i(e_i))\bar{f}_i \tanh(\frac{z_i \bar{f}_i}{\varpi_i})$ in (35) turns to 0 and only the item $\gamma_i(e_i)\hat{f}_i$ plays a role. When the state runs out of domain $\Omega_{2i}$, only the robust item plays a role and pulls the state back. When the state is between $\Omega_{1i}$ and $\Omega_{2i}$, both the terms play a role and pull the state to the approximation domain $\Omega_{1i}$.

[Fig. 2: Global NN tracking performance.]

*Theorem 1:* For the unknown robot manipulator in (1), when the initial conditions are within the output constraints in (11) and (12), the tracking error $e_i$ in (10) can be fixed-time convergent without violating the constraints when the NN controller in (35) and the adaptive law in (36) are employed. Moreover, all the closed-loop signals in the system are GUUB.

[Proof omitted]

*Remark 6:* From (46) and (51), we can conclude that the relatively small $\Lambda_1$ and $\Lambda_2$ and the relatively large $\psi_1$, $\psi_2$, and $\psi_3$ will lead to the smaller tracking error without violating the predefined output constraints. From (52), we can conclude that relatively large $\psi_2$ and $\psi_3$ will lead to shorter convergence time. From the definitions of the above terms in the article, we can see that the relatively small $\Lambda_1$ and $\Lambda_2$ can be obtained from the relatively small $\varpi_i$ and $m_i$. The relatively large $\psi_1$, $\psi_2$, and $\psi_3$ can be obtained from the relatively large $m_i$, $Q_i$, and $k_{ji}(j = 1, 2, \ldots, 6)$. The above theoretical analysis can guide the parameter adjustment combined with the operator's experience to obtain better control performance.
