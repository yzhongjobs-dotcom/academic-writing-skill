# Abstract

In robotic manipulation, performing force-tracking tasks in an uncertain environment poses the risk of the robot and the environment encountering high contact forces. While learning control methods are used when interacting with uncertain environments, the robots generally take some time to learn the correct reference path in such scenarios. During this process, it is important to reduce the contact forces until the environment properties are learned to ensure the safety of the interaction. To this end, this letter proposes a force-dependent variable impedance controller (FVIC) that provides compliance in the presence of reference uncertainty and improves the position tracking accuracy as the certainty of the reference position increases. In this FVIC, the stiffness and damping of the robot are defined as functions of force and force rate, respectively, to ensure compliance and stability. An online reference adaptation law is further integrated with the FVIC, so that the reference position is corrected toward the actual environment surface during the interaction and the robot transitions from compliant contact to accurate tracking. The proposed method is validated via simulations and experiments conducted using the Kinova Gen3 7DOF robot. The results show that, unlike the traditional variable impedance control (VIC) methods, this method ensures stability without compromising the desired impedance characteristics. It is further demonstrated that with this method, the contact forces can be maintained significantly low when there’s a reference uncertainty, thus ensuring safety.

# I. INTRODUCTION

HANDLING uncertainty has always been a challenge presented with robots [1]. Historically, the main reasons for uncertainty were either unknown robot dynamics [2], [3] or unknown or dynamic environments [4], [5]. As human-robot collaborations and robotic applications in the medical field become increasingly prevalent, the presence of humans in the task space further adds to this uncertainty. Such uncertainties can compromise not only the task performance but also the safety.

The safety of robot manipulation can be categorized into human safety, robot safety, and environmental safety. Many commercial collaborative robots (cobots) now incorporate various features, such as state limits and protection zones, to ensure human and robot safety in collaboration. For the same purpose, Zanchettin et al. developed a method to constrain the robot’s speed based on the distance between the human and the robot [6]. Some other works have explored obstacle avoidance methods based on optimization algorithms [7] and potential force fields [8]. In contrast to these methods, which try to avoid any physical contact, Haddadin et al. proposed a reactive collision avoidance method that changes the trajectory in real-time based on contact [9].

While the above methods minimize contact with humans or the environment, contact-rich operations such as robotic polishing, material manipulation, robotic surgeries, robotic medical palpation, or robotic ultrasound imaging require maintaining a desired contact with the environment. In such scenarios, it is crucial to control the contact dynamics to ensure a safe contact, especially in medical applications where the human body serves as the environment. Thus, the main focus of this letter will be safe robot-environment interactions. Many researchers have looked into variable impedance control (VIC) for this purpose. Balatti et al. proposed a Cartesian impedance controller with self-tuning impedance parameters based on Cartesian error and external force measurement to manipulate granular material in scooping and pouring actions [4]. Some work focuses on optimization-based stiffness update methods that minimize the stiffness/stiffness error and the contact force error for impedance learning and force tracking scenarios [10], [11]. Zhang et al. developed an observer-based VIC method for machining thin-walled workpieces where the environment impedance varies. In that work, the robot’s impedance was adapted based on the environment’s impedance to reduce machining vibrations [12]. For ensuring safety in manipulation, Schwarz et al. has proposed a system with operation, safety, and recovery modes to update the stiffness based on compliance requirements [13].

In many VIC works, stiffness is the primary impedance parameter that is modulated as required to maintain compliant behaviors, thereby ensuring safety in contact. Some works focus solely on stiffness update [10], [13], while some others discuss how the variable admittance can be achieved by varying the stiffness and inertia parameters [14]. Some work also modulates damping and inertia, but this is mostly used in human-robot interactions rather than robot-environment interactions [15]. In some works, the damping variable is updated with stiffness to maintain a critical damping condition [4], [11]. While it is important to maintain desirable damping characteristics, constraining to a critical damping state will not always be desirable (this will be demonstrated in Section IV-A). Ji et al. discuss an apple harvesting scenario where the grasping force’s overshoot should be minimized to not cause damage to the apple. In that work, the damping parameter is modulated based on force error dynamics and velocity error [16]. Bitz et al. discuss the importance of damping modulation for agility while updating the damping parameter using a logistic function based on the user intent [17]. Thus, in addition to stiffness modulation, damping modulation plays an important role in maintaining favorable and safe dynamics during contact with uncertain environments.

