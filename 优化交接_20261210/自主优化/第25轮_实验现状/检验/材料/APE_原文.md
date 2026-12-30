# V. SIMULATION AND EXPERIMENT STUDY

To illustrate the effectiveness of the proposed algorithms, simulations and experiments are carried out based on a 7-DOF Baxter robot arm as shown in Fig. 3.

[Fig. 3: Overlook of the Baxter robot.]

## A. Kinematics FT Estimation and Verification

### 1) Simulation Setup:

The coordinate frames of the 7-DOF Baxter robot are shown in Fig. 3. For a chain of revolute joints, the DH notation was used to build the kinematics model as listed in Table II, and the nominal values are $a_1 = 0.069$, $a_3 = 0.069$, $a_5 = 0.01$, $d_3 = 0.36435$, $d_5 = 0.37429$, and $d_7 = 0.22953$. These parameters are assumed to be unknown and will be estimated using the FT adaptation law (12). During the kinematic estimation, the Baxter robot would run in the position control module such that the velocity of each joint is stable and bounded.

TABLE II: DH CONVENTION TABLE OF THE BAXTER LEFT ROBOTIC ARM

| Link $i$ | $\theta_i$ (deg) | $d_i$ (m) | $a_{i-1}$ (m) | $\alpha_{i-1}$ (rad) |
|---|---|---|---|---|
| 1 | $q_1$ | 0 | 0 | 0 |
| 2 | $q_2 + \pi/2$ | 0 | $a_1$ | $-\pi/2$ |
| 3 | $q_3$ | $d_3$ | 0 | $\pi/2$ |
| 4 | $q_4$ | 0 | $a_3$ | $-\pi/2$ |
| 5 | $q_5$ | $d_5$ | 0 | $\pi/2$ |
| 6 | $q_6$ | 0 | $a_5$ | $-\pi/2$ |
| 7 | $q_7$ | $d_7$ | 0 | $\pi/2$ |

The Baxter robot is commanded to track the reference trajectory $q_{di} = a_i \cos(0.3t + b_i\pi) + c_i$, where $a_1 = a_2 = 0.1$, $a_3 = a_4 = 0.3$, $a_5 = a_6 = a_7 = 0.5$, $b_1 = 0$, $b_2 = 0.4$, $b_3 = 0.1$, $b_4 = 0.3$, $b_5 = 0.6$, $b_6 = 0.8$, $b_7 = 0.5$, $c_1 = 0.2$, $c_2 = 0.15$, $c_3 = c_4 = -0.1$, $c_5 = c_6 = c_7 = 0$, which is excited during the period 0–12 s and 18–24 s, and remains unchanged during 12–18 s. The gains are set to $\vartheta = 0.015$, $\Gamma = 0.025$, $l_1 = 0.01$. The initial values of the estimated parameters are selected to $\hat{\theta}(0) = [0.05, 0.05, 0.05, 0.2, 0.19, 0.1]^T$.

### 2) Simulation Results:

Results of the kinematic estimation are shown in Figs. 4–7. Fig. 4 illustrates the joint velocities of the robot, which satisfied the IE condition. We can see that $\dot{q}_i$ is excited during the time interval 0–12 s and 18–24 s, and during the period 12–18 s the inputs stay the same. Parameters estimation performance is shown in Fig. 5, and the tracking errors are shown in Fig. 6. It can be seen from Fig. 5 that all the estimated DH parameters (solid line "−") converge to their true values (dashed line "−−") with fast convergence rate. Even the inputs are keeping silent for a short period of time, the proposed algorithm can still guarantee the estimation performance. Comparing with the adaptive gradient descent method as shown in Fig. 5, the estimation performance of the proposed FT algorithm is much better in both convergence speed and accuracy. Fig. 7 shows the profile of the minimum eigenvalue of the auxiliary matrix $\mathcal{D}$.

[Fig. 4: Input signals with IE.]

[Fig. 5: Convergence of the estimate parameters in the interval time.]

[Fig. 6: Tracking performance.]

[Fig. 7: Minimum eigenvalue of the auxiliary matrix $\mathcal{D}$.]

As shown in Fig. 7, the minimum eigenvalue of the $\mathcal{D}$ rises during the periods 1–12 s and 18–24 s, and reaches to the peak at about 24 s, which verified the satisfaction of IE condition. This also shows that the proposed algorithm could effectively work under the interval exciting inputs.

### 3) Robustness Verification and Experiment:

To further show the effectiveness of our proposed estimation algorithm, robustness tests are conducted by adding unknown external disturbances to the system model. In some practical applications, uncertainties may inevitably exist in the measurement of end-effector position, e.g., the camera-based object tracking system may easily be affected by environmental noises. In the comparative studies, we conduct the test by adding the white noises with different intensity to the measured end-effector position. The external disturbance is chosen to be $d(t) = \sigma w(t)$, where $\sigma$ is the degree of intensity, and $w(t)$ is the white Gaussian noise with the power of 1 dBW. For fair comparisons, the parameters in the adaptive estimation are chosen the same and robot is tracking the same trajectories.

The simulation results are depicted as shown in Figs. 8–13. The disturbances added on the measured end-effector position are shown in Figs. 8, 10, and 12, with $\sigma$ chosen to be $\sigma = 0.005$, $\sigma = 0.01$, and $\sigma = 0.02$. It can be observed from the figures that the maximum deviations added on the measured positions are about $\pm 2$ cm, $\pm 4$ cm, and $\pm 6$ cm, respectively. The parameters estimation performance are shown in Figs. 9, 11, and 13. We can see from the figures that the parameters of three groups are observed with satisfactory convergence rate and accuracy, even in the presence of external disturbances.

[Fig. 8: Added disturbances on the end-effector position $\sigma = 0.005$.]

[Fig. 9: Kinematics estimation performance with the disturbance $\sigma = 0.005$.]

[Fig. 10: Added disturbances on the end-effector position ($\sigma = 0.01$).]

[Fig. 11: Kinematics estimation performance with the disturbance ($\sigma = 0.01$).]

[Fig. 12: Added disturbances on the end-effector position ($\sigma = 0.02$).]

[Fig. 13: Kinematics estimation performance with the disturbance ($\sigma = 0.02$).]

In addition, experiments have been further performed based on the left robotic arm of a real Baxter robot, as shown in Fig. 3. In the experiment, the robot is commanded to track a set of sinusoidal and cosine trajectories depicted in Fig. 14. The estimation results are shown in Fig. 15. We can see from the figure that most of the estimated parameters are close to the nominal values (dashed line) and observed with satisfactory convergence performance. Thus, the robustness of the proposed estimation algorithm can be verified.

[Fig. 14: Trajectories of the joint angles.]

[Fig. 15: Kinematics estimation performance of the experiments.]

## B. Adaptive FT Dynamics Estimation and Control

A numerical experiment is further conducted to verify the dynamic parameters estimation. The initial NE model of Baxter robot contains 70 inertial parameters. After MR, these parameters are recombined into 43 parameters with 22 absolutely identifiable parameters and 21 linear combinations of the linearly identifiable parameters. Periodic and bandlimited excitation joint reference trajectories $\ddot{q}_d$, $\dot{q}_d$, $q_d$ are generated by using the Fourier expansion to guarantee the excitation condition [Ref-15].

The control gains are chosen as $k_1 = \mathrm{diag}\,[320, 185, 40, 42, 5, 10, 0.38]$, $k_2 = \mathrm{diag}\,[26, 19, 3, 5, 0.4, 0.75, 0.03]$. The gains of the adaptation law are selected to be $\Gamma_d = 20$ and $\delta = 2$. The initial parameters of $\hat{\Phi}_r$ are selected to be zero. The initial states of $q$, $\dot{q}$, and $\ddot{q}$ are set to zero.

The estimation results are depicted as shown inFigs. 16–25, where Figs. 16–22 show the robot tracking performance and Figs. 24 and 25 show the parameters estimation performance. We can see from the figures that the robot follows the reference trajectories well by using our proposed finite-time estimation algorithm, and satisfactory transient performances are observed.

[Fig. 16: Tracking performance of Joint 1.]

[Fig. 17: Tracking performance of Joint 2.]

[Fig. 18: Tracking performance of Joint 3.]

[Fig. 19: Tracking performance of Joint 4.]

[Fig. 20: Tracking performance of Joint 5.]

[Fig. 21: Tracking performance of Joint 6.]

[Fig. 22: Tracking performance of Joint 7.]

[Fig. 23: RMSE of the tracking error.]

[Fig. 24: Estimation performance of the inertial parameters with the proposed method.]

[Fig. 25: RMSE of the estimated inertial parameters.]

To further verify the effectiveness of the proposed algorithm, comparison studies have been carried out based on a PID controller, an adaptive controller in [Ref-26], and the proposed controller, respectively. The comparative results are depicted in Figs. 16–23. As seen from the figures, although stable tracking performance can be obtained by all three types of controllers, the tracking errors of the PID control (dashed-dotted line "−.") are relatively large, and the control performance of the FT method is superior to the PID controller in both transient and steady stages. Comparing with the adaptive controller, the tracking errors under the proposed controller converged faster than the adaptive control method and are observed with better transient control performance. This is because that the MR algorithm used in this paper can reduce the redundant information of the NE robot dynamic model and result in better estimation performance. Fig. 23 shows the profile of the root-mean-square error (RMSE) of tracking errors of the seven joints. We can see clearly from the figure that both steady-state and transient errors are improved than the other two, which verify the effectiveness of the proposed controller.

