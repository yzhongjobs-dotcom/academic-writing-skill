# Abstract

The ability to handle contact makes robots qualified for many complicated tasks, such as welding, hammering, and wiping. Robot cameras facilitate position planning and control without the geometric knowledge of contact surfaces since they can project contact surfaces onto a 2-dimensional image plane. However, existing hybrid vision-force control (HVFC) methods still rely on this knowledge to project the force on the constraint subspace and do not adequately leverage the redundant degrees of freedom (DoFs) for redundant robots with contact tasks. This paper proposes an enhanced HVFC solution for redundant robots equipped with an eye-to-hand camera to unify HVFC in the Cartesian space and impedance control in the joint nullspace into one closed-loop dynamics with rigorous stability guarantees. Any geometric knowledge of contact surfaces is not required by projecting the force into the redundant space of the visual task rather than the surface’s normal space. Experiments on a seven-DoF collaborative robot have verified that the proposed method is qualified for simultaneous contact tasks in the Cartesian space and compliant interaction in the joint nullspace.

# I. INTRODUCTION

Contact between robot tooltips and environments frequently occurs during complex operations, flexible object manipulation, and interactions [1]. The ability to handle robot-environment contact becomes crucial for versatile robots to assist humans with repetitive, tedious, and time-consuming tasks in factories, such as spot-welding, deburring, and assembly [2]. Hybrid position-force control has been widely studied to tackle robotic applications with surface contact, e.g., see [3]–[8], where the essential idea is to control position and force in two separative subspaces [9]. But many of the existing methods rely on the geometric knowledge of the surface [3], [4]. Although some of them get rid of this dependency [5]–[8], challenges remain with aspect to computational efficiency, rigorous stability analysis [5], the complex mechanical structure of macro-micro robots [8], and a stringent condition of persistent excitation for the accuracy estimation of the surface normal [6], [7]. Moreover, as the desired signal of the above methods is the Cartesian coordinate of the contact point, surface-based position planning requires the extra processes of offline teaching without the surface geometry, degrading their practicability for real-time operations and teleoperations.

Cameras (i.e., vision sensors) can project 3-dimensional objects onto a 2-dimensional image plane. Thereby, position planning and control can be directly operated on the image plane through image-based visual servoing without any prior geometric knowledge of the surface. Besides, cameras facilitate teleoperation, enabling robots to work in tough and dangerous environments. Therefore, hybrid vision-force control (HVFC), as a natural evolution of hybrid position-force control, has attracted much attention, where the vision feedback from a monocular camera with the eye-in-hand [10], [11] or eye-to-hand (ETH) [12]–[15] configuration can be applied to control the position on the surface for various robots, e.g., unmanned aerial manipulators [10], rigid robot manipulators [11]–[14], and soft robots [15]. Regarding the HVFC methods for rigid robot manipulators, there exist several limitations: 1) The exact surface geometric knowledge is required in [12]; 2) an approximate surface normal instead of the exact one is used in [14]; 3) the tooltip orientation or contact force is assumed to be along the surface normal, which are then used to estimate the surface normal in [11], [13]; 4) none of them fully exploit the redundant property of multi-DoF robot manipulators.

Motivated by the above investigation, this paper presents a novel HVFC framework for redundant robot manipulators with a monocular ETH camera to perform contact tasks on rigid surfaces. Specifically, two translational degrees of freedom (DoFs) of the tooltip are allocated for precise position control on contact surfaces, while an additional DoF is dedicated to force control so that it does not require any prior geometric knowledge or the extra model estimation of contact surfaces. The desired target is expressed in image coordinates, which eliminates the need for geometric knowledge in position planning. Moreover, the remaining DoFs are effectively employed for nullspace impedance control to ensure safe interactions to some extent by sufficiently exploiting the redundancy of multi-DoF robot manipulators. Hence, the proposed method unifies visual servoing, force control, and impedance control in a stable closed-loop system, which distinguishes it from existing HVFC methods. Experiments are conducted on a seven-DoF collaborative robot to validate the qualification of the proposed HVFC for contact tasks on rigid surfaces and compliant interactions in the joint nullspace.