It is a known fact that stiffness changes can introduce instability to controllers. In this regard, many works have used the concept of passivity to ensure stability. A passive system is one in which the energy stored in it does not exceed the energy supplied into the system from outside, while the difference between these energies becomes the dissipated energy [18]. From Lyapunov’s stability theory, it can be shown that this dissipation ensures the stability of the system, hence the passivity is a sufficient condition to ensure the stability of a system [19]. Many VIC works are proposed with Virtual Energy Tank (VET)-based methods to ensure passivity conditions where the energy needed for modulation of stiffness is acquired through a VET, which is refilled with the energy dissipated from the system [10], [13], [14], [20]. However, since in most of these works the increase in stiffness is limited by the energy reserve in the VET, it compromises the desired behavior. A similar problem can be seen in other works that maintain stability by applying certain conditions to the impedance modulation [12], [21].

When interacting with uncertain environments, many robotic algorithms are designed to learn the environment as the operations proceed. Reference adaptation is a common approach for this, wherein the tracking performance is prioritized while the reference is adapted to conform to the external forces [22], [23], [24], [25]. However, in such learning control methods, high contact forces at the beginning phases of the learning process are a common problem. Therefore, it is important to prioritize safety when the correct reference is uncertain (hereafter referred to as an “uncertain reference”) and prioritize position tracking when the reference has been adapted correctly (hereafter referred to as a “certain reference”). In this letter, we propose a stable VIC that provides safe robot-environment interactions in the presence of reference uncertainty, without compromising the desired behavior. In terms of medical-related applications, this environment can be the human body, for which the safety considerations are paramount. A stiffness modulation strategy based on contact force with the environment is employed to facilitate safe interaction, avoiding excessive contact forces. A damping modulation strategy, based on the rate of change of contact force, is used to mitigate any unnecessary oscillations, thereby stabilizing the system. We introduce this method as force-dependent variable impedance control (FVIC). This is designed in the context of a contact-rich surface exploration scenario where a serial manipulator robot explores an unknown surface geometry while applying a desired contact force.

The main contributions of this letter are as follows.

- Proposing a force-based adaptation strategy for robotic stiffness to reduce contact force in the presence of reference uncertainty while maintaining high stiffness when the reference is certain.
- Introducing damping variation based on contact force rate to reduce oscillations due to sudden stiffness changes.
- Developing stability conditions for implementing the above strategy so that the desired impedance performance is not compromised, in contrast to available stability implementation methods such as virtual energy tank.
- Integrating the FVIC with an online reference adaptation law that corrects the reference position from the measured contact force, so that the uncertainty of the reference is removed during the interaction and the high tracking stiffness is recovered.

The rest of this letter is organized as follows. Section II introduces the robot and environment models related to this letter, Section III provides the proposed stiffness and damping methods and the stability analysis, and Section IV validates the proposed method by presenting the results of simulations and experiments. Finally, Section V concludes the article by summarizing the work and discussing the limitations and future work.

# II. PRELIMINARIES

To formulate the robot controller, it is important to understand the dynamics of the robot as well as those of the environment. A general second-order model for the motion of a serial robotic manipulator with n_c (≤ 6) degrees of freedom (DOF) in the Cartesian space can be described as,

Λ(X)Ẍ + C(X, Ẋ)Ẋ + g(X) = F_e + F_m  (1)

where X ∈ R^{n_c} is the Cartesian position of the end-effector, Λ(X) ∈ R^{n_c×n_c} is the inertia matrix, C(X, Ẋ) ∈ R^{n_c×n_c} is the Coriolis and centrifugal matrix, g(X) ∈ R^{n_c} is the gravity vector, F_e ∈ R^{n_c} is the external force acting on the robot, and F_m ∈ R^{n_c} is the force acting on the robot due to the motor torques of the joints which is defined as J^{-T}u; J ∈ R^{n_j×n_c} is the Jacobian matrix of the robot and u ∈ R^{n_j} is the torque input vector by motors of the joints where n_j is the DOF of the robot in the joint space.

