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

According to (1), let $x_1=[q_1,q_2,q_3,\ldots,q_n]^T$, $x_2=[\dot{q}_1,\dot{q}_2,\dot{q}_3,\ldots,\dot{q}_n]^T$, and $F_x=J^{-T}\tau_e$, where $x_1$ is the actual trajectory, $x_2$ is the actual velocity, and $F_x$ is the interaction force. The purpose of the control is to make the joint variable $x_1$ keep tacking the reference path $x_r$ while there exists an interaction force. In addition, the closed-loop signals are required to be bounded and converged as well as preventing the position constraints $|x_{1,i}(t)|<k_{c_i}, i=1,2,\ldots,n$ from being violated $\forall t>0$.

*Assumption 1:* Positive constants $k_{d_i}, i=1,2,\ldots,n$, exist, such that $|x_{r_i}(t)|\le k_{d_i}<k_{c_i}, i=1,\ldots,n, \forall t\ge 0$.

*Assumption 2:* A positive constant $F_{xm}$ exists, so we have $\|F_x(t)\|\le F_{xm}\forall t\ge 0$, where $F_{xm}$ denotes the maximum of the interaction force.

*Assumption 3:* For $\forall t\in R^+$, the unknown external disturbance $f_{\mathrm{dis}}$ and its derivative $\dot{f}_{\mathrm{dis}}$ are bounded, i.e., $\|f_{\mathrm{dis}}\|\le f_M^*$, $\|\dot{f}_{\mathrm{dis}}\|\le f^*$, where $f_M^*$ and $f^*$ are positive constants.

*Lemma 1 (see [Ref-21]):* If a Lyapunov function $V(x)$ exists in the consideration of initially bounded, which is positive definite and $C^1$ continuous, and satisfies $\kappa_1(\|x\|)\le V(x)\le\kappa_2(\|x\|)$, such that $\dot{V}(x)\le-\kappa V(x)+c$, where $\kappa_1,\kappa_2:\mathbb{R}^n\to\mathbb{R}$ are class $\mathcal{K}$ functions, while both $\kappa$ and $c$ are positive constants, then the solution to the Lyapunov function, $x(t)$, is uniformly bounded.

# III. ADAPTIVE ADMITTANCE CONTROL DESIGN

## A. Reference Trajectory Shaping

While interacting with the human, the robotic exoskeleton will track a new trajectory that deviates from the desired trajectory, which is due to the human subject’s intention. In general, the human intention can be represented by the new trajectory, namely reference trajectory. Considering the decrease in the interaction force and the convergence of the tracking errors in the meantime, we assume that the adaption to the desired trajectory is to minimize the following cost function:

$$\Phi=\int_0^T \|F_x\|_R+\|x(\delta)-x_d(\delta)\|_G\,d\delta \tag{5}$$

where $\|\cdot\|_R$ and $\|\cdot\|_G$ are norms of the matrix while $R$ and $G$ are weights. Then, there is a balance between the human force and the error of the reshaped trajectory.

An impedance model for the exoskeleton is used to solve the cost function (5), then we have

$$M(\ddot{x}-\ddot{x}_d)+D(\dot{x}-\dot{x}_d)+K(x-x_d)=F_x \tag{6}$$

where $x\in\mathbb{R}^n$ is the position of the exoskeleton joint, $x_d\in\mathbb{R}^n$ is the desired position, and $M$, $D$, $K$, and $F_x$ are the inertia, damping, stiffness, and force matrix, respectively. The external force for interaction and the error in the tasks can also be regulated using the above model, and $x_d$ is the initial desired trajectory. $x$ and $F_x$ solved from (6) will minimize $\Phi$ in the cost function.

Equation (6) can be equivalently written as

$$w=(\ddot{x}-\ddot{x}_d)+K_D(\dot{x}-\dot{x}_d)+K_P(x-x_d)-K_FF_x \tag{7}$$

where $w$, $x$, $x_d$ and its first and second derivatives are the functions of time $t$, $w\in\mathbb{R}^n$, $K_D\in\mathbb{R}^{n\times n}$, $K_P\in\mathbb{R}^{n\times n}$ and $K_F\in\mathbb{R}^{n\times n}$, $K_D=M^{-1}D=\mathrm{diag}[K_{D1},K_{D2},\ldots,K_{Dn}]$, $K_P=M^{-1}K=\mathrm{diag}[K_{P1},K_{P2},\ldots,K_{Pn}]$, $K_F=M^{-1}=\mathrm{diag}[K_{F1},K_{F2},\ldots,K_{Fn}]$.

