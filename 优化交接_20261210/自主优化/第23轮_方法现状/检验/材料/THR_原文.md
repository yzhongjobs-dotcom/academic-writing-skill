# II. FORCE BALANCING MODEL

## A. Framework of the Force Balancing Model

*Assumption 1:* The legs have zero mass, and the robot's CoM is at the plane's center point, consisting of six hip joints.

*Assumption 2:* The shape of the leg is a semicircle, and its deformation is ignored.

*Assumption 3:* Friction coefficients between legs and terrain are constant and identical.

*Assumption 4:* The drive motors of the six legs are identical.

Since the total mass of the six legs accounts for about 3% of the robot's mass, its influence on the robot's dynamics is negligible. In addition, the C-shaped legs are made of hard steel. Their shape deformations are extremely tiny while impacting terrains. Thus, we ignore the legs' deformations. The unmodeled dynamics caused by ignoring the legs' masses can make the established force balancing model unable to accurately reflect the robot's motion. Therefore, it cannot yield the accurate maximum and minimum thruster forces, and the accuracy of stability judgement can be reduced. However, the unmodeled dynamics caused by ignoring legs' masses are relatively small, and their adverse effects can be ignored.

According to whether touching the rough terrain, the six legs can be divided into two categories: supporting legs and swing legs. Fig. 3 shows the diagram of $i$th supporting leg that touches rough terrain. $O_0x_0y_0z_0$ and $Oxyz$ are earth-fixed and body-fixed frames. $A_i$ and $B_i$ represent the front and end points of the robot body and $i$th supporting leg, $C_i$ and $D_i$ represent the hip joint point and touchdown point, $r$ is the radius of the leg, $q_i$ represents the rotation angle, where $q_i = \angle F_iC_iT_i$ and the segment $C_iT_i$ is perpendicular to $C_iB_i$. $\gamma_i = 2\angle B_iC_iD_i$ is the support angle of the leg. $\theta$ is the robot's pitch angle. $f_i^x$, $f_i^y$, and $f_i^z$ are forward, vertical, and lateral touching forces.

[Fig. 3: Diagram of $i$th supporting leg that touches rough terrain.]

Using momentum and angular momentum conservation laws, we obtain the framework as

$$\begin{cases} \dot{Q} + w \times Q = F_B + F_G + F_b^f + F_l^f + F_T + A_f f \\ \dot{L} + w \times L + v \times Q = M_{BG} + M_b^f + M_l^f + M_T + A_m f \end{cases} \tag{1}$$

$$\|B_t f_i\| \le u^\top(\mu) f_i \le \Gamma_i, \quad i = 1, \ldots, N_s \tag{2}$$

where $Q = m(v + w \times r_c) \in \mathbb{R}^3$ is the momentum of the robot; $L = J_0 w + m r_c \times v \in \mathbb{R}^3$ is the angular momentum of the robot; $v \in \mathbb{R}^3$ and $w \in \mathbb{R}^3$ are velocity and angular velocity of the robot buoyant center; $m \in \mathbb{R}$ is the mass of the robot, $J_0 \in \mathbb{R}^{3\times3}$ is the inertial matrix of the robot; $r_c \in \mathbb{R}^3$ is the position vector from the buoyant center to CoM; $F_B \in \mathbb{R}^3$ and $F_G \in \mathbb{R}^3$ are the buoyancy and gravity vectors; $M_{BG} \in \mathbb{R}^3$ is the moment caused by buoyancy and gravity; $F_b^f \in \mathbb{R}^3$ and $M_b^f \in \mathbb{R}^3$ are the fluid force and fluid moment applied to robot body; $F_l^f \in \mathbb{R}^3$ and $M_l^f \in \mathbb{R}^3$ are the fluid force and fluid moment applied to C-shaped legs; $F_T \in \mathbb{R}^3$ and $M_T \in \mathbb{R}^3$ are the force and moment caused by eight thruster forces; $f = [f_1^\top, \ldots, f_i^\top, \ldots, f_{N_s}^\top]^\top \in \mathbb{R}^{3N_s}$ is the set of contact forces of $N_s$ supporting legs; $f_i = [f_i^x, f_i^y, f_i^z]^\top \in \mathbb{R}^3$ is the contact force of $i$th supporting leg; $A_f \in \mathbb{R}^{3\times3N_s}$ and $A_m \in \mathbb{R}^{3\times3N_s}$ are the contact matrices that sum all contact forces and contact moments; $B_t = \mathrm{diag}(1, 0, 1) \in \mathbb{R}^{3\times3}$ is the friction cone matrix, $\mathrm{diag}(\cdot)$ is a function to describe the diagonal matrix; $u = [0, \mu, 0]^\top \in \mathbb{R}^3$ is the matrix representing the contact normals and the friction coefficient $\mu$; $\|\cdot\|$ is the Euclidian norm; $\Gamma_i$ is a positive constant, which is related to the torque limit of $i$th supporting leg's hip joint.

Next, we need to further model, as follows:

1) the forces, such as $F_T$, $M_T$, $F_B$, $F_G$, and $M_{BG}$, caused by thrusters, buoyancy, and gravity;
2) the fluid forces, such as $F_b^f$, $M_b^f$, $F_l^f$, and $M_l^f$, related to the robot motion states;
3) the contact matrices $A_f$ and $A_m$ that are associated with robot's touching state and terrain's outline;
4) the positive constant $\Gamma_i$ related to $i$th hip joint's torque limit.

*Remark 1:* The established model in (1) shows that only one touching point is required for each support leg. To ensure this, the curvature radius of the terrain near the touching point should be larger than the leg's radius. In addition, the terrain cannot be sticky because the established model is based on nonnegative vertical contact forces. Once it is sticky, the vertical contact force $f_i^y$ can be less than zero, and the friction constraint in (2) cannot be satisfied.

## B. Thruster Forces, Gravity, and Buoyancy

According to the thruster placement in Fig. 4, we obtain the force $F_T$ and moment $M_T$ caused by eight thrusters as

[Fig. 4: Placement of thrusters and legs [Ref-5].]

$$\left[F_T^\top, M_T^\top\right]^\top = C_t \cdot T \tag{3}$$

where $F_T = [F_{Tx}, F_{Ty}, F_{Tz}]^\top$, $M_T = [M_{Tx}, M_{Ty}, M_{Tz}]^\top$, $T = [T_1, \ldots, T_8]^\top \in \mathbb{R}^8$ is the thruster force vector, $C_t \in \mathbb{R}^{6\times8}$ is the force allocation matrix [Ref-4] and it is defined as