Notation: $\mathbb{R}$, $\mathbb{R}^+$, $\mathbb{R}^n$, and $\mathbb{R}^{m\times n}$ represent the spaces of real numbers, positive real numbers, real n-vectors, and real m × n-matrices, respectively, $\mathbb{N}$ denotes the set of natural numbers, 0 denotes a zero matrix or vector, max{·} denotes the maximum operator, ∥x∥ denotes the Euclidean norm of x, diag(x_1, x_2, · · · , x_n) is a diagonal matrix with diagonal elements x_i to x_n, and rank(B) is the rank of B, where n, m ∈ $\mathbb{N}$, x ∈ $\mathbb{R}^n$, x_i ∈ $\mathbb{R}$, A_i ∈ $\mathbb{R}^{m\times n}$, and B ∈ $\mathbb{R}^{m\times n}$.

# II. CAMERA PROJECTION MODEL

Consider a redundant robotic system in Fig. 1 where an ETH camera is fixed on the world frame {B}, and a feature point Q is rigidly attached to the robot end-effector. Without loss of generality, we assume that Q is the tooltip. Then, the projection model of a pin-hole camera is built in this section.

Let $x(t)\in\mathbb{R}^3$ denote the coordinate of Q in {B}, $p(t)=[u,v,1]^T\in\mathbb{R}^3$ be its homogeneous pixel coordinate on the image plane, $u(t),v(t)\in\mathbb{R}$ be the coordinates at the u and v-axes, respectively, $K\in\mathbb{R}^{3\times3}$ be an intrinsic camera parameter, and ${}^cT_b\in\mathbb{R}^{3\times4}$ be an extrinsic camera parameter given by

$${}^cT_b=[\,{}^cR_b\;\;{}^ct_b\,]\tag{1}$$

with ${}^cR_b\in\mathbb{R}^{3\times3}$ and ${}^ct_b\in\mathbb{R}^3$ denoting the rotation matrix and the translation vector from the world frame {B} to the camera frame {C}, respectively. Then, the projection model of a pinhole camera can be represented by [16]

$$p=\frac1z(Rx+t)\tag{2}$$

in which $R:=K\,{}^cR_b\in\mathbb{R}^{3\times3}$ and $t:=K\,{}^ct_b\in\mathbb{R}^3$ are two constant parameters of the ETH camera, and $z(t)\in\mathbb{R}^+$ is the depth of Q in {C} calculated by

$$z(t)=r_3^Tx+t_3\tag{3}$$

in which $r_3^T\in\mathbb{R}^3$ is the 3rd row of R, and $t_3\in\mathbb{R}$ is the 3rd element of t. Taking the time derivation of (2) and (3), one gets the following velocity relationships:

$$\dot p(t)=\frac1zA\dot x\in\mathbb{R}^3,\tag{4}$$

$$\dot z(t)=r_3^T\dot x\in\mathbb{R}\tag{5}$$

where $A(t):=R-pr_3^T\in\mathbb{R}^{3\times3}$ is an depth-independent image Jacobian matrix .

Fig. 1. An illustration of a redundant robot with vision and force feedback, where the robot has more DoFs than tasks in the Cartesian space.

Fig. 2. A block diagram of the proposed HVFC framework. Note that this framework does not depend on any geometric knowledge of the contact surface, and the control torque τc and the hybrid control force Fc also include other items that are used for nonlinear compensation.

# III. A UNIFIED CONTROL FRAMEWORK

In the redundant robotic system shown in Fig. 1, the position x of the tooltip (i.e., Q) is observed by an ETH camera, and a force sensor mounted on the wrist is used to measure the contact force $F_e\in\mathbb{R}^3$. Fig. 2 shows the block diagram of the overall system, where impedance control is implemented in the joint nullspace to fully use robot redundancy, and an HVFC method is developed in the Cartesian space to perform surface contact tasks with 3 DoFs.

## A. Joint Nullspace Impedance Control

The dynamics of an n-DoF redundant robotic manipulator can be described by an Euler-Lagrange formulation

$$M(q)\ddot q+C(q,\dot q)\dot q+g(q)=\tau_c+\tau_e\tag{6}$$

