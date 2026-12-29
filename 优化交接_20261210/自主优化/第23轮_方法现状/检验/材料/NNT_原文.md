# II. Problem Formulation and Preliminaries

## A. Problem Formulation

Consider an $n$-link serial robot manipulator, its dynamics is governed by

$$H(q)\ddot{q} + C(q,\dot{q})\dot{q} + G(q) = \ell(\tau) \tag{1}$$

where $H(q)$, $C(q,\dot{q})$, and $G(q)$ represent the inertia matrix, the Coriolis/centrifugal matrix, and the gravitation torque, respectively. $q$ is the joint position with $\dot{q}$ being its corresponding velocity. In the following, $H(q)$, $C(q,\dot{q})$, and $G(q)$ are abbreviated for $H$, $C$, and $G$ for saving space, and $C$ and $G$ are unknown.

*1) Input Saturation:* $\ell(\tau)$ embodies the input saturation effect with $\ell(\tau) = \varphi(\tau,\mu) + \Delta\tau$, where

$$\begin{aligned}
\ell_i(\tau_i) &= \begin{cases} \tau_i^{\max}, & \tau_i > \tau_i^{\max} \\ \tau_i, & \tau_i^{\min} \le \tau_i \le \tau_i^{\max} \\ \tau_i^{\min}, & \tau_i < \tau_i^{\min} \end{cases} \\
\varphi_i(\tau_i,\mu_i) &= \begin{cases} \mu_i\tau_i^{\max} + \bar{\tau}_i^{\max}, & \tau_i > \mu_i\tau_i^{\max} \\ \tau_i, & \mu_i\tau_i^{\min} \le \tau_i \le \mu_i\tau_i^{\max} \\ \mu_i\tau_i^{\min} + \underline{\tau}_i^{\min}, & \tau_i < \mu_i\tau_i^{\min} \end{cases}
\end{aligned} \tag{2}$$

where $\tau_i$, $\mu_i$, $\ell_i(\cdot)$, and $\varphi_i(\cdot,\cdot)$ are the $i$th elements of $\tau$, $\mu$, $\ell(\cdot)$, and $\varphi(\cdot,\cdot)$, respectively, $\tau_i^{\max} > 0$ and $\tau_i^{\min} < 0$ are the upper and lower limits of the $i$th actuator, $\mu_i \in (0,1)$ is a user-defined parameter, and

$$\begin{aligned}
\bar{\tau}_i^{\max} &= (1-\mu_i)\tau_i^{\max}\tanh\left(\frac{\tau_i - \mu_i\tau_i^{\max}}{(1-\mu_i)\tau_i^{\max}}\right) \\
\underline{\tau}_i^{\min} &= (1-\mu_i)\tau_i^{\min}\tanh\left(\frac{\tau_i - \mu_i\tau_i^{\min}}{(1-\mu_i)\tau_i^{\min}}\right).
\end{aligned}$$

We notice that the piecewise function $\varphi(\tau,\mu)$, $\mu \in (0,1)$, is twice differentiable relative to $\tau$, and $\Delta\tau$ is bounded, which helps to get a smoother control input around the limits by designing a control law $\tau$ and then substituting it into $\varphi(\tau,\mu)$ rather than into $\ell(\tau)$. Note that, by using $\varphi(\tau,\mu)$ instead of $\bar{v} \times \tanh(\tau/\bar{v})$ employed in [Ref-14] with $\bar{v}$ being the limit of the actuator, the discrepancy $\Delta\tau$ between $\varphi(\tau,\mu)$ and $\ell(\tau)$ totally vanishes in $[\mu \odot \tau^{\min}, \mu \odot \tau^{\max}]$, and its maximum value can be tuned by $\mu$.

*2) Output Error Constraints:* The output error constraints are defined as

$$\varpi := \left\{ q \in \mathbb{R}^n \,\middle|\, -k_{ci} < q_i - q_{di} < k_{ci},\ i = 1,2,\ldots,n \right\} \tag{3}$$

