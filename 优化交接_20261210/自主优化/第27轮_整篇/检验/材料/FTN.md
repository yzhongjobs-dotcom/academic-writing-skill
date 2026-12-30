## Abstract

For parameter identifications of robot systems, most existing works have focused on the estimation veracity, but few works of literature are concerned with the convergence speed. In this paper, we developed a robot control/identification scheme to identify the unknown robot kinematic and dynamic parameters with enhanced convergence rate. Superior to the traditional methods, the information of parameter estimation error was properly integrated into the proposed identification algorithm, such that enhanced estimation performance was achieved. Besides, the Newton–Euler (NE) method was used to build the robot dynamic model, where a singular value decomposition-based model reduction method was designed to remedy the potential singularity problems of the NE regressor. Moreover, an interval excitation condition was employed to relax the requirement of persistent excitation condition for the kinematic estimation. By using the Lyapunov synthesis, explicit analysis of the convergence rate of the tracking errors and the estimated parameters were performed. Simulation studies were conducted to show the accurate and fast convergence of the proposed finite-time (FT) identification algorithm based on a 7-DOF arm of Baxter robot.

## I. INTRODUCTION

AS ONE of the most promising techniques, robotics have been extensively studied by industrial and academic communities in recent years [1]–[5], while automated robots have been widely allocated in the modern manufacturing and factories, e.g., YuMi made by ABB, Baxter made by Rethink, and Rolins’ Justin developed by German Aerospace Agency [6]. To guarantee the control performance of the robot manipulators, whose dynamics are highly nonlinear, time varying, and strong coupling, model-based control methods were proposed by using complete robot dynamic information. Many well-performed robot controllers such as computed torque control [7], augmented proportional-derivative control [8], and impedance control [9] are model-based control and have been successfully implemented in a wide range of robot applications.

A prerequisite of the model-based control is that the robot dynamic model should be perfectly known, since an inaccurate model may lead to degradation of the control performance or even incur instability [3]. Approximation-based control approaches such as fuzzy logic control and neural network have been used to learn the robot dynamic model [10]–[12]. In these approximation-based controls, however, only uniformly ultimate boundedness of the tracking errors was proved and the convergence of the estimated weights was not guaranteed to their real values. This may lead to slow convergence speed and longer weights training process, which block the approximation-based control for practical applications. Alternatively, the Newton–Euler (NE) modeling method, which builds the robot dynamic model by using forward and backward iterations, is appreciated by modeling accuracy and computational efficiency and has been widely implemented in robot dynamic modeling [13]. In this paper, a modified NE method is used to establish the robot dynamic model.

In the NE modeling procedure, the knowledge of robot dynamic parameters is important for establishing an accurate model. However, such parameters are hardly known beforehand due to the complex robotic mechanism and uncertainties in the environment. Therefore, many techniques have been proposed to obtain the robot dynamic parameters. An early study of the robotic dynamics identification was reported in [14], where least square (LS) methods were used to identify the unknown inertial parameters. An application of the above-mentioned work was shown in [15], where the dynamic parameters of the upper limb of a humanoid robot were successfully identified by using a modified LS identifier. An identification algorithm was proposed for flexible joint robot manipulators in [16], where accurate prediction of the joint torque has been achieved. Moreover, the estimation with uncertainties such output measurements delay and dirty derivative velocity were successfully addressed in [17]–[19]. While numerous approaches have been reported to identify the unknown dynamic parameters, few have considered the convergence rate of the estimation. Without the accurate and fast convergence of the estimated parameter, the disturbances caused by unknown robot dynamics cannot be suppressed timely, which may lead to the degeneration of the control performance and transient responses.

On the other hand, kinematic uncertainties widely exist in robot control and the nominal kinematic values may not provide accurate information in the realistic operation scenarios. In resent literature, the robot tracking control with uncertain kinematics has been reported [20], [21]. To control a robot with uncertain kinematics and gravitational force, an adaptive set-point control scheme was proposed in [21], where the knowledge of robot Jacobian matrix was not used. A neural network robot control scheme combining with an adaptive Jacobin approximation control was presented to deal with the absence of kinematics and dynamics [22]. Although the above-mentioned adaptive schemes guaranteed the performance of the tracking control, only boundedness of the estimated parameters was obtained, whereas the convergence of the estimated parameters to their true values cannot be retained. It will be more desirable to achieve fast and accurate estimation of robot kinematic parameters rather than boundedness since we can obtain better control performance (especially transient performance) from the convergence of the estimated parameters [23].

In this paper, we develop an adaptive scheme to estimate the unknown kinematic and dynamic parameters, such that the kinematic parameters converged to their real values within a finite time, whereas the estimated errors of the dynamic parameters converged to a small neighborhood around zero in the finite time. It has been reported that the estimation performance will be improved if the adaptive laws contain the information of the estimated errors [24]. In [25], an optimal control strategy with finite-time adaptation was applied in a nonlinear system by using the dynamic programming algorithm. An adaptive estimation technique was proposed for a robot manipulator [26], where the information of estimation errors was used. Motivated by the above-mentioned works, in this paper, a set of auxiliary-filtered matrices are designed for both robot kinematic and dynamic estimation by integrating the information of the estimation errors. Comparing with the Lagrange model used in [26], the NE model used in this paper is much simpler and is more computationally efficient.

Another contribution to be highlighted is the improved accuracy of the estimated parameters by using the model reduction (MR) method. In the adaptive estimation, the persistent excitation (PE) condition is important to guarantee the convergence of the estimated parameters. However, the PE condition may not be able to satisfy when we identify the NE model of a high degree of freedom (DOF) robot (such as 7-DOF Baxter). Taking the robot dynamics τ = SΦ for example, where S is an NE regressor matrix, Φ is a vector of dynamic parameters, and τ is the joint torque. It has been reported in [27] that some columns in the matrix S may be linearly dependent on each other due to the restriction of robotic mechanism and lack of sensors. In this regard, the regressor matrix may have a rank deficiency and consequently lead to the dissatisfaction of the PE condition. To address this problem, this paper develops an MR algorithm using two steps of singular value decompositions (SVD), such that the PE condition could be fulfilled in a relaxed manner.