where q(t), $\dot q(t)$ and $\ddot q(t)\in\mathbb{R}^n$ are vectors of joint positions, velocities, and accelerations, respectively, $M(q)\in\mathbb{R}^{n\times n}$ is an inertial matrix, $C(q,\dot q)\in\mathbb{R}^{n\times n}$ is a centripetal-Coriolis matrix, and $g(q),\tau_c(t),\tau_e(t)\in\mathbb{R}^n$ are vectors of gravity, control, and external torques, respectively. Note that $\tau_e$ can be measured by torque sensors or estimated as in [17]. The velocity $\dot x\in\mathbb{R}^3$ and acceleration $\ddot x\in\mathbb{R}^3$ of the feature point Q in the Cartesian space are generated by

$$\dot x=J(q)\dot q,\;\ddot x=J(q)\ddot q+\dot J(q)\dot q\tag{7}$$

where $J(q)\in\mathbb{R}^{3\times n}$ is the translational part of a robot Jacobian of Q. As only the nonsingular case is considered here, one has rank(J(q)) = 3. Let the nullspace projection matrix be $N:=I-J^NJ\in\mathbb{R}^{n\times n}$ with $J^N:=M^{-1}J^T(JM^{-1}J^T)^{-1}\in\mathbb{R}^{n\times n}$ [18]. Then, N has the following properties: 1) $JN=0$; 2) $NM^{-1}J^T=0$; 3) $NN=N$; 4) $MN=N^TM$ [19].

Applying an overall control torque

$$\tau_c=J^T(q)F_c+MN\tau_n+C(q,\dot q)\dot q+g(q)\tag{8}$$

to (6) with $F_c\in\mathbb{R}^3$ and $\tau_n\in\mathbb{R}^n$ being the input forces in the Cartesian space and joint nullspace, respectively, one gets

$$\ddot q=M^{-1}J^TF_c+N\tau_n+M^{-1}\tau_e.\tag{9}$$

Design a control torque $\tau_n$ in the joint nullspace

$$\tau_n=\ddot q_d-M_d^{-1}(B_d\dot{\tilde q}+K_d\tilde q),\tag{10}$$

where $\tilde q(t):=q_d(t)-q(t)\in\mathbb{R}^n$ is a tracking error with $q_d(t)\in\mathbb{R}^n$ being the desired joint position, and $M_d$, $B_d$, and $K_d\in\mathbb{R}^{n\times n}$ are the positive-definite desired inertia, damping, and stiffness matrices, respectively.

## B. Cartesian Space Hybrid Control

Let $\tilde p:=p-p_d\in\mathbb{R}^3$ be a pixel error and $\tilde F_e:=F_e-F_d\in\mathbb{R}^3$ be a contact force error, where $p_d\in\mathbb{R}^3$ and $F_d\in\mathbb{R}^3$ are the desired pixel position and the desired contact force, respectively. Then, the objective is expressed by

$$\tilde p\to0,\;\tilde F_e\to0.$$

First, left-multiplying both sides of (9) by J and using the property $JN=0$, one obtains

$$J\ddot q=JM^{-1}J^TF_c+JM^{-1}\tau_e.\tag{11}$$

Then, combining (11) with (7) leads to

$$\Lambda\ddot x-\Lambda\dot J(q)\dot q=F_c+\Lambda JM^{-1}\tau_e\tag{12}$$

with $\Lambda:=(JM^{-1}J^T)^{-1}\in\mathbb{R}^{3\times3}$. Before giving the hybrid control force $F_c$, we present the following property.

Property 1: Let $D:=A^T+\frac12r_3\tilde p^T\in\mathbb{R}^{3\times3}$ and $Z:=[d_1,d_2,r_3]\in\mathbb{R}^{3\times3}$ with $d_i\in\mathbb{R}^3$ being the ith column of D. If rank(R) = 3, one has rank(D) = 2 and rank(Z) = 3. Besides, denoting $\zeta^T\in\mathbb{R}^3$ as a normalized vector of the 3rd row of $Z^{-1}$, one has $\zeta^T\zeta=1$, $\zeta^TD=0$, and $D^T\zeta=0$.

Proof: 1) Using the definition of A in (4), one gets

