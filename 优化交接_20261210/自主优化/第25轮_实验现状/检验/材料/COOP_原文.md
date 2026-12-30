# V. SIMULATION STUDIES

In this section, to illustrate the efficacy of the proposed adaptive control method, two sets of simulation studies are conducted, the results are compared, and the model of planar two-link manipulators are employed in this paper, as shown in Fig. 5. The manipulators with the force sensor on the end effector cooperate to move an object along a predefined desired trajectory.

[Fig. 5: Illustration of a planar two-link manipulator.]

## A. Robot Manipulator Model

Consider two homogeneous manipulators with two revolute joints [Ref-50]. These manipulators with the force sensor mounted on the end effectors share the same parameters as listed in Table I, where $m_i$, $l_i$, and $I_i$, $i = 1, 2$ are the mass, length, and inertia of the $i$th link, respectively.

**TABLE I. Parameters of the Manipulator**

| Parameters | Description | Values |
|---|---|---|
| $m_{i1}$ | Mass of link 1 | 2.00 kg |
| $m_{i2}$ | Mass of link 2 | 0.85 kg |
| $l_{i1}$ | Length of link 1 | 0.30 m |
| $l_{i2}$ | Length of link 2 | 0.30 m |
| $I_{i1}$ | Inertia of link 1 | 0.045 kg·m² |
| $I_{i2}$ | Inertia of link 2 | 0.019 kg·m² |

The carried object is chosen as a cube with its length $l_o = 0.1$ m, mass $m_o = 0.1$ kg, and inertia $I_o = 0.1$ kg· m². The desired trajectory of the mass center of the object $x_{do}$ is

$$x_{do} = \begin{bmatrix} x_{d1} \\ x_{d2} \\ \theta \end{bmatrix} = \begin{bmatrix} 0.2 * \cos(0.1t) \\ 0.2 * \sin(0.1t) \\ 0 \end{bmatrix}$$

which is a circle with the center at $[0, 0]^T$ and radius being 0.1 m and there is no rotation during the translation of the object. $x_{d1}$ and $x_{d2}$ are the $x$-coordinate and $y$-coordinate of the object, respectively, and $\theta$ is the orientation of the object. The parameters of dynamics for the object are given as

$$M_o = \begin{bmatrix} 1&0&0 \\ 0&1&0 \\ 0&0&1 \end{bmatrix},\quad C_o = \begin{bmatrix} 1&0&0 \\ 0&1&0 \\ 0&0&1 \end{bmatrix},\quad G_o = \begin{bmatrix} 0 \\ -9.8 \\ 0 \end{bmatrix}.$$

Denote $q_1$ and $q_2$ as the first and the second joint angles of the first manipulator, respectively. The position of the end effector of the first manipulator in the Cartesian space are $x_1$ and $x_2$, respectively. Correspondingly, $q_3$, $q_4$, $x_3$, and $x_4$ are joint angles and positions of the end effector for the second manipulator. Therefore, we have the following kinematic relationship:

$$\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} l_1\cos q_1 + l_2\cos(q_1+q_2) \\ l_1\sin q_1 + l_2\sin(q_1+q_2) \end{bmatrix} + \begin{bmatrix} b_1 \\ 0 \end{bmatrix}$$

$$\begin{bmatrix} x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} l_1\cos q_3 + l_2\cos(q_3+q_4) \\ l_1\sin q_3 + l_2\sin(q_3+q_4) \end{bmatrix} + \begin{bmatrix} b_2 \\ 0 \end{bmatrix}$$

where $[b_1, 0]^T$ and $[b_2, 0]^T$ are the position of the bases of two manipulators. Therefore, the Jacobian matrix between the joint space of the manipulator and the corresponding Cartesian space is

$$J_{e,1}(q) = \begin{bmatrix} -l_1\sin q_1 - l_2\sin(q_1+q_2) & -l_2\sin(q_1+q_2) \\ l_1\cos q_1 + l_2\cos(q_1+q_2) & l_2\cos(q_1+q_2) \end{bmatrix}$$

$$J_{e,2}(q) = \begin{bmatrix} -l_1\sin q_3 - l_2\sin(q_3+q_4) & -l_2\sin(q_3+q_4) \\ l_1\cos q_3 + l_2\cos(q_3+q_4) & l_2\cos(q_3+q_4) \end{bmatrix}.$$

The Jacobian matrix between the end effectors and the object $J_o$ is

$$J_1(x_o) = \begin{bmatrix} 1 & 0 & \dfrac{l_o}{2}\sin\theta \\ 0 & 1 & -\dfrac{l_o}{2}\cos\theta \end{bmatrix}$$

$$J_2(x_o) = \begin{bmatrix} 1 & 0 & -\dfrac{l_o}{2}\sin\theta \\ 0 & 1 & \dfrac{l_o}{2}\cos\theta \end{bmatrix}.$$

The dynamic parameters of the $i$th ($i$ = 1 and 2) manipulator are

$$M_{e,i} = \begin{bmatrix} D_{i11} & D_{i12} \\ D_{i21} & D_{i22} \end{bmatrix},\quad C_{e,i} = \begin{bmatrix} C_{i11} & C_{i12} \\ C_{i21} & C_{i22} \end{bmatrix},$$

$$G_{e,i} = \begin{bmatrix} G_{i1}^T & G_{i2}^T \end{bmatrix}^T$$

where