In this scenario, we assume that the robot only interacts with the environment. Therefore, the external force F_e can be considered as the contact force from the environment. We assume that this force is measured by a six-axis force/torque sensor attached to the end-effector and that the environment is continuous, which can be linearly or non-linearly elastic.

# III. PROPOSED VARIABLE IMPEDANCE CONTROLLER

To ensure safety and maintain compliance, we propose a variable impedance controller to control the robot in the Z direction in the world coordinate frame as,

F_m = Λ(X)Ẍ + C(X, Ẋ)Ẋ + g(X) − Më − D(Ḟ_e)e − K(F_e)ė − F_d  (2)

［原文如此：式(2)中 D(Ḟ_e) 乘 e、K(F_e) 乘 ė。］

where the inertia matrix M ∈ R^{n_c×n_c}, damping matrix D(Ḟ_e) ∈ R^{n_c×n_c}, and stiffness matrix K(F_e) ∈ R^{n_c×n_c} are diagonal and positive definite. Here e ∈ R^{n_c} represents X − X_r where X_r ∈ R^{n_c} is a reference trajectory. F_d is the target desired force of the end-effector contact. For the purpose of this letter, we assume that the motion in the XY plane is carried out via position control in a pre-defined path. Therefore, from this point onwards, we will discuss the application of FVIC in the Z-direction. Assuming that Z-direction components of M, D, K, F_e, F_d and e are M, D, K, F, F_d, and e, respectively, from (1) and (2), we obtain the following closed loop dynamics for the Z-direction.

［原文上句前一组 M, D, K, F_e, F_d, e 为粗体（矩阵、向量），后一组为 Z 向标量。］

Më + Dė + Ke = F̃  (3)

Here, F̃ = F − F_d, e = z − z_r where z and z_r are actual and reference positions in Z direction, M is a positive constant, and D and K are functions of Ḟ(t) and F(t), respectively.

Fig. 1. Proposed impedance parameter variation according to the contact force: (a) stiffness, (b) damping. K_U and K_L are upper and lower limits of the saturation function defining stiffness, respectively. D_L represents the minimum value of the damping parameter that is required to achieve accurate position tracking under the maximum stiffness value (K_U ).

## A. Stiffness Update

As the primary objective of this proposed method is to maintain safe interaction in uncertainty, we require the robot to exhibit high compliance at high contact forces and high accuracy at low contact forces. Therefore, we design the stiffness variation of the robot using the following sigmoid function, which varies K(F) as a negative saturation function between K_U and K_L, where K_U > K_L > 0.

K(F(t)) = { K_U − (K_U − K_L)/(1 + exp(−μ(F(t) − λ))), if K̇(F(t)) ≤ 2D_L ė²/e²;  K(F(t − t_s)), otherwise }  (4)

Here, μ and λ are positive constants that are selected based on the required stiffness change rate and the desired force. D_L is a positive constant that will determine the lower limit of the damping parameter as defined in Section III-B and t_s is the sampling time. This stiffness parameter variation is visually represented in Fig. 1 (a). For FVIC, the exact equation of the saturation function is insignificant as long as the saturation function is linear in the transition region.

## B. Damping Update

Reducing the stiffness when the contact forces are high can induce oscillations in the contact dynamics. In such cases, inducing overdamping conditions can help stabilize such oscillations. To react to high oscillation situations, the damping parameter D is defined based on the rate of change of force as follows.

D(Ḟ(t)) = D_L + βḞ²(t)  (5)

Here, D_L and β are positive constants where D_L is the lower limit of the damping parameter. The resulting variation of the damping parameter is presented in Fig. 1 (b). This is different compared to the available damping adaptation methods (e.g., [16]) in that we use this strictly for maintaining stable in-contact motion by increasing the damping coefficient during high force variations.

## C. Stability Analysis

The stability of the proposed system is ensured by the following theorem.

Theorem 1: A robot-environment interaction in which the robot’s closed-loop dynamics are defined as (3), and its stiffness and damping parameters are defined as (4) and (5), respectively (including the hard constraint of (4)), is passive with respect to the input-output pair ⟨F̃, e⟩.

Proof: Consider the following energy storage function of this system.