$$D=A^T+\frac12r_3\tilde p^T=R^T-r_3p^T+\frac12r_3\tilde p^T=R^T-\frac12r_3(p+p_d)^T=\left(R^T-r_3\eta^T\right)$$

with $\eta=[\eta_1,\eta_2,\eta_3]^T:=\frac12(p+p_d)\in\mathbb{R}^3$ and $\eta_3=1$, so

$$D=[\,r_1-\eta_1r_3\;\;r_2-\eta_2r_3\;\;0\,],\quad Zn=[\,r_1-\eta_1r_3\;\;r_2-\eta_2r_3\;\;r_3\,].$$

If rank(D) < 2, there must exist two real numbers $k_1,k_2\in\mathbb{R}$ that are not all 0, such that $k_1(r_1-\eta_1r_3)+k_2(r_2-\eta_2r_3)=0$ that can be rearranged to $k_1r_1+k_2r_2+(-k_1\eta_1-k_2\eta_2)r_3=0$. As this equation collides with rank(R) = 3 even when $-k_1\eta_1-k_2\eta_2=0$, there must have rank(D) = 2. We can get rank(Z) = 3 by a similar way. Additionally, as $\zeta^T$ is the normalized vector of the 3rd row of $Z^{-1}$ and $Z^{-1}Z=I$, we have $\zeta^TZ=[0,0,\zeta^Tr_3]$, i.e., $\zeta^T(r_1-\eta_1r_3)=0$, $\zeta^T(r_2-\eta_2r_3)=0$, which implies $\zeta^TD=0$ and $D^T\zeta=0$.

The hybrid control force $F_c$ is given by

$$F_c=-\Lambda\dot J(q)\dot q-\Lambda JM^{-1}\tau_e-(K_v+\Omega(q,\dot q))\dot x-k_f\zeta\zeta^T\tilde F_e-DK_s\tilde p-\bar D^+\bar D^TK_I\dot x,\tag{13}$$

with $\bar D:=[d_1,d_2]\in\mathbb{R}^{3\times2}$ being a full-rank submatrix of D, $\bar D^+:=\bar D(\bar D^T\bar D)^{-1}\in\mathbb{R}^{3\times2}$, and $\Omega(q,\dot q):=-\Lambda JM^{-1}\dot J^T\Lambda+\Lambda JM^{-1}CM^{-1}J\Lambda\in\mathbb{R}^{3\times3}$, in which $K_s\in\mathbb{R}^{3\times3}$, $K_I\in\mathbb{R}^{3\times3}$, $K_v\in\mathbb{R}^{3\times3}$ and $k_f\in\mathbb{R}$ are positive-definite control gains, and Ω satisfies the skew-symmetry of $\dot\Lambda-2\Omega$ [20]. Then, substituting (13) into (12) leads to the following closed-loop dynamics in the Cartesian space

$$\Lambda\ddot x+(K_v+\bar D^+\bar D^TK_I+\Omega)\dot x=-k_f\zeta\zeta^T\tilde F_e-DK_s\tilde p.\tag{14}$$

Note that the 3rd column of D is 0, and one has $\zeta^T\bar D=0$ and $\bar D^T\bar D^+\bar D^T=\bar D^T$ from Property 1.

## C. Theoretical Results With Stability Analysis

The following theorem concludes the theoretical results of the proposed HVFC method.

Theorem 1: Consider a redundant robotic system (6) driven by the control law composed of (8), (10) and (13). The closed-loop dynamics has global stability in the sense that:

1) The robot manipulator has a compliance behavior in the nullspace (i.e., the projection space of N);

2) The projected contact force error $\zeta^T\tilde F_e$ exponentially converges to 0;

3) The pixel error $\tilde p$ asymptotically converges to 0 such that the tooltip (i.e. the feature point Q) reaches the desired contact point on the surface.

Proof: 1) Left-multiplying both sides of (9) by N and using the property $NM^{-1}J^T=0$, one obtains the closed-loop dynamics in the nullspace as follows:

$$N(\ddot q-\tau_n-M^{-1}\tau_e)=0.\tag{15}$$

Substituting (10) into (15) yields