It is worth to mention that the PE condition requires continuous excitation input of the robot joints, which may cause excessive actuator torque in practice. In comparison to the PE condition, the interval excitation (IE) condition only needs the interval exciting input, which greatly alleviates the requirement of the input. In this paper, the IE condition is introduced in the estimation of kinematic parameters, such that the finite-time identification is more feasible for implementation.

Main contributions of this paper are summarized as follows.

1) The construction of a novel finite-time robot control/identification scheme based on an NE model, with a leakage term driven by parameter estimation errors.

2) The designed robot controller efficiently works in the presence of dynamics uncertainties to guarantee the finite-time convergence of both tracking error and estimation error simultaneously.

3) The potential singularity problem of the NE regressor is remedied by introducing an SVD-based MR algorithm.

## II. ROBOT KINEMATICS AND DYNAMICS MODELING

In this section, we present a brief review of the robot kinematic modeling and dynamic modeling. The robot kinematics will be modeled using Denavit-Hartenberg (DH) notation, and the robot dynamic model will be built using the NE formulations.

### A. Kinematic Modeling of the Robotic Manipulator

Let us define a vector of the robotic end-effector positions x ∈ ℝ^{N_0} and a vector of joint angles q ∈ ℝ^N, where N_0 is the DOF of the task space and N is the DOF of joint space. Forward kinematics of the manipulator can be described in the following form:

$$x=f_{kine}(q). \tag{1}$$

Then, the relationship between the joint velocity q̇ and end-effector velocity ẋ can be obtained by taking the partial differentiation of f_{kine} as follows:

$$\dot x=\frac{\partial f_{kine}(q)}{\partial q}\dot q=J(q,\theta)\dot q \tag{2}$$

where θ ∈ ℝ^h are constants denoting the kinematic parameters, h denotes the number kinematics parameters, and J(q, θ) ∈ ℝ^{N_o×N} is the robotic Jacobian matrix.

To facilitate the parameters estimation, the following property and assumption are considered.

Property 1 (See [22]). The Jacobian matrix J(q, θ) can be linearly parameterized as follows:

$$J(q,\theta)\dot q=R(q,\dot q)\theta \tag{3}$$

where R(q, q̇) ∈ ℝ^{N×h} is the regressor of Jacobian.

Assumption 1: The Jacobian matrix of the robotic arm is of full rank and the robot is well controlled to avoid the singularity during the estimation.

### B. Dynamic Modeling of the Robotic Manipulator

The robot dynamic model is built by using the NE method. The modeling procedure consists of two recursions: a forward recursion and a backward recursion, which are derived as follows [14]. Some symbols used in the modeling procedure are given in Table I

$$\begin{aligned}\psi_i&={}^{i-1}_{\ \ i}R\psi_{i-1}+z_i\dot q_i\\ \dot\psi_i&={}^{i-1}_{\ \ i}R\dot\psi_{i-1}+{}^{i-1}_{\ \ i}R\psi_{i-1}\times z_i\dot q_i+z_i\ddot q_i\\ \dot v_i&={}^{i-1}_{\ \ i}R[\dot v_{i-1}+\dot\psi_{i-1}\times{}^{i-1}_{\ \ i}P+\psi_{i-1}\times(\psi_{i-1}\times{}^{i-1}_{\ \ i}P)]\\ f_{ci}&=m_i\dot\varsigma_i+\dot\psi_i\times m_{h_i}+\psi_i\times(\psi_i\times m_{h_i})\\ n_{ci}&=I_i\dot\psi_i+\psi_i\times(I_i\psi_i)-\dot\varsigma_i\times m_{h_i}\end{aligned} \tag{4}$$

**TABLE I. Kinematic and Inertia Parameters in NE Modeling**

| Symbol | Meaning |
|---|---|
| m_i ∈ ℝ | Mass of link i |
| τ_i ∈ ℝ | The actuator torque at joint i |
| ψ_i ∈ ℝ^3 | Angular velocity of the ith coordinate frame. |
| ψ̇_i ∈ ℝ^3 | Angular acceleration of the ith coordinate frame. |
| v_i ∈ ℝ^3 | Line velocity of link i |
| v̇_i ∈ ℝ^3 | Line acceleration of link i |
| f_{ci} ∈ ℝ^3 | The force at joint i caused by the motion of link i |
| n_{ci} ∈ ℝ^3 | The torque at joint i caused by the motion of link i |
| I_i ∈ ℝ^3 | Inertial parameters of link i |

where z_i is a vector of joint rotation axis, i.e., z_i = [0, 0, 1]^T, ς̇_i = v̇_i + ψ_i × v_i, _i^{i−1}R is the rotation transform matrix, and _i^{i−1}P ∈ ℝ^3 is the transformation vector. Then, the linear parameterization of (4) with respect to m_i, m_{hi}, and I_i can be given as

$$\zeta_{ii}=[n_{ci}^T,f_{ci}^T]^T=\begin{bmatrix}0&-L(\dot\varsigma_i)&E(\dot\psi_i)+L(\psi_i)E(\psi_i)\\ \dot\varsigma_i&L(\dot\psi_i)+L(\psi_i)L(\psi_i)&0\end{bmatrix}\begin{bmatrix}m_i\\ m_{h_i}\\ \mathfrak L(\bar I_i)\end{bmatrix}=A_i\Phi_i \tag{5}$$

where A_i is a matrix with a proper dimension, Φ_i = [m_i, m_{hi}, 𝔏(Ī_i)]^T is a vector of unknown inertia parameters, and 𝔏(Ī_i) = [I_{xx}, I_{xy}, I_{xz}, I_{yy}, I_{yz}, I_{zz}]^T is a vector of link inertias. L(·) and E(·) are defined as

$$L(\psi)=\begin{bmatrix}0&-\psi_z&\psi_y\\ \psi_z&0&-\psi_x\\ -\psi_y&\psi_x&0\end{bmatrix},\qquad E(\psi)=\begin{bmatrix}\psi_x&\psi_y&\psi_z&0&0&0\\ 0&\psi_x&0&\psi_y&\psi_z&0\\ 0&0&\psi_x&0&\psi_y&\psi_z\end{bmatrix}.$$