V = ½Mė² + ½Ke²  (6)

The derivative of the above function yields,

V̇ = Mëė + Kėe + ½K̇e² = F̃ė − Dė² + ½K̇e²  (7)

From the passivity theory, the passivity with respect to the input-output pair ⟨F̃, e⟩ can be ensured if,

Dė² ≥ ½K̇e²  (8)

Considering that the inequality (8) is satisfied when K̇ = 0, we shall now consider the instance when K̇ ≠ 0. In K vs F curve (Fig. 1(a)), let us simplify the definition of K in the range where K̇ ≠ 0 such that K = −αF + c where both α and c are positive constants. Then its derivative is given as,

K̇ = −αḞ  (9)

Substituting the definitions of K and D from (4) and (5), respectively, in (8), the resulting, following inequality ensures passivity.

(D_L + βḞ²)ė² ≥ −(α/2)Ḟe²

Ḟ ≥ −[ (α/2)e² − sqrt((α²/4)e⁴ − 4D_L βė⁴) ] / (2βė²)  (10)

Let G(e, ė) = [ (α/2)e² − sqrt((α²/4)e⁴ − 4D_L βė⁴) ] / (2βė²). Then, it can be shown that there exists a function H(e, ė) = 2D_L ė²/(αe²) such that H(e, ė) ≤ G(e, ė) (see the Appendix). Hence, −H(e, ė) ≥ −G(e, ė).

According to the definition of K in (4), K is updated only when K̇ ≤ 2D_L ė²/e². From (9), this inequality becomes, Ḟ ≥ −2D_L ė²/(αe²) = −H(e, ė). Since −H(e, ė) ≥ −G(e, ė), it follows Ḟ ≥ −G(e, ė). As shown in (10), this condition ensures passivity. Hence, the system is stable. ■

# IV. VALIDATION OF THE PROPOSED METHOD

## A. Simulations

The FVIC method was validated using simulations in MATLAB (ver. R2024b) environment. For this, a 2D depiction of a surface with the rest position varying according to z_e = 0.01 sin(10x) + 0.05 was used. Since the FVIC is compared against the safety of the contact dynamics, a stiff surface with a model F = 2 × 10^6 (z_e − z)^{3/2} was considered. The desired force (F_d) was set as 10N, while a reference of z_r = 0.01 sin(10x) + 0.0003 sin(100x) + 0.049 was set to depict the uncertainty of the reference position. Three sets of simulations were conducted to compare the following cases.

- FVIC case: FVIC with K, D varying as in (4) and (5)
- VET case: a VET-based VIC similar to the method described in [20] where K is updated based on (4) (without the hard constraint described in theorem 1) while D is updated based on D = 2√(KM) to maintain the critical damping condition
- No-passivity case: a VIC with K updated as in (4) with constant D and no VET (no passivity implementations)

For all three cases, the closed-loop dynamics model described in (3) was used. The simulation parameters were selected as in Table I: Parameters with t_s = 0.01s. To ensure that the end-effector goes quickly to the in-contact state from the free space, only for F <1N range, D_L and β were selected as 500Nsm^{-1} and 100. These parameters were selected through trial and error, first selecting stiffness and damping parameters that can perform position tracking accurately during constant impedance control as K_U and D_L, and then selecting a stiffness parameter that can provide a safe contact force during constant impedance control as K_L. For the VET case, the upper and lower limits of the energy tank were selected as 0.5J and 5J, respectively. The initial energy level of the energy tank was selected to be 0.605 J. For all three cases, the initial position of the end-effector was set to be in free space (at z = 0.055 m). The results of this simulation are presented in Fig. 2 and Table I: Simulation Results. The sub-figures at Fig. 2 (a) show that the contact forces during uncertain reference are maintained below 31N by the FVIC method while showing smoother motions indicated by smaller max [Ḟ]. Meanwhile, higher forces and high frequency oscillations can be seen at the beginning of the VET case (Fig. 2 (b)). No-passivity case shows how the changes in stiffness affect the overall system’s stability when there are no passivity implementations set in place (Fig. 2 (c)). This shows that when there’s uncertainty in the reference trajectory, FVIC is capable of maintaining low contact forces while not compromising the performance, unlike the traditional methods.