$$\begin{bmatrix} 0 & 0 & 0 & 0 & \frac{\sqrt2}{2} & \frac{\sqrt2}{2} & \frac{\sqrt2}{2} & \frac{\sqrt2}{2} \\ 1 & 1 & 1 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & \frac{\sqrt2}{2} & -\frac{\sqrt2}{2} & \frac{\sqrt2}{2} & -\frac{\sqrt2}{2} \\ \frac{l_1}{2} & -\frac{l_1}{2} & -\frac{l_1}{2} & \frac{l_1}{2} & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & -\frac{\sqrt2 l_{34}}{4} & \frac{\sqrt2 l_{34}}{4} & \frac{\sqrt2 l_{34}}{4} & -\frac{\sqrt2 l_{34}}{4} \\ \frac{l_2}{2} & \frac{l_2}{2} & -\frac{l_2}{2} & -\frac{l_2}{2} & 0 & 0 & 0 & 0 \end{bmatrix}$$

where $l_1$, $l_2$, and $l_3$ are three geometrical distances between thrusters, which are shown in Fig. 4, and $l_{34} = l_3 + l_4$.

The robot body's gravity and buoyancy in the body-fixed frame can be expressed as

$$F_B = \begin{bmatrix} B\sin\theta \\ B\cos\theta\cos\phi \\ -B\cos\theta\sin\phi \end{bmatrix}, \; F_G = \begin{bmatrix} -G\sin\theta \\ -G\cos\theta\cos\phi \\ G\cos\theta\sin\phi \end{bmatrix} \tag{4}$$

where $\phi$ is the robot' roll angle.

We can deduce the moment vector caused by buoyancy and gravity in the body-fixed frame as

$$M_{BG} = r_c \times F_G \tag{5}$$

## C. Fluid Forces Applied to Robot Body and Legs

The fluid forces applied to the robot body are described as

$$\begin{cases} F_b^f = -\mathrm{diag}(\lambda_1, \lambda_2, \lambda_3)\dot{v} - \mathrm{diag}(c_x, c_y, c_z)v \\ M_b^f = -\mathrm{diag}(\lambda_4, \lambda_5, \lambda_6)\dot{w} - \mathrm{diag}(m_x, m_y, m_z)w \end{cases} \tag{6}$$

where $\lambda_1$, $\lambda_2$, and $\lambda_3$ are added masses along the robot body's longitudinal, vertical, and lateral directions, $\lambda_4$, $\lambda_5$, and $\lambda_6$ are added moments of inertia along the three directions. $c_x$, $c_y$, $c_z$ and $m_x$, $m_y$, $m_z$ are two groups of hydrodynamic parameters linearly related to water drags and moments of resistance.

*Remark 2:* Because our robot's cruising speed is lower than that of torpedo-like underwater robots, we believe that the first-order fluid force accounts for most of the hydrodynamics and then ignores the second or higher order fluid force. In addition, these hydrodynamic parameters such as $\lambda_1, \ldots, \lambda_6$, $c_x$, $c_y$, $c_z$, $m_x$, $m_y$, and $m_z$ are identified from experimental data by multiple pool cruising tests. In addition, the value of the angular acceleration $\dot{w}$ cannot be measured directly by sensors. Here, we use the value of the robot's current and previous angular velocities and the difference method to obtain the value of $\dot{w}$.

Before deducing the fluid forces applied to the legs, we need to know the velocities of the legs. In addition, we need to lump all fluid forces into the buoyancy centre. Here, we split the deducing process into three steps: deduce the legs' velocities, deduce the fluid forces, and lump the forces into the buoyancy centre.

*Step 1:* Deduce the legs' velocities. Based on the placement of the hip joints in Fig. 4 and the velocity $v$ and angular velocity $w$ in the buoyant centre, we can deduce the velocity of $k$th hip joint as

$$v_k^h = v + w \times r_k^h, \; k = 1, \ldots, 6 \tag{7}$$

where $r_1^h = [d_2, 0, -d_1]^\top$, $r_2^h = [d_2, 0, d_1]^\top$, $r_3^h = [0, 0, -d_1]^\top$, $r_4^h = [0, 0, d_1]^\top$, $r_5^h = [-d_2, 0, -d_1]^\top$, and $r_6^h = [-d_2, 0, d_1]^\top$, $d_1$ and $d_2$ are two kinds of distances between hip joints and are shown in Fig. 4.

As shown in Fig. 5, we provide the diagram of a short arc and its velocity $v_i^\alpha$ in $k$th leg. Based on the geometrical relationship, we obtain the velocity $v_k^\alpha$ as

[Fig. 5: Velocity of one short arc that belongs to $k$th leg.]

$$v_k^\alpha = v_k^h + [0, 0, -\dot{q}_k]^\top \times r_k^\alpha \tag{8}$$

where $r_k^\alpha = [2r\cos\alpha_k \cdot \cos(\theta + q_k + \alpha_k - \frac{\pi}{2}), -2r\cos\alpha_k \cdot \sin(\theta + q_k + \alpha_k - \frac{\pi}{2}), 0]^\top$, $\alpha_k = \angle B_kC_kE_k$.

*Step 2:* Deduce fluid forces. The fluid force applied to the short acr can be described as

$$dF_k^\alpha = \mathrm{diag}(-\mu_l, -\mu_l, 0)v_k^\alpha \cdot d\alpha_k \tag{9}$$

where $\mu_l$ is the hydrodynamic coefficient related to the water density and C-shaped leg's width. Note that we ignore the fluid force along the leg's lateral direction because the C-shaped leg's width is much larger than its thickness.

The moment on the $k$th hip joint caused by $dF_k^\alpha$ can be deduced as

$$dM_k^\alpha = r_k^\alpha \times dF_k^\alpha. \tag{10}$$

Integrating both sides of (9) and (10), we can deduce the fluid force and moment applied to the $i$th hip joint as

$$\begin{cases} F_k^\alpha = \int_0^{\frac{\pi}{2}} \mathrm{diag}(-\mu_l, -\mu_l, 0)v_k^\alpha \cdot d\alpha_k \\ M_k^\alpha = \int_0^{\frac{\pi}{2}} r_k^\alpha \times \mathrm{diag}(-\mu_l, -\mu_l, 0)v_k^\alpha \cdot d\alpha_k. \end{cases} \tag{11}$$

*Step 3:* Lump the forces into the buoyancy center. Lumping the forces on six hip joints, we can deduce the force and moment applied to the buoyancy center as