Let $\ddot{y}=\ddot{x}-\ddot{x}_d$, $\dot{y}=\dot{x}-\dot{x}_d$, and $y=x-x_d$. We consider a mass–damper–spring system $f=\ddot{y}+K_D\dot{y}+K_Py$, where $f\in\mathbb{R}^n$ is the applied force and $f=[f_1,f_2,\ldots,f_n]^T$. Now, we consider a force function $h(y,u)$, as defined in [Ref-18], taking place of the spring item, where the stiffness regulating input $u(t)$ and the derivative $\dot{u}(t)$ are both bounded. We can obtain

$$f_i=\ddot{y}_i+K_{Di}\dot{y}_i+h(y_i,u_i) \tag{8}$$

where $i=1,2,\ldots,n$. Then, we assume that the ratio between $\dot{u}_i(t)$ and the velocity error of the robot joint is bounded, i.e., for any time $t$, the inequality holds $\frac{|\dot{u}_i(t)|}{|\dot{y}_i(t)|}<v\in\mathbb{R}\forall t$. The stiffness to be obtained is

$$\frac{\partial f_i}{\partial y_i}=\frac{\partial h(y_i,u_i)}{\partial y_i}=K_{Pi}(y_i,u_i(t)). \tag{9}$$

According to [Ref-18], the stiffness $K_{Pi}(y_i,u_i(t))$ is time-varying. Let $\hat{K}_{Pi}(t)$ be the estimated stiffness, and $\tilde{K}_{Pi}(t)=K_{Pi}(y_i,u_i(t))-\hat{K}_{Pi}(t)$ represent the estimation error. Taking the differential form of (8) with respect to time

$$\dot{f}_i=\dddot{y}_i+K_{Di}\ddot{y}_i+K_{Pi}\dot{y}_i+h_{ui}\dot{u}_i \tag{10}$$

where $h_{ui}=\frac{\partial h(y_i,u_i)}{\partial u_i}$. The estimate of $\dot{f}_i$ is as follows:

$$\dot{\hat{f}}_i=\dddot{y}_i+K_{Di}\ddot{y}_i+\hat{K}_{Pi}\dot{y}_i. \tag{11}$$

The update law of the estimated stiffness is

$$\dot{\hat{K}}_{Pi}=\alpha_i\dot{\tilde{f}}_i\mathrm{sgn}(\dot{y}_i) \tag{12}$$

with $\dot{\tilde{f}}_i=\dot{f}_i-\dot{\hat{f}}_i$, $\alpha_i>0$ and

$$\mathrm{sgn}(\bullet)=\begin{cases}\frac{\bullet}{\|\bullet\|}, & \|\bullet\|\ne 0\\ 0, & \|\bullet\|=0\end{cases}. \tag{13}$$

In order to calculate the stiffness $\hat{K}_{Pi}$ from the updating law in (12), $\dot{\tilde{f}}_i$ needs to be calculated firs. Note that the item $\dddot{y}_i$ appears both in (10) and (11), thus for convenience, the item can be canceled out in the equation $\dot{f}_i-\dot{\hat{f}}_i$. Actually, $\dot{f}_i$ denotes the time derivative of the interaction force and can be obtained in the sampling of the force sensor. The item $\dot{\hat{f}}_i$ is calculated using the stiffness $K_{Pi}$, the damping $K_{Di}$, and in the absence of $\dddot{y}_i$ as is mentioned before. Thus, we can obtain $\dot{\tilde{f}}_i=\dot{f}_i-\dot{\hat{f}}_i$ in the calculation of the estimated stiffness.

Consider the positive definite error function

$$V_k=\sum_{i=1}^{n}\frac{1}{2}\tilde{K}_{Pi}^2 \tag{14}$$

and its derivative with respect to time, we can obtain

$$\begin{aligned}\dot{V}_k&=\sum_{i=1}^{n}(\tilde{K}_{Pi}\dot{K}_{Pi}-\alpha_i\tilde{K}_{Pi}h_{ui}\dot{u}_i\mathrm{sgn}(\dot{y}_i)-\alpha_i\tilde{K}_{Pi}^2|\dot{y}_i|)\\ &\le\sum_{i=1}^{n}(\tilde{K}_{Pi}\dot{K}_{Pi}-\alpha_i\tilde{K}_{Pi}h_{ui}\dot{u}_i\mathrm{sgn}(\dot{y}_i)).\end{aligned} \tag{15}$$

