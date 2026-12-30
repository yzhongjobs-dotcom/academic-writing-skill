# IV. SIMULATIONS

To verify the effectiveness of our control scheme, three numerical simulations are carried out. The robot's dynamic model is similar to [Ref-34]. The mechanical structure of a three-axis mobile manipulator is shown in Fig. 10(b). The physical parameters of the robots are taken as $r = 0.065$ m and $L_0 = 0.1$ m. The mass of the robot is $m_c = 3$ kg, and the wheel is $m_w = 0.1$ kg. The moment of inertia $I_c = 1.625$ kg · m², $I_w = 0.005$ kg · m², and $I_m = 0.0025$ kg · m² and the gravitational constant $g = 9.8$ m / s². The length and width of the robot chassis are 0.15 m, and the height $h$ is 0.1 m. The length of each joint is $L_1 = 0.2$ m, $L_2 = 0.3$ m, and $L_3 = 0.15$ m, and the radius is 0.025 m. The bounds are $q_a^+ = -q_a^- = [\frac{\pi}{2}, \frac{\pi}{2}, \frac{\pi}{2}]^T$ rad and $\dot{\xi}^+ = -\dot{\xi}^- = [2.5, 2.5, 2.5, 2.5, 2.5]^T$ m/s or rad/s. In each case, the simulations have the same initial pose $q_v(0) = [0, 0, \pi/3]^T$, $q_a(0) = [0, \pi/3, -\pi/8]^T$ and desired end-effector trajectory $O_{er} = [0.26 + 0.45t, 0.38, 0.31]^T$. There are two obstacles. The first obstacle is an infinitely long cylinder with a radius of 0.025 m, perpendicular to the $x$-axis, and its $x = 0.47, z = 0.4$, which is used to demonstrate the effect of the method on the avoidance of obstacles above the moving platform. According to the radius of obstacle 1 and the manipulator, the obstacle avoidance thresholds are $d_1 = 0.05$ m and $d_2 = 0.3$ m. The second obstacle is placed on the ground at $x = 4, y = 0.55, z = 0$, and its radius is 0.15 m. The second obstacle can reflect the obstacle avoidance effect of the moving platform. The obstacle avoidance thresholds are $d_1 = 0.3$ m and $d_2 = 0.6$ m.

[Fig. 10: Experimental facilities. (a) Control system of the WMMR. (b) Mechanical structure of the two-axis mobile manipulator.]

## A. Test of the Obstacle Avoidance Function

This subsection discusses the effect of HQP-PPC on obstacle avoidance by turning ON and OFF the obstacle avoidance function. The control gains in HQP-PPC are chosen as $K_e = 0.001$, $K_o = 4$, and $K_\xi = \mathrm{diag}([6, 6, 4, 2, 2])$. The gain of the first QP solver in [Ref-17] is 1000, and that of the second QP solver is 500. The parameters of the PPF are $\rho_{0o} = 0.2$, $\rho_{\infty o} = 0.005$, $\rho_{0\xi} = 0.6$, $\rho_{\infty\xi} = 0.1$, $\delta_o = \delta_\xi = 1$, $T_o = T_\xi = 5$, and $k_{to} = k_{t\xi} = 1$.

The simulation cases are as follows.

*1) HQP-PPC-AO2:* Turn ON all obstacle avoidance functions to avoid all obstacles.

*2) HQP-PPC-AO1:* Turn ON the first obstacle avoidance function to avoid the first obstacle.

*3) HQP-PPC-NAO:* Turn OFF all obstacle avoidance functions and not avoid obstacles.

Fig. 4(a)–(c) shows the trajectory of the WMMR by using HQP-PPC. The WMMR will certainly collide with obstacles if the obstacle avoidance function is not performed, which can also be seen from the distance between the obstacles and the critical points in Fig. 4(d) and (e). As shown in Fig. 5, the velocity, position, and tracking error constraints are not violated in HQP-PPC-AO2.