where $n$ is the degree of freedom of the robot manipulator, and $k_{ci}$ are user-defined constraints. For simplicity, only symmetric constant constraints are considered in this article, while it is easy to deduce the time-varying and asymmetric constraints controller analogous to the proposed control framework.

The control problem to be resolved is stated as follows: design a trajectory tracking controller with a control law $\varphi(\tau,\mu)$ for an $n$-link robot manipulator in (1) under the output error constraints in (3) and the input saturation $\ell(\tau)$, such that the ultimately uniformly bounded (UUB) stability of the whole system is guaranteed and the tracking errors converge to a small bounded neighborhood around the origin.

## B. Definition, Lemmas, and Assumptions

*Assumption 1:* The inertia matrix $H(q)$ of the robotic dynamics is exactly known, and the desired joint trajectory $q_d(t)$ is twice differentiable.

There are multiple techniques to guarantee system stability when analyzing the Lyapunov function, such as the logic-based switchings applied in [Ref-20] and the nonlinear measures in [Ref-21]. For the ease of control design, the following lemma is introduced.

*Lemma 1 (See [Ref-22, Corollary 1.1 and Lemma 1.2]):* Let the Lyapunov function candidate $V(\chi)$ be positive and continuously differentiable with a bounded initial value $V(\chi(0))$ and $\rho_c\|\chi\|^2 \le V(\chi)$, where $\chi$ is a column vector consists of system states and weights of the neural networks, $\rho_c$ is a positive scalar. If the following inequality holds:

$$\dot{V}(\chi) \le -\gamma V(\chi) + \rho \tag{4}$$

where $\gamma > 0$ and $\rho > 0$, then $V(\chi)$ is bounded, and the solution of $\chi$ will converge exponentially to a compact set $\Omega = \{\chi \,|\, \|\chi\| \le \sqrt{\rho/(\rho_c\gamma)}\}$.

*Definition 1 (See [Ref-9, Definition 2]):* A BLF is a scalar function $V_{\mathrm{BLF}}(x)$ defined with respect to the system $\dot{x} = f(x)$ on an open region $D$ containing the origin. BLF is continuous, positive definite, and has continuous first-order partial derivatives at every point of $D$. It has the property that $V(x) \to \infty$ as $x$ approaches the boundary of $D$ and satisfies $V(x(t)) \le b\ \forall t \ge 0$ along the solution of $\dot{x} = f(x)$ for $x(0) \in D$ and some $b > 0$.

# III. Bounded Lyapunov Function

Let us begin with an example. Consider a second order integrator system given as follows:

$$\begin{aligned}
\dot{x}_1 &= x_2 \\
\dot{x}_2 &= f_2(x_1,x_2) + u
\end{aligned} \tag{5}$$

where constraint is imposed on $x_1$, requiring that $|x_1| < k_c$, and the Lyapunov function candidate is chosen as $V = V_{\mathrm{BLF}}(x_1) + 0.5x_2^2$, where $V_{\mathrm{BLF}}(x_1)$ is a BLF relative to $x_1$. To guarantee system stability, the control law is designed as

$$u = -f_2(x_1,x_2) - k_2x_2 - \tau_b \tag{6}$$

where $\tau_b := \partial V_{\mathrm{BLF}}/\partial x_1$ refers to the corresponding control term derived from a BLF.

*Remark 1:* Considering input saturation, the output error constraints are regarded as soft constraints, which implies that constraint violation should be taken into account during the control design. Fig. 1 [Fig. 1: Curves of $\partial V_{\mathrm{BLF}}/\partial x_1$ derived from different types of BLFs.] shows the curves of $\tau_b$ derived from different types of BLFs in (7) from [Ref-9] and [Ref-10]