It should be noted that ζ_{ii} is a force/torque at joint i exclusively depending on the movement of link i. Then, the network force ζ_i can be obtained by summarizing the torque of each link in the following manner [14], i.e., ζ_i = Σ_{j=i}^N ζ_{ij}, with

$$\zeta_{ij}=T_{ci}T_{ci+1}\cdots T_{cj}\zeta_{jj},\quad T_{ci}=\begin{bmatrix}{}^{\ \ i}_{i+1}P\,{}^{\ \ i}_{i+1}R&{}^{\ \ i}_{i+1}R\\ {}^{\ \ i}_{i+1}R&0\end{bmatrix}.$$

Since τ_i = [z_i^T 0]^T ζ_i and considering (5), we can obtain the linear-in-parameterized NE formulation as follows

$$\tau=S\Phi=\begin{bmatrix}S_{11}&S_{12}&\cdots&S_{1N}\\ 0&S_{22}&\cdots&S_{2N}\\ \vdots&\vdots&\ddots&\vdots\\ 0&0&\cdots&S_{NN}\end{bmatrix}\begin{bmatrix}\Phi_1\\ \Phi_2\\ \vdots\\ \Phi_N\end{bmatrix} \tag{6}$$

where H_{ij} = T_{ci}T_{ci+1} ⋯ T_{cj} A_i, and particularly, H_{ii} = A_i. S_{ij} = [z_i 0]^T H_{ij}.

## III. FINITE PARAMETER IDENTIFICATION SCHEME DESIGN

In this section, finite-time identification schemes are developed to obtain the robot kinematic and dynamic parameters, which are assumed to be unknown in this paper.

### A. Identification of the Kinematic Parameters

Fig. 1 illustrates the kinematic estimation strategy. The unknown kinematic parameters θ would be estimated using a finite-time estimator with ensured finite-time convergence. Combining (1)–(3), we have

$$\dot x=J(q,\theta)\dot q=R(q,\dot q)\theta. \tag{7}$$

**Fig. 1.** Finite-time kinematics estimation strategy.

Note that the end-effector velocity ẋ is measured by using an external sensor, which may be sensitive to noises. To avoid using the velocity term, a stable linear filter (·)_f = 1/(l_1s+1) (·) is adopted on both sides of (7) as follows

$$R_f(q,\dot q)\theta=\dot x_f \tag{8}$$

where R_f (q, q̇) ∈ ℝ^{N×h} is the filtered regressor matrix, and ẋ_f is the filtered velocity satisfying the following equality,

$$\begin{cases}l_1\dot R_f(q,\dot q)+R_f(q,\dot q)=R(q,\dot q)&R_f|_{t=0}=0\\ l_1\dot x_f+x_f=x&x_f|_{t=0}=0\end{cases} \tag{9}$$

with l_1 being a positive constant. Then, ẋ_f could be replaced by (x − x_f)/l_1 in terms of (9). Therefore, only position information need to be used during the estimation. Two definitions are introduced as follows.

Definition 1 (See [26]): A vector or matrix function R_f is persistently exciting (or satisfy the PE condition) if there exist T > 0, ε > 0 such that ∫_t^{t+T} R_f(r)^T R_f(r)dr ≥ εI, ∀t ≥ 0.

Definition 2 (See [28]): A bounded vector or matrix function R_f is interval exciting (or satisfy the IE condition) over an interval [T_e − T_0, T_e] if there exist T_e, T_0, and ε such that ∫_{T_e−T_0}^{T_e} R_f(τ)^T R_f(τ)dτ ≥ εI holds.

Remark 1: The PE condition is necessary to ensure the convergence of the estimated parameters. However, this condition is not easy to guarantee. In comparison to the PE condition, the IE condition only needs to hold in an interval time, which greatly alleviates the requirement.

In the following, let us introduce an auxiliary matrix 𝒟 ∈ ℝ^{h×h} and two auxiliary vectors 𝒯 ∈ ℝ^N and 𝒫 ∈ ℝ^N as follows:

$$\begin{cases}\dot{\mathcal D}=-\vartheta\mathcal D+R_f(q,\dot q)^TR_f(q,\dot q)&\mathcal D(0)=0\\ \dot{\mathcal T}=-\vartheta\mathcal T+R_f(q,\dot q)^T\frac{(x-x_f)}{l_1}&\mathcal T(0)=0\\ \mathcal P=\mathcal T-\mathcal D\hat\theta\end{cases} \tag{10}$$

where ϑ is a positive constant representing a forgetting factor for the filter matrix, and it is designed to keep the balance between the robustness and the convergence rate.

Integrating on both sides of (10) with respect to time, the solution of 𝒟 and 𝒯 can be derived as follows:

$$\begin{cases}\mathcal D(t)=\int_0^te^{-\vartheta(t-r)}R_f(q(r),\dot q(r))^TR_f(q(r),\dot q(r))dr\\ \mathcal T(t)=\int_0^te^{-\vartheta(t-r)}R_f(q(r),\dot q(r))^T\frac{(x-x_f)}{l_1}dr.\end{cases} \tag{11}$$