According to [Ref-18], when the inequality holds $|\tilde{K}_{Pi}|>|h_{ui}|\frac{|\dot{u}_i|}{|\dot{y}_i|}+\frac{1}{\alpha_i}\frac{|\dot{K}_{Pi}|}{|\dot{y}_i|}$, one can obtain $\dot{V}_k<0$, thus the estimation error of the stiffness would decrease. By writing $\dot{K}_{Pi}=K_{yi}\dot{y}+K_{ui}\dot{u}$ and consider the upper bound assumed above, i.e., $\frac{|\dot{u}_i(t)|}{|\dot{y}_i(t)|}<v\in\mathbb{R}\forall t$, the estimation of the stiffness would converge to the true value, and the ultimate uniform error is given in the following form:

$$|\tilde{K}_{Pi}|>\frac{|K_{yi}|}{\alpha_i}+\left(|h_{ui}|+\frac{|K_{ui}|}{\alpha_i}\right)v. \tag{16}$$

By increasing the observer gain $\alpha_i$, the size of the ultimate error can be guaranteed.

In this paper, we employ an adaptive approach to obtain the human’s intention reference trajectory [Ref-19]

$$x_r(t+\Delta t)=x_r(t)-Lz(t) \tag{17}$$

where $t$ denotes the current time in the adaption and $\Delta t$ denotes the constant time interval during the adaption. At the initial time $t_0$, the trajectory is initialized as the desired trajectory, i.e., $x_r(t_0)=x_d(t_0)$. $L$ is a constant matrix that would make the reference trajectory convergent and the item $z(t)$ is defined as follows:

$$z=(\dot{x}-\dot{x}_d)+\Lambda(x-x_d)-f_e \tag{18}$$

where $z$, $\dot{x}$, and $\dot{x}_d$ are the functions of time $t$, $z$ is the combination of the position and velocity errors with $\Lambda$ being the weight of the two items while performing tracking, and $f_e$ is the filtered force, defined in (22). Then, we have

$$\dot{z}=(\ddot{x}-\ddot{x}_d)+\dot{\Lambda}(x-x_d)+\Lambda(\dot{x}-\dot{x}_d)-\dot{f}_e \tag{19}$$

such that

$$\begin{aligned}w=\dot{z}+\Gamma z=\;&(\ddot{x}-\ddot{x}_d)+(\Lambda+\Gamma)(\dot{x}-\dot{x}_d)\\ &+(\dot{\Lambda}+\Gamma\Lambda)(x-x_d)-(\dot{f}_e+\Gamma f_e).\end{aligned} \tag{20}$$

Compared with (7), we have coefficients in the following form:

$$\begin{cases}K_D=\Gamma+\Lambda\\ K_P=\dot{\Lambda}+\Gamma\Lambda\end{cases} \tag{21}$$

$$\dot{f}_e+\Gamma f_e=K_FF_x. \tag{22}$$

The coefficient $K_P$ is obtained by the stiffness observer and updated by (12), and the coefficient $K_D$ is obtained by the relation between the stiffness and the damper, $K_{Di}=\sqrt{2K_{Pi}}$. The inertia coefficient is set to be an identity matrix in this paper. In summary, we have the following theorem for the adaption of the reference trajectory.

*Theorem 1:* Considering the human–robot interaction dynamics (1) that satisfies Assumption (1) and Assumption (2), using the impedance model (6) and the trajectory adaptation algorithm (17) under the control proposed later in (36), the objective (7) can be minimized to 0.

The proof can be found in Appendix A.

[Proof omitted]

## B. Control Design

The overall control framework is shown in Fig. 2. In the two-loop control scheme, the reference trajectory is generated according to the impedance model in the outer loop. In the inner loop, the adaptive control is proposed to deal with the unknown dynamics of the robot.

[Fig. 2: Block diagram of the control scheme.]

Assume that full state information $q$ and $\dot{q}$ are available. According to (1), let $x_1=[q_1,q_2,q_3\ldots,q_n]^T$, $x_2=[\dot{q}_1,\dot{q}_2,\dot{q}_3\ldots,\dot{q}_n]^T$, then the dynamics of the interaction task can be written in the following form:

$$\dot{x}_1=x_2 \tag{23}$$

$$\dot{x}_2=M^{-1}[\tau+\tau_e-f_{\mathrm{dis}}-G-Cx_2]. \tag{24}$$

Consider discrete points of the reference trajectory (17), a continuous trajectory is needed to be fitted online. Here, Bezier curve is employed. The definition of a parametric Bezier curve can be expressed as follows:

$$Q(u)=\sum_{i=0}^{p}A_iJ_{p,i}(u),\ \ 0\le u\le 1 \tag{25}$$

where $u$ is a normalized parameter, $p$ is the degree of the curve, and $A_i$ is the $i$th control point of the Bezier curve. The $i$th Bezier function is $J_{p,i}(u)={}^{p}C_iu^i(1-u)^{p-i}$, and $u^i(1-u)^{p-i}$ is the blending function, where ${}^{p}C_i=\frac{p!}{(p-i)!i!}$. Here, a three-degree Bezier curve defined by four control points is used to achieve the continuous trajectory

$$\begin{aligned}x_p(u)=\;&A_0(1-u)^3+3A_1u(1-u)^2\\ &+3A_2u^2(1-u)+A_3u^3\\ =\;&a_0+a_1u+a_2u^2+a_3u^3\end{aligned} \tag{26}$$

where $A_0$, $A_1$, $A_2$, $A_3$ are control points and $a_0$, $a_1$, $a_2$, $a_3$ are the corresponding coefficients. According to [Ref-20], the radius of curvature varies smoothly in this Bezier curve for its high-order differential, which is existing, so that we have the continuous reference trajectory $x_r^*=x_p(u)$. The errors $z_1$ and $z_2$ are defined as follows:

$$z_1=x_1-x_r^* \tag{27}$$

$$z_2=x_2-\alpha_1 \tag{28}$$

where $\alpha_1$ is the virtual control to $z_1$. Considering an $n$-degrees of freedom robotic exoskeleton, $\alpha_1\in\mathbb{R}^n$, $z_1\in\mathbb{R}^n$, and $z_2\in\mathbb{R}^n$, we have

$$\dot{z}_1=\dot{x}_1-\dot{x}_r^*=z_2+\alpha_1-\dot{x}_r. \tag{29}$$

Considering a Lyapunov function candidate $V_1=\frac{1}{2}z_1^Tz_1$, the time derivative of $V_1$ is

$$\dot{V}_1=z_1^T\dot{z}_1=z_1^T(z_2+\alpha_1-\dot{x}_r^*). \tag{30}$$

Let $\alpha_1=\dot{x}_r^*-K_1z_1$ with $K_1\in\mathbb{R}^{n\times n}$ and $\lambda_{\min}(K_1)>0$, the Lyapunov function can be written in the following form:

$$\dot{V}_1=-z_1^TK_1z_1+z_1^Tz_2 \tag{31}$$

then, we can have

$$\begin{aligned}\dot{z}_2&=\dot{x}_2-\dot{\alpha}_1\\ &=M^{-1}[\tau+\tau_e(t)-f_{\mathrm{dis}}-G-Cx_2]-\dot{\alpha}_1\end{aligned} \tag{32}$$

where $\dot{\alpha}_1=-K_1\dot{z}_1+\ddot{x}_r^*$. We consider a Lyapunov function $V_2=V_1+\frac{1}{2}z_2^TMz_2$, so the time derivative of $V_2$ will be

$$\begin{aligned}\dot{V}_2&=\dot{V}_1+z_2^TM\dot{z}_2+\frac{1}{2}z_2^T\dot{M}z_2\\ &=-z_1^TK_1z_1+z_1^Tz_2+z_2^T\Big(\tau+\tau_e-f_{\mathrm{dis}}\\ &\qquad -G-Cx_2-M\dot{\alpha}_1+\frac{1}{2}\dot{M}z_2\Big).\end{aligned} \tag{33}$$

Applying Property 1, we have

$$\begin{aligned}\dot{V}_2=\;&-z_1^TK_1z_1+z_1^Tz_2+z_2^T\big(\tau+\tau_e-f_{\mathrm{dis}}\\ &-G-C\alpha_1-M\dot{\alpha}_1\big).\end{aligned} \tag{34}$$

Once if the parameters of the dynamics are all known, a control method is expressed in the following form:

$$\tau=-z_1-K_2z_2+f_{\mathrm{dis}}+G+C\alpha_1+M\dot{\alpha}_1-\tau_e. \tag{35}$$

Nevertheless, it is not easy to have the precise information of disturbance $f_{\mathrm{dis}}$ as well as the terms of the robotic dynamics including $G,C,M$. Property 3 is applied to deal with the unknown dynamics. Moreover, the external disturbance is compensated by a disturbance observer. The adaptive control law is given as

$$\tau=-z_1-K_2z_2+Y(Z)\hat{W}+\hat{f}-\tau_e \tag{36}$$