$$\begin{aligned}
V_{\mathrm{BLF}}^{\mathrm{Log}} &= \frac{1}{2}\log\left(\frac{k_c^2}{k_c^2 - x_1^2}\right), & \tau_b^{\mathrm{Log}} &= \frac{x_1}{k_c^2 - x_1^2} \\
V_{\mathrm{BLF}}^{\mathrm{Tan}} &= \frac{k_c^2}{\pi}\tan\left(\frac{\pi x_1^2}{2k_c^2}\right), & \tau_b^{\mathrm{Tan}} &= \frac{x_1}{\cos^2\left(\frac{\pi x_1^2}{2k_c^2}\right)} \\
V_{\mathrm{BLF}}^{\mathrm{Tan}^2} &= \frac{k_c}{\pi}\tan^2\left(\frac{\pi x_1}{2k_c}\right), & \tau_b^{\mathrm{Tan}^2} &= \frac{\sin\left(\frac{\pi x_1^2}{2k_c^2}\right)}{\cos^3\left(\frac{\pi x_1^2}{2k_c^2}\right)}.
\end{aligned} \tag{7}$$

Note that when $|x_1| > k_c$, $V_{\mathrm{BLF}}^{\mathrm{Log}}(x_1)$ is undefined, and $V_{\mathrm{BLF}}^{\mathrm{Tan}}(x_1)$ is less than 0. Although $V_{\mathrm{BLF}}^{\mathrm{Tan}^2}(x_1) > 0$ for $|x_1| > k_c$, $\tau_b^{\mathrm{Tan}^2}$ behaves an opposite control direction, which may lead to system instability. Besides, all these $\tau_b$s suffer from the singularity problem at $|x_1| = k_c$ if they are applied directly to handle the soft constraints. Therefore, BLFs in (7) cannot guarantee the system stability outside the constrained space. Furthermore, the infinite increase of the control torque around the constraints may also boost the saturation effect. Hence, we turn our attention to the magnitude and control direction of $\tau_b$ along $x_1 \in \mathbb{R}$ and circumventing the singularity problem of $\tau_b$ at $|x_1| = k_c$. Next, a new form of BLF will be designed whose curves of $\tau_b$ will have similar shape as other BLFs.

To handle the constraints' effect under the consideration of input saturation, we propose the BBLF whose definition is given as follows.

*Definition 2:* A BBLF is a scalar function $V_{\mathrm{BBLF}}(x)$, $x \in \mathbb{R}$ defined with respect to the system $\dot{x} = f(x)$ along the real axis. BBLF is continuous, positive definite, and has first-order partial derivative. Let $D$ be a close region and $\partial D$ be the boundary of $D$. BBLF has the property that: 1) $\partial V_{\mathrm{BBLF}}(x)/\partial x \to \tau_b^{\max}$, as $x \to \partial D$ and 2) $\partial D = \arg\max_x |\tau_b(x)|$.

The following shows the specific mathematical form of BBLF:

$$\begin{aligned}
\bar{V}(z_1) &= \frac{1}{2}\sum_{i=0}^{n} V_{\mathrm{BBLF}}(z_{1i}) + \frac{1}{2}z_1^TK_1z_1 \\
V_{\mathrm{BBLF}}(z_{1i}) &= k_i^{\mathrm{des}}\frac{k_{\zeta i}^2\zeta_i^2}{1 - k_{\zeta i}^2\zeta_i^2}, \quad \zeta_i = \tanh\left(\kappa_i\frac{z_{1i}}{k_{ci}}\right)
\end{aligned} \tag{8}$$

where $K_1$ is a positive diagonal matrix, $z_{1i}$ is an element of the constrained variable $z_1 \in \mathbb{R}^n$, $k_{ci}$ is the user-defined constraint, $k_{\zeta i} \in (0,1)$ is a user-defined scaling factor for $\zeta_i$ such that $V_{\mathrm{BBLF}}$ is bounded for $\forall z_{1i} \in \mathbb{R}$, and $k_i^{\mathrm{des}}$ is the control gain determined by (11). $(1/2)z_1^TK_1z_1$ is an augmented component for the BBLF such that the magnitude of the feedback term will not vanished when $k_{ci} \to \infty$. Note that if $k_{\zeta i} = 1$ and $\kappa_i$ is chosen wisely, then the proposed BBLF will behave as the traditional BLFs, i.e., as $z_{1i} \to k_{ci}$ and $\bar{V} \to \infty$. Next, taking the first time derivative of (8) yields

$$\dot{\bar{V}}(z_1) = \left(\tau_b^T + z_1^TK_1\right)\dot{z}_1 \tag{9}$$