Remark 2: From the definition of PE condition, we can obtain that ∫_t^{t+T} R_f^T(r)R_f(r)dr ≥ εI, which also equals to ∫_{t−T}^t R_f^T(r)R_f(r)dr ≥ εI, for t > T > 0. Thus, if R_f satisfies the PE condition, the relationship ∫_{t−T}^t R_f^T(r)R_f(r)dr ≥ εI will hold for t > T > 0. Then, let us consider the integration interval r ∈ [t − T, t]. Since t − r ≤ T, we can obtain that e^{−ϑ(t−r)} ≥ e^{−ϑT} > 0 according to the monotonicity of the exponential function. Then, we can derive that ∫_{t−T}^t e^{−ϑ(t−τ)}R_f^T(r)R_f(r)dr ≥ ∫_{t−T}^t e^{−ϑT}R_f^T(τ)R_f(τ)dr ≥ e^{−ϑT}εI. In addition, ∫_0^t e^{−ϑ(t−r)}R_f^T(r)R_f(r)dr > ∫_{t−T}^t e^{−ϑ(t−r)}R_f^T(r)R_f(r)dr holds for all t > T > 0. From the above-mentioned analysis, we have 𝒟 = ∫_0^t e^{−ϑ(t−r)}R_f^T(r)R_f(r)dr > e^{−ϑT} ∫_{t−T}^t R_f^T(r)R_f(r)dr ≥ e^{−ϑT} εI. This implies that 𝒟 is positive definite and its minimum eigenvalue satisfies λ_{min}(𝒟) > σ with σ = e^{−ϑT} ε.

Remark 3: Comparing the structure between 𝒟(t) and 𝒯 (t) in (11), and in terms of (8), we can obtain that 𝒯 = 𝒟θ. Hence, 𝒫 can be represented by 𝒫 = 𝒟θ − 𝒟θ̂ = 𝒟θ̃. This implies that 𝒫 contains the information of the estimated error θ̃.

Then, the updating law for θ̂ is designed as follows:

$$\dot{\hat\theta}=\begin{cases}-\Gamma\dfrac{\mathcal P}{||\mathcal P||}&\text{if }P\neq0\\ 0&\text{if }P=0\end{cases} \tag{12}$$

where Γ is a positive constant to be specified by the designer. Note that in the estimation of kinematic parameters, the end-effector position x and the joint variables q, q̇ are assumed to be bounded and available. This can be achieved via an internal position controller of the robot manipulator.

Theorem 1: Consider the robotic kinematics model (3), assume that R_f (q, q̇) satisfies the IE condition ∫_{T_e−T_0}^{T_e} R_f (τ)^T R_f (τ)(τ)dτ ≥ εI for some positive constants T_e, T_0, and ε. Then, the estimation error of kinematic parameters will converge to the origin in a finite time t_a under the parameter estimation law (12), satisfying t_a ≤ ||θ̃(0)||λ_{max}(Γ^{−1})/σ + T_e, with σ being a positive value, λ_{max}(•) being the maximum matrix eigenvalue.

Proof. Please see Appendix A. ∎

### B. Identification of the Dynamic Parameters

In this part, an adaptive estimation scheme will be developed to identify the unknown dynamic parameters. The estimation strategy is demonstrated in Fig. 2.

**Fig. 2.** Finite-time dynamic estimation strategy of a robot manipulator.

1) Auxiliary Matrix Design: Similar to the identification process in Section III-A, a group of auxiliary matrix is constructed for the dynamic identification as follows:

$$\begin{cases}\dot U=-\delta U+S^TS&U(0)=0\\ \dot B=-\delta B+S^T\tau&B(0)=0\\ E=B-U\hat\Phi\end{cases} \tag{13}$$

where δ is a positive constant to be specified. The solution of U and B can be derived as U(t) = ∫_0^t e^{−δ(t−r)}S^T(r)S(r)dr, B(t) = ∫_0^t e^{−δ(t−r)}S^T(r)τdr.

Note that in the estimation, the PE condition may not be satisfied since U(t) may not be full rank [15]. To solve this problem, an SVD-MR method is developed as follows.

2) SVD-MR: As for a common robotic arm, the unknown inertial parameters can be categorized into three groups, i.e., parameters absolutely identifiable, parameters unidentifiable, and parameters identified in linear combinations [29]. The main idea is to build a minimum set of inertial parameters through the following three steps.

1) Eliminating the zero elements columns of U.

2) Recombining the linear identifiable columns in U and then eliminating the columns that have no effect on the joint torque.

3) Rearranging and selecting the inertial parameters Φ.

Assuming that the rank of matrix U is rank(U) = ζ_r, applying the SVD on the matrix U, we have

$$U=VAY^T=V\begin{bmatrix}\Sigma&0\\ 0&0\end{bmatrix}\begin{bmatrix}Y_1^T\\ Y_2^T\end{bmatrix} \tag{14}$$

where V ∈ ℝ^{ζ_u×ζ_u} and Y = [Y_1^T, Y_2^T]^T ∈ ℝ^{ζ_u×ζ_u} are orthogonal matrices, Σ ∈ ℝ^{ζ_r×ζ_r} is a matrix of principal elements, ζ_u is a constant denoting the dimension of U. Y_1 ∈ ℝ^{ζ_u×ζ_r} and Y_2 ∈ ℝ^{ζ_u×(ζ_u−ζ_r)} are the submatrices.

From (14) we have B(t) = U(t)Φ = V ΣY_1^T Φ = ∫_{0}^{t} e^{−δ(t−r)}S^T (r)τdr. Thus, we can derive that the matrix Y_2 and zero rows in Y_1 would not affect the output of B(t). Hence, the corresponding inertial parameters can be grouped into the unidentifiable parameters. On the other hand, since [Y_1^T, Y_2^T]^T is an orthogonal matrix, thus the subspace of zero columns in Y_2^T corresponds to the subspace of linearly independent columns in Y_1^T, which means that we can find the absolutely identifiable inertial parameters Φ through the zero columns in Y_2^T. Then, the rest of inertial parameters can be grouped into linear identifiable parameters.

After the categorization of the three groups’ inertial parameters, we need to obtain the combinations form of the linear identifiable parameters Φ_c. Then, an augment matrix U_r is designed by eliminating the columns of U, which are corresponding to the unidentifiable parameters and absolutely identifiable parameters. Assume that the rank of U_r is rank(U_r) = ζ_{r2}, then an SVD is further employed on U_r as follows:

$$U_r=V_rA_rY_r^T=V_r\begin{bmatrix}\Sigma_r&0\\ 0&0\end{bmatrix}\begin{bmatrix}Y_{r1}^T\\ Y_{r2}^T\end{bmatrix} \tag{15}$$

