# II. PRELIMINARIES AND PROBLEM FORMULATION

The dynamics of an $n$-link robotic exoskeleton interacting with the human subject (the interaction model is shown in Fig. 1) can be described as follows:

[Fig. 1: Human–robot interaction task model.]

$$M(q)\ddot{q}+C(q,\dot{q})\dot{q}+G(q)+f_{\mathrm{dis}}(t)=\tau+\tau_e(t) \tag{1}$$

where $q\in\mathbb{R}^n$ is the position coordinates of the robotic joints, $\tau\in\mathbb{R}^n$ is the applied torque as the input item, $\tau_e\in\mathbb{R}^n$ is the torque in interaction tasks with the environment (or human), $M(q)\in\mathbb{R}^{n\times n}$ is the inertia matrix of symmetric positive definite of the robotic exoskeleton, $C(q,\dot{q})\in\mathbb{R}^{n\times n}$ is considered as the centripetal and Coriolis torques, $G(q)\in\mathbb{R}^n$ is the force of gravity contributed by the robotic exoskeleton, and $f_{\mathrm{dis}}(t)\in\mathbb{R}^n$ is considered as the external disturbance to the robot system. The terms $M(q)$, $C(q,\dot{q})$, and $G(q)$ include uncertain dynamic parameters.

*Property 1 (see [Ref-22]):* The matrix $\dot{M}(q)-2C(q,\dot{q})$ is skew-symmetric.

*Property 2 (see [Ref-23]):* Its inverse $M^{-1}(q)$ exists, and is also positive definite and bounded, i.e., $\|M^{-1}(q)\|<\alpha_{M^{-1}}$, where $\alpha_{M^{-1}}$ is a positive constant.

*Property 3 (see [Ref-24]):* There exists a vector $W\in\mathbb{R}^m$ with components depending on the robotic exoskeleton parameters (masses, moments of inertia, etc.), such that for the exoskeleton dynamics (1), we have

$$M(q)\dot{\zeta}+C(q,\dot{q})\zeta+G(q)=Y(q,\dot{q},\zeta,\dot{\zeta})W \tag{2}$$

where $Y(q,\dot{q},\zeta,\dot{\zeta})\in\mathbb{R}^{n\times m}$ is called the dynamic regressor matrix and $\zeta\in\mathbb{R}^n$ is a vector of differentiable function.

We can transform the joint space into task space and the relation yields $x=\Omega(q)$, $\dot{x}=J(q)\dot{q}$. Consider an exoskeleton with two joints, actually we have

$$\begin{cases} x=L_1\cos(q_1)+L_2\cos(q_1+q_2)\\ y=L_1\sin(q_1)+L_2\sin(q_1+q_2)\end{cases} \tag{3}$$

where $L_1$ and $L_2$ are the length of joint links, $q_1$ and $q_2$ are the joint angles, and $x$ and $y$ are the coordinates in the task space. Then, we have the robot Jacobian

$$J(q)=\begin{bmatrix}-L_1\sin(q_1)-L_2\sin(q_1+q_2) & -L_2\sin(q_1+q_2)\\ L_1\cos(q_1)+L_2\cos(q_1+q_2) & L_2\cos(q_1+q_2)\end{bmatrix}. \tag{4}$$

The determinant of (4) is

$$\det J(q)=L_1L_2\sin(q_2) \tag{5}$$

thus, the Jacobian is nonsingular when $\sin(q_2)\ne 0$, i.e., when the two links are neither fully extended nor fully folded. In this case, its inverse is

$$J^{-1}(q)=\frac{1}{L_1L_2\sin(q_2)}\begin{bmatrix}L_2\cos(q_1+q_2) & L_2\sin(q_1+q_2)\\ -L_1\cos(q_1)-L_2\cos(q_1+q_2) & -L_1\sin(q_1)-L_2\sin(q_1+q_2)\end{bmatrix} \tag{6}$$

and the joint velocity and acceleration can be obtained from the motion in the task space

