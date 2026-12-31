# Introduction

Over the past decades, wearable robotic exoskeletons have been used to assist walking, augment human strength and endurance, and support medical rehabilitation [1]–[3]. Most existing exoskeletons are rigid structures, which transfer the body weight to the ground during walking and thus reduce the load and energy consumption of the wearer [4]–[7]. However, rigid structures have large inertia and are difficult to align with the human joints, which increases the net metabolic rate of the wearer. In daily life, moreover, partial assistance is more common than the full support provided by rigid exoskeletons in the laboratory. Soft exosuits have therefore been designed to assist walking [9]. They transmit tensile forces to the limb through contracting cables and are lighter, smaller, and more flexible than rigid exoskeletons [10]. As the wearer carries such a suit into daily life, it has to provide assistance on the various terrains where walking takes place.

Terrain has a direct influence on walking. The roughness, damping, stiffness, and friction of the ground affect gait biomechanics and energy consumption [14]. For example, walking on sand consumes 2.1–2.7 times as much energy as walking on level ground [15]. Humans can easily switch their gait to compensate for the force variation and instability caused by a change of terrain. An ankle exosuit has to work together with this ability, since the cable pulls the ankle while the foot is in contact with the ground. The impedance parameters that describe this interaction are unknown and change with the terrain, which may make the interaction between the exosuit and the ground unstable. Insufficient adaptation restricts the movement of the wearer and, in the worst case, leads to falls [33]. Therefore, it is essential to consider how an exosuit can adapt its assistance to the terrain.

Exosuits have been developed with both passive and actuated designs. In [11], a passive ankle exoskeleton was developed to provide assistance through energy conversion and flexible transmission, where the interaction between the exoskeleton and the environment was not considered. In [13], an unpowered ankle exoskeleton without protruding components was designed to assist ankle flexion, but it cannot adapt to complex dynamic environments. For actuated exosuits, human-in-the-loop control has been employed to involve the suit actively in human motion. In [30], a force-based position controller was used in a soft exosuit. In [31] and [32], admittance-based force tracking was employed to assist the lower or upper limbs. These studies have shown that a cable-driven suit can deliver assistance within the motion loop of the wearer. However, the controller in [30] does not adapt to walking on different terrains, and few works have been able to identify the terrain and adapt to it during walking. To achieve this adaptation, the exosuit needs information about the interaction between the foot and the ground.

Impedance learning provides a way to obtain such information. The human central nervous system can efficiently regulate limb motion and impedance in dynamic environments with uncertain internal dynamics [16], [17]. Inspired by this ability, learning methods have been used to adjust the parameters of a target impedance model [19], [20], [49]. In [21], an equilibrium point control model was employed, and the stiffness was learned by a natural actor–critic algorithm according to different application requirements. In [22], a framework was proposed for robots to actively learn the motion and stiffness features of human demonstrators. In [23], a sensorless admittance controller was designed for a manipulator interacting with unknown environments under actuator saturation. In [49], impedance learning in an outer loop was combined with position control in an inner loop, where the outer loop generates a virtual reference trajectory and the inner loop tracks it. This two-loop structure is suitable for an exosuit, because the effect of the terrain can be expressed in the reference trajectory of the ankle. In the learning methods of [21]–[23] and [49], the environment dynamics are described or estimated by conventional adaptive means.

For a cable-driven ankle exosuit, information about the ground is contained in a signal that is already measured. When the foot–ground interaction is described by a damping–stiffness model, the cable force is linear in the two impedance parameters. At each instant, however, this relation provides only one equation for the damping and stiffness of each ankle, and a criterion is needed to determine both of them. We therefore formulate the learning of the foot–ground impedance as a quadratic program (QP), where the weighted estimation errors of the damping and stiffness are minimized subject to the cable force relation and prescribed bounds. This formulation enables the exosuit to adjust the damping and stiffness simultaneously by using the measured cable force and the desired trajectory of the ankle.

