## IV. EXPERIMENTS

The comparative experiments are performed for the following purposes.

1) To show that the RBF NN compensation is effective to improve the tracking performance, in comparison with typical PD control without compensation.
2) To demonstrate that the wave variable technique enhanced master-slave teleoperation system remains stable in the presence of various time delays.
3) To illustrate the seamless combination of neural control scheme and wave variable technique for teleoperation system.

### A. Experiment Platform

The experimental platform is set up with the TouchX haptic device and a computer connected to it, as well as the slave robot Baxter simulated using MATLAB Robotics Toolbox (see Figs. 8 and 9). The human operator moves the stylus of the TouchX joystick, through which the desired trajectory is sent to the simulated communication channels and the contact force between the simulated robot and the environment is regulated. Through the communication channels, the desired position of the slave robot is passed to the simulated left arm of the Baxter robot.

[Fig. 8: Experiment platform of the master-slave teleoperation system (photo taken at South China University of Technology).]

[Fig. 9: Simulated slave robot.]

### B. Trajectory Tracking Under Different Controllers

First the controller for the slave robot is designed as a typical PD controller. A desired trajectory set by the master device (TouchX) for the slave robot (simulated Baxter robot arm) is designed, which requires the human operator to move the stylus of the master joystick from an initial position to the minimum value along the $x$ direction, then to the maximum value along the $x$ direction and finally restore back to the initial position, for a time span of 0–3 s. Then, the human operator performs the same motion along the $y$ direction for 3–6 s, and along the $z$ direction for 6–9 s. The trajectory tracking result for the slave robot with the conventional PD controller is shown in Fig. 10.

[Fig. 10: Trajectory of the master device (solid) and the slave (dashed) with the conventional PD controller.]

Then, the RBF NN control is added on top of the basic PD controller to compensate for the uncertain nonlinear dynamics. In this experiment, the first 10 s is reserved for NN training. At 10–19 s the human operator repeats the process of the last experiment. In comparison to the tracking performance of two experiments shown in Figs. 10 and 12, after adding the RBF NN controller, the tracking performance of the slave robot is much improved. The reason can be found from the weights of the NN shown in Fig. 11. It is clear that the weights for different joints converge to different values, among which the values of the normed weights for joints $S1$, $W0$, and $W2$ are close to 0, for they are almost not affected by gravity during the movement of the robot. This means that the uncertain dynamics of these three joints have been fully compensated by the NN, whereas the larger weights of the other joints indicate the uncertainties that still remain. Therefore, the improvement of the tracking performance mainly comes from the NN compensation for joints $S1$, $W0$, and $W2$.

[Fig. 11: Norm of NN weights for each joint of the slave robot during NN training.]

[Fig. 12: Trajectory of the master device (solid) and the slave (dashed) with the RBF NN compensation.]

### C. Trajectory and Force Reflection Under Different Communications

Under the circumstances of time-varying delays, the system is very likely to become unstable and uncontrollable. In this section, we test the wave variables technique in the communication of the teleoperation system, and then perform comparison with the other set of experiment without using the wave variables. The added time delays $T_1$ and $T_2$ in the experiment are illustrated in Fig. 13, and the force reflection to the human operator in Fig. 7 is calculated by $F_{\mathrm{fb}} = K_{\mathrm{fb}}(x_s - x_m)$.

[Fig. 13: Varying time delays $T_1$ (solid) and $T_2$ (dashed).]

The human operator is required to repeat the movement twice of the last experiment, one with wave variables in the communication channels and the other without, while the slave controller with the RBF NN compensation is kept the same. The trajectory tracking performances of the two comparative experiments are shown in Figs. 14 and 15. With the wave variables, the slave robot follows the master device stably under the time-varying delays, whereas without the wave variables, the trajectory of the slave robot oscillates and deviates from that of the master device.

In the force reflection experiment, a rigid workpiece similar to a wall is set up and installed along the $x$ direction, as shown in Fig. 9. In the first 3 s both the master device and the slave robot are in free motion. Then the master begins to move toward the place where the slave will get in touch with the workpiece and the contact will last for about 10 s. During the contact with the workpiece, the slave robot almost does not move, and the environmental force applied on the slave robot converges to a set value, and the operator holds the master device with a constant force. Then, the operator moves the master joystick back in free motion, and the slave robot leaves the workpiece and tracks the master's motion under the time-varying delays. The trajectories along the $x$ direction of the master device and of the slave telerobot and the force reflections with time-varying delays and the wave variables are shown in Fig. 16. The oscillation as can be seen is due to the process of force feedback before and after the contact.

[Fig. 14: Trajectory of the master device (solid) and the slave (dashed) with time-varying delayed communication, using wave variable technique.]

[Fig. 15: Trajectory of the master device (solid) and the slave (dashed) with time-varying delayed communication, without using the wave variable technique.]

[Fig. 16: (Top) Trajectories along the $x$ direction of the master device (solid) and of the slave (dashed) with time-varying delayed communication, using wave variable technique. (Middle) Environmental force to the slave robot. (Bottom) Force reflections to the master device along the $x$ direction with time-varying delayed communication, using wave variable technique.]