where

$$\begin{aligned}
\tau_b &= K^{\mathrm{des}}\mathrm{vec}\left(h(\zeta_i)\frac{\zeta_i}{1 - k_{\zeta i}^2\zeta_i^2}\right) \\
h(\zeta_i) &= \frac{\kappa_ik_{\zeta i}^2}{k_{ci}}\frac{1 - \zeta_i^2}{1 - k_{\zeta i}^2\zeta_i^2}
\end{aligned}$$

To meet the properties 1) and 2) of Definition 2, $\kappa_i$ is selected according to $k_{\zeta i}$, such that $\tau_{bi}$ will reach its maximum when $z_{1i}$ reaches constraint boundaries

$$\begin{aligned}
\kappa_i &= \ln\left(\sqrt{\frac{1 + \xi_i}{1 - \xi_i}}\right) \\
\xi_i &= \sqrt{\frac{3k_{\zeta i} - \sqrt{4 - 3k_{\zeta i}^2}}{2k_{\zeta i}}}
\end{aligned} \tag{10}$$

and $K^{\mathrm{des}} = \mathrm{diag}(k_i^{\mathrm{des}})$

$$k_i^{\mathrm{des}} = \tau_i^{\mathrm{des}}\left(\frac{h(\xi_i)\xi_i}{1 - k_{\zeta i}^2\xi_i^2}\right)^{-1} \tag{11}$$

where $\tau_i^{\mathrm{des}}$ is the user-defined parameter that decides the maximum control input generated from BBLF.

*Remark 2:* Fig. 2 [Fig. 2: Example of plots of $\tau_b^{\mathrm{BBLF}} = \partial V_{\mathrm{BBLF}}(z_1)/\partial z_1$ in (9) under different choices of $k_\zeta$, where $\tau^{\mathrm{des}} = 5$ N, and $\kappa$ and $k^{\mathrm{des}}$ are selected according to (10) and (11). Red dashed lines denote $\tau_b = \pm 0.1\tau^{\mathrm{des}}$, and green dashed lines denote $z_1 = \pm k_c$.] presents the curves of $\tau_b^{\mathrm{BBLF}}$ under different choices of $k_\zeta$. For the convenience of expression, we define the region of $z_1$, where $|\tau_b(z_1)| > 0.1\tau^{\mathrm{des}}$ as the activate zone. We can see that $\tau_b$ mainly activates around the constraints at $z_1 = \pm k_c$. Besides, as $k_\zeta \to 1$, the active zone becomes narrower such that when $z_1$ converge to zero, and $\tau_b$ vanishes more quickly. The proposed BBLF can be applied on iterative learning control to guarantee the control accuracy of the final iteration, such as the motion control of a soft robot in [Ref-23], tracking control for strict-feedback systems in [Ref-24], and the policy iteration for human-robot coordination in [Ref-25], while the traditional BLFs are hard to realize that, at the first iteration of the iterative learning control, the control performance usually does not achieve the prescribed control performance. From Fig. 1, we can see that when the constrained variables are in violation of the constraints, system stability cannot be guaranteed because of the reverse control direction or the singularity problem at the constraint boundaries. Note that the curve of $\tau_b^{\mathrm{BBLF}}$ is analogous to those in Fig. 1, except that $\tau_b^{\mathrm{BBLF}}$ is bounded along the real axis and without singularity problem at the constraint boundary. Accordingly, the value of $V_{\mathrm{BBLF}}(z_1)$ on the outside of constrained space is still positive. Therefore, the use of BBLF does not suffer from the feasibility condition. BBLF also features in offering flexibility of changing the boundedness of the $\tau_b$ via $\tau_b^{\mathrm{des}}$ and the slope via $k_\zeta$.

# IV. Controller Design

Unlike backstepping control in [Ref-26] where the controller is designed step by step, we introduce some auxiliary variables and give out the Lyapunov function candidate directly. Define the auxiliary variables $q_r$ and $r$ as follows:

$$\begin{aligned}
q_r &= \dot{q}_d + \Lambda e \\
r &= \dot{e} + \Lambda e
\end{aligned}$$