To further validate the parameter estimation performance, the RMSE of the estimated parameters is introduced as $e_{\mathrm{RMSE}} = \sum_{i=1}^{n} \sqrt{(\hat{\Phi}_i - \Phi_i)^2/n}$, where $n$ is the parameters number. The parameters estimation performance is depicted as shown in Figs. 24–25. As seen from Fig. 24, all the estimated inertial parameters could converge to a small bound of their true values in a short time, whereas in Fig. 25, the two subfigures show that the profiles of RMSE converge to a small neighborhood around zero. Comparisons of the parameter estimation performance have also been carried out based on our proposed FT estimated algorithm and the adaptive estimation method in [Ref-26]. The details of the estimated parameters are shown in Table III, where the real values, the parameters estimated by using our proposed finite-time algorithm, and adaptive estimation method in [Ref-26] have been presented, respectively. We can see from Table III that the parameters estimated by using our proposed method is close to the real dynamic parameters, and has more estimation accuracy than conventional adaptive estimation method.

TABLE III: ESTIMATION PERFORMANCE OF DYNAMIC PARAMETERS

| No. | Real | Proposed | Adaptive |
|---|---|---|---|
| 1 | 0.0689 | 0.1322 | 0.0864 |
| 2 | -0.2773 | -0.6104 | -1.4653 |
| 3 | -4.1237 | -4.0514 | -3.4160 |
| 4 | 1.5528 | 1.5552 | 1.3533 |
| 5 | 0.6692 | 0.9955 | 1.8549 |
| 6 | 1.5244 | 1.5274 | 1.4008 |
| 7 | -0.0253 | 0.0211 | 0.1150 |
| 8 | 0.1696 | 0.1666 | 0.0683 |
| 9 | 0.4057 | 0.3986 | 0.4159 |
| 10 | 0.0168 | 0.0600 | 0.0580 |
| 11 | -0.0241 | -0.0670 | -0.1071 |
| 12 | 0.0087 | 0.0334 | 0.0360 |
| 13 | 0.0027 | -0.0051 | 0.0484 |
| 14 | 0.0332 | 0.0839 | 0.0266 |
| 15 | -0.4721 | -0.4638 | 1.4161 |
| 16 | -1.8565 | -1.8240 | -1.1679 |
| 17 | -0.0162 | -0.0153 | -0.0279 |
| 18 | 0.7035 | 0.6918 | 0.4194 |
| 19 | 0.1869 | 0.1836 | -0.2221 |
| 20 | 0.6905 | 0.6790 | 0.3696 |
| 21 | -0.0246 | 0.0217 | 0.1070 |
| 22 | 0.0087 | 0.0085 | -0.0214 |
| 23 | 0.0208 | 0.0205 | 0.0084 |
| 24 | 0.0118 | 0.0110 | 0.0105 |
| 25 | 0.0021 | 0.0032 | 0.0338 |
| 26 | 0.0284 | 0.0283 | 0.0063 |
| 27 | -0.0011 | -0.0015 | 0.0344 |
| 28 | 0.0033 | 0.0032 | -0.0114 |
| 29 | 0.0093 | 0.0091 | 0.0345 |
| 30 | 0.0071 | 0.0069 | 0 |
| 31 | 0.0007 | 0.0013 | 0.0047 |
| 32 | 0.0168 | 0.0166 | -0.0086 |
| 33 | 0.0006 | -0.0007 | 0.0146 |
| 34 | 0.0112 | 0.0110 | 0.0016 |
| 35 | 0.0054 | 0.0055 | 0.0021 |
| 36 | 0.0039 | 0.0031 | 0.0226 |
| 37 | -0.0002 | -0.0008 | 0.0109 |
| 38 | 0.0028 | 0.0027 | 0.0088 |
| 39 | 0.0005 | 0.0005 | 0.0013 |
| 40 | 0.0009 | 0.0009 | -0.0030 |
| 41 | 0.0005 | 0.0007 | 0.0044 |
| 42 | 0.0001 | 0.0001 | 0.0179 |
| 43 | 0.0002 | 0.0002 | 0.0117 |

*Remark 5:* In this paper, we investigated the parameters estimation of the unknown robot dynamics based on the NE model. The SVD-based MR algorithm has been used to remove the redundant information in the NE model, such that the efficiency and accuracy of the parameters estimation have been improved. In comparison with the estimation method in [Ref-26], the NE model used in this paper is much simpler and more suitable for the real-time estimation of a high DOF robot.