Since the cable force and the desired trajectory vary continuously, the solution of the QP needs to be updated throughout walking. Conventional descent methods for QPs compute the Hessian matrix of the Lagrangian function repeatedly [45], [46]. In contrast, a QP can be transformed into a linear variational inequality and solved by a primal–dual projection model, which has been applied to the joint torque optimization of redundant manipulators and the contact force distribution of quadruped robots [43], [44]. Motivated by these works, the primal–dual projection model is employed to solve the impedance learning problem, where the bounds on the estimation errors are imposed by projection. The impedance estimates can thus be updated with the measured cable force without repeated computation of the Hessian matrix.

The adaptation to the terrain also depends on the accuracy with which the ankle tracks the resulting reference trajectory. The slack of the Bowden cable causes time delay and tracking errors, and the human–exosuit system is subject to nonlinearity, compliance, friction, and disturbances. Proportional–derivative (PD) control can guarantee closed-loop stability with adjustable gains, but its performance is sensitive to unknown dynamics. Adaptive control has been widely studied to deal with parametric and nonparametric uncertainties [24]–[26]. In [27], a neural adaptive controller was developed with a linear-in-the-parameter regressor based on neural networks. In [28], a robust regressor was combined with adaptive parameter tuning to exploit a partial dynamic model. The controllers in [27] and [28] achieve good tracking performance, while information about the robot dynamics is indispensable for their implementation. Such information is hard to specify for an exosuit coupled with its wearer. Nevertheless, the cable force can be measured and compensated for directly, and the inertial, Coriolis, friction, and gravitational terms of the exosuit are bounded along a bounded reference trajectory. Based on this fact, an adaptive controller is designed to estimate an upper bound of these terms online from a sufficiently large initial value, and neither a regression matrix nor the exact value of the bound is required.

The objective of this article is to develop an adaptive control framework for a cable-driven soft exosuit that assists the ankle during walking on different terrains. The main contributions of this article can be summarized as follows.

1) A two-loop adaptive control framework is developed for a soft exosuit to assist walking on terrains with unknown impedance. In contrast to the controller in [30], which does not adapt to different terrains, the outer loop converts the estimated foot–ground impedance into the reference trajectory tracked by the inner loop. This allows the assistance to be adjusted according to the terrain.

2) In contrast to the learning methods in [21]–[23] and [49], which describe or estimate the environment dynamics by conventional adaptive means, the learning of the foot–ground impedance is formulated as a bounded QP constrained by the measured cable force and solved by a primal–dual projection model. This allows the damping and stiffness to be adjusted simultaneously without the repeated computation of the Hessian matrix in conventional descent methods [45], [46].

3) An adaptive tracking controller is designed by compensating for the measured cable force and estimating an upper bound of the remaining dynamics online. The regressor required in [27] and [28] is thus avoided, and the tracking errors are proved to converge to zero under sufficient conditions on the control gains and the initial bound estimate.

# Method

### II. Problem Formulation

#### A. Human–Exosuit System

The exosuit assists the plantar flexion of both ankles. For each leg, a motor at the waist winds a Bowden cable that passes a pulley on the shank and ends at the heel of the shoe. The ankle is modeled as a revolute joint with a fixed center [34]–[37]. With $n=2$ and $q=[q_1,q_2]^T\in\mathbb R^n$ collecting the left and right ankle angles, the human–exosuit dynamics are

$$M(q)\ddot q+C(q,\dot q)\dot q+\tau_f(\dot q)+G(q)=\tau_m-F_m \tag{1}$$

where $M(q)$, $C(q,\dot q)\in\mathbb R^{n\times n}$ are the inertia and Coriolis–centrifugal matrices, $G(q)\in\mathbb R^n$ is the gravitational term, $\tau_f(\dot q)=f_v\dot q+f_c\,\mathrm{sgn}(\dot q)$ is the friction with diagonal viscous and Coulomb coefficients $f_v$ and $f_c$, $\tau_m\in\mathbb R^n$ is the control input, and $F_m\in\mathbb R^n$ is the interaction force between the ankles and the motors, which is measured through the cables by load cells and referred to as the cable force. The motor angles are measured by encoders and are related to the ankle angles by the cable kinematics given below. The following properties hold [38]–[41], [48].