$$\dot{q}=J^{-1}(q)\dot{x},\quad \ddot{q}=J^{-1}(q)\big(\ddot{x}-\dot{J}(q)\dot{q}\big). \tag{7}$$

The joint angles corresponding to a given position in the task space follow from the geometry of the two links. Squaring and adding the two equations in (3), we have

$$q_2=\pm\arccos\frac{x^2+y^2-L_1^2-L_2^2}{2L_1L_2} \tag{8}$$

where the sign is determined by the bending direction of the human joint, and then

$$q_1=\mathrm{atan2}(y,x)-\mathrm{atan2}\big(L_2\sin(q_2),L_1+L_2\cos(q_2)\big). \tag{9}$$

For the same two-joint exoskeleton, the regressor in Property 3 can also be written explicitly. Let $m_j$, $I_j$, and $l_{cj}$ be the mass, the moment of inertia, and the distance from the joint to the center of mass of the $j$th link, respectively, and let $g$ be the gravitational acceleration. The parameter vector is

$$W=\begin{bmatrix}I_1+I_2+m_1l_{c1}^2+m_2(L_1^2+l_{c2}^2)\\ I_2+m_2l_{c2}^2\\ m_2L_1l_{c2}\\ m_1l_{c1}+m_2L_1\\ m_2l_{c2}\end{bmatrix} \tag{10}$$

and the regressor is

$$Y=\begin{bmatrix}\dot{\zeta}_1 & \dot{\zeta}_2 & y_{13} & g\cos(q_1) & g\cos(q_1+q_2)\\ 0 & \dot{\zeta}_1+\dot{\zeta}_2 & y_{23} & 0 & g\cos(q_1+q_2)\end{bmatrix} \tag{11}$$

with $y_{13}=\cos(q_2)(2\dot{\zeta}_1+\dot{\zeta}_2)-\sin(q_2)(\dot{q}_2\zeta_1+(\dot{q}_1+\dot{q}_2)\zeta_2)$ and $y_{23}=\cos(q_2)\dot{\zeta}_1+\sin(q_2)\dot{q}_1\zeta_1$. All the elements of $Y$ are known functions of the measured motion, and the unknown masses, moments of inertia, and centers of mass appear only in $W$.

According to (1), let $x_1=[q_1,q_2,q_3,\ldots,q_n]^T$, $x_2=[\dot{q}_1,\dot{q}_2,\dot{q}_3,\ldots,\dot{q}_n]^T$, and $F_x=J^{-T}\tau_e$, where $x_1$ is the actual trajectory, $x_2$ is the actual velocity, and $F_x$ is the interaction force. The purpose of the control is to make the joint variable $x_1$ keep tacking the reference path $x_r$ while there exists an interaction force. In addition, the closed-loop signals are required to be bounded and converged as well as preventing the position constraints $|x_{1,i}(t)|<k_{c_i}, i=1,2,\ldots,n$ from being violated $\forall t>0$.

*Assumption 1:* Positive constants $k_{d_i}, i=1,2,\ldots,n$, exist, such that $|x_{r_i}(t)|\le k_{d_i}<k_{c_i}, i=1,\ldots,n, \forall t\ge 0$.

*Assumption 2:* A positive constant $F_{xm}$ exists, so we have $\|F_x(t)\|\le F_{xm}\forall t\ge 0$, where $F_{xm}$ denotes the maximum of the interaction force.

*Assumption 3:* For $\forall t\in R^+$, the unknown external disturbance $f_{\mathrm{dis}}$ and its derivative $\dot{f}_{\mathrm{dis}}$ are bounded, i.e., $\|f_{\mathrm{dis}}\|\le f_M^*$, $\|\dot{f}_{\mathrm{dis}}\|\le f^*$, where $f_M^*$ and $f^*$ are positive constants.

