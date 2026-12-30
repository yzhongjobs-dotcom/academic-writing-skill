## IV. VALIDATION OF THE PROPOSED METHOD

### A. Simulations

The FVIC method was validated using simulations in MATLAB (ver. R2024b) environment. For this, a 2D depiction of a surface with the rest position varying according to $z_e = 0.01\sin(10x) + 0.05$ was used. Since the FVIC is compared against the safety of the contact dynamics, a stiff surface with a model $F = 2 \times 10^6 (z_e - z)^{3/2}$ was considered. The desired force ($F_d$) was set as 10N, while a reference of $z_r = 0.01\sin(10x) + 0.0003\sin(100x) + 0.049$ was set to depict the uncertainty of the reference position. Three sets of simulations were conducted to compare the following cases.

- *FVIC case:* FVIC with $K$, $D$ varying as in (4) and (5)
- *VET case:* a VET-based VIC similar to the method described in [Ref-20] where $K$ is updated based on (4) (without the hard constraint described in theorem 1) while $D$ is updated based on $D = 2\sqrt{KM}$ to maintain the critical damping condition
- *No-passivity case:* a VIC with $K$ updated as in (4) with constant $D$ and no VET (no passivity implementations)

For all three cases, the closed-loop dynamics model described in (3) was used. The simulation parameters were selected as in Table I: Parameters with $t_s = 0.01$s. To ensure that the end-effector goes quickly to the in-contact state from the free space, only for $F < 1$N range, $D_L$ and $\beta$ were selected as 500Nsm$^{-1}$ and 100. These parameters were selected through trial and error, first selecting stiffness and damping parameters that can perform position tracking accurately during constant impedance control as $K_U$ and $D_L$, and then selecting a stiffness parameter that can provide a safe contact force during constant impedance control as $K_L$. For the VET case, the upper and lower limits of the energy tank were selected as 0.5J and 5J, respectively. The initial energy level of the energy tank was selected to be 0.605 J. For all three cases, the initial position of the end-effector was set to be in free space (at $z = 0.055$ m). The results of this simulation are presented in Fig. 2 and Table I: Simulation Results. The sub-figures at Fig. 2 (a) show that the contact forces during uncertain reference are maintained below 31N by the FVIC method while showing smoother motions indicated by smaller $\max[\dot F]$. Meanwhile, higher forces and high frequency oscillations can be seen at the beginning of the VET case (Fig. 2 (b)). No-passivity case shows how the changes in stiffness affect the overall system's stability when there are no passivity implementations set in place (Fig. 2 (c)). This shows that when there's uncertainty in the reference trajectory, FVIC is capable of maintaining low contact forces while not compromising the performance, unlike the traditional methods.

**TABLE I: PARAMETERS AND RESULTS OF SIMULATIONS AND EXPERIMENTS**

Parameters

| | $M$ (kg) | $K_U$ (Nm$^{-1}$) | $K_L$ (Nm$^{-1}$) | $\mu$ | $\lambda$ | $D_L$ (Nsm$^{-1}$) | $\beta$ |
|---|---|---|---|---|---|---|---|
| Simulation | 10 | $5 \times 10^6$ | $1 \times 10^4$ | 4 | 12 | $5 \times 10^3$ | 1 |
| Experiment | 10 | $5 \times 10^4$ | $1 \times 10^3$ | 4 | 14 | $2.5 \times 10^4$ | 5000 |

Simulation Results

| | Uncertain Reference: $\max[F]$ (N) | Uncertain Reference: $\max[\dot F]$ (N/s) | Certain Reference: RMSE (N) |
|---|---|---|---|
| FVIC | 30.8 | 382.3 | 0.18 |
| VET | 91.4 | 8498.3 | 1.05 |

Experiment Results

| | Uncertain Reference: FVIC | Uncertain Reference: VET | Uncertain Reference: CIC | Certain Reference: FVIC | Certain Reference: VET | Certain Reference: CIC |
|---|---|---|---|---|---|---|
| RMSE (N) | 4.45 | 9.01 | 14.45 | 1.83 | 2.73 | 2.06 |
| $\max[F]$ (N) | 20.3 | 35.06 | 34.62 | 12.42 | 18,38 | 19.28 |

Note: RMSE = Root mean square error