where Σ_r ∈ ℝ^{ζ_{r2}×ζ_{r2}} is a diagonal matrix. Y_{r1} ∈ ℝ^{ζ_{u2}×ζ_{r2}} and Y_{r2} ∈ ℝ^{ζ_{u2}×(ζ_{u2}−ζ_{r2})} are the submatrices and ζ_{u2} is a constant denoting the dimension of U_r. The rows of matrix Y_{r2} (and the corresponding elements in Φ_c) can be rearranged as follows [27]:

$$P^TY_{r2}^T=\begin{bmatrix}Y_{r21}^T\\ Y_{r22}^T\end{bmatrix}\qquad P^T\Phi_c=\begin{bmatrix}\Phi_1\\ \Phi_2\end{bmatrix} \tag{16}$$

where P is a selecting permutation matrix to guarantee Y_{r22}^T to be a regular matrix, Φ_1 ∈ ℝ^{ζ_{u2}−ζ_{r2}} and Φ_2 ∈ ℝ^{ζ_{r2}} are the subvectors. Premultiplying P^T on Φ_c as shown in the right-hand side of (16), we can derive the detailed form of the linear identifiable parameters Φ_c′ as Φ_c′ = Φ_1 − βΦ_2, where β = Y_{r21}Y_{r22}^{−1} is the coefficient matrix of the linear combinations. Then, the argument parameters set Φ_r could be obtained by adding Φ_a to Φ_c′ as Φ_r = [Φ_a, Φ_c′]^T. The corresponding regressor matrix S_r can be obtained by choosing the corresponding columns in S. Thus, the NE equation (6) could be reconstructed as τ = S_{r}Φ_r.

Remark 4: It should be emphasized that the regrouping of inertial parameters would not change the calculation result of the joint torque, i.e., τ = S_{r}Φ_r = SΦ, since the deleted parameters and the corresponding columns in S have no contribution to the joint torque [27].

3) Finite-Time Estimation Design: Subsequently, we will introduce an alternative FT adaptive law to estimate the parameters Φ_r. Let us define an auxiliary matrix Q, where the time derivative of Q is given as follows:

$$\dot Q=\delta Q-QS_r^TS_rQ,\quad Q(0)=Q_0^{-1}>0 \tag{17}$$

and δ > 0 is a positive constant. Note that the following matrix equality exists: (d/dt)QQ^{−1} = Q̇Q^{−1} + QQ̇^{−1} = 0. Multiplying Q^{−1} on both side of (17) and considering the above-mentioned equality, we have

$$Q^{-1}\dot QQ^{-1}=-Q^{-1}Q\dot Q^{-1}=\delta Q^{-1}QQ^{-1}-Q^{-1}QS_r^TS_rQQ^{-1}=\delta Q^{-1}-S_r^TS_r. \tag{18}$$

Then, the solution of the first-order differential equation (18) can be obtained as Q^{−1}(t) = e^{−δt}Q_0 + ∫_0^t e^{−δ(t−r)}S_r^T(r)S_r(r)dr, where the initial condition Q_0 = Q^{−1}(0) > 0 is used, selected as Q_0 = ηI, η is a positive constant. Since 𝒰_c = ∫_0^t e^{−δ(t−r)}S_r^T(r)S_r(r)dr, we have Q(t) = [e^{−δt}Q_0 + 𝒰_c(t)]^{−1}.

Then, let us employ the SVD for the matrix 𝒰_c as 𝒰_c = 𝒱_{c}𝒜_{c}𝒴_c^T, where 𝒱_c is an orthogonal matrix whose columns are eigenvectors of 𝒰_{c}𝒰_c^T, 𝒴_c is an orthogonal matrix whose columns are eigenvectors of 𝒰_c^T 𝒰_c, and 𝒜_c is a diagonal matrix of the form 𝒜_c = diag{a_1, ..., a_n}. Note that the matrix 𝒱_c and 𝒴_c are unitary matrices such that the relationships 𝒱_{c}𝒱_c^T = I and 𝒴_{c}𝒴_c^T = I hold. Then, it follows that

$$Q=\left[e^{-\delta t}Q_0+\mathcal U_c\right]^{-1}=\left[\mathcal V_c(\mathcal A_c+e^{-\delta t}\eta I)\mathcal Y_c^T\right]^{-1}=\mathcal Y_c(\mathcal A_c+e^{-\delta t}\eta I)^{-1}\mathcal V_c^T. \tag{19}$$

Since 𝒱_c satisfies that 𝒱_c^{−1} = 𝒱_c^T, we can obtain that 𝒱_c^T 𝒰_c = 𝒜_{c}𝒴_c^T. Then, multiplying 𝒰_c on both side of (19), we have

$$\begin{aligned}Q\mathcal U_c&=\mathcal Y_c(\mathcal A_c+e^{-\delta t}\eta I)^{-1}\mathcal V_c^T\mathcal U_c=\mathcal Y_c(\mathcal A_c+e^{-\delta t}\eta I)^{-1}\mathcal A_c\mathcal Y_c^T\\ &=\mathcal Y_c\,\mathrm{diag}\left(\frac{a_1}{a_1+e^{-\delta t}\eta},\dots,\frac{a_n}{a_n+e^{-\delta t}\eta}\right)\mathcal Y_c^T.\end{aligned} \tag{20}$$

It should be noted that 𝒜_c is a diagonal matrix in the above-mentioned equation.

Let us define an auxiliary term F (t) as follows:

$$F(t)=\mathcal Y_c\,\mathrm{diag}\left(\frac{e^{-\delta t}\eta}{a_1+e^{-\delta t}\eta},\dots,\frac{e^{-\delta t}\eta}{a_n+e^{-\delta t}\eta}\right)\mathcal Y_c^T. \tag{21}$$

Then, (20) can be rewritten as follows:

$$Q(t)\mathcal U_c(t)=I-F(t). \tag{22}$$

Note that for the nonzero eigenvalue a_i, the term e^{−δt}η/(a_i + e^{−δt}η) would converge to zero when t → ∞. Then, we have

$$\tilde\Phi_r=\Phi_r-\hat\Phi_r=[Q\mathcal U_c+F]\Phi_r-\hat\Phi_r. \tag{23}$$