where $q_d$ denotes the desired joint trajectory; $e := q_d - q$ is the tracking error; and $\Lambda$ represents a positive-definite diagonal matrix. Subsequently, we have $\dot{q} = q_r - r$ and $\ddot{q} = \dot{q}_r - \dot{r}$. In the field of adaptive control, there are many approximation tools to tackle unknown dynamics; in this article, the RBFNN that is time-efficient is employed, substituting which into (1) yields the following equality:

$$H\dot{r} = W^TS + \varepsilon + H\dot{q}_r - Cz_2 - \ell(\tau) \tag{12}$$

where $W^TS + \varepsilon = C(q_r - \tilde{a}) + G$, $W^TS$ stands for the approximation of the lumped uncertainty, $\varepsilon \in L_\infty$ is the approximation error, and $S$ is short for $S(q_r,q,\dot{q},\tilde{a})$; $z_2 := r - \tilde{a}$, where $\tilde{a}$ is another auxiliary variable regarding the input saturation, and it will be specified later.

Let us take a further look at the approximation component $W^TS$; expanding the lumped uncertainty yields

$$\begin{aligned}
&C(q,\dot{q})q_r + G(q) - C(q,\dot{q})\tilde{a} \\
&\quad = \underbrace{C(q_d - e,\dot{q}_d - \dot{e})(\dot{q}_d + \Lambda e) + G(q_d - e)}_{\approx \hat{W}_1^TS_1}\underbrace{-C(q,\dot{q})\tilde{a}}_{\approx \hat{W}_2^TS_2}.
\end{aligned} \tag{13}$$

We divide the abovementioned lumped uncertainty into two parts and use two RBFNNs to approximate them separately: $\hat{W}_1^TS_1(q_d,\dot{q}_d,e,\dot{e}) \approx C(q_d - e,\dot{q}_d - \dot{e})(\dot{q}_d + \Lambda e) + G(q_d - e)$ and $\hat{W}_2^TS_2(q,\dot{q},\tilde{a}) \approx -C(q,\dot{q})\tilde{a}$. Hence, $S = [S_1^T,\ S_2^T]^T$, and $\hat{W}^T = [\hat{W}_1^T,\ \hat{W}_2^T]$.

*Remark 3:* To reduce the number of the hidden neurons, a simplified structure of the RBFNN for $\hat{W}_1^TS_1$ is adopted, as shown in Fig. 3 [Fig. 3: Illustration of the simplified structure of the RBFNN $\hat{W}_1^TS_1(q_d,\dot{q}_d,e,\dot{e})$, where the yellow solid circles denote the output neurons and the blue solid circles stand for the hidden neurons mapping the input column vector into a scalar by using a Gaussian function in (14).], where $\hat{W}_2^TS_2(q,\dot{q},\tilde{a})$ shares a similar structure, $S_1 = [\Phi_{q_d}(q_d)^T,\ \Phi_{\dot{q}_d}(\dot{q}_d)^T,\ \Phi_e(e)^T,\ \Phi_{\dot{e}}(\dot{e})^T]^T$, $S_2 = [\Phi_q(q)^T,\ \Phi_{\dot{q}}(\dot{q})^T,\ \Phi_{\tilde{a}}(\tilde{a})^T]^T$, and the Gaussian function is

$$\phi(x) = \exp\left(-(x - c)^T\left(\Sigma^2\right)^{-1}(x - c)\right) \tag{14}$$

where $c$ is the center, $x$ is the input signal, and $\Sigma$ is the standard deviation matrix. Although the simplified network may results in larger $\|\varepsilon\|$, it can greatly reduce the complexity of the network. Simulation results show that the degradation of the control performance is acceptable. Besides, we select the input signals of the first RBFNN as $q_d,\dot{q}_d,e,\dot{e}$ rather than the commonly used $q,\dot{q},q_r$ out of the consideration that at the transient phase, magnitudes of $q$ and $\dot{q}$ are unpredictable, the centers will need some gut feeling to be set, and these parameters may varies with different desired trajectories. However, with the known $q_d$ and $\dot{q}_d$, the centers can be set to make part of the network sufficiently excited under limited neurons. The second RBFNN uses $q$ (not $q_d$ and $e$), $\dot{q}$ (not $\dot{q}_d$ and $\dot{e}$), and $\tilde{a}$ as input signals in order to inject more information into the network for better approximation.