*Property 1:* $M(q)$ is symmetric and positive definite, and $m_1\|\xi\|^2\le\xi^TM(q)\xi\le m_2\|\xi\|^2$ for all $\xi\in\mathbb R^n$, where $m_1$ and $m_2$ are positive constants.

*Property 2:* $\xi^T(\tfrac12\dot M(q)-C(q,\dot q))\xi=0$ and $C(q,\xi)\nu=C(q,\nu)\xi$ for all $\xi,\nu\in\mathbb R^n$.

*Property 3:* $\|M(q)\|\le k_M$, $\|C(q,\dot q)\|\le k_C\|\dot q\|$, and $\|G(q)\|\le k_G$, where the positive constants $k_M$, $k_C$, and $k_G$ are unknown.

The motor is located at the waist while the assistance is specified at the ankle. During the assist phase, the cable is taut and regarded as inextensible, so the length wound on the output wheel equals the shortening of the cable between the shank and the heel. For each leg, the law of cosines gives

$$r_h(q_h-q_0)=\sqrt{l_a^2+r_a^2-2l_ar_a\cos\alpha}-\sqrt{l_a^2+r_a^2-2l_ar_a\cos(\alpha-q)} \tag{2}$$

where $q_h$ is the actuator angle with initial value $q_0$, $r_h$ is the radius of the output wheel, $l_a$ and $r_a$ are the distances from the ankle center to the shank pulley and to the heel attachment, and $\alpha$ is the initial angle between them. In (2) and (3), $q$ denotes the angle of the ankle considered. Differentiating (2) yields

$$\dot q=J(q)\dot q_h,\qquad J(q)=\frac{r_h\sqrt{l_a^2+r_a^2-2l_ar_a\cos(\alpha-q)}}{l_ar_a\sin(\alpha-q)} \tag{3}$$

which is valid for $\sin(\alpha-q)\ne0$, i.e., as long as the cable has a nonzero moment arm about the ankle.

#### B. Effect of the Terrain and Control Objective

The foot–ground interaction is dominated by its spring and damping components [42] and is described by the target impedance model

$$C_d(\dot q_d-\dot q_r)+G_d(q_d-q_r)=F_m \tag{4}$$

where $q_d\in\mathbb R^n$ is the desired trajectory, $q_r\in\mathbb R^n$ is the reference trajectory, and $C_d=\mathrm{diag}[c_{dl},c_{dr}]$ and $G_d=\mathrm{diag}[g_{dl},g_{dr}]$ are the damping and stiffness matrices, whose elements with the subscripts $dl$ and $dr$ belong to the left and right ankles. If $C_d$ and $G_d$ were known, (4) would directly convert the measured force into the reference trajectory that suits the terrain. However, both matrices change with the terrain and are unknown, so $q_r$ cannot be obtained from $F_m$ alone. Moreover, a reference that suits the terrain is useful only when the ankle follows it, whereas the dynamics in (1) are also unknown.

The control objective is therefore twofold. The outer loop determines estimates $\hat C_d$ and $\hat G_d$ that are consistent with the measured force and generates $q_r$ from them. The inner loop drives the tracking error $e_r=q_r-q$ to zero and keeps all its signals bounded without knowledge of the exact dynamic parameters. The outer loop thus passes the terrain to the inner loop in the form of a time-varying reference trajectory, and the two loops share the measurement of $F_m$, which serves as the information about the terrain in the former and as a load to be compensated for in the latter. This arrangement of impedance learning and position control follows [49]. The estimation problem is formulated in Section III and solved in Section IV, and the inner loop is designed in Section V.

### III. Impedance Learning as a Quadratic Program