Now the estimated errors could be expressed by (23), which will be used to design the adaptive law in the next section.

## IV. ADAPTIVE FINITE-TIME ROBOT CONTROL DESIGN

Based on the NE dynamic model and the finite-time identification, in this section, we aim to control the robot to track a desired trajectory in the presence of dynamics uncertainties. The dynamics of a robot manipulator can be described as follows:

$$M(q)\ddot q+C(q,\dot q)\dot q+G(q)=S_r(\ddot q,\dot q,q)\Phi_r=\tau \tag{24}$$

where q ∈ ℝ^N is the vector of joint position, M(q) ∈ ℝ^{N×N} is a symmetric inertia matrix, C(q, q̇)q̇ ∈ ℝ^N denotes the centripetal and Coriolis matrix, G(q) ∈ ℝ^{N×N} is a gravity force, and τ ∈ ℝ^N is the joint torque. Before processing the control design, we introduce two residual error signals as follows:

$$e_q=q-q_d,\qquad e_s=\dot q-\dot q_r \tag{25}$$

where q_d is the reference joint position trajectory, whereas q̇_r is reference velocity, which is defined as q̇_r = q̇_d + λe_q, and λ is a positive constant. Substituting the definition into (25), e_s could be rewritten as e_s = ė_q + λe_q.

To facilitate formulation, the following property of the robot control and assumption are introduced.

Property 2: The matrix M(q) is symmetric and positive definite while the matrix Ṁ(q) − 2C(q, q̇) is skew-symmetric.

Assumption 2: The reference joint position trajectory q_d and its derivatives q̇_d are continuous and bounded.

Substituting (25) into (24), we have

$$M(q)\dot e_s+C(q,\dot q)e_s=\tau-S_r(\ddot q_r,\dot q_r,\dot q,q)\Phi_r. \tag{26}$$

Then, let us design the control signal as follows:

$$\tau=-K_1e_s+S_r(\ddot q_r,\dot q_r,\dot q,q)\hat\Phi_r+\tau_r \tag{27}$$

where τ_r is the robust term defined as

$$\tau_r=\begin{cases}-K_2\frac{e_s}{||e_s||}&(e_s\neq0)\\ 0&(e_s=0)\end{cases}$$

K_1 and K_2 are the selected positive control gains. Substituting controller (27) into (26), the error dynamics could be formulated as follows:

$$M(q)\dot e_s+C(q,\dot q)e_s=-K_1e_s+S_r(\ddot q_r,\dot q_r,\dot q,q)\tilde\Phi_r+\tau_r. \tag{28}$$

The adaptive law can be designed as follows:

$$\dot{\hat\Phi}_r=\begin{cases}-\Gamma_d\left(S_r^Te_s-\dfrac{\hat\Phi_r-QB_c}{||\hat\Phi_r-QB_c||}\right)&\text{if }||\hat\Phi_r-QB_c||\neq0\\ -\Gamma_dS_r^Te_s&\text{if }||\hat\Phi_r-QB_c||=0\end{cases} \tag{29}$$

where Γ_d is a positive constant, B_c = ∫_{0}^{t} e^{−δ(t−r)}S_r^T (r)τdr.

Theorem 2: Consider the robotic dynamic model (24) with the controller (27) and FT adaptation law in (29) and employ the generated excitation trajectory. It could be derived that the tracking error converges to a small neighborhood around the origin, and the estimated errors Φ̃_r converges to a small compact set around zero within a finite time.

Proof. Please see Appendix B. ∎

## V. SIMULATION AND EXPERIMENT STUDY

To illustrate the effectiveness of the proposed algorithms, simulations and experiments are carried out based on a 7-DOF Baxter robot arm as shown in Fig. 3.

**Fig. 3.** Overlook of the Baxter robot.

### A. Kinematics FT Estimation and Verification

1) Simulation Setup: The coordinate frames of the 7-DOF Baxter robot are shown in Fig. 3. For a chain of revolute joints, the DH notation was used to build the kinematics model as listed in Table II, and the nominal values are a_1 = 0.069, a_3 = 0.069, a_5 = 0.01, d_3 = 0.36435, d_5 = 0.37429, and d_7 = 0.22953. These parameters are assumed to be unknown and will be estimated using the FT adaptation law (12). During the kinematic estimation, the Baxter robot would run in the position control module such that the velocity of each joint is stable and bounded.

**TABLE II. DH Convention Table of the Baxter Left Robotic Arm**

| Link i | θ_i (deg) | d_i (m) | a_{i−1} (m) | α_{i−1} (rad) |
|---|---|---|---|---|
| 1 | q_1 | 0 | 0 | 0 |
| 2 | q_2 + π/2 | 0 | a_1 | −π/2 |
| 3 | q_3 | d_3 | 0 | π/2 |
| 4 | q_4 | 0 | a_3 | −π/2 |
| 5 | q_5 | d_5 | 0 | π/2 |
| 6 | q_6 | 0 | a_5 | −π/2 |
| 7 | q_7 | d_7 | 0 | π/2 |

The Baxter robot is commanded to track the reference trajectory q_{di} = a_i cos(0.3t + b_{i}π) + c_i, where a_1 = a_2 = 0.1, a_3 = a_4 = 0.3, a_5 = a_6 = a_7 = 0.5, b_1 = 0, b_2 = 0.4, b_3 = 0.1, b_4 = 0.3, b_5 = 0.6, b_6 = 0.8, b_7 = 0.5, c_1 = 0.2, c_2 = 0.15, c_3 = c_4 = −0.1, c_5 = c_6 = c_7 = 0, which is excited during the period 0–12 s and 18–24 s, and remains unchanged during 12–18 s. The gains are set to ϑ = 0.015, Γ = 0.025, l_1 = 0.01. The initial values of the estimated parameters are selected to θ̂(0) = [0.05, 0.05, 0.05, 0.2, 0.19, 0.1]^T.