Let $z_1 = e$ and define an error dynamic system governed by the auxiliary variables mentioned earlier and the robot dynamics in (1) as follows:

$$\begin{aligned}
\dot{z}_1 &= z_2 + \tilde{a} - \Lambda z_1 \\
\dot{z}_2 &= \dot{r} - \dot{\tilde{a}}.
\end{aligned} \tag{15}$$

The Lyapunov function candidate is then chosen to be

$$V = \bar{V} + \frac{1}{2}z_2^THz_2 + \frac{1}{2}\mathrm{tr}\left(\widetilde{W}^T\Gamma^{-1}\widetilde{W}\right) \tag{16}$$

where $\widetilde{W} = W - \hat{W}$. Taking its first time derivative along (9), (12), and (15) and the skew-symmetric property of $\dot{H} - 2C$, one can obtain

$$\begin{aligned}
\dot{V} = {} & \left(\tau_b^T + z_1^TK_1\right)(z_2 + \tilde{a} - \Lambda z_1) - \mathrm{tr}\left(\widetilde{W}^T\Gamma^{-1}\dot{\hat{W}}\right) \\
& + z_2^T\left(W^TS + \varepsilon + H\dot{q}_r - \ell(\tau) - H\dot{\tilde{a}}\right).
\end{aligned} \tag{17}$$

Design the following auxiliary system:

$$\dot{\tilde{a}} = -H^{-1}(K_{\tilde{a}}\tilde{a} + \tilde{\tau}) \tag{18}$$

where $\tilde{\tau} = \tau - \varphi(\tau,\mu)$ so that the input saturation effect can be properly handled in the stability analysis. Finally, the control scheme is proposed as follows:

$$\begin{aligned}
\tau &= \underbrace{\hat{W}^TS + H\dot{q}_r}_{\mathcal{A}} + \underbrace{K_2r + K_1z_1}_{\mathcal{B}} + \underbrace{\tau_b}_{\mathcal{C}} + \underbrace{(K_{\tilde{a}} - K_2)\tilde{a}}_{\mathcal{D}} \\
\upsilon &= \varphi(\tau,\mu)
\end{aligned} \tag{19}$$

with the updated law

$$\dot{\hat{W}} = \Gamma\left(Sz_2^T - \gamma\hat{W}\right) \tag{20}$$

where the proposed controller consists of four components, as shown in Fig. 4 [Fig. 4: Block diagram of the proposed control scheme.]: 1) $\mathcal{A}$ serves for nonlinear compensation; 2) $\mathcal{B}$ is to suppress the compensation error and to improve the system's robustness; 3) $\mathcal{C}$ is responsible for handling the constraint problem; and 4) $\mathcal{D}$ systematically incorporates the input saturation effects into the controller; $\upsilon$ is the final designed control input.

*Remark 4:* It worth mentioning the benefit of the boundedness of $\tau_b$. Combined with $\tau$ in (19), the proposed auxiliary system in (18) is bounded-input bounded-output (BIBO) since: 1) the user-defined $K_{\tilde{a}}$ and the inverse of inertia matrix $H$ are positive definite throughout the control, which implies that the auxiliary system is Hurwitz and 2) $\tau_b$ generated from BBLF is bounded regardless of the value of $z_1$, and thus, the input for the auxiliary system is also bounded. Therefore, $\tilde{a} \in L_\infty$ during the control.

*Theorem 1:* For an $n$-link serial robot manipulator with dynamics in (1) under Assumption 1, unknown $C$ and $G$, the control input saturation in (2), and the output error constraints in (3), if it is controlled by (19) with an auxiliary system given by (18) and the updated law in (20), then the whole system will be UUB stable, and the tracking errors of the robot manipulator will converge to a small region around the origin.

[Proof omitted]