$$N\left(\ddot{\tilde q}+M_d^{-1}(B_d\dot{\tilde q}+K_d\tilde q)-M^{-1}\tau_e\right)=0\tag{16}$$

which shows the compliance feature in the nullspace. Particularly, if the desired inertia is chosen to be the same as the robot inertia, i.e., $M_d=M$, one has

$$NM^{-1}(M\ddot{\tilde q}+(B_d\dot{\tilde q}+K_d\tilde q)-\tau_e)=0.$$

As $MN=N^TM$, the above equation can be rewritten to

$$N^T(M\ddot{\tilde q}+B_d\dot{\tilde q}+K_d\tilde q-\tau_e)=0.\tag{17}$$

Thus, the robot has a compliance behavior as $M\ddot{\tilde q}+B_d\dot{\tilde q}+K_d\tilde q-\tau_e=0$ with the user-specified desired damping $B_d$ and desired stiffness $K_d$ in nullspace.

2) Left-multiplying both sides of (14) by $\zeta^T$ and using the properties $\zeta^T\zeta=1$, $\zeta^TD=0$ and $\zeta^T\bar D=\bar0$ yields

$$\zeta^T\left(\Lambda\ddot x+(K_v+\Omega)\dot x+k_f\tilde F_e\right)=0.\tag{18}$$

Hence, one obtains the subspace closed-loop dynamics

$$\Lambda\ddot x+(K_v+\Omega)\dot x=-k_f\tilde F_e.\tag{19}$$

The contact model of a rigid surface can be expressed by

$$F_e(t)=K_o(x(t)-x_o)$$

where $K_o\in\mathbb{R}^{3\times3}$ is a positive-definite stiffness matrix, and $x_o\in\mathbb{R}^3$ is a constant equilibrium position of the contact point. Thus, for a constant $F_d$, one has $\dot{\tilde F}_e(t)=\dot F_e(t)=K_o\dot x$. Select a Lyapunov candidate function

$$V_f=\dot x^T\Lambda\dot x+k_f\tilde F_e^TK_o^{-1}\tilde F_e.$$

Taking the time derivation of $V_f$ leads to

$$\dot V_f=2\dot x^T\Lambda\ddot x+\dot x^T\dot\Lambda\dot x+2k_f\tilde F_e^TK_o^{-1}\dot{\tilde F}_e.$$

Applying the above equation, (19) and the skew-symmetry of $\dot\Lambda-2\Omega$, one gets $\dot V_f=-2\dot x^TK_v\dot x\le0$. From the Invariant Set Theorem [21], $\dot x$ eventually reaches an invariant set $\mathcal M_1:=\{\dot x|\dot V_f\equiv0\}$ with $\dot x\equiv0$, which implies by (19) that $\ddot x\equiv0$ and $\tilde F_e\equiv0$ in the projection space of $\zeta^T$. Therefore, one obtains the convergence of $\zeta^T\tilde F_e\to0$ exponentially.

3) Left-multiplying (14) by $\bar D^T$ and applying the properties $\bar D^T\zeta=0$ and $\bar D^T\bar D^+\bar D^T=\bar D^T$ yields

$$\bar D^T(\Lambda\ddot x+(K_v+K_I+\Omega)\dot x+DK_s\tilde p)=0.$$

Thus, one gets another subspace closed-loop dynamics

$$\Lambda\ddot x+(K_v+K_I+\Omega)\dot x=-DK_s\tilde p.\tag{20}$$

Select a Lyapunov candidate function

$$V=\frac12\dot x^T\Lambda\dot x+\frac12z\tilde p^TK_s\tilde p.$$

Calculating $\dot V$ and using $\dot\Lambda-2\Omega=0$ yield

$$\dot V=\dot x^T\Lambda\ddot x+\frac12\dot x^T\dot\Lambda\dot x+z\tilde p^TK_s\dot{\tilde p}+\frac12\dot z\tilde p^TK_s\tilde p=z\tilde p^TK_s\dot{\tilde p}+\frac12\dot z\tilde p^TK_s\tilde p-\dot x^T(K_v+K_I)\dot x-\dot x^TDK_s\tilde p.$$