$$F_l^f = \sum_{i=1}^{6} F_k^\alpha, \; M_l^f = \sum_{i=1}^{6} (M_k^\alpha + r_k^h \times F_k^\alpha). \tag{12}$$

## D. Contact Matrices and Torque Limit

Fig. 6 shows the contact force $f_i = [f_i^x, f_i^y, f_i^z]^\top$ of $i$th supporting leg, where $i = 1, 2, \ldots, N_s$, $f_i^y$ and $f_i^x$ are parallel and perpendicular to the line segment $D_iE_i$, respectively, $f_i^z$ is parallel to the axis $Oz$ of the body-fixed frame, $C_i$ and $D_i$ are points of $i$th hip joint and touching with the rough terrain, and $E_i$ is the point that $D_i$ projects to the robot body along the direction of $f_i^y$.

[Fig. 6: Contact force of the $k$th supporting leg.]

Since $\angle A_iC_iB_i = \theta + q_i - \frac{\pi}{2}$, we can derive the position vector from $C_i$ to $D_i$ as $r_i^t = [l_i^{cd}\cos\angle A_iC_iD_i, -l_i^{cd}\sin\angle A_iC_iD_i, 0]^\top$, where $l_i^{cd} = 2r\cos(\frac{\gamma_i}{2})$, $\angle A_iC_iD_i = \angle A_iC_iB_i + \frac{\gamma_i}{2} = \theta + q_i - \frac{\pi}{2} + \frac{\gamma_i}{2}$.

Then, we derive the contact matrices $A_f$ and $A_m$ as

$$\begin{cases} A_f = \mathrm{diag}(J_1, J_2, \ldots, J_{N_s}) \\ A_m = \mathrm{diag}(\hat{r}_1^t J_1, \hat{r}_2^t J_2, \ldots, \hat{r}_{N_s}^t J_{N_s}) \end{cases} \tag{13}$$

where the hat map $(\hat{\cdot})$ is used to turn a vector into a skew-symmetric matrix, $J_i$ denotes a rotation matrix to project the $f_i$ into the body-fixed frame, which is expressed as $J_i = \begin{bmatrix} \cos(\angle A_iE_iD_i - \frac{\pi}{2}) & \sin(\angle A_iE_iD_i - \frac{\pi}{2}) & 0 \\ -\sin(\angle A_iE_iD_i - \frac{\pi}{2}) & \cos(\angle A_iE_iD_i - \frac{\pi}{2}) & 0 \\ 0 & 0 & 1 \end{bmatrix}$, where $\angle A_iE_iD_i = \angle A_iC_iB_i + \gamma_i = \theta + q_i - \frac{\pi}{2} + \gamma_i$.

According to the geometrical relationship in Fig. 6, we can derive the needed torque of the driving motor in $i$th hip joint as

$$\tau_i = l_i^{cd} f_i^x \cos\left(\frac{\gamma_i}{2}\right) + l_i^{cd} f_i^y \sin\left(\frac{\gamma_i}{2}\right). \tag{14}$$

Equation (14) can be rewritten as

$$\tau_i = l_i^{cd}\sqrt{{f_i^x}^2 + {f_i^y}^2}\sin\left(\frac{\gamma_i}{2} + \alpha_i\right) \tag{15}$$

where $\alpha_i = \arctan(f_i^x / f_i^y)$.

Since $\sin(\frac{\gamma_i}{2} + \alpha_i) \le 1$ and $f_i^x \le \mu|f_i^y|$, we have

$$\tau_i \le l_i^{cd}\sqrt{1 + \mu^2} \cdot u^\top(\mu) f_i \le \tau_{\max} \tag{16}$$

where $\tau_{\max}$ is the maximum torque that the driving motor in $i$th hip joint can be provided.

Based on (16), we have $u^\top(\mu) f_i \le \frac{\tau_{\max}}{l_i^{cd}\sqrt{1+\mu^2}}$. Thus, we can obtain $i$th supporting leg's $\Gamma_i$ as

$$\Gamma_i = \frac{\tau_{\max}}{l_i^{cd}\sqrt{1 + \mu^2}}. \tag{17}$$

# III. WALKING MOTION DEFINITION

We introduce the existing definition of the humanoid robot's walking motions, which uses the relation between ZMP, CoM, and the support area to judge its stability. Inspired by this, we propose a new method to define the walking motions for thruster-assisted legged robots using the established force balancing model to check whether there are feasible contact forces. Finally, we fuse the alternating support character by relaxing the established model as inequality constraints.

According to the relationship between the CoM, ZMP and the support convex polygon, Chen et al. [Ref-39] define three types of humanoid robot walking motions. Concretely, when the CoM and ZMP are located in the support convex polygon area, the robot belongs to *static walking motion*. When the CoM is located in the region of the supporting convex polygon, and the ZMP is outside the polygon, the robot is in *quasi-dynamic walking motion*. The robot is in *dynamic walking motion* when the ZMP is located outside the support convex polygon.

Before defining the motions, we remove the inertia and fluid forces from (1) and obtain the static force balancing model as

$$\begin{cases} F_B + F_G + A_f f + F_T = 0 \\ M_{BG} + A_m f + M_T = 0. \end{cases} \tag{18}$$

According to whether there are feasible contact forces $f$ to make (1), (2), and (18) satisfy, we can sort the motions into three categories: static, quasi-dynamic, and dynamic walking motions, which are shown in Fig. 7.

[Fig. 7: Diagram of static, quasi-dynamic, and dynamic walking motions.]

*Definition 1 (Static Walking):* If $\exists f$, satisfying (1), (2), and also $\exists f$, satisfying (2), (18), the robot is in static walking motion.

*Definition 2 (Quasi-dynamic Walking):* If $\exists f$, satisfying (1) and (2), but $\nexists f$ satisfies (2) and (18), then the robot is in quasi-dynamic walking motion.

*Definition 3 (Dynamic Walking):* If $\nexists f$, satisfying (1) and (2), then the robot is in dynamic walking motion.

*Remark 3:* Compared to the definition of the three types of motions in [Ref-39], our definition has the advantage of being close to the actual situation and can be applied to more universal cases. The advantages lie in the following three aspects.

1) Unlike the definition in [Ref-39], in addition to being relevant to the gravity and inertia force, our definition is also relevant to the fluid and thruster forces. Therefore, our definition is more universal and can be used to define the motion of thruster-assisted robots and underwater-legged robots.
2) Different from the definition in [Ref-39], which assumes that leg-terrain friction and joints' driving torques are large enough, our definition relaxes these assumptions. That said, the walking motions sorted by our definition are closer to the actual situation.
3) Our definition sorts the walking motions by checking whether feasible leg-terrain contact forces exist. Therefore, it is convenient to sort the robot's motion of climbing rough terrain. In contrast, the definition in [Ref-39] needs to assume that the terrain is flat. In addition, the use of a contact force-based force balancing model makes it easy to fuse other kinds of external forces and thrusts.