*Lemma 1 (see [Ref-21]):* If a Lyapunov function $V(x)$ exists in the consideration of initially bounded, which is positive definite and $C^1$ continuous, and satisfies $\kappa_1(\|x\|)\le V(x)\le\kappa_2(\|x\|)$, such that $\dot{V}(x)\le-\kappa V(x)+c$, where $\kappa_1,\kappa_2:\mathbb{R}^n\to\mathbb{R}$ are class $\mathcal{K}$ functions, while both $\kappa$ and $c$ are positive constants, then the solution to the Lyapunov function, $x(t)$, is uniformly bounded.

# III. ADAPTIVE ADMITTANCE CONTROL DESIGN

## A. Reference Trajectory Shaping

While interacting with the human, the robotic exoskeleton will track a new trajectory that deviates from the desired trajectory, which is due to the human subject’s intention. In general, the human intention can be represented by the new trajectory, namely reference trajectory. Considering the decrease in the interaction force and the convergence of the tracking errors in the meantime, we assume that the adaption to the desired trajectory is to minimize the following cost function:

$$\Phi=\int_0^T \|F_x\|_R+\|x(\delta)-x_d(\delta)\|_G\,d\delta \tag{12}$$

where $\|\cdot\|_R$ and $\|\cdot\|_G$ are norms of the matrix while $R$ and $G$ are weights. Then, there is a balance between the human force and the error of the reshaped trajectory.

An impedance model for the exoskeleton is used to solve the cost function (12), then we have

$$M(\ddot{x}-\ddot{x}_d)+D(\dot{x}-\dot{x}_d)+K(x-x_d)=F_x \tag{13}$$

where $x\in\mathbb{R}^n$ is the position of the exoskeleton joint, $x_d\in\mathbb{R}^n$ is the desired position, and $M$, $D$, $K$, and $F_x$ are the inertia, damping, stiffness, and force matrix, respectively. The external force for interaction and the error in the tasks can also be regulated using the above model, and $x_d$ is the initial desired trajectory. $x$ and $F_x$ solved from (13) will minimize $\Phi$ in the cost function.

Equation (13) can be equivalently written as

$$w=(\ddot{x}-\ddot{x}_d)+K_D(\dot{x}-\dot{x}_d)+K_P(x-x_d)-K_FF_x \tag{14}$$

where $w$, $x$, $x_d$ and its first and second derivatives are the functions of time $t$, $w\in\mathbb{R}^n$, $K_D\in\mathbb{R}^{n\times n}$, $K_P\in\mathbb{R}^{n\times n}$ and $K_F\in\mathbb{R}^{n\times n}$, $K_D=M^{-1}D=\mathrm{diag}[K_{D1},K_{D2},\ldots,K_{Dn}]$, $K_P=M^{-1}K=\mathrm{diag}[K_{P1},K_{P2},\ldots,K_{Pn}]$, $K_F=M^{-1}=\mathrm{diag}[K_{F1},K_{F2},\ldots,K_{Fn}]$.

The stiffness $K_P$ is time-varying and is estimated online by the stiffness observer in [Ref-18]. The reference trajectory is updated by [Ref-19]

$$x_r(t+\Delta t)=x_r(t)-Lz(t) \tag{15}$$

where $t$ denotes the current time in the adaption and $\Delta t$ denotes the constant time interval during the adaption. At the initial time $t_0$, the trajectory is initialized as the desired trajectory, i.e., $x_r(t_0)=x_d(t_0)$. $L$ is a constant matrix that would make the reference trajectory convergent and the item $z(t)$ is defined as follows:

$$z=(\dot{x}-\dot{x}_d)+\Lambda(x-x_d)-f_e \tag{16}$$

where $z$, $\dot{x}$, and $\dot{x}_d$ are the functions of time $t$, $z$ is the combination of the position and velocity errors with $\Lambda$ being the weight of the two items while performing tracking, and $f_e$ is the interaction force $F_x$ after a first-order filter. The weight $\Lambda$ and the filter are determined by the coefficients of (14). In summary, we have the following theorem for the adaption of the reference trajectory.