Applying (4) and (5) results in

$$z\tilde p^TK_s\dot{\tilde p}+\frac12\dot z\tilde p^TK_s\tilde p=\dot x^TA^TK_s\tilde p+\frac12\dot x^Tr_3\tilde p^TK_s\tilde p=\dot x^T(A^T+\frac12r_3\tilde p)K_s\tilde p=\dot x^TDK_s\tilde p.$$

Combining the above two results leads to

$$\dot V=-\dot x^T(K_v+K_I)\dot x\le0.$$

Therefore, $\dot x$ ultimately converges to a set $\mathcal M_2:=\{\dot x|\dot V\equiv0\}$ with $\dot x\equiv0$ from the Invariant Set Theorem [21], which in turn implies $DK_s\tilde p=0$ from (14). As rank(R) = 3, one has rank(D) = rank($\bar D$) = 2 from Property 1. Hence, one gets $\tilde p=0$, as rank($K_s$) = 3 and the available dimension of $\tilde p$ is 2 excluding the 3rd element with a constant value of 0.

Remark 1: In the hybrid control force $F_c$ (13), $K_s$ and $k_f$ are the gains of the pixel error $\tilde p$ and the projected force error $\zeta^T\tilde F_e$, respectively. The dynamics in (19) and (20) indicate that $K_v$ is the damping for both vision and force control, while $K_I$ is only used to adjust the damping for vision control.

Remark 2: If $F_d=f_dF_e/\|F_e\|$ with $f_d\in\mathbb{R}^+$ being the desired value along the contact force $F_e$ and $\zeta^T\tilde F_e=0$, one has $(f-f_d)\zeta^TF_e/\|F_e\|=0$, which implies $f-f_d=0$ when $F_e$ is not in the direction of ζ. Since the normal of a friction-free surface can be denoted by $n=F_e/\|F_e\|$, the proposed HVFC method can control the contact force $F_e$ along the surface normal by setting $F_d=f_dF_e/\|F_e\|$.

# IV. EXPERIMENTAL VALIDATION

This section verifies the proposed approach on a seven-DoF redundant collaborative robot named Franka Emika Panda. The experimental setup is shown in Fig. 3, where an ATI Gamma force/torque sensor is installed on the robot end-effector to measure the contact force $F_e$, torque sensors in each actuator are used to measure the external torque $\tau_e$, a gripper is mounted on the F/T sensor, a red rectangle marker acting as a feature point Q is attached to its tip, and a monocular ETH camera named RealSense D435i (from Intel Inc.) with 30 frames per second is fixed towards the robot to guarantee that Q is in the view of the camera. The control law (8) with (10) and (13) is implemented on a personal computer with the Robot Operating System and the Ubuntu System. The image feature is extracted by color and shape using OpenCV.

Fig. 3. An experimental setup, where a red rectangle marker is used for position control, and P denotes a contact point on the surface.

The initial joint configuration is $q(0)=[105,35,-95,-130,80,140,10]^T$ degrees. Unless otherwise specified, the control parameters in (13) are set as $K_s=0.00012I$, $K_v=10I$, $K_I=34I$, and $k_f=1$. The desired impedance parameters in (8) are set as $M_d=M$, $B_d$ = diag(8, 8, 8, 8, 8, 5, 5) and $K_d$ = diag(4, 4, 4, 4, 2, 2, 2). Two experimental cases are considered to validate hybrid control and nullspace compliance, respectively, where in Case 1, the proposed HVFC is compared to a parallel vision-force control (PVFC) method with a parallel scheme in [9] and the control law (8) with (10) and

$$F_c=-\Lambda\dot J(q)\dot q-\Lambda JM^{-1}\tau_e-(K_v+\Omega(q,\dot q))\dot x-k_f\tilde F_e-DK_s\tilde p+\bar D^+\bar D^TK_I\dot x.$$

The proposed HVFC has a framework that can decouple the force and vision subspaces, while the PVFC does not control the force in the orthogonal subspace of the vision task space. The parameters of the two controllers are set the same for fair comparisons. Unlike the HVFC, the force control of the PVFC is not achieved in the individual projection space.