We may be unable to find the feasible contact forces (solutions) by using optimization methods when the constraints in (1) and (2) are too strict. Many factors lead to the constraints' strictness, e.g., the number of support legs, the amount of inertial, fluid forces, and thrusts. Next, the existence of feasible solutions when the robot has 1, 2, and at least three support legs will be discussed, respectively.

1) When the robot has only one support leg, the number of unknown variables in (1) is 3, and there are three contact forces at the touchdown point. The number of the equality constraints in (1) is 6. Thus, (1) is overconstrained. That said, there is no feasible contact force. In such a case, the robot belongs to dynamic walking.
2) When the robot has two support legs, the number of unknown variables in (1) is 6, which is the number of contact forces at the two touchdown points. The number of inequality and equality constraints are 4 and 6, respectively. Thus, it is highly likely that a feasible solution for six variables cannot be found. In such a case, the robot is highly dynamic walking.
3) When the robot has at least $N_s (N_s \ge 3)$ support legs, the number of unknown variables in (1) is $3N_s$. The number of equality constraints in (1) is 6, and the number of inequality constraints is $2N_s$. Thus, when the inertial forces and the thrusts are within a reasonable range, feasible solutions in $3N_s$ variables can be found, and the robot may belong to static or dynamic walking.

When it belongs to dynamic walking, and its swing leg does not switch to the support one, the legged robot must fall due to tip over. However, the legged robot relies on the legs' alternate support character to realize the walking. It is still possible to make the swing leg switch to the support leg timely by gait planning, and the robot remains stable.

If the robot's stability is judged only by the existence of feasible solutions, the necessity of the stability criterion will be reduced. Therefore, the equality constraints in (1) should be appropriately relaxed to improve the necessity of the stability criterion as follows.

$$\begin{cases} -\Omega_F \le -\dot{Q} - w \times Q + (F_B + F_G + F_b^f + F_l^f \\ \qquad\quad + A_f q_f + A_f f + F_T) \le \Omega_F \\ -\Omega_M \le -\dot{L} - w \times L - v \times Q + (M_{BG} + M_b^f \\ \qquad\quad + M_l^f + A_m q_f + A_m f + M_T) \le \Omega_M \end{cases} \tag{19}$$

where $\Omega_F = [\Omega_F^1, \Omega_F^2, \Omega_F^3]^\top \in \mathbb{R}^3$ and $\Omega_M = [\Omega_M^1, \Omega_M^2, \Omega_M^3]^\top \in \mathbb{R}^3$ are relaxations, $\Omega_F^2 = \Omega_M^2 = 0$, $\Omega_F^1$, $\Omega_F^3$, $\Omega_M^1$, and $\Omega_M^3$ are positive. Note that the values of relaxations reflect the degree of losing the model equation in (1) into an inequality in (19), and the relaxations contribute to fusing the legged robot's alternating support character.

The magnitude of the relaxation is related to the leg's alternate touching/swing smoothness and the robot's mass. When the alternation is smoother, the relaxation should be smaller. In addition, if the vertical force of the robot body is relaxed, the supporting leg may leave the ground, and the walking property of the legged robot may be lost. Thus, the relaxation amount $\Omega_F^2$ is set to zero to maintain the vertical balance. Finally, the magnitude of $\Omega_M^2$ represents the degree of losing the yawing motion, which is unrelated to the alternating support character. Then, we set $\Omega_M^2 = 0$.

# IV. VERTICAL THRUST-BASED STABILITY CRITERION AND ENHANCEMENT

We present a criterion to judge the robot's stability by checking whether the vertical thrust belongs to the range of allowable vertical forces. On this basis, we propose a method to enhance the stability by changing the vertical thrust's value.

When the vertical thrust is too large, the robot may fall due to the support leg's torque limit. When the vertical thrust is too small, the forward and lateral contact forces may not be sufficient to suppress the robot's inertial and fluid forces, resulting in the support leg slipping. Setting the appropriate vertical thrusts is necessary so the robot will not fall or slip. We need to find the maximum/minimum vertical thrusts that can be applied to the robot body without losing stability.

Specifically, we transform the problem of exploring the maximum/minimum vertical thrusts, e.g., $F_{Ty}^{\max}$ and $F_{Ty}^{\min}$, into a second-order cone programming problem. Then, we use the sequential least squares programming algorithm to find the optimal solutions

$$\begin{cases} \max \;\; F_{Ty} \text{ or } -F_{Ty} \\ \text{s.t.} \;\; (2) \text{ and } (19). \end{cases} \tag{20}$$

*Proposition 1:* When the vertical thrust is greater than $F_{Ty}^{\min}$ or less than $F_{Ty}^{\max}$, i.e., $F_{Ty} \in [F_{Ty}^{\min}, F_{Ty}^{\min}]$, the robot is stable, and its stability margin is $\Psi = \min(F_{Ty} - F_{Ty}^{\min}, F_{Ty}^{\max} - F_{Ty})$. Otherwise, it is unstable.

When the robot climbs rough terrains, it will inevitably suffer from various disturbances caused by ocean currents and cables. The disturbances may make the robot lose its balance. Unlike the conventional ground legged robots, our robot is actuated by thrusters and legs simultaneously, where thruster forces can alter the robot's dynamics and break or maintain the robot's balance. Thus, we present a solution to find the set of feasible thruster forces to keep the robot's dynamic equilibrium and prevent the legs' slippage.

The vertical thrust can be set as the average of the obtained maximum/minimum vertical thrust to make the robot in the most stable state

$$F_{Ty} = \frac{F_{Ty}^{\min} + F_{Ty}^{\max}}{2}. \tag{21}$$

Note that the stability margin of the robot with this vertical thrust is maximum, which can be expressed as $\Psi_{\max} = \frac{F_{Ty}^{\max} - F_{Ty}^{\min}}{2}$. In fact, we do not request the robot walk with maximum stability margin because stability and flexibility conflict. Once the robot is in the most stable state, it may be unable to maneuver flexibly. Then, we need to balance the two conflicting requests by setting the stability margin.

Specifically, once the robot is requested to walk with the desired stability margin $\Psi_d \in [0, \Psi_{\max}]$, we can set the vertical thrust as