The interaction force in (4) is linear in the damping and stiffness, which makes it possible to learn both of them from the measured cable force. Separating the terms of the desired and reference trajectories, we rewrite (4) as

$$F_m=C_d\dot q_d+G_dq_d-F_0,\qquad F_0=C_d\dot q_r+G_dq_r. \tag{5}$$

With the estimates $\hat C_d$ and $\hat G_d$, the estimated force is $\hat F_m=\hat C_d\dot q_d+\hat G_dq_d-\hat F_0$, where $\hat F_0=\hat C_d\dot q_r+\hat G_dq_r$. Define the estimation error of a quantity as $\tilde{(\cdot)}=\hat{(\cdot)}-(\cdot)$, and let $\chi=[\tilde c_{dl},\tilde c_{dr},\tilde g_{dl},\tilde g_{dr}]^T\in\mathbb R^N$ with $N=2n$ collect the errors of the impedance parameters. Subtracting (5) from the estimated force, we obtain

$$\mathcal R\chi=\tilde F_m+\tilde F_0,\qquad \mathcal R=\begin{bmatrix}\dot q_{dl}&0&q_{dl}&0\\0&\dot q_{dr}&0&q_{dr}\end{bmatrix}. \tag{6}$$

Equation (6) states that the parameter errors have to account for the force error. For each ankle, it provides one equation for two unknowns, and hence it does not determine the damping and stiffness errors by itself. This freedom is resolved by selecting the smallest weighted error that satisfies (6) within prescribed bounds. The impedance learning is thus formulated as the following QP:

$$\begin{aligned}\min_{\chi}\quad&\tfrac12\chi^TW\chi\\ \text{s.t.}\quad&\mathcal R\chi=\tilde F_m+\tilde F_0\\&\chi^-\le\chi\le\chi^+\end{aligned} \tag{7}$$

where $W=\mathrm{diag}[W_c,W_k]\in\mathbb R^{N\times N}$ contains the positive diagonal weights $W_c$ and $W_k$ of the damping and stiffness errors, and $\chi^-$ and $\chi^+$ are the lower and upper bounds of $\chi$.

The way in which (7) distributes the force error can be seen from a single ankle when the bounds are inactive. With the weights $w_c$ and $w_k$ of this ankle, the solution of (7) satisfies

$$\frac{\tilde c_d}{\tilde g_d}=\frac{\dot q_d/w_c}{q_d/w_k}. \tag{8}$$

The force error is therefore attributed mainly to the damping when the ankle moves fast and mainly to the stiffness when the ankle angle is large, and the weights shift this division. As the gait passes through both conditions, the two parameters are adjusted simultaneously. Note that (7) yields the smallest correction that explains the force error at each instant. It does not imply that $\hat C_d$ and $\hat G_d$ equal the true impedance of the ground, since other pairs of errors also satisfy (6).

By the definition of $\chi$, the estimates are corrected by subtracting its solution, i.e.,

$$\hat C_d\leftarrow\hat C_d-\mathrm{diag}[\chi_1,\chi_2],\qquad \hat G_d\leftarrow\hat G_d-\mathrm{diag}[\chi_3,\chi_4]. \tag{9}$$

[Evidence needed: online expression of $\tilde F_0$, which contains the unknown $C_d$ and $G_d$ through $F_0$, and the initial values and update interval of (9).]

### IV. Primal–Dual Solution and Reference Generation

Since $F_m$, $q_d$, and $\dot q_d$ vary continuously during walking, (7) has to be solved repeatedly. The primal–dual projection model in [43] and [44] is employed, because it handles the equality constraint and the bounds in one projection and does not recompute the Hessian matrix of the Lagrangian function as conventional descent methods do [45], [46].

Let $\rho\in\mathbb R^n$ be the dual variable of the equality constraint in (7), and define

$$y=\begin{bmatrix}\chi\\\rho\end{bmatrix},\quad y^\pm=\begin{bmatrix}\chi^\pm\\\pm\varpi\end{bmatrix},\quad \Phi=\begin{bmatrix}W&-\mathcal R^T\\\mathcal R&0\end{bmatrix},\quad \eta=\begin{bmatrix}0\\-(\tilde F_m+\tilde F_0)\end{bmatrix} \tag{10}$$