**Case 1**: A slow tracking task is designed as a repeating polishing or wiping task on a planar surface with an unknown slope (i.e., the unknown surface normal). The desired trajectory $p_d:=[u_d,v_d,1]^T$ is an ellipse that can be expressed by

$$a=(p_1-p_2)/2,\;b=(p_1+p_2)/2,$$

$$u=b_1+a_1\cos(0.5t)+\frac{50a_2}{\|a\|}\sin(0.5t),\quad v=b_2+a_2\cos(0.5t)-\frac{50a_1}{\|a\|}\sin(0.5t)$$

with $a_i$ and $b_i$ being the ith element of a and b, respectively, where $p_1$ and $p_2$ are two-pixel positions that are manually selected on the image plane. The desired contact force is set to $F_d=8\frac{F_e}{\|F_e\|}$ N. Although high-accuracy tracking is not shown e∥ by both methods as they are designed for position regulation, the path of the tooltip Q by the proposed HVFC is much closer to the desired path $p_d$ [see Fig. 4(a)], despite of their similar force control performance with a maximum error of 1.5 N between the norms $\|F_e\|$ and $\|F_d\|$ [see Fig. 4(b)].

Fig. 4. Experimental results of Case 1. (a) The pixel path p of the tooltip Q on the image plane. (b) The norm of the contact force $F_e$. Note that we set the desired force $F_d=f_d\frac{F_e}{\|F_e\|}$ ($f_d=8$) as discussed in Remark 2.

［图中可读：(b) 时间 960–980 s，灰带为 ‖F_d‖ ± 1.5（6.5–9.5）；HVFC 与 PVFC 都在 8 附近作约 ±1 的缓慢起伏，HVFC 在约 972.3 s 的尖峰接近 10，略出灰带。］

**Case 2**: An experiment is designed to show the nullspace compliance of the robot. As the planar surface has a normal close to the z-axis of the world frame {B} in this experiment, only the contact force $F_z$ along z−axis is considered with its desired value $F_{zd}$ = 8 N. The desired pixel position $p_d$ is manually selected to match the pixel position of P. A human operator exerts an interaction tore $\tau_h\in\mathbb{R}^7$ (calculated by $\tau_h=\tau_e-J^TF_e$) on the robot by pulling and dragging the 5th link [see Fig. 5(a)]. Experimental results show that the joint position q varies with $\tau_h$, resulting in a mild interaction torque with $\|\tau_h\|$ < 8 N/m [see Fig. 5(b)-(c)]. Note that q would not recover after $\tau_h=0$ due to the small stiffness $K_d$ and friction. On the other hand, the pixel positions u and v of Q deviate from their desired values $u_d$ and $v_d$ within 5 pixels, respectively, and the contact force $F_z$ deviates from its desired value $F_{dz}$ within 2 N [see Figs. (c)-(f)], which indicates that the nullspace compliant interaction has tiny influences on the contact task in the Cartesian space.

Fig. 5. Experimental results of Case 2. (a) Snapshots of the robot configurations before, during, and after interaction with the human operator. (b) The joint position q. (c) The interaction torque $\tau_h$. (d) The contact force $F_z$ at the z-axis. (e) The pixel position u at the u-axis. (f) The pixel position v at the v-axis.

［图中可读：时间 1333–1342 s；(c) ‖τ_h‖ 峰值约 7.3，约 1338 s 降到约 1，末尾停在约 2.8；(d) F_zd = 8 N，灰带 F_zd ± 2，约 1340 s 的尖峰约 10.2，略出灰带；(e) u_d ≈ 218，u 在约 217.5–220.5；(f) v_d = 340，v 在约 335–342.5。］

# V. CONCLUSION

This paper has proposed a unified framework of HVFC and nullspace compliance for redundant robots with contact tasks, where vision feedback from an ETH monocular camera is applied for position control on contact surfaces, and force feedback from a force sensor is utilized for direct contact force control. The proposed method achieves position and force control on the surface without prior geometric knowledge and impedance control in the joint nullspace, which prevents harmful contact forces. Experiments on a seven-DoF redundant robot have validated the above distinctive features. Future work would focus on improving tracking performance and compliant visual control in contact tasks.