TABLE I: PARAMETERS AND RESULTS OF SIMULATIONS AND EXPERIMENTS

Parameters

| | M (kg) | K_U (Nm^-1) | K_L (Nm^-1) | μ | λ | D_L (Nsm^-1) | β |
|---|---|---|---|---|---|---|---|
| Simulation | 10 | 5 × 10^6 | 1 × 10^4 | 4 | 12 | 5 × 10^3 | 1 |
| Experiment | 10 | 5 × 10^4 | 1 × 10^3 | 4 | 14 | 2.5 × 10^4 | 5000 |

Simulation Results

| | Uncertain Reference: max[F] (N) | Uncertain Reference: max[Ḟ] (N/s) | Certain Reference: RMSE (N) |
|---|---|---|---|
| FVIC | 30.8 | 382.3 | 0.18 |
| VET | 91.4 | 8498.3 | 1.05 |

Experiment Results

| | Uncertain Reference: FVIC | Uncertain Reference: VET | Uncertain Reference: CIC | Certain Reference: FVIC | Certain Reference: VET | Certain Reference: CIC |
|---|---|---|---|---|---|---|
| RMSE (N) | 4.45 | 9.01 | 14.45 | 1.83 | 2.73 | 2.06 |
| max[F] (N) | 20.3 | 35.06 | 34.62 | 12.42 | 18,38 | 19.28 |

Note: RMSE = Root mean square error

［表中 “18,38” 为原文写法。］

Fig. 2. The results for the simulation of the three cases for uncertain reference: (a) FVIC case, (b) VET case, (c) No-passivity case. The Roman sub-figure numbers (i), (ii), (iii), and (iv) refer to the variations of z -position, contact force, robot’s stiffness (K ), and robot’s damping (D ), respectively.

［图2：(a-ii) FVIC 接触力约 4–31 N 周期波动；(b-ii) VET 在 x < 约 0.21 m 内高频振荡、峰值约 90 N，此后约 15–22 N；(c-ii) No-passivity 接触力尖峰接近 500 N。(a-iii) FVIC 刚度约 1×10^4 N/m，最高约 1.04×10^4；(b-iii)(c-iii) 刚度在接近 0 与 5×10^6 N/m 间反复跳变。(a-iv) FVIC 阻尼约 5000；(c-iv) No-passivity 阻尼恒为 500。］

To demonstrate the accurate path following capability of the proposed method under the certain reference trajectory, another simulation was done by setting the reference trajectory to coincide with the desired trajectory which should provide the desired contact force of 10N. The results for FVIC case and VET case are presented in Fig. 3 and Table I: Simulation Results.

From both simulations, it is evident that the VET method compromises the performance in trying to maintain passivity, while FVIC is capable of performing well when there’s certainty in the reference trajectory and maintaining safe contact when there’s uncertainty in the reference trajectory.

Fig. 3. The contact force results for the simulation performed by giving a certain reference trajectory to coincide with the desired trajectory: (a) FVIC case, (b) VET case.

［图3：(a) FVIC 接触力进入接触后贴合 10 N；(b) VET 约在 8.7–11.5 N 间缓慢变化。］

## B. Experiments

To further validate the proposed FVIC method’s ability to prioritize safety in uncertainty and trajectory tracking performance in certainty, we tested this method using an experimental setup that emulated an ultrasound scanning scenario of a human hand using a hand phantom 3D printed with flexible thermoplastic polyurethane (TPU) material. This hand phantom is shown in Fig. 4 (a).

For this experiment, a Kinova Gen3 7DOF robot (Kinova Robotics, Canada) equipped with a six-axis force-torque sensor, OnRobot HEX QC (OnRobot, Denmark), at the end-effector to measure the contact force was employed. The tool side of the sensor was equipped with a probe with a roller end to ensure low friction forces. This setup is shown in Fig. 4 (b). A straight line from the distal phalanx to the proximal phalanx of the middle finger of the hand phantom was used as the exploration region with the robot moving at a speed of 5mms^{-1} along this line. For both surfaces, two sets of experiments were done, the first one with a ‘certain reference’, by providing z_r to coincide with the desired trajectory which would provide a 10N desired contact force, and the second one with an ‘uncertain reference’, by providing z_r below the desired trajectory. The response to both references was tested with the designed FVIC, a VET-based VIC with tank energy range [0.2, 1500] J, and a constant impedance controller (CIC) for which K_U and D_L were set as its constant stiffness and damping parameters, respectively, for comparison. Since the critical damping condition made the VET highly unstable, the damping parameter for VET was also set constant at D_L. At the beginning of the experiments, the robot end-effector started approximately 1 cm above the surface of the hand phantom to demonstrate the response of the controller to collisions.