[Fig. 4: Simulation results of HQP-PPC. (a) Trajectory of the WMMR in HQP-PPC-AO2. (b) Trajectory of the WMMR in HQP-PPC-AO1. (c) Trajectory of the WMMR in HQP-PPC-NAO. (d) Distance 1 between the robot and obstacle. (e) Distance 2 between the robot and obstacle.]

[Fig. 5: Simulation results of HQP-PPC-AO2. (a) Velocity of the WMMR. (b) Joint angles of the manipulator. (c) Control input. (d) Tracking errors.]

## B. Test of the HQP Function

This subsection serves to show the performance of HQP. In this subsection, the two commonly used inverse kinematics methods QP [Ref-4] and GWLN [Ref-22] are used for comparison. It should be noted that these two methods operate in kinematics, and there are no disturbances in the simulation that affect the performance of these two methods.

*1) Quadratic programming (QP):* As shown in Fig. 6(a), the QP method is not effective in trajectory tracking of the WMMR with low redundancy. None of the obstacles can be successfully avoided, especially obstacle 2, which directly affects the trajectory tracking of the end effector. This is because the inequality constraint (28) (or [Ref-4, inequality (9)]) does not directly provide the force to move away from the obstacle and may cause critical points to stop, which conflicts with the trajectory tracking and makes the whole system out of control. On the other hand, the *sign* function makes the velocity discontinuous, as seen in Fig. 6(b); even at relatively stable 0–5 s, the velocity curves are discontinuous, making control at the dynamic level very difficult. In Fig. 6(c), the joint angles of the manipulator are shown. Note that the velocity and position constraints are not violated when the robot is out of control, which is due to the characteristics of LVI-PDNN.

[Fig. 6: Simulation results of QP. (a) Trajectory of the WMMR. (b) Velocity of the WMMR. (c) Joint angles of the manipulator.]

*2) General weighted least-norm (GWLN):* Fig. 7(a) shows the trajectory of the WMMR using the GWLN method, which shows good performance in tracking. However, due to the shortcomings of the GWLN method, the robot inevitably enters a singularity when it approaches obstacles, which leads to the failure of obstacle avoidance. Due to the singularity, the velocity increases sharply near the obstacles in Fig. 7(b). Therefore, this method must be used with great caution in practical applications. At approximately 10 s in Fig. 7(c), the position is outside of the constraint due to the sudden increase in velocity.

[Fig. 7: Simulation results of the GWLN. (a) Trajectory of the WMMR. (b) Velocity of the WMMR. (c) Joint angles of the manipulator.]

In summary, without HQP, neither single-layer QP nor the GWLN can achieve good obstacle avoidance and obtain a satisfactory solution to inverse kinematics.

## C. Test of the PPC Function

This subsection discusses the effect of PPC, in which the two common dynamics control methods, adaptive robust control (ARC) [Ref-6] and fuzzy logic control (FLC) [Ref-36], are used for comparison.

If the PPF is not applied, not only can the end-effector tracking accuracy shown in Figs. 8(a) and 9(a) not be guaranteed but the velocity constraints shown in Fig. 8(b) and Fig. 9(b) are also violated because the velocity tracking error bound cannot be determined in advance.

[Fig. 8: Simulation results of ARC. (a) Tracking errors. (b) Velocity of the WMMR.]

[Fig. 9: Simulation results of FLC. (a) Tracking errors. (b) Velocity of the WMMR.]

# V. EXPERIMENTS

To verify the effectiveness of our method, comparative experiments are performed. The experimental apparatus is shown in Fig. 10(a). The host computer obtains the position of the mobile platform via OptiTrack and reads the encoder to obtain the joint angle and velocity of the WMMR. The communication frequency between the host computer and the WMMR is 70 Hz. Since the chatter in the velocity data collected by the sensor affects the control effect, median filtering is performed on all velocity signals.