2) Simulation Results: Results of the kinematic estimation are shown in Figs. 4–7. Fig. 4 illustrates the joint velocities of the robot, which satisfied the IE condition. We can see that q̇_i is excited during the time interval 0–12 s and 18–24 s, and during the period 12–18 s the inputs stay the same. Parameters estimation performance is shown in Fig. 5, and the tracking errors are shown in Fig. 6. It can be seen from Fig. 5 that all the estimated DH parameters (solid line “−”) converge to their true values (dashed line “−−”) with fast convergence rate. Even the inputs are keeping silent for a short period of time, the proposed algorithm can still guarantee the estimation performance. Comparing with the adaptive gradient descent method as shown in Fig. 5, the estimation performance of the proposed FT algorithm is much better in both convergence speed and accuracy. Fig. 7 shows the profile of the minimum eigenvalue of the auxiliary matrix 𝒟.

**Fig. 4.** Input signals with IE.

【纵轴为 Joint position q (rad)，不是关节速度；各曲线约在 12–20 s 保持不变，约 25 s 后不再变化。读图近似值。】

**Fig. 5.** Convergence of the estimate parameters in the interval time.

【实线为 FT，黑色虚线为 AGD；FT 的 d_3、d_5 约在 30 s 前到达真值附近，AGD 约在 40–50 s 以后。读图近似值。】

**Fig. 6.** Tracking performance.

**Fig. 7.** Minimum eigenvalue of the auxiliary matrix 𝒟.

【λ_min(D) 约在 9 s 有一峰（约 0.021），约 21 s 降至约 0.008，约 25 s 达到最大（约 0.033），约 60 s 后接近 0。读图近似值。】

As shown in Fig. 7, the minimum eigenvalue of the 𝒟 rises during the periods 1–12 s and 18–24 s, and reaches to the peak at about 24 s, which verified the satisfaction of IE condition. This also shows that the proposed algorithm could effectively work under the interval exciting inputs.

3) Robustness Verification and Experiment: To further show the effectiveness of our proposed estimation algorithm, robustness tests are conducted by adding unknown external disturbances to the system model. In some practical applications, uncertainties may inevitably exist in the measurement of end-effector position, e.g., the camera-based object tracking system may easily be affected by environmental noises. In the comparative studies, we conduct the test by adding the white noises with different intensity to the measured end-effector position. The external disturbance is chosen to be d(t) = σw(t), where σ is the degree of intensity, and w(t) is the white Gaussian noise with the power of 1 dBW. For fair comparisons, the parameters in the adaptive estimation are chosen the same and robot is tracking the same trajectories.

The simulation results are depicted as shown in Figs. 8–13. The disturbances added on the measured end-effector position are shown in Figs. 8, 10, and 12, with σ chosen to be σ = 0.005, σ = 0.01, and σ = 0.02. It can be observed from the figures that the maximum deviations added on the measured positions are about ±2 cm, ±4 cm, and ±6 cm, respectively. The parameters estimation performance are shown in Figs. 9, 11, and 13. We can see from the figures that the parameters of three groups are observed with satisfactory convergence rate and accuracy, even in the presence of external disturbances.

**Fig. 8.** Added disturbances on the end-effector position σ = 0.005.

**Fig. 9.** Kinematics estimation performance with the disturbance σ = 0.005.

**Fig. 10.** Added disturbances on the end-effector position (σ = 0.01).

**Fig. 11.** Kinematics estimation performance with the disturbance (σ = 0.01).

**Fig. 12.** Added disturbances on the end-effector position (σ = 0.02).

**Fig. 13.** Kinematics estimation performance with the disturbance (σ = 0.02).

In addition, experiments have been further performed based on the left robotic arm of a real Baxter robot, as shown in Fig. 3. In the experiment, the robot is commanded to track a set of sinusoidal and cosine trajectories depicted in Fig. 14. The estimation results are shown in Fig. 15. We can see from the figure that most of the estimated parameters are close to the nominal values (dashed line) and observed with satisfactory convergence performance. Thus, the robustness of the proposed estimation algorithm can be verified.

**Fig. 14.** Trajectories of the joint angles.

**Fig. 15.** Kinematics estimation performance of the experiments.

【d_7 约到 60 s 才接近标称值，其余参数更早接近。读图近似值。】

### B. Adaptive FT Dynamics Estimation and Control

A numerical experiment is further conducted to verify the dynamic parameters estimation. The initial NE model of Baxter robot contains 70 inertial parameters. After MR, these parameters are recombined into 43 parameters with 22 absolutely identifiable parameters and 21 linear combinations of the linearly identifiable parameters. Periodic and bandlimited excitation joint reference trajectories q̈_d, q̇_d, q_d are generated by using the Fourier expansion to guarantee the excitation condition [15].

The control gains are chosen as k_1 = diag [320, 185, 40, 42, 5, 10, 0.38], k_2 = diag [26, 19, 3, 5, 0.4, 0.75, 0.03]. The gains of the adaptation law are selected to be Γ_d = 20 and δ = 2. The initial parameters of Φ̂_r are selected to be zero. The initial states of q, q̇, and q̈ are set to zero.

The estimation results are depicted as shown inFigs. 16–25, where Figs. 16–22 show the robot tracking performance and Figs. 24 and 25 show the parameters estimation performance. We can see from the figures that the robot follows the reference trajectories well by using our proposed finite-time estimation algorithm, and satisfactory transient performances are observed.

To further verify the effectiveness of the proposed algorithm, comparison studies have been carried out based on a PID controller, an adaptive controller in [26], and the proposed controller, respectively. The comparative results are depicted in Figs. 16–23. As seen from the figures, although stable tracking performance can be obtained by all three types of controllers, the tracking errors of the PID control (dashed-dotted line “−.”) are relatively large, and the control performance of the FT method is superior to the PID controller in both transient and steady stages. Comparing with the adaptive controller, the tracking errors under the proposed controller converged faster than the adaptive control method and are observed with better transient control performance. This is because that the MR algorithm used in this paper can reduce the redundant information of the NE robot dynamic model and result in better estimation performance. Fig. 23 shows the profile of the root-mean-square error (RMSE) of tracking errors of the seven joints. We can see clearly from the figure that both steady-state and transient errors are improved than the other two, which verify the effectiveness of the proposed controller.