with $K_2\in\mathbb{R}^{n\times n}$ and $\lambda_{\min}(K_2)>0$, and $\hat{f}$ is the high-order disturbance observer, and the disturbance observer is given in the following form [Ref-25]:

$$\begin{cases}\hat{f}=\hat{z}-K_dx_2\\ \dot{\hat{z}}=K_d\Big(Y_d(Z_d)\hat{W}_d-\hat{f}\Big)\end{cases} \tag{37}$$

where $Y_d(Z_d)\in R^{n\times m}$ is the dynamic regressor matrix, $Z=[x_1^T,x_2^T,\alpha_1^T,\dot{\alpha}_1^T]$, $Z_d=[\tau^T,x_1^T,x_2^T]$, and $K_d^T=K_d>0$. $W\in R^m$ and $W_d\in R^m$ are physical parameters and their updating laws are designed as

$$\dot{\hat{W}}_i=-\Gamma_i\Big(Y_i(Z)z_{2i}+\theta_i\hat{W}_i\Big)(i=1,2,\ldots,m) \tag{38}$$

$$\dot{\hat{W}}_{di}=-\Gamma_{di}\Big(\theta_{di}\hat{W}_{di}\Big)(i=1,2,\ldots,m) \tag{39}$$

where $\theta_i$ and $\theta_{di}$ are small positive real numbers, $\Gamma_i>0$, and $\Gamma_{di}>0$. The characteristic of the regressor is also used in the disturbance observer

$$Y(Z)W^*=G(x_1)+C(x_1,x_2)\alpha_1+M\dot{\alpha}_1-\epsilon \tag{40}$$

$$Y_d(Z_d)W_d^*=M^{-1}\Big(\tau+\tau_e-C(x_1,x_2)x_2-G(x_1)\Big)-\epsilon_d \tag{41}$$

where $W^*$ and $W_d^*$ are optimal values, $\epsilon$ and $\epsilon_d$ are estimate errors, $\epsilon$ and $\epsilon_d$ satisfy $\max_{Z\in\Omega_Z}|\epsilon|<\epsilon^*$, and $\max_{Z_d\in\Omega_Z}|\epsilon_d|<\epsilon_d^*$, respectively [Ref-23].

*Remark 1:* In the adaptive control law (36), the parameters are uncertain and there may exist deviations, but the control (36) can maintain its robustness once the parameters are chosen in the bounded region, i.e., $\theta_i>0$, $\theta_{di}>0$, $K_1=K_1^T>0$ and $K_2-1.5I_{n\times n}=\left(K_2-1.5I_{n\times n}\right)^T>0$ and $K_d-2I_{n\times n}=(K_d-2I_{n\times n})^T>0$, which is proved in Appendix B. With such parameters, the robustness of the proposed control is guaranteed.

*Theorem 2:* Consider the robotic dynamics (23) and (24), using (36), together with (37), and the adaptive laws (38) and (39), and the overall control scheme is shown in Fig. 2, the control signals of the closed-loop system, $z_1$, $z_2$, $\tilde{W}$, and $\tilde{W}_d$ are semiglobally bounded. Furthermore, the error signals $z_1$, $z_2$, $\tilde{W}$, and $\tilde{W}_d$ will be kept in the compact sets $\Omega_{z1}$, $\Omega_{z2}$, $\Omega_{\tilde{W}}$, and $\Omega_{\tilde{W}_d}$ respectively, defined as follows: $\Omega_{z1}=\{z_1\in\mathbb{R}^n|\ \|z_{1i}\|\le\sqrt{D_1}\}$, $\Omega_{z2}=\{z_2\in\mathbb{R}^n|\ \|z_{2i}\|\le\sqrt{\frac{D_1}{\lambda_{\min}(M)}}\}$, $\Omega_{\tilde{W}}=\{\tilde{W}\in\mathbb{R}^m|\ \|\tilde{W}_i\|\le\sqrt{\frac{D_1}{\lambda_{\min}(\Gamma^{-1})}}\}$, $\Omega_{\tilde{W}_d}=\{\tilde{W}_d\in\mathbb{R}^m|\ \|\tilde{W}_{dk}\|\le\sqrt{\frac{D_1}{\lambda_{\min}(\Gamma_d^{-1})}}\}$, where $D_1=2(V_2^*(0)+\frac{B_1}{\kappa_1})$ with $\kappa_1$ and $B_1$ given in (70) and (71), where both are positive definite.

The proof can be found in Appendix B.

[Proof omitted]