Since the robot may violate constraints in the comparison experiment, we set $\dot{\xi}^+ = -\dot{\xi}^- = [1, 1, 1, 1, 1]^T$ m/s or rad/s in the experiments for safety. The initial pose is $q_v(0) = [-1.35, 0.65, 0]^T$, $q_a(0) = [0, 0, 0]^T$, and the desired end-effector trajectory is $O_{er} = [0.35 - 3.6\cos(\pi t/8)/\pi, 0.15 - 3.6\sin(\pi t/8)/\pi, 0.45 + 0.1\cos t]^T$. We set up two obstacles. The first obstacle is placed on the ground at $[0.1, -0.85, 0]$, and its radius is 0.15 m. The second obstacle is infinitely long with a radius of 0.025 m, perpendicular to the $x$-axis, and one end of the stick is $[-0.5, 1.0, 0.35]$. The obstacle avoidance thresholds are $d_1 = 0.05$ m and $d_2 = 0.3$ m.

## A. Test of the Obstacle Avoidance Function

The control gains in HQP-PPC are chosen as $K_e = 0.001$, $K_o = 0.1$, and $K_\xi = \mathrm{diag}([0.6, 0.6, 0.4, 0.2, 0.2])$. The parameters of the PPF are $\rho_{0o} = 1.2$, $\rho_{\infty o} = 0.02$, $\rho_{0\xi} = 0.6$, $\rho_{\infty\xi} = 0.1$, $\delta_o = \delta_\xi = 1$, $T_o = T_\xi = 10$, and $k_{to} = k_{t\xi} = 0.1$. The gain of the first QP solver in [Ref-17] is 100, and the second is 50.

As with the simulations, there are three cases in this subsection: HQP-PPC-AO2, HQP-PPC-AO1, and HQP-PPC-NAO. Fig. 11 shows the trajectory of the WMMR in these three cases. It can be seen that two obstacles collide when the robot turns OFF the obstacle avoidance function, and each obstacle is successfully avoided when the obstacle avoidance function is turned ON. The experimental results of HQP-PPC-AO2 are shown in Fig. 12. Fig. 12(a) shows the velocity, which verifies the superiority of the proposed method in implementing the physical constraints of the robot. Fig. 12(d) shows the tracking errors, which reflects the high accuracy of our method. Fig. 12(b) shows the joint angles of the manipulator. Fig. 12(c) shows the control input.

[Fig. 11: Experimental trajectory of the WMMR by using HQP-PPC. (a) HQP-PPC-AO2. (b) HQP-PPC-AO1. (c) HQP-PPC-NAO.]

[Fig. 12: Experimental results of HQP-PPC-AO2. (a) Velocity of the WMMR. (b) Joint angles of the manipulator. (c) Control input. (d) Tracking errors.]

## B. Test of the HQP Function

In this subsection, we set the motors to velocity mode and used QP to determine the reference velocity.

Fig. 13 shows the WMMR velocity and the reference velocity planned through QP. The reference velocity $\xi_r$ varies greatly. Although the reference velocity satisfies the velocity constraint, the actual velocity violates it. As shown in Fig. 16, the robot successfully avoided the first obstacle but collided with the second obstacle.

[Fig. 13: Experimental results of QP. (a) Velocity of the WMMR. (b) Reference velocity $\xi_r$ by solving QP.]

[Fig. 16: Distances between the robot and the obstacle in the experiment. (a) Distance 1. (b) Distance 2.]

## C. Test of the PPC Function

In this subsection, similar to the simulation, ARC and FLC were used instead of PPC. Figs. 14 and 15 show the velocity and tracking error of ARC and FLC, respectively. Compared with Fig. 12(a) and (d), PPC has better tracking accuracy and meets the velocity constraints.

[Fig. 14: Experimental results of ARC. (a) Velocity of the WMMR. (b) Tracking errors.]

[Fig. 15: Experiment results of FLC. (a) Velocity of the WMMR. (b) Tracking errors.]