where the constant vector $\varpi\in\mathbb R^n$ is chosen sufficiently large to replace the infinite bound of $\rho$. When (7) is feasible and $\varpi$ exceeds the magnitude of the optimal dual variable, (7) is equivalent to the linear variational inequality of finding $y^*\in\Omega=\{y\mid y^-\le y\le y^+\}$ such that [43], [44]

$$(y-y^*)^T(\Phi y^*+\eta)\ge0,\qquad\forall y\in\Omega. \tag{11}$$

The rows of (11) associated with $\chi$ contain the optimality condition under the bounds, and those associated with $\rho$ contain the equality constraint. The solution of (11) is the fixed point $y=P_\Omega(y-(\Phi y+\eta))$, where $P_\Omega(\cdot)$ limits each element of its argument to the interval $[y_i^-,y_i^+]$. It is computed by the following dynamics [43], [44]:

$$\dot y=\gamma(I+\Phi^T)\big\{P_\Omega\big(y-(\Phi y+\eta)\big)-y\big\} \tag{12}$$

where $\gamma>0$ determines the convergence rate. The term in braces is the residual of the fixed-point equation. As $\Phi+\Phi^T\succeq0$, the matrix $I+\Phi^T$ is nonsingular, and (12) is at rest only at a solution of (11). The first $N$ elements of $y$ provide $\chi$ for (9). The convergence of (12) for constant $\Phi$ and $\eta$ is given in [43] and [44]; $\gamma$ is thus chosen such that (12) evolves much faster than the gait.

Replacing the unknown matrices in (4) with their estimates and solving for the reference velocity, we obtain

$$\dot q_r=\dot q_d-\hat C_d^{-1}\big[F_m-\hat G_d(q_d-q_r)\big] \tag{13}$$

where $\hat C_d$ and $\hat G_d$ are required to be positive definite. In terms of the deviation $\epsilon=q_d-q_r$, (13) reads $\hat C_d\dot\epsilon+\hat G_d\epsilon=F_m$, which for fixed estimates is a stable first-order system driven by the interaction force. A larger force moves the reference trajectory further away from the desired one, whereas a larger estimated impedance keeps the two closer. In this way, the change of the terrain is converted into a change of the trajectory that the inner loop has to track.

### V. Adaptive Tracking Control

#### A. Error Dynamics and the Load Along the Reference

The reference trajectory generated by (13) is assumed to satisfy the following condition.

*Assumption 1:* $q_r$, $\dot q_r$, and $\ddot q_r$ are bounded, with $\|\dot q_r\|\le l_2$ and $\|\ddot q_r\|\le l_1$.

Following [48], we define the auxiliary error

$$r=-\dot e_r-\mu\tanh(e_r) \tag{14}$$

where $\mu$ is a positive definite diagonal matrix and $\tanh(\cdot)$ acts on each element. When $r=0$, (14) reduces to $\dot e_r=-\mu\tanh(e_r)$ and $e_r$ converges to zero, so the tracking problem becomes that of regulating $r$. Substituting $\dot q=r+\dot q_r+\mu\tanh(e_r)$ into (1) yields

$$M(q)\dot r=-C(q,\dot q)r+\Delta-d_r+\tau_m-F_m \tag{15}$$

where

$$d_r=M(q)\ddot q_r+C(q,\dot q_r)\dot q_r+f_v\dot q_r+f_c\,\mathrm{sgn}(\dot q)+G(q) \tag{16}$$

is the load that the exosuit has to carry along the reference trajectory, and $\Delta$ collects the remaining terms, which vanish when $e_r=r=0$. The two parts of the unknown dynamics have different properties. The part $\Delta$ decreases with the errors and satisfies

$$\|\Delta\|\le\zeta_0\|e_r\|+\zeta_1\|r\| \tag{17}$$