$$F_{Ty} = F_{Ty}^{\max} - \Psi_d \text{ or } \Psi_d - F_{Ty}^{\min}. \tag{22}$$

*Remark 4:* We use the optimization method to strip the feasible thrusts from multiple variables. Thus, the robot's stability can be judged by checking whether the vertical thrust belongs to the region that consists of maximum and minimum thruster forces. Unlike the criteria that use multiclass states with different physical meanings, our criterion only relies on one physical quantity (vertical thrust). Thus, it has precise physical meanings and is also convenient for designing the stability enhancement method.

*Remark 5:* Although it possesses the above advantages, the criterion in this section only uses vertical thrust. Once the robot cannot maintain the prescriptive balance by adjusting the vertical thrust, the criterion regards that the robot is unstable. However, the robot may still be stable when using the 6-D thrust. That said, the criterion is slightly conservative. Thus, we need to use the 6-D thrust to improve its necessity and the accuracy of judging the robot's stability. In addition, the relaxations in this section are constant and designed artificially. They should be time-varying. Thus, we need to derive the expressions of these relaxations.

# V. 6-D THRUST-BASED STABILITY CRITERION AND ENHANCEMENT

This section presents two stability criteria and their corresponding stability enhancement method by using the robot's eight thrusters, which can generate 6-D thruster forces and moments. First, we provide the method to derive the expressions of relaxations. Second, we present a method to produce allowable thruster forces and moments. Then, we propose a stability criterion and a method to enhance stability. Finally, we propose a 6-D thrust based robust stability criterion.

## A. Derivation of Relaxations

This section establishes a 3-D pendulum's dynamic model to represent the robot's longitudinal and lateral motions under external forces. In addition, we deduce the allowable forces and moments according to the robot's allowable swing. Finally, we deduce the relaxations' expressions.

As shown in Fig. 8, the pendulum comprises one virtual supporting leg and one robot body, whose endpoint is fixed on the buoyant centre. The legs' touch angle $\gamma$ and rotation angle $q$ are the average values of all supporting legs, such as $\gamma = \sum_{i=1}^{N_s}\gamma_i$ and $q = \sum_{i=1}^{N_s}q_i$. $\gamma_0$ and $q_0$ are initial touch and rotation angles. $(x^0, y^0)$ and $(x, y)$ are initial and current positions of the pendulum. We also assume that the segment of $D_0D$ is a straight line, and its slant angle is $\varphi$. In addition, $F_x$, $F_y$, and $F_z$ are forward, vertical, and lateral external forces exerted on the body. $M_x$ and $M_z$ are roll and pitch external moments, respectively. These forces are in the direction of the body-fixed frame.

[Fig. 8: Motion of rolling on the terrain.]

Actuated by these external forces, the 3-D pendulum's dynamic model can be established as follows:

$$\begin{cases} ml_y\ddot{x} + ml_x\ddot{y} = [F_x\cos\theta + F_y\cos(\theta + 0.5\pi)]l_y \\ \qquad\quad + [F_x\sin\theta + F_y\sin(\theta + 0.5\pi)]l_x - M_z \\ ml_y^2\ddot{\zeta} = F_zl_y + M_x \end{cases} \tag{23}$$

where $\zeta$ is the virtual supporting leg's dip angle, $l_x = 2r\cos(0.5\gamma)\sin(\pi - q - 0.5\gamma)$, and $l_y = 2r\cos(0.5\gamma)\cos(\pi - q - 0.5\gamma)$.

*Remark 6:* Because the allowable variation range of dip angle is slight and often less than $10^\circ$, the coupling between the longitudinal and lateral motions is small. Thus, we split the 3-D locomotion into longitudinal and lateral motions. Moreover, the accelerations $\ddot{x}$ and $\ddot{y}$ are coupled, and they are related to the leg's rotation angle $q$ and the slant angle $\varphi$.

Fig. 8(a) shows that the leg rolls from the initial touch point $D^0$ to the current point $D$ on the slope. Then, we obtain the position of the point $D$ as

$$x = x_D^0 + l_D\cos\varphi - l_x, \;\; y = y_D^0 + l_D\sin\varphi + l_y \tag{24}$$

where $l_D$ is the length of the segment $D_0D$.

The local surface that the leg rolls during a complete cycle cannot change dramatically, and it is assumed as a slope. Since the segments $O^0D^0$ and $OD$ are parallel to the segment $D^0D$, we have

$$q_0 - 0.5\pi + \gamma_0 = q - 0.5\pi + \gamma. \tag{25}$$

Thus, we obtain that the length of the segment $D_0D$ as

$$l_D = r(\gamma_0 - \gamma) = r(q - q_0). \tag{26}$$

Taking the derivative of both sides of (24) and using the definitions of $l_x$ and $l_y$, we have

$$\dot{x} = r\cos\varphi\dot{q} - r\cos q\dot{q}, \;\; \dot{y} = r\sin\varphi\dot{q} + r\sin q\dot{q}. \tag{27}$$

Taking the derivative of (27), we have

$$\begin{cases} \ddot{x} = r\cos\varphi\ddot{q} - r\cos q\ddot{q} + r\sin q\dot{q}^2 \\ \ddot{y} = r\sin\varphi\ddot{q} + r\sin q\ddot{q} + r\cos q\dot{q}^2. \end{cases} \tag{28}$$

Substituting (28) into (23) and based on the fact of $q + \varphi + \gamma = \pi$, we can rewrite the 3-D pendulum model as

$$2mr^2(\cos\gamma + 1)\ddot{q} + mr^2\sin\gamma\dot{q}^2 = u_1, \;\; ml_y^2\ddot{\zeta} = u_2 \tag{29}$$

where $u_1 = (F_x\cos\theta - F_y\sin\theta)l_y + (F_x\sin\theta + F_y\cos\theta)l_x - M_z$ and $u_2 = F_zl_y + M_x$.

Next, we will use the 3-D pendulum model, gait planning results, and the allowable lateral motion states to deduce the allowable forces and moments.

The gait planner provides all legs' rotation angles related to time. Then, we define that the virtual leg needs $T_f$ seconds to make the $q$ and $\dot{q}$ converge to $q_d$ and $\dot{q}_d$, where $T_f$ also means the time spent making the swing legs touching the terrain, and $q_d$ is the supporting leg's rotation angle when it begins to leave the terrain and to turn into swing leg. In addition, the allowable lateral motion states are $\zeta_d$ and $\dot{\zeta}_d$, which are maximal dip angle and angular velocity at the moment of $t_0 + T_f$, where $t_0$ is the current moment.