*Theorem 1:* Considering the human–robot interaction dynamics (1) that satisfies Assumption (1) and Assumption (2), using the impedance model (13) and the trajectory adaptation algorithm (15) under the control proposed later in (35), the objective (14) can be minimized to 0.

The proof can be found in Appendix A.

[Proof omitted]

## B. Control Design

The overall control framework is shown in Fig. 2. In the two-loop control scheme, the reference trajectory is generated according to the impedance model in the outer loop. In the inner loop, the adaptive control is proposed to deal with the unknown dynamics of the robot.

[Fig. 2: Block diagram of the control scheme.]

Assume that full state information $q$ and $\dot{q}$ are available. According to (1), let $x_1=[q_1,q_2,q_3\ldots,q_n]^T$, $x_2=[\dot{q}_1,\dot{q}_2,\dot{q}_3\ldots,\dot{q}_n]^T$, then the dynamics of the interaction task can be written in the following form:

$$\dot{x}_1=x_2 \tag{17}$$

$$\dot{x}_2=M^{-1}[\tau+\tau_e-f_{\mathrm{dis}}-G-Cx_2]. \tag{18}$$

Consider discrete points of the reference trajectory (15), a continuous trajectory is needed to be fitted online. Here, Bezier curve is employed. The definition of a parametric Bezier curve can be expressed as follows:

$$Q(u)=\sum_{i=0}^{p}A_iJ_{p,i}(u),\ \ 0\le u\le 1 \tag{19}$$

where $u$ is a normalized parameter, $p$ is the degree of the curve, and $A_i$ is the $i$th control point of the Bezier curve. The $i$th Bezier function is $J_{p,i}(u)={}^{p}C_iu^i(1-u)^{p-i}$, and $u^i(1-u)^{p-i}$ is the blending function, where ${}^{p}C_i=\frac{p!}{(p-i)!i!}$. Here, a three-degree Bezier curve defined by four control points is used to achieve the continuous trajectory

$$\begin{aligned}x_p(u)=\;&A_0(1-u)^3+3A_1u(1-u)^2\\ &+3A_2u^2(1-u)+A_3u^3\\ =\;&a_0+a_1u+a_2u^2+a_3u^3\end{aligned} \tag{20}$$

where $A_0$, $A_1$, $A_2$, $A_3$ are control points and $a_0$, $a_1$, $a_2$, $a_3$ are the corresponding coefficients. Expanding the blending functions and collecting the powers of $u$, we have

$$\begin{cases}a_0=A_0\\ a_1=3(A_1-A_0)\\ a_2=3(A_0-2A_1+A_2)\\ a_3=A_3-3A_2+3A_1-A_0.\end{cases} \tag{21}$$

The curve starts from $A_0$ and ends at $A_3$, i.e.,

$$x_p(0)=A_0,\quad x_p(1)=A_3 \tag{22}$$

thus, two successive points of the reference trajectory are taken as $A_0$ and $A_3$. The other two control points adjust the shape of the curve between them. Differentiating (20) with respect to $u$ yields

$$\frac{dx_p}{du}=3(1-u)^2(A_1-A_0)+6u(1-u)(A_2-A_1)+3u^2(A_3-A_2). \tag{23}$$

At the two ends, (23) becomes

$$\left.\frac{dx_p}{du}\right|_{u=0}=3(A_1-A_0),\quad \left.\frac{dx_p}{du}\right|_{u=1}=3(A_3-A_2) \tag{24}$$

which means that the curve is tangent to the line $A_0A_1$ at the start and to the line $A_2A_3$ at the end. Therefore, two adjacent segments are connected with a continuous velocity when $A_2$ and $A_3$ of the former segment and $A_1$ of the latter one are collinear and equally spaced. The second derivative is

$$\frac{d^2x_p}{du^2}=6(1-u)(A_2-2A_1+A_0)+6u(A_3-2A_2+A_1) \tag{25}$$