with positive constants $\zeta_0$ and $\zeta_1$ in the operating range considered. The part $d_r$ does not vanish with the errors, but it is bounded according to Property 3 and Assumption 1. Hence, there exists a constant vector $\mathcal K=[\mathcal K_1,\dots,\mathcal K_n]^T$ with positive elements such that

$$|d_{r,i}|\le\mathcal K_i,\qquad i=1,\dots,n \tag{18}$$

where the inertial, Coriolis, and gravitational terms contribute at most $k_Ml_1+k_Cl_2^2+k_G$ to $\|d_r\|$, and the friction terms are bounded in the same way. Since the exosuit is fixed to the wearer and the cable force is measured, the system parameters and thus $\mathcal K$ remain the same over the gait cycles [49]. The vector $\mathcal K$ is unknown because $k_M$, $k_C$, and $k_G$ are unknown.

#### B. Adaptive Controller

When $d_r$ is absent, a nonlinear PD controller with force compensation

$$\tau_m=K_p\tanh(e_r)+K_d\dot e_r+F_m \tag{19}$$

can stabilize (15), where $K_p$ and $K_d$ are positive definite diagonal gains. The load $d_r$ prevents this conclusion from holding in general. To see this, consider the function [48]

$$V=\tfrac12r^TM(q)r+\sum_{i=1}^nk_{p,i}\ln\cosh(e_{r,i}) \tag{20}$$

where $k_{p,i}$ is the $i$th diagonal element of $K_p$. Along (15) with (19), Property 2 and (14) give

$$\dot V=-\tanh^T(e_r)\mu K_p\tanh(e_r)-r^T\mu K_d\tanh(e_r)-r^TK_dr+r^T\Delta-r^Td_r. \tag{21}$$

The first four terms can be made negative by a proper choice of the gains, because they are all of second order in the errors. The last term is only of first order and dominates them near the origin, so convergence to zero cannot be concluded for any finite $K_p$ and $K_d$. Computing $d_r$ for compensation would require the dynamic parameters. Its bound in (18), however, is constant and has only one element for each joint. This fact is exploited by adding a robust term to (19), whose gain $\hat{\mathcal K}$ is adjusted online as an estimate of this bound:

$$\tau_m=K_p\tanh(e_r)+K_d\dot e_r-\mathrm{sgn}(r)\hat{\mathcal K}+F_m \tag{22}$$

$$\dot{\hat{\mathcal K}}=-h(t)\Gamma\bar r\hat{\mathcal K},\qquad h(t)=\frac1{(1+t)^2} \tag{23}$$

where $\mathrm{sgn}(r)=\mathrm{diag}[\mathrm{sgn}(r_1),\dots,\mathrm{sgn}(r_n)]$, $\bar r=\mathrm{diag}[|r_1|,\dots,|r_n|]$, and $\Gamma=\mathrm{diag}[\Gamma_1,\dots,\Gamma_n]$ is a positive definite adaptation gain. The robust term contributes $-\sum_i|r_i|\hat{\mathcal K}_i$ to $\dot V$, which is of the same order as $r^Td_r$ and outweighs it as long as $\hat{\mathcal K}_i\ge\mathcal K_i$.

The adaptation starts from a conservative value and tightens it. Integrating (23) gives

$$\hat{\mathcal K}_i(t)=\hat{\mathcal K}_i(0)\exp\!\Big(-\Gamma_i\int_0^th(s)|r_i(s)|\,ds\Big). \tag{24}$$

For $\hat{\mathcal K}_i(0)>0$, the gain never increases, and it decreases only while $r_i\ne0$, which reduces the amplitude of the switching action. The function $h(t)$ limits this decrease. As $\int_0^\infty h(t)\,dt=1$, a bound $|r_i|\le Z$ implies $\hat{\mathcal K}_i(t)\ge\hat{\mathcal K}_i(0)e^{-\Gamma_iZ}$, whereas with a constant $h$ the gain could continue to decrease below $\mathcal K_i$. The laws (22) and (23) use only $e_r$, $\dot e_r$, and $F_m$, and no regression matrix of the dynamics is computed.