In a word, we need to find the external forces $F_x$, $F_y$, $F_z$, and moments $M_x$, $M_z$ to make the following conditions $\lim_{t\to t_0+T_f} q(t) = q_d$, $\lim_{t\to t_0+T_f} \dot{q}(t) = \dot{q}_d$, $\lim_{t\to t_0+T_f} \zeta(t) = \zeta_d$, and $\lim_{t\to t_0+T_f} \dot{\zeta}(t) = \dot{\zeta}_d$ hold, where $q_d$ is determined by the gait planner, $\dot{q}_d$ is equal to $\Theta_{\min}$ or $\Theta_{\max}$ $(\Theta_{\min} < \Theta_{\max})$, $\dot{\zeta}_d$ is equal to $\Upsilon_{\min}$ or $\Upsilon_{\max}$ $(\Upsilon_{\min} < \Upsilon_{\max})$, $\Theta_{\min}$, $\Theta_{\max}$, $\Upsilon_{\min}$, and $\Upsilon_{\max}$ are constants.

Thanks to the finite-time control theory in [Ref-40], we can find the external moments to satisfy the following conditions:

$$\begin{cases} u_1 = -\frac{ac_1V_1^{\chi_1}}{\dot{q} - \dot{q}_d} + b\dot{q}^2 - a(q - q_d - \ddot{q}_d) \\ u_2 = -\frac{c_2ml_y^2V_2^{\chi_2}}{\dot{\zeta} - \dot{\zeta}_d} - ml_y^2(\zeta - \zeta_d - \ddot{\zeta}_d) \end{cases} \tag{30}$$

where $\chi_1$ and $\chi_2$ are positive constants, $0 < \chi_1 \le \frac{1}{2}$ and $0 < \chi_2 \le \frac{1}{2}$, $c_1 = \frac{V_1^{1-\chi_1}(t=t_0)}{T_f(1-\chi_1)}$, $V_1 = \frac{(q-q_d)^2 + (\dot{q}-\dot{q}_d)^2}{2}$, $a = 2mr^2(\cos\gamma + 1)$, $b = mr^2\sin\gamma$, $c_2 = \frac{V_2^{1-\chi_2}(t=t_0)}{T_f(1-\chi_2)}$, $V_2 = \frac{(\zeta-\zeta_d)^2 + (\dot{\zeta}-\dot{\zeta}_d)^2}{2}$, $\ddot{q}_d$ and $\ddot{\zeta}_d$ are constants, $u_1$ and $u_2$ aim to make the equations such as $\dot{V}_1 = -c_1V_1^{\chi_1}$ and $\dot{V}_2 = -c_2V_2^{\chi_2}$ hold.

Because $\dot{V}_1 = (\dot{q} - \dot{q}_d)(q - q_d + \ddot{q} - \ddot{q}_d)$ and $\dot{V}_2 = (\dot{\zeta} - \dot{\zeta}_d)(\zeta - \zeta_d + \ddot{\zeta} - \ddot{\zeta}_d)$, $\dot{q} - \dot{q}_d$ and $\dot{\zeta} - \dot{\zeta}_d$ will not go to be zero until the $V_1$ and $V_2$ are going to zeros. Thus, $\dot{q} - \dot{q}_d$ and $\dot{\zeta} - \dot{\zeta}_d$ will not be zeros when $t \in (t_0, t_0 + T_f)$.

*Lemma 1:* The functions of $u_1$ and $u_2$ in (30) are monotonically decreasing in the variables of $\dot{q}_d$ and $\dot{\zeta}_d$, respectively. That said, $\frac{\partial u_1}{\partial \dot{q}_d} < 0$ and $\frac{\partial u_2}{\partial \dot{\zeta}_d} < 0$.

The Lemma's proof process can be seen in Appendix A.

Substituting the expressions of $l_x$ and $l_y$ into the expression of the $u_1$ behind (29), we can rewrite $u_1$ as

$$\begin{aligned} u_1 = {} & 2r\cos(0.5\gamma)\cos(q + 0.5\gamma + \theta - \pi)F_x \\ & - 2r\cos(0.5\gamma)\sin(q + 0.5\gamma + \theta - \pi)F_y - M_z. \end{aligned} \tag{31}$$

The angle $q + 0.5\gamma + \theta$ would be roughly around $\pi$ because the robot body is substantially parallel to the segment of $D^0D$. Thus, we ignore the rolling dynamics caused by $F_y$. In addition, the $u_1$ is equally allocated to $F_x$ and $M_z$, and the $u_2$ is equally assigned to $F_z$ and $M_x$. In such cases, the external forces and moments are formulated as

$$\begin{cases} F_x = \frac{u_1}{4r\cos(0.5\gamma)\cos(q + 0.5\gamma + \theta - \pi)} \\ F_y = 0, \; F_z = \frac{u_2}{2l_y}, \; M_z = -\frac{u_1}{2}, \; M_x = \frac{u_2}{2}. \end{cases} \tag{32}$$

Since $\dot{q}_d \in [\Theta_{\min}, \Theta_{\max}]$ and $\dot{\zeta}_d \in [\Upsilon_{\min}, \Upsilon_{\max}]$, and using the conclusion in Lemma 1, we can derive that the maximum and minimum of $F_x$, $F_z$, $M_x$, and $M_z$ in (32) as $F_x^{\max} = \max(F_x(\dot{q}_d = \Theta_{\min}), F_x(\dot{q}_d = \Theta_{\min}))$, $F_x^{\min} = \min(F_x(\dot{q}_d = \Theta_{\min}), F_x(\dot{q}_d = \Theta_{\max}))$, $F_z^{\max} = F_z(\dot{q}_d = \Theta_{\min})$, $F_z^{\min} = F_z(\dot{q}_d = \Theta_{\max})$, $M_x^{\min} = M_x(\dot{q}_d = \Theta_{\max})$, $M_x^{\max} = M_x(\dot{q}_d = \Theta_{\min})$, $M_z^{\min} = M_z(\dot{q}_d = \Theta_{\min})$, $M_z^{\max} = M_z(\dot{q}_d = \Theta_{\max})$, where $\min(\cdot, \cdot)$ and $\max(\cdot, \cdot)$ are functions to obtain the maximum and minimum values.

Then, using the maximum and minimum of $F_x$, $F_z$, $M_x$, and $M_z$, we can relax the robot dynamics equations in (1) and convert them to following inequations:

$$\begin{cases} F_{\text{low}} \le -\dot{Q} - w \times Q + F_B + F_G + F_b^f + F_l^f \\ \qquad\quad + F_T + A_f f \le F_{\text{up}} \\ M_{\text{low}} \le -\dot{L} - w \times L - v \times Q + M_{BG} + M_b^f \\ \qquad\quad + M_l^f + M_T + A_m f \le M_{\text{up}} \end{cases} \tag{33}$$

where $F_{\text{low}} = [F_x^{\min}, 0, F_z^{\min}]^\top$, $F_{\text{up}} = [F_x^{\max}, 0, F_z^{\max}]^\top$, $M_{\text{low}} = [M_x^{\min}, 0, M_z^{\min}]^\top$, $M_{\text{up}} = [M_x^{\max}, 0, M_z^{\max}]^\top$.

## B. Stability Criterion and Enhancement

We choose a set of linearly independent unit vectors to represent the directions to find feasible maximum and minimum forces. Then, we regard the forces as vertices and construct a 6-D convex set to approximate the real feasible set for reducing the computational burden. Next, by using the established force balancing model, we formulate the problem of finding forces along the designed directions as an optimization problem

$$\begin{aligned} \max \;\; & \vartheta_j^\top \xi \\ \text{s.t.} \;\; & (33), (2) \end{aligned} \tag{34}$$

where $\vartheta_j \in \mathbb{R}^6$ $(j = 1, 2, \ldots, N_\vartheta)$ is the unit vector to denote the $j$th designed direction, $\xi = [F_T^\top, M_T^\top]^\top \in \mathbb{R}^6$.

After optimizing, we can obtain an extremal vertex called $\xi_j^*$ along the search direction $\vartheta_j$. Then, the 6-D feasible region can be approximated as a convex set $\mathcal{A}_n$, which is represented by the vertices representation method as

$$\mathcal{A}_n = \left\{ \sum_{j=1}^{N_\vartheta} \beta_j\xi_j^* \,|\, \beta_1 \ge 0, \ldots, \beta_{N_\vartheta} \ge 0, \sum_{j=1}^{N_\vartheta}\beta_j = 1 \right\} \tag{35}$$

where $\beta_j$ is the $j$th coefficient.

*Proposition 2:* The robot is stable if the vertex $\xi$, composed of the robot's thruster force and moment, belongs to $\mathcal{A}_n$. Otherwise, it is unstable.

Generally, the hyperplane representation method has the advantage of rapidly checking whether a vector is interior to a polytope by simply checking some given inequations and equations. However, it is difficult to represent a convex set if the number of vertices exceeds the vector's dimension number. Thus, we propose a stability checking method based on vertices representation.

*Proposition 3:* The vertex $\xi$ belongs to $\mathcal{A}_n$ if there exist coefficients such as $\beta_1, \ldots, \beta_{N_\vartheta}$ satisfy the following conditions:

1) $\xi = \sum_{j=1}^{N_\vartheta}\beta_j\xi_j^*$;
2) $\beta_1 \ge 0, \ldots, \beta_{N_\vartheta} \ge 0$;
3) $\sum_{j=1}^{N_\vartheta}\beta_j = 1$.

Here, we use a linear programming algorithm to find the feasible coefficients as follows:

$$\begin{aligned} \text{find} \;\; & \beta \\ \text{s.t.} \;\; & \varrho\beta = \xi, \; \varpi^\top\beta = 1, \; \beta \succeq 0 \end{aligned} \tag{36}$$

where $\varpi = [1, 1, \ldots, 1]^\top \in \mathbb{R}^{N_\vartheta}$, $\beta = [\beta_1, \ldots, \beta_{N_\vartheta}]^\top \in \mathbb{R}^{N_\vartheta}$, $\varrho = [\xi_1^*, \ldots, \xi_{N_\vartheta}^*] \in \mathbb{R}^{6\times N_\vartheta}$.

Here, we propose two kinds of stability enhancement methods. The first method aims to make the robot walk with the maximum stability margin. The second one finds the stable thruster forces that closest approach to the previous thrusts.

The first method uses a quadratic programming algorithm to find the farthest thrust vector $\xi'$ away from these vertices in the convex set

$$\begin{aligned} \min \;\; & \sum_{i=1}^{N_\vartheta} \|\xi' - \xi_i^*\|_2^2 \\ \text{s.t.} \;\; & \xi' = \sum_{j=1}^{N_\vartheta}\beta_j\xi_j^*, \; \varpi^\top\beta = 1, \; \beta \succeq 0 \end{aligned} \tag{37}$$

where $\xi'$ is the thrust vector to generate the maximum stability margin, the eight thrusters' forces can be calculated as $T = C_t^\dagger\xi'$, $C_t^\dagger$ is the pseudo-inverse matrix of $C_t$.

In the second method, we also use a quadratic programming algorithm to find the vector $\xi'$ that not only inside the convex set but also is closest to previous thrust vector

$$\begin{aligned} \min \;\; & \sum_{i=1}^{N_\vartheta} \|\xi' - \xi_{\text{pre}}\|_2^2 \\ \text{s.t.} \;\; & \xi' = \sum_{j=1}^{N_\vartheta}\beta_j\xi_j^*, \; \varpi^\top\beta = 1, \; \beta \succeq 0 \end{aligned} \tag{38}$$

where $\xi_{\text{pre}}$ is the thrust vector of the previous moment, which is called previous thrust vector, and the eight thrusters' forces can be described as $T = C_t^\dagger\xi'$.

*Remark 7:* When the robot is in the most stable situation, it may be unable to maneuver flexibly because stability and flexibility conflict. To balance the two conflicting factors, we present the second stability enhancement method, which decreases the variation of thrusts by obtaining the forces closest to the robot's previous thrusts. Note that the second method can steer the robot in a critical state once it is unstable in the previous moment.

## C. Robust Stability Criterion and Enhancement

The force balancing model in (1) is not accurate enough because it ignores some dynamics, such as legs' inertia forces, high-order fluid forces, and external disturbances caused by ocean currents and the electrical cable.

The difficulty of providing an accurate enough robot model lies in the following three aspects.

1) The coupled dynamics between the legs and robot body increase the difficulty of modeling. They are challenging to decouple for stability analysis.
2) Unlike the torpedo-like robots with regular shapes and high locomotion velocity, our robot has an irregular open-frame structure and slow locomotion velocity. It is difficult to obtain accurate fluid forces for such a robot and scenario, especially the high-order fluid forces.
3) Ocean current varies in size from place to place, which is challenging to obtain a priori or measure online.

The unmodeled dynamics lead to an inaccurate convex set that may result in an inaccurate stability assessment. Thus, we formulate a stricter leg-terrain friction constraint to suppress uncertainties and present a robust stability criterion that will result in an accurate stability assessment.