Fig. 4. Experiment setup: (a) hand phantom and process path, (b) the robot interacting with the hand phantom; and experiment results for FVIC compared with CIC and VET: z-position variations for (c) ‘certain’ and (d) ‘uncertain’ references, force variations for (e) ‘certain’ and (f) ‘uncertain’ references, and comparison of (g) stiffness and (h) damping variations in VIC methods when following ‘certain’ and ‘uncertain’ references.

［图4：(e) 确定参考下初始峰值 CIC 约 19 N、VET 约 18 N、FVIC 约 12 N，之后均在 10 N 附近；(f) 不确定参考下初始峰值 CIC、VET 约 35 N，FVIC 约 20 N，其后 CIC 约 22–27 N、VET 约 15–17 N、FVIC 由约 20 N 逐渐降至约 8–10 N；(g) 刚度上限 5×10^4 N/m；(h) FVIC 不确定参考下阻尼峰值约 3×10^7 Ns/m。横轴为 Sub-region Number 0–20。］

The controller was implemented using the Kinova Kortex API in C++ on a Windows 10 (11th Gen Intel Core i7 2.80 GHz, 16 GB RAM) computer. The Cartesian velocity controller of the Kinova robot was used to implement the desired dynamics by calculating the end-effector’s velocity using (3). The parameters of the FVIC controller were set up as in Table I: Parameters. The low-level communication loop of the robot operated at a 1kHz frequency while the high-level control loop for FVIC averaged around 12Hz.

The position and force variations in the experiment with the ‘certain’ reference are shown in Figs. 4 (c) and 4 (e) while the results for the ‘uncertain’ reference are given in Figs. 4 (d) and 4 (f). The robot’s stiffness variation during FVIC and VET methods, and the damping variation during the FVIC method are shown in Figs. 4 (g) and 4 (h), respectively. The quantitative results are given in Table I: Experiment Results.

The experiment results show that the FVIC method proposed in this letter can reduce the contact forces and oscillations compared to VET and CIC methods when the reference trajectory is uncertain. It further shows that when the certainty becomes high, the FVIC controller can follow the trajectory with a better accuracy compared to VET and CIC methods. From both sets of results, it can be further seen that FVIC minimizes overshoots when initiating contact with the surface by overdamping the system.

# V. CONCLUSION

This letter proposes a novel variable impedance controller where the adaptations of the stiffness and damping parameters are implemented based on the contact force. This method is targeted towards contact-rich learning control applications where the uncertainty of the reference trajectory is high at the beginning, thus the safety of the contact dynamics is at risk. The proposed FVIC method ensures that the robot’s stiffness is reduced during high contact forces. However, this change in stiffness can increase the instability of the contact dynamics. Therefore, the FVIC further changes the robot’s damping based on the rate of change of contact force, thus stabilizing the system. The proposed method is inherently passive; thus, it is devoid of the need for virtual energy tanks to implement passivity. This is an advantage as virtual energy tanks compromise the contact performance in trying to maintain passivity. The simulations and experimental results show that FVIC can ensure contact safety without compromising the performance.

One limitation of this method is that FVIC relies on force-response due to the elasticity of the environment; it is not applicable to tasks on plastic materials. Additionally, the current update functions do not account for the delays resulting from slower high-level control loop frequencies. Thus, in the future, stability conditions will be incorporated with delay compensation for a robust solution. Another limitation is the requirement to manually tune the K_L, K_U, and D_L parameters, depending on the desired force and surface stiffness. Furthermore, the current implementation of FVIC is limited to a single DOF. In expanding this to multi-DOF scenarios, the challenge of mitigating the effect of unaccounted forces, such as friction, in determining the correct stiffness variation direction should be explored.

（附录略）