**Fig. 16.** Tracking performance of Joint 1.

**Fig. 17.** Tracking performance of Joint 2.

**Fig. 18.** Tracking performance of Joint 3.

**Fig. 19.** Tracking performance of Joint 4.

**Fig. 20.** Tracking performance of Joint 5.

**Fig. 21.** Tracking performance of Joint 6.

**Fig. 22.** Tracking performance of Joint 7.

**Fig. 23.** RMSE of the tracking error.

【初始峰值约 FT 0.8–0.9、Adaptive 1.1、PID 1.3；约 5 s 后 FT 约 0.02–0.04、Adaptive 约 0.03–0.09、PID 约 0.15–0.35。读图近似值。】

To further validate the parameter estimation performance, the RMSE of the estimated parameters is introduced as e_{RMSE} = Σ_{i=1}^n √((Φ̂_i − Φ_i)^2/n), where n is the parameters number. The parameters estimation performance is depicted as shown in Figs. 24–25. As seen from Fig. 24, all the estimated inertial parameters could converge to a small bound of their true values in a short time, whereas in Fig. 25, the two subfigures show that the profiles of RMSE converge to a small neighborhood around zero. Comparisons of the parameter estimation performance have also been carried out based on our proposed FT estimated algorithm and the adaptive estimation method in [26]. The details of the estimated parameters are shown in Table III, where the real values, the parameters estimated by using our proposed finite-time algorithm, and adaptive estimation method in [26] have been presented, respectively. We can see from Table III that the parameters estimated by using our proposed method is close to the real dynamic parameters, and has more estimation accuracy than conventional adaptive estimation method.

**Fig. 24.** Estimation performance of the inertial parameters with the proposed method.

**Fig. 25.** RMSE of the estimated inertial parameters.

【上图 Φ_{r1−21} 约 0.5 s 后稳定在约 0.03，下图 Φ_{r22−43} 约 0.5 s 后接近 0；纵轴标为 ASMEE。读图近似值。】

**TABLE III. Estimation Performance of Dynamic Parameters**

| No. | Real | Proposed | Adaptive |
|---|---|---|---|
| 1 | 0.0689 | 0.1322 | 0.0864 |
| 2 | −0.2773 | −0.6104 | −1.4653 |
| 3 | −4.1237 | −4.0514 | −3.4160 |
| 4 | 1.5528 | 1.5552 | 1.3533 |
| 5 | 0.6692 | 0.9955 | 1.8549 |
| 6 | 1.5244 | 1.5274 | 1.4008 |
| 7 | −0.0253 | 0.0211 | 0.1150 |
| 8 | 0.1696 | 0.1666 | 0.0683 |
| 9 | 0.4057 | 0.3986 | 0.4159 |
| 10 | 0.0168 | 0.0600 | 0.0580 |
| 11 | −0.0241 | −0.0670 | −0.1071 |
| 12 | 0.0087 | 0.0334 | 0.0360 |
| 13 | 0.0027 | −0.0051 | 0.0484 |
| 14 | 0.0332 | 0.0839 | 0.0266 |
| 15 | −0.4721 | −0.4638 | 1.4161 |
| 16 | −1.8565 | −1.8240 | −1.1679 |
| 17 | −0.0162 | −0.0153 | −0.0279 |
| 18 | 0.7035 | 0.6918 | 0.4194 |
| 19 | 0.1869 | 0.1836 | −0.2221 |
| 20 | 0.6905 | 0.6790 | 0.3696 |
| 21 | −0.0246 | 0.0217 | 0.1070 |
| 22 | 0.0087 | 0.0085 | −0.0214 |
| 23 | 0.0208 | 0.0205 | 0.0084 |
| 24 | 0.0118 | 0.0110 | 0.0105 |
| 25 | 0.0021 | 0.0032 | 0.0338 |
| 26 | 0.0284 | 0.0283 | 0.0063 |
| 27 | −0.0011 | −0.0015 | 0.0344 |
| 28 | 0.0033 | 0.0032 | −0.0114 |
| 29 | 0.0093 | 0.0091 | 0.0345 |
| 30 | 0.0071 | 0.0069 | 0 |
| 31 | 0.0007 | 0.0013 | 0.0047 |
| 32 | 0.0168 | 0.0166 | −0.0086 |
| 33 | 0.0006 | −0.0007 | 0.0146 |
| 34 | 0.0112 | 0.0110 | 0.0016 |
| 35 | 0.0054 | 0.0055 | 0.0021 |
| 36 | 0.0039 | 0.0031 | 0.0226 |
| 37 | −0.0002 | −0.0008 | 0.0109 |
| 38 | 0.0028 | 0.0027 | 0.0088 |
| 39 | 0.0005 | 0.0005 | 0.0013 |
| 40 | 0.0009 | 0.0009 | −0.0030 |
| 41 | 0.0005 | 0.0007 | 0.0044 |
| 42 | 0.0001 | 0.0001 | 0.0179 |
| 43 | 0.0002 | 0.0002 | 0.0117 |

Remark 5: In this paper, we investigated the parameters estimation of the unknown robot dynamics based on the NE model. The SVD-based MR algorithm has been used to remove the redundant information in the NE model, such that the efficiency and accuracy of the parameters estimation have been improved. In comparison with the estimation method in [26], the NE model used in this paper is much simpler and more suitable for the real-time estimation of a high DOF robot.

## VI. CONCLUSION

Based on a novel parameter identification scheme, this paper developed a robot controller in the presence of unknown kinematics and dynamics. The DH method was employed to build the kinematic model of a robot, whereas the recursive NE formulation was applied to build the robot dynamic model. Finite-time identifiers were developed to estimate the unknown kinematic and dynamic parameters with guaranteed finite-time convergence. An MR technique was introduced to relax the PE condition in the identification of robot dynamic parameters. Simulation and experimental results demonstrated that the proposed method could guarantee the convergence of the estimated parameters to a small neighborhood of their real values in the finite time, which verified the effectiveness of the proposed controller.

（附录略）