The force balancing model that includes the unmodeled dynamics (uncertainties) $\triangle F \in \mathbb{R}^3$ and $\triangle M \in \mathbb{R}^3$ can be established as

$$\begin{cases} \dot{Q} + w \times Q = F_B + F_G + F_b^f + F_l^f + F_T + A_f f^j + \triangle F \\ \dot{L} + w \times L + v \times Q = M_{BG} + M_b^f + M_l^f + M_T + A_m f^j \\ + \triangle M, \; \|B_t f_i^j\| \le u^\top f_i^j \end{cases} \tag{39}$$

where $\triangle F$ and $\triangle M$ are bounded and satisfy that $\|\triangle F\| < r_f$, $\|\triangle M\| < r_m$, $r_f$ and $r_m$ are two known constants.

*Theorem 1:* If there exists a group of contact forces $f = [f_1^\top, \ldots, f_{N_s}^\top]^\top \in \mathbb{R}^{3N_s}$ to make (40) true, we will find a group of contact forces $f^j$ to make (39) true

$$\begin{cases} \dot{Q} + w \times Q = F_B + F_G + F_b^f + F_l^f + F_T + A_f f \\ \dot{L} + w \times L + v \times Q = M_{BG} + M_b^f + M_l^f + M_T + A_m f \\ \|B_t f_i\| \le u^\top f_i + l_i - s_i \end{cases} \tag{40}$$

where $l_i$ and $s_i$ are two bounds, $s_i = (r_f + r_m)\bar{\sigma}(E_i^tA^\dagger)$, $\bar{\sigma}(\cdot)$ denotes the largest singular value of the matrix $(\cdot)$, $l_i = -(r_f + r_m)\|E_i^nA^\dagger\|$, $i$ represents the sequence number for $i$th supporting leg, $A = [A_f^\top, A_m^\top]^\top \in \mathbb{R}^{6\times3N_s}$, $^\dagger$ is the function to calculate the pseudoinverse matrix, $E_i^n = [0_{1\times3}, \ldots, \underbrace{u^\top}_{i\text{th}}, \ldots, 0_{1\times3}] \in \mathbb{R}^{1\times3N_s}$, $E_i^t = \mathrm{diag}(0_{3\times3}, \ldots, \underbrace{B_t}_{i\text{th}}, \ldots, 0_{3\times3}) \in \mathbb{R}^{3\times3N_s}$.

That said, we can transfer the uncertainties on the robot body to the legs' contacting points and then use stricter friction constraints to suppress the effects caused by the uncertainties. This theorem's proof process is provided in Appendix B.

Inequation (40) is based on the scaling operations in (47) and (48) that aim to find their extreme values. Referring to [Ref-21], we state that these operations need to satisfy the following conditions.

1) $\triangle$ is perpendicular to the vectors of $E_1^nA^\dagger, \ldots, E_{N_s}^nA^\dagger$.
2) $\triangle$ is collinear to the max singular vectors of $E_1^tA^\dagger, \ldots, E_{N_s}^tA^\dagger$.

We cannot get the extreme values for each leg if these conditions cannot be satisfied simultaneously. Then, we use larger values to replace the effect caused by the bounded uncertainties $\triangle F_j$ and $\triangle M_j$. It can reduce the tightness and increase the conservativeness of the formulated constraint, leading to a more conservative stability region.

Next, we will propose a method that finds an integrated realizable extreme value and then slacks the extreme value for each leg's friction constraint.

Hexapod robots often use a tripod or quadruped gait for locomotion. That is, $N_s = 3$ or $N_s = 4$. When $N_s = 3$, the vector $\triangle$ needs to simultaneously satisfy the $2N_s = 6$ conditions because the vectors $E_1^tA^\dagger, \ldots, E_3^tA^\dagger$ and the matrices $E_1^nA^\dagger, \ldots, E_3^nA^\dagger$ are different from each other. However, the vector $\triangle$ is 6-D, and the maximal number of different conditions that can be satisfied simultaneously is five rather than six or eight. Thus, the items are incompatible.

*Theorem 2:* If there exists a group of contact forces $f = [f_1^\top, \ldots, f_{N_s}^\top]^\top \in \mathbb{R}^{N_s}$ to make (41) true, we will find a group of contact forces $f^j$ to make (39) true

$$\begin{cases} \dot{Q} + w \times Q = F_B + F_G + F_b^f + F_l^f + F_T + A_f f \\ \dot{L} + w \times L + v \times Q = M_{BG} + M_b^f + M_l^f + M_T + A_m f \\ \|B_t f_i\| \le u^\top f_i + \frac{(s_i - l_i)\cdot V_I}{\sum_{i=1}^{N_s}(s_i - l_i)} \end{cases} \tag{41}$$

where $V_I = l_I - \sum_{i=1}^{N_s}s_i$ is an integrated realizable extreme value, $l_I = -(r_f + r_m)\|E_I^nA^\dagger\|$, $E_I^n = \sum_{i=1}^{N_s}E_i \in \mathbb{R}^{1\times3N_s}$.

This theorem's proof process is provided in Appendix C.

Compared with the leg-terrain fraction constraint in (40), we can obtain a looser friction constraint for $i$th leg as follows:

$$\|B_t f_i\| \le u^\top f_i + \frac{(s_i - l_i)\cdot V_I}{\sum_{i=1}^{N_s}(s_i - l_i)}. \tag{42}$$

Based on the established model in (33) and the formulated tight friction constraint in (42), we use a quadratic programming algorithm to find the feasible force vector $\xi$ that is aligned with the predesigned direction $\vartheta_j$ as follows:

$$\begin{aligned} \max \;\; & \vartheta_j^\top\xi \\ \text{s.t.} \;\; & (33), (42), \text{ and } u^\top f_i \le \Gamma_i. \end{aligned} \tag{43}$$

Then, the 6-D feasible region can be approximated as a convex set $\mathcal{A}_n$, which is represented as

$$\mathcal{A}_n = \left\{ \sum_{j=1}^{N_\vartheta} \beta_j\xi_j^* \,|\, \beta_1 \ge 0, \ldots, \beta_{N_\vartheta} \ge 0, \sum_{j=1}^{N_\vartheta}\beta_j = 1 \right\} \tag{44}$$

where $\beta_j$ is the $j$th coefficient, $\xi_j^*$ is the extremal vertex along the $j$th search direction.

The methods of checking and enhancing the robot's stability are the same as the approaches in Section V-B.