[Fig. 2: The results for the simulation of the three cases for uncertain reference: (a) FVIC case, (b) VET case, (c) No-passivity case. The Roman sub-figure numbers (i), (ii), (iii), and (iv) refer to the variations of $z$-position, contact force, robot's stiffness ($K$), and robot's damping ($D$), respectively.]

To demonstrate the accurate path following capability of the proposed method under the certain reference trajectory, another simulation was done by setting the reference trajectory to coincide with the desired trajectory which should provide the desired contact force of 10N. The results for FVIC case and VET case are presented in Fig. 3 and Table I: Simulation Results.

[Fig. 3: The contact force results for the simulation performed by giving a certain reference trajectory to coincide with the desired trajectory: (a) FVIC case, (b) VET case.]

From both simulations, it is evident that the VET method compromises the performance in trying to maintain passivity, while FVIC is capable of performing well when there's certainty in the reference trajectory and maintaining safe contact when there's uncertainty in the reference trajectory.

### B. Experiments

To further validate the proposed FVIC method's ability to prioritize safety in uncertainty and trajectory tracking performance in certainty, we tested this method using an experimental setup that emulated an ultrasound scanning scenario of a human hand using a hand phantom 3D printed with flexible thermoplastic polyurethane (TPU) material. This hand phantom is shown in Fig. 4 (a).

[Fig. 4: Experiment setup: (a) hand phantom and process path, (b) the robot interacting with the hand phantom; and experiment results for FVIC compared with CIC and VET: z-position variations for (c) 'certain' and (d) 'uncertain' references, force variations for (e) 'certain' and (f) 'uncertain' references, and comparison of (g) stiffness and (h) damping variations in VIC methods when following 'certain' and 'uncertain' references.]

For this experiment, a Kinova Gen3 7DOF robot (Kinova Robotics, Canada) equipped with a six-axis force-torque sensor, OnRobot HEX QC (OnRobot, Denmark), at the end-effector to measure the contact force was employed. The tool side of the sensor was equipped with a probe with a roller end to ensure low friction forces. This setup is shown in Fig. 4 (b). A straight line from the distal phalanx to the proximal phalanx of the middle finger of the hand phantom was used as the exploration region with the robot moving at a speed of 5mms$^{-1}$ along this line. For both surfaces, two sets of experiments were done, the first one with a 'certain reference', by providing $z_r$ to coincide with the desired trajectory which would provide a 10N desired contact force, and the second one with an 'uncertain reference', by providing $z_r$ below the desired trajectory. The response to both references was tested with the designed FVIC, a VET-based VIC with tank energy range [0.2, 1500] J, and a constant impedance controller (CIC) for which $K_U$ and $D_L$ were set as its constant stiffness and damping parameters, respectively, for comparison. Since the critical damping condition made the VET highly unstable, the damping parameter for VET was also set constant at $D_L$. At the beginning of the experiments, the robot end-effector started approximately 1 cm above the surface of the hand phantom to demonstrate the response of the controller to collisions.

The controller was implemented using the Kinova Kortex API in C++ on a Windows 10 (11th Gen Intel Core i7 2.80 GHz, 16 GB RAM) computer. The Cartesian velocity controller of the Kinova robot was used to implement the desired dynamics by calculating the end-effector's velocity using (3). The parameters of the FVIC controller were set up as in Table I: Parameters. The low-level communication loop of the robot operated at a 1kHz frequency while the high-level control loop for FVIC averaged around 12Hz.

The position and force variations in the experiment with the 'certain' reference are shown in Figs. 4 (c) and 4 (e) while the results for the 'uncertain' reference are given in Figs. 4 (d) and 4 (f). The robot's stiffness variation during FVIC and VET methods, and the damping variation during the FVIC method are shown in Figs. 4 (g) and 4 (h), respectively. The quantitative results are given in Table I: Experiment Results.

The experiment results show that the FVIC method proposed in this letter can reduce the contact forces and oscillations compared to VET and CIC methods when the reference trajectory is uncertain. It further shows that when the certainty becomes high, the FVIC controller can follow the trajectory with a better accuracy compared to VET and CIC methods. From both sets of results, it can be further seen that FVIC minimizes overshoots when initiating contact with the surface by overdamping the system.
