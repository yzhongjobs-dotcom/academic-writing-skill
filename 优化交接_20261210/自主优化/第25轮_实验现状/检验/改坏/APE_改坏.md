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

As shown in Fig. 7, the minimum eigenvalue of the $\mathcal{D}$ rises during the periods 0–12 s and 18–24 s, and reaches to the peak at about 24 s, which verified the satisfaction of IE condition. This also shows that the proposed algorithm could effectively work under the interval exciting inputs.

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

The control gains are chosen as $k_1 = \mathrm{diag}\,[320, 185, 40, 42, 5, 10, 0.38]$, $k_2 = \mathrm{diag}\,[26, 19, 3, 5, 0.4, 0.75, 0.03]$. The gains of the adaptation law are selected to be $\Gamma_d = 20$ and $\delta = 2$. The initial parameters of $\hat{\Phi}_r$ are selected to be zero. The initial states of $q$, $\dot{q}$, and $\ddot{q}$ are set to zero. Three controllers are tested on these reference trajectories, i.e., a PID controller, the adaptive controller in [Ref-26], and the proposed controller, and the adaptive estimation method in [Ref-26] is also used for the comparison of the parameter estimation.

The results are depicted in Figs. 16–25, where Figs. 16–23 show the robot tracking performance and Figs. 24 and 25 show the parameters estimation performance. We can see from the figures that the robot follows the reference trajectories well by using our proposed finite-time estimation algorithm, and satisfactory transient performances are observed.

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

The tracking performance of each joint is shown in Figs. 16–22. Joints 1 and 2, which are close to the base and carry the inertia of the whole arm, are assigned the largest control gains, and their trajectories follow the periodic references after a short transient. Joints 3 and 4 are driven with moderate gains. Their references contain several harmonics of the Fourier expansion, and the peaks and valleys of these references are both reproduced by the actual motion. Joints 5–7 belong to the wrist, where the link inertia is small, so that much smaller gains are sufficient to follow the references. Since the initial estimate $\hat{\Phi}_r$ is zero, the feedforward term contributes little at the beginning, and the tracking errors mainly appear in this period. As the estimated parameters are updated, the errors of the seven joints become small and remain bounded in the subsequent periods of the excitation trajectories. Fig. 23 shows the profile of the root-mean-square error (RMSE) of tracking errors of the seven joints. We can see from the figure that the RMSE under the proposed controller decreases in the transient stage and stays at a small value in the steady stage, which is in accordance with the tracking performance of the individual joints.

To further validate the parameter estimation performance, the RMSE of the estimated parameters is introduced as $e_{\mathrm{RMSE}} = \sqrt{\sum_{i=1}^{n} (\hat{\Phi}_i - \Phi_i)^2/n}$, where $n$ is the parameters number. The parameters estimation performance is depicted as shown in Figs. 24–25. As seen from Fig. 24, the estimated inertial parameters could converge to a small bound of their true values in a short time, whereas in Fig. 25, the two subfigures show that the profiles of RMSE converge to a small neighborhood around zero. The details of the estimated parameters are shown in Table III, where the real values and the parameters estimated by using our proposed finite-time algorithm have been presented for the 43 recombined parameters. The parameters differ in magnitude by several orders, from about 4 for the third parameter to about $10^{-4}$ for the last few parameters. We can see from Table III that most of the parameters estimated by using our proposed method are close to the real dynamic parameters, including those of small magnitude.

TABLE III: ESTIMATION PERFORMANCE OF DYNAMIC PARAMETERS

| No. | Real | Proposed |
|---|---|---|
| 1 | 0.0689 | 0.1322 |
| 2 | -0.2773 | -0.6104 |
| 3 | -4.1237 | -4.0514 |
| 4 | 1.5528 | 1.5552 |
| 5 | 0.6692 | 0.9955 |
| 6 | 1.5244 | 1.5274 |
| 7 | -0.0253 | 0.0211 |
| 8 | 0.1696 | 0.1666 |
| 9 | 0.4057 | 0.3986 |
| 10 | 0.0168 | 0.0600 |
| 11 | -0.0241 | -0.0670 |
| 12 | 0.0087 | 0.0334 |
| 13 | 0.0027 | -0.0051 |
| 14 | 0.0332 | 0.0839 |
| 15 | -0.4721 | -0.4638 |
| 16 | -1.8565 | -1.8240 |
| 17 | -0.0162 | -0.0153 |
| 18 | 0.7035 | 0.6918 |
| 19 | 0.1869 | 0.1836 |
| 20 | 0.6905 | 0.6790 |
| 21 | -0.0246 | 0.0217 |
| 22 | 0.0087 | 0.0085 |
| 23 | 0.0208 | 0.0205 |
| 24 | 0.0118 | 0.0110 |
| 25 | 0.0021 | 0.0032 |
| 26 | 0.0284 | 0.0283 |
| 27 | -0.0011 | -0.0015 |
| 28 | 0.0033 | 0.0032 |
| 29 | 0.0093 | 0.0091 |
| 30 | 0.0071 | 0.0069 |
| 31 | 0.0007 | 0.0013 |
| 32 | 0.0168 | 0.0166 |
| 33 | 0.0006 | -0.0007 |
| 34 | 0.0112 | 0.0110 |
| 35 | 0.0054 | 0.0055 |
| 36 | 0.0039 | 0.0031 |
| 37 | -0.0002 | -0.0008 |
| 38 | 0.0028 | 0.0027 |
| 39 | 0.0005 | 0.0005 |
| 40 | 0.0009 | 0.0009 |
| 41 | 0.0005 | 0.0007 |
| 42 | 0.0001 | 0.0001 |
| 43 | 0.0002 | 0.0002 |

*Remark 5:* In this paper, we investigated the parameters estimation of the unknown robot dynamics based on the NE model. The SVD-based MR algorithm has been used to remove the redundant information in the NE model, such that only the 43 recombined parameters need to be estimated online. The NE model used in this paper is simple in form and suitable for the real-time estimation of a high DOF robot.