$$\begin{aligned}
D_{i11} &= p_{i1} + 2p_{i2}\cos(q_{i2}); \quad D_{i12} = p_{i3} + p_{i2}\cos(q_{i2}); \\
D_{i21} &= p_{i3} + p_{i2}\cos(q_{i2}); \quad D_{i22} = p_{i3}; \\
C_{i11} &= -p_{i2}\sin(q_{i2})\dot{q}_{i2}; \quad C_{i12} = -p_{i2}\sin(q_{i2})\dot{q}_{i2}; \\
C_{i21} &= p_{i2}\sin(q_{i2})(\dot{q}_{i1} + \dot{q}_{i2}); \quad C_{i22} = 0; \\
G_{i1} &= (m_{i1}l_{c2} + m_{i2}l_{i1})g\cos(q_{i1}) + m_{i2}l_{c2}g\cos(q_{i1} + q_{i2}); \\
G_{i2} &= m_{i2}l_{c2}g\cos(q_{i1} + q_{i2}); \\
p_{i1} &= m_{i1}l_{c1}^2 + m_{i2}(l_{i1}^2 + l_{c2}^2) + I_{i1} + I_{i2}; \\
p_{i2} &= m_{i2}l_{i1}l_{c2}; \quad p_{i3} = m_{i2}l_{c2}^2 + I_{i2}
\end{aligned}$$

where $l_{c1}$ and $l_{c2}$ are the centers of the first and the second links of the manipulator, respectively. Here, $q_{11}$, $q_{12}$, $q_{21}$, and $q_{22}$ stand for $q_1$, $q_2$, $q_3$, and $q_4$, respectively.

## B. Experimental Results

### 1) Proportional Derivative (PD) Control:

A conventional PD controller is designed as $\tau_{PD} = K_P z_1 + K_D z_2$, where the position error $z_1 = x_1 - x_d$ and velocity error $z_2 = \dot{z}_1 = x_2 - \dot{x}_d$, and $K_P$ and $K_D$ are the positive gain matrices. In this simulation study, the parameters are selected as $K_P = [5000, 5000, 1000]^T$ and $K_D = [450, 450, 350]^T$. The start position of the carried object is $[0.196, 0]$. The environmental disturbance is chosen as $F_d = [0.02 * \sin(t), 0.02 * \cos(t), 0]$. The total simulation duration is 90 s, and the sample time is 0.03 s. The simulation results of the PD control are shown in Figs. 6–10. Figs. 6 and 7 show the tracking performance of the PD controller, and we can find that the tracking errors change with respect to the time with a relative high vibration, as shown in Figs. 8 and 9. In Fig. 10, we can also find that the control force is not stable and the amplitude is large.

[Fig. 6: Trajectory of the mass center of the object in the $xy$ plane (PD control).]

[Fig. 7: Trajectories of the mass center of the object (PD control).]

[Fig. 8: Position tracking error of the object $z_1$ (PD control).]

[Fig. 9: Tracking error $z_2$ (PD control).]

[Fig. 10: Control torque exerted on the object (PD control).]

### 2) ANN Control:

For NN, the number of NN nodes are chosen as $2^{12}$, the center of NN nodes is evenly distributed in $[-1, 1]$, and the variance is 50. The NN weights are all initialized as zeros, and the gain of the NN adaptive law are chosen as $\Theta_1 = 120$, $\Theta_2 = 150$, $\Theta_3 = 120$, and $\sigma_1 = \sigma_2 = \sigma_3 = 0.001$. The designed parameters of the controller are selected as $K_1 = \mathrm{diag}(15, 20, 15)$, $K_2 = \mathrm{diag}(11, 15, 10)$, and $K_r = \mathrm{diag}(0.01, 0.01, 0.01)$. The predefined bound of the position of the end effector are $k_{c1} = k_{c2} = k_{c3} = 0.35$. The initial position of the mass center of the object is $x_o = [0.19, 0]^T$. The disturbance and the simulation time are the same as the case for the PD control.

The simulation results are shown in Figs. 11–16. Figs. 11 and 12 show the tracking trajectories of the NN control. In the proposed iBLF function-based control method, positive constant $k_{ci}$ stands for the output constraints. In our simulation, we set $k_{c1} = k_{c2} = k_{c3} = 0.35$. As shown in Fig. 12, the tracking trajectories remain in the predefined bound (green lines) during the whole simulation process, which validate the effectiveness of output constraints functionality of the proposed control scheme. From Figs. 13 and 14, the tracking errors converge to a small neighborhood of zero quickly within 2 s, that is, due to the learning process of NNs. In Fig. 15, we can find that the control torque is stable at a relative low level when the NN weight matrix reaches the optimal value. As depicted in Fig. 16, it takes less than 2 s for the estimated NN weight matrices to rapidly converge to stable values. In general, the NN control can make the controller more stable and efficient compared with the PD control. These results verify the efficacy of the proposed method for the position tracking of the object carried by multiple robot manipulators.

[Fig. 11: Trajectory of the mass center of the object in the $xy$ plane (NN control).]

[Fig. 12: Trajectories of the mass center of the object (NN control).]

[Fig. 13: Position tracking error of the object $z_1$ (NN control).]

[Fig. 14: Tracking error $z_2$ (NN control).]

[Fig. 15: Control torque exerted on the object (NN control).]

[Fig. 16: Norms of the estimated NN weights (NN control).]