which is linear in $u$ and hence bounded in each segment. Since each blending function is nonnegative and their sum is equal to one, the curve always lies in the convex hull of the four control points. According to [Ref-20], the radius of curvature varies smoothly in this Bezier curve for its high-order differential, which is existing, so that we have the continuous reference trajectory $x_r^*=x_p(u)$. The errors $z_1$ and $z_2$ are defined as follows:

$$z_1=x_1-x_r^* \tag{26}$$

$$z_2=x_2-\alpha_1 \tag{27}$$

where $\alpha_1$ is the virtual control to $z_1$. Considering an $n$-degrees of freedom robotic exoskeleton, $\alpha_1\in\mathbb{R}^n$, $z_1\in\mathbb{R}^n$, and $z_2\in\mathbb{R}^n$, we have

$$\dot{z}_1=\dot{x}_1-\dot{x}_r^*=z_2+\alpha_1-\dot{x}_r. \tag{28}$$

Considering a Lyapunov function candidate $V_1=\frac{1}{2}z_1^Tz_1$, the time derivative of $V_1$ is

$$\dot{V}_1=z_1^T\dot{z}_1=z_1^T(z_2+\alpha_1-\dot{x}_r^*). \tag{29}$$

Let $\alpha_1=\dot{x}_r^*-K_1z_1$ with $K_1\in\mathbb{R}^{n\times n}$ and $\lambda_{\min}(K_1)>0$, the Lyapunov function can be written in the following form:

$$\dot{V}_1=-z_1^TK_1z_1+z_1^Tz_2 \tag{30}$$

then, we can have

$$\begin{aligned}\dot{z}_2&=\dot{x}_2-\dot{\alpha}_1\\ &=M^{-1}[\tau+\tau_e(t)-f_{\mathrm{dis}}-G-Cx_2]-\dot{\alpha}_1\end{aligned} \tag{31}$$

where $\dot{\alpha}_1=-K_1\dot{z}_1+\ddot{x}_r^*$. We consider a Lyapunov function $V_2=V_1+\frac{1}{2}z_2^TMz_2$, so the time derivative of $V_2$ will be

$$\begin{aligned}\dot{V}_2&=\dot{V}_1+z_2^TM\dot{z}_2+\frac{1}{2}z_2^T\dot{M}z_2\\ &=-z_1^TK_1z_1+z_1^Tz_2+z_2^T\Big(\tau+\tau_e-f_{\mathrm{dis}}\\ &\qquad -G-Cx_2-M\dot{\alpha}_1+\frac{1}{2}\dot{M}z_2\Big).\end{aligned} \tag{32}$$

Applying Property 1, we have

$$\begin{aligned}\dot{V}_2=\;&-z_1^TK_1z_1+z_1^Tz_2+z_2^T\big(\tau+\tau_e-f_{\mathrm{dis}}\\ &-G-C\alpha_1-M\dot{\alpha}_1\big).\end{aligned} \tag{33}$$

Once if the parameters of the dynamics are all known, a control method is expressed in the following form:

$$\tau=-z_1-K_2z_2+f_{\mathrm{dis}}+G+C\alpha_1+M\dot{\alpha}_1-\tau_e. \tag{34}$$

Nevertheless, it is not easy to have the precise information of disturbance $f_{\mathrm{dis}}$ as well as the terms of the robotic dynamics including $G,C,M$. Property 3 is applied to deal with the unknown dynamics. Moreover, the external disturbance is compensated by a disturbance observer. The adaptive control law is given as

$$\tau=-z_1-K_2z_2+Y(Z)\hat{W}+\hat{f}-\tau_e \tag{35}$$

with $K_2\in\mathbb{R}^{n\times n}$ and $\lambda_{\min}(K_2)>0$, and $\hat{f}$ is the high-order disturbance observer, and the disturbance observer is given in the following form [Ref-25]:

$$\begin{cases}\hat{f}=\hat{z}-K_dx_2\\ \dot{\hat{z}}=K_d\Big(Y_d(Z_d)\hat{W}_d-\hat{f}\Big)\end{cases} \tag{36}$$