#### C. Stability Analysis

Let $z=[e_r^T,r^T]^T$, let $\lambda_{\min}\{\cdot\}$ and $\lambda_{\max}\{\cdot\}$ denote the smallest and largest eigenvalues, and define

$$Z=\cosh^{-1}\!\Big(\exp\big(\tfrac{\lambda_2}{\lambda_1}\|z(0)\|^2\big)\Big),\quad \lambda_1=\min\{\lambda_{\min}\{K_p\},\tfrac{m_1}2\},\quad \lambda_2=\max\{\lambda_{\max}\{K_p\},\tfrac{m_2}2\} \tag{25}$$

where $\cosh^{-1}(\cdot)$ is the inverse hyperbolic cosine.

*Theorem 1:* Consider the human–exosuit system in (1) with the controller in (22) and the adaptive law in (23). Suppose that Assumption 1 and the bounds in (17) and (18) hold. If $\zeta_2=\lambda_{\min}\{K_d\}-\zeta_1>0$ and the gains and initial values satisfy

$$\lambda_{\min}\{\mu K_p\}>\frac{\big(\lambda_{\max}\{\mu K_d\}+\zeta_0(Z+1)\big)^2}{4\zeta_2} \tag{26}$$

$$\hat{\mathcal K}_i(0)\ge\mathcal K_ie^{\Gamma_iZ},\qquad i=1,\dots,n \tag{27}$$

then $\lim_{t\to\infty}e_r(t)=0$ and $\lim_{t\to\infty}r(t)=0$, the signals $e_r$, $\dot e_r$, $r$, and $\hat{\mathcal K}$ are bounded, and $\mathcal K_i\le\hat{\mathcal K}_i(t)\le\hat{\mathcal K}_i(0)$ for all $t\ge0$.

*Proof:* Since $\lambda_1\ln\cosh\|z\|\le V\le\lambda_2\|z\|^2$, a nonincreasing $V$ keeps $\|z\|\le Z$, on which (24) and (27) give $\hat{\mathcal K}_i\ge\mathcal K_i$ and the inequality $\|e_r\|\le(Z+1)\|\tanh(e_r)\|$ yields $\dot V\le-\lambda_{\min}\{\mu K_p\}s^2+(\lambda_{\max}\{\mu K_d\}+\zeta_0(Z+1))s\|r\|-\zeta_2\|r\|^2$ with $s=\|\tanh(e_r)\|$. The right-hand side is negative definite in $(s,\|r\|)$ under (26), so $V$ is indeed nonincreasing, $s$ and $r$ are square integrable, and the convergence follows from Barbalat's lemma. $\blacksquare$

Theorem 1 shows that the ankle follows the terrain-dependent reference trajectory without a steady error caused by the unknown load $d_r$, while $\hat{\mathcal K}$ remains an upper bound of this load. The exact values of $k_M$, $k_C$, and $k_G$ do not enter the controller, but the initial gain must be large enough to satisfy (27). It is not shown that $\hat{\mathcal K}$ converges to $\mathcal K$, and this is not needed for tracking. Since $Z$ increases with $\|z(0)\|$, both conditions become more demanding for a larger initial error, and the result is not global. The outer loop enters the theorem through Assumption 1. The convergence of the impedance estimates and the stability of the coupled loops are not covered.

*Remark 1:* The sign function in (22) can cause chattering of the control torque. In implementation, it is replaced with the saturation function $\mathrm{sat}(r_i)$, which equals $r_i/\varsigma$ for $|r_i|<\varsigma$ and $\mathrm{sgn}(r_i)$ otherwise, where $\varsigma>0$ is the width of the boundary layer. A larger $\varsigma$ suppresses chattering at the cost of tracking accuracy, as the errors then converge only to a small set around zero [50].