where $Y_d(Z_d)\in R^{n\times m}$ is the dynamic regressor matrix, $Z=[x_1^T,x_2^T,\alpha_1^T,\dot{\alpha}_1^T]$, $Z_d=[\tau^T,x_1^T,x_2^T]$, and $K_d^T=K_d>0$. $W\in R^m$ and $W_d\in R^m$ are physical parameters and their updating laws are designed as

$$\dot{\hat{W}}_i=-\Gamma_i\Big(Y_i(Z)z_{2i}+\theta_i\hat{W}_i\Big)(i=1,2,\ldots,m) \tag{37}$$

$$\dot{\hat{W}}_{di}=-\Gamma_{di}\Big(\theta_{di}\hat{W}_{di}\Big)(i=1,2,\ldots,m) \tag{38}$$

where $\theta_i$ and $\theta_{di}$ are small positive real numbers, $\Gamma_i>0$, and $\Gamma_{di}>0$. The characteristic of the regressor is also used in the disturbance observer

$$Y(Z)W^*=G(x_1)+C(x_1,x_2)\alpha_1+M\dot{\alpha}_1-\epsilon \tag{39}$$

$$Y_d(Z_d)W_d^*=M^{-1}\Big(\tau+\tau_e-C(x_1,x_2)x_2-G(x_1)\Big)-\epsilon_d \tag{40}$$

where $W^*$ and $W_d^*$ are optimal values, $\epsilon$ and $\epsilon_d$ are estimate errors, $\epsilon$ and $\epsilon_d$ satisfy $\max_{Z\in\Omega_Z}|\epsilon|<\epsilon^*$, and $\max_{Z_d\in\Omega_Z}|\epsilon_d|<\epsilon_d^*$, respectively [Ref-23].

*Remark 1:* In the adaptive control law (35), the parameters are uncertain and there may exist deviations, but the control (35) can maintain its robustness once the parameters are chosen in the bounded region, i.e., $\theta_i>0$, $\theta_{di}>0$, $K_1=K_1^T>0$ and $K_2-1.5I_{n\times n}=\left(K_2-1.5I_{n\times n}\right)^T>0$ and $K_d-2I_{n\times n}=(K_d-2I_{n\times n})^T>0$, which is proved in Appendix B. With such parameters, the robustness of the proposed control is guaranteed.

*Theorem 2:* Consider the robotic dynamics (17) and (18), using (35), together with (36), and the adaptive laws (37) and (38), and the overall control scheme is shown in Fig. 2, the control signals of the closed-loop system, $z_1$, $z_2$, $\tilde{W}$, and $\tilde{W}_d$ are semiglobally bounded. Furthermore, the error signals $z_1$, $z_2$, $\tilde{W}$, and $\tilde{W}_d$ will be kept in the compact sets $\Omega_{z1}$, $\Omega_{z2}$, $\Omega_{\tilde{W}}$, and $\Omega_{\tilde{W}_d}$ respectively, defined as follows: $\Omega_{z1}=\{z_1\in\mathbb{R}^n|\ \|z_{1i}\|\le\sqrt{D_1}\}$, $\Omega_{z2}=\{z_2\in\mathbb{R}^n|\ \|z_{2i}\|\le\sqrt{\frac{D_1}{\lambda_{\min}(M)}}\}$, $\Omega_{\tilde{W}}=\{\tilde{W}\in\mathbb{R}^m|\ \|\tilde{W}_i\|\le\sqrt{\frac{D_1}{\lambda_{\min}(\Gamma^{-1})}}\}$, $\Omega_{\tilde{W}_d}=\{\tilde{W}_d\in\mathbb{R}^m|\ \|\tilde{W}_{dk}\|\le\sqrt{\frac{D_1}{\lambda_{\min}(\Gamma_d^{-1})}}\}$, where $D_1=2(V_2^*(0)+\frac{B_1}{\kappa_1})$ with $\kappa_1$ and $B_1$ given in (69) and (70), where both are positive definite.

The proof can be found in Appendix B.

[Proof omitted]
