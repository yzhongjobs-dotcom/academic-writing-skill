# III. EXPERIMENTS

To evaluate the assistive efficacy of the proposed framework, three experiments are conducted. Specifically, trajectory tracking is first performed as a fundamental validation of the interaction control capability, followed by circle drawing and obstacle avoidance to assess performance in representative physical interaction tasks. The experimental setup is illustrated in Fig. 2, where all algorithms are executed on a host computer equipped with an Intel Core i9-12900H processor featuring a maximum turbo frequency of 5 GHz and 32 GB RAM, running Ubuntu 18.04 with a PREEMPT-RT Linux kernel, while the control loop is implemented at 1000 Hz. Although not involved in the control architecture, the MYO armband is employed as an independent evaluation device to acquire upper-limb sEMG signals from the operator. These physiological measurements provide an objective basis for assessing muscle activation and exertion under different control strategies, with the detailed results presented subsequently.

[Fig. 2: Experimental setup. (a) ROKAE robot used in experiments. (b) Circle drawing task. (c) Obstacle avoidance task.]

## A. Experimental Results of Trajectory Tracking Task

For validating the position-tracking performance of the proposed controller, a comparative experiment is carried out on the ROKAE robot against the fuzzy PID controller [Ref-56] and the constraint controller [Ref-45], where the former is adopted as a widely used industrial baseline, and the latter is included as a benchmark for evaluating effectiveness in enforcing error constraints. In this experiment, Joints 1-4 are selected for the sake of analytical simplicity and without loss of generality, since these proximal joints generally undergo more pronounced coupling, inertial, and gravitational effects. The reference trajectory is given by $\boldsymbol{q}_c = [0.3\cos(t), -0.3+0.1\sin(t), -0.3\cos(t), 1.57+0.1\sin(t)+0.3\cos(t)]^\top$ rad, with an experimental duration of 40 s. For the proposed method, the control parameters are selected according to the stability conditions and then fine-tuned within the admissible range to balance convergence speed, tracking accuracy, and control effort. Following this criterion, the parameters are set as $\boldsymbol{k}_1 = \mathrm{diag}[6, 8, 6, 5]$, $\boldsymbol{k}_2 = \mathrm{diag}[56, 62, 56, 55]$, $\phi = 3$, $T = 5$, $\boldsymbol{Q}_l = \mathrm{diag}[1, 1, 1, 1]$, $\mu_l = 1$. The RBFNN is configured with 208 hidden nodes, whose centers are evenly distributed over the compact input domain $[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]\times[-3,3]$ and the width is set to 10 to provide sufficient coverage and smooth approximation over the operating region. The controller settings of References [Ref-45] and [Ref-56] are determined in accordance with the tuning guidelines described in the corresponding studies.

Figs. 3–6 compare the reference and actual joint trajectories of different methods together with their associated position errors. It can be observed that Reference [Ref-56] has difficulty in strictly confining the tracking error within the desired bounds. Although Reference [Ref-45] can provide reliable error-bounding performance, its steady-state accuracy remains lower. By contrast, the proposed method achieves more satisfactory constraint enforcement while exhibiting better tracking consistency. Furthermore, the asymmetric squeezing characteristic of the PPF effectively suppresses transient overshoot in Joints 1 and 3. For Joint 2, since the initial robot state is consistent with the reference signal, a relatively narrow performance bound can be prescribed, thereby enabling refined local regulation. For Joint 4, where a relatively wide symmetric bound is adopted without explicit overshoot constraints, the designed position controller still exhibits faster convergence and higher tracking accuracy. Overall, these results demonstrate the effectiveness of the proposed method in maintaining prescribed output constraints and improving control flexibility. Fig. 7 illustrates the convergence behavior of the estimated weight $\hat{\boldsymbol{W}}_l$ for model uncertainty estimation. After stabilization, only small fluctuations are observed, confirming the effectiveness of the RBFNN in dynamic compensation. Furthermore, the average jitter introduced by the NN is 0.1923 ms, as calculated from the deviation between the actual execution time of each control cycle and the desired sampling period, indicating that the developed architecture meets the real-time response requirements for practical implementation. Fig. 8 displays the control input $\boldsymbol{\tau}$ of the proposed method. Given the torque limit of 85 Nm for the tested joints, it is not hard to see that the generated drive commands remain strictly within the permissible range throughout the entire process, with no input saturation observed, thus verifying its implementation feasibility. Further, the root mean square error (RMSE) is defined to quantitatively evaluate the steady-state performance of the comparison methods as

$$\mathrm{RMSE} = \sqrt{\frac{1}{n_s}\sum\nolimits_{i=1}^{n_s} e_i^2} \tag{35}$$

where $n_s$ denotes the total number of sampling points. As shown in Tab. I, it is evident that the proposed method outperforms Ref erences [Ref-45] and [Ref-56] across all joints, reducing the steady-state tracking errors by approximately 69.1% and 32.8% on average, respectively. Therefore, the designed scheme provides the robot with robust position control capabilities, satisfies the inner-loop accuracy requirements of the admittance model, and establishes a solid motion control foundation for the pHRI system.

[Fig. 3: Position tracking and error of the joint 1.]

[Fig. 4: Position tracking and error of the joint 2.]

[Fig. 5: Position tracking and error of the joint 3.]

[Fig. 6: Position tracking and error of the joint 4.]

[Fig. 7: Norm of the weights $\hat{\boldsymbol{W}}_l$ for trajectory tracking task.]

[Fig. 8: Control input torque $\boldsymbol{\tau}$ of proposed method.]

**TABLE I. Quantitative Comparison Between the Controller in References [Ref-45] and [Ref-56] and the Proposed Method (Unit: Rad)**

| | Joint 1 | Joint 2 | Joint 3 | Joint 4 |
|---|---|---|---|---|
| Ref. [Ref-56] | $1.3\times10^{-2}$ | $2.8\times10^{-2}$ | $1.5\times10^{-2}$ | $2.3\times10^{-2}$ |
| Ref. [Ref-45] | $6.7\times10^{-3}$ | $8.9\times10^{-3}$ | $7.1\times10^{-2}$ | $1.4\times10^{-2}$ |
| Proposed | $\mathbf{3.3\times10^{-3}}$ | $\mathbf{7.8\times10^{-3}}$ | $\mathbf{5.1\times10^{-3}}$ | $\mathbf{8.4\times10^{-3}}$ |

## B. Experimental Results of Circle Drawing Task

To examine the performance of the high-level interaction strategy, four algorithms are comparatively evaluated: the classic admittance control (CAC) described in (6), the variable damping-based admittance control [Ref-25], the direct HMI estimation-based interaction control [Ref-13], and the proposed neural adaptive admittance control. In the interaction task, the human guides the robot to draw a planar circle trajectory $\boldsymbol{x}_d = \left[-8+8\cos(2\pi t/T_f), 50-8\sin(2\pi t/T_f)\right]^\top$ cm, as shown in Fig. 2(b). The goal of this experiment is to equip the robot with the ability to actively follow unknown human motion, thus enabling natural interaction to reduce the force exerted by humans while ensuring precise position tracking. The control parameters are selected by considering compliant force-responsive behavior and stable online NN adaptation, and are set as $\boldsymbol{M}_d = \mathrm{diag}[1, 1, 1]$ kg, $\boldsymbol{B}_0 = \mathrm{diag}[200, 200, 200]$ Ns/m, $\boldsymbol{\kappa} = \mathrm{diag}[25, 25, 25]$, $\boldsymbol{Q}_h = \mathrm{diag}[1, 1, 1]$, $\mu_{h1} = 2$, and $\mu_{h2} = 20$. The NN consisted of 72 hidden nodes, with centers uniformly distributed over $[-2,2]\times[-3,3]\times[-2,2]\times[-3,3]\times[-2,2]\times[-3,3]$, and the corresponding width parameter is specified as 10.

Fig. 9 presents the motion trajectories of the robot under different controllers, while Fig. 10 illustrates the interaction force along the X- and Y-axes. It can be observed that CAC exhibits relatively limited adaptability and larger trajectory deviations, which can be mainly attributed to fixed admittance parameters and inadequate consideration of operator-dependent motion variations. The method in [Ref-25] improves interaction compliance by modulating the damping coefficient, thereby alleviating the excessive conservativeness of CAC. Nevertheless, since the parameter adjustment is mainly force-responsive rather than intent-aware, this method remains limited in capturing time-varying human motion tendencies. As a result, residual trajectory deviations and interaction forces are still observed during the circle drawing task. Although the method in Reference [Ref-13] further enhances the interactive control capability through direct HMI estimation, its intent prediction mechanism relies strongly on force sensing accuracy and is therefore susceptible to measurement noise. Moreover, the highly dynamic characteristics of human intention impose stringent requirements on the real-time responsiveness and robustness of the estimation algorithm. In comparison, by comprehensively taking into account interaction uncertainty compensation and compliant adaptation, the proposed method achieves more accurate trajectory following while reducing required operating forces, thereby demonstrating improved control reliability in pHRI tasks. Fig. 11 illustrates the convergence behavior of NN weights in the high-level strategy, where $\hat{\boldsymbol{W}}_h$ is dynamically regulated according to variations in robot states and force feedback, thereby enhancing the interaction sensitivity of the human-robot coupled system.

[Fig. 9: Motion trajectories of the robot for circle drawing task under different interaction strategies.]

[Fig. 10: Interaction forces $\boldsymbol{F}_h$ for circle drawing task.]

[Fig. 11: Norm of NN weights $\hat{\boldsymbol{W}}_h$ for circle drawing task.]

## C. Experimental Results of Obstacle Avoidance Task

The second experiment aims to test the superiority of the proposed strategy for a spatial obstacle avoidance task. As shown in Fig. 2(c), the human guides a ROKAE robot from the start point to the end point while avoiding obstacles on the path. Figs. 12 and 13 present the actual trajectories taken by the robot and corresponding interaction forces applied by the operator, respectively. Although all comparison methods are capable of completing the task, the proposed approach consistently produces lower interaction forces during movement. Fig. 14 illustrates the temporal evolution of the NN weights, whose adaptive regulation is aligned with the desired human motion direction, thereby effectively compensating for the uncertainty term in the coupled human-robot system.

[Fig. 12: Motion trajectories of the robot for obstacle avoidance task under different interaction strategies.]

[Fig. 13: Interaction forces $\boldsymbol{F}_h$ for obstacle avoidance task.]

[Fig. 14: Norm of NN weights $\hat{\boldsymbol{W}}_h$ for obstacle avoidance task.]

Collectively, extensive experimental results demonstrate the capability of the proposed scheme to achieve accurate, compliant, and robust human-robot cooperative task execution.

## D. Overall Results of Multiple Subjects for Circle Drawing and Obstacle Avoidance Tasks

Further, a total of eight healthy subjects, including four males and four females with an age of 30 ± 5 years, are recruited to complete the planar circle drawing and spatial obstacle avoidance tasks. None of them reports any known neuromuscular disorders, and all participants provide informed consent before the experiments. Before formal data collection, each subject is allowed to practice until becoming familiar with the task procedure. For each interaction task, every subject performs six trials per control method. The order of different approaches is randomized for each subject, and the participants are unaware of which control mode is used in each trial. A short rest interval is also provided between consecutive trials to reduce possible fatigue effects.

Tabs. II–III summarize the average $L_2$ norm of position error and interaction force for the planar circle drawing task, and Tab. IV reports the average $L_2$ norm of interaction forces for the spatial obstacle avoidance task. It is evident that, in comparison with CAC and methods in References [Ref-13] and [Ref-25], the proposed strategy delivers superior overall performance across all subjects. Specifically, it not only improves tracking accuracy but also reduces the force exerted by the operator, thereby exhibiting enhanced interaction compliance and more effective human-robot coordination. To quantitatively evaluate human effort [Ref-21], the following metric is defined as

$$J_h = \int_0^{T_f} \left|\boldsymbol{F}_h(t)^\top \boldsymbol{v}(t)\right| \mathrm{d}t \tag{36}$$

where $\boldsymbol{v}(t)$ is the synergy velocity of the interaction system. In addition, taking CAC as the baseline, we also utilized the upper limb sEMG signals collected by the MYO armband to assess the assistive efficiency (ASE) [Ref-18] of the remaining controllers, which is calculated in the following way

$$\mathrm{ASE} = \frac{\int_0^{T_f}|U_{\mathrm{CAC}}(t)|\,\mathrm{d}t - \int_0^{T_f}|U_i(t)|\,\mathrm{d}t}{\int_0^{T_f}|U_{\mathrm{CAC}}(t)|\,\mathrm{d}t}100\% \tag{37}$$

where $U(t)$ denotes the processed sEMG signal. Specifically, the multi-channel raw sEMG signals are aggregated as

$$U_0(t) = \frac{1}{N_1}\sum_{i=1}^{N_1}|\mathrm{sEMG}_i(t)| \tag{38}$$

where $N_1 = 8$ denotes the number of MYO armband channels, $\mathrm{sEMG}_i(t)$ is the raw sEMG signal from the $i$-th channel, and $U_0(t)$ is the averaged rectified sEMG signal. Subsequently, a moving-average operation [Ref-4] is applied, yielding

$$\bar{U}(t) = \frac{1}{N_2}\sum_{k=0}^{N_2-1}U_0(t-k) \tag{39}$$

where $N_2 \in \mathcal{R}^+$ denotes the window length. Finally, a low-pass filter with a cut-off frequency of 2.5 Hz is applied to $\bar{U}(t)$ to extract the envelope signal $U(t)$, which is used in the ASE calculation described above.

**TABLE II. Comparison of the Average $L_2$ Norm for Position Error in the Circle Drawing Task (Unit: mm)**

| | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|
| CAC | 1.067 | 0.898 | 0.712 | 0.852 | 0.969 | 1.095 | 0.799 | 0.956 |
| Ref. [Ref-25] | 0.881 | 0.611 | 0.587 | 0.796 | 0.653 | 0.781 | 0.828 | 0.548 |
| Ref. [Ref-13] | 0.613 | 0.362 | 0.422 | 0.502 | 0.486 | 0.659 | 0.672 | 0.343 |
| Proposed | **0.384** | **0.199** | **0.308** | **0.326** | **0.249** | **0.291** | **0.264** | **0.169** |

**TABLE III. Comparison of the Average $L_2$ Norm for Interaction Force in the Circle Drawing Task (Unit: N)**

| | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|
| CAC | 2.873 | 3.067 | 2.567 | 3.248 | 2.691 | 2.432 | 3.329 | 3.135 |
| Ref. [Ref-25] | 2.142 | 1.812 | 1.678 | 1.591 | 1.926 | 1.854 | 1.721 | 1.594 |
| Ref. [Ref-13] | 1.839 | 1.535 | 1.623 | 1.687 | 1.721 | 1.496 | 1.379 | 1.348 |
| Proposed | **0.812** | **0.761** | **1.029** | **0.635** | **0.851** | **0.546** | **0.773** | **0.923** |

**TABLE IV. Comparison of the Average $L_2$ Norm for Interaction Force in the Obstacle Avoidance Task (Unit: N)**

| | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|
| CAC | 2.271 | 2.302 | 2.519 | 3.023 | 2.823 | 2.945 | 2.351 | 2.597 |
| Ref. [Ref-25] | 1.684 | 1.587 | 1.438 | 1.798 | 1.832 | 1.726 | 1.342 | 1.848 |
| Ref. [Ref-13] | 1.399 | 1.186 | 1.572 | 1.641 | 1.223 | 1.278 | 1.376 | 1.493 |
| Proposed | **0.755** | **0.876** | **0.723** | **0.929** | **0.881** | **0.621** | **0.748** | **0.767** |

Figs. 15 and 16 present the quantitative comparisons of human effort and assistive efficiency under different control strategies, respectively. For the circle drawing task in Fig. 15(a), the mean human effort of the proposed method is approximately 9.2 J, in contrast to about 35.8 J for CAC, 19.4 J for Reference [Ref-25], and 15.9 J for Reference [Ref-13], corresponding to reductions of approximately 74.3%, 52.6%, and 42.1%, respectively. Similarly, for the obstacle avoidance task in Fig. 15(b), the proposed method yields a mean human effort of approximately 8.2 J, whereas CAC, Reference [Ref-13] and [Ref-25] require about 24.3 J, 18.4 J, and 15.1 J, respectively, indicating reductions of approximately 66.3%, 55.4%, and 45.7%. Moreover, statistical analysis is performed using a one-way repeated-measures ANOVA followed by Bonferroni-corrected paired comparisons, with significance set at $p < 0.05$. As indicated by the significance markers in Fig. 15, the proposed method differs significantly from the other controllers, thereby substantiating its superiority in reducing human effort from a statistical perspective. The ASE results in Fig. 16 further support the above findings. Specifically, the proposed method attains average ASE values of approximately 56.3% and 50.1% for the two tasks, respectively, both of which are markedly higher than those of References [Ref-13] and [Ref-25]. In particular, the corresponding improvements reach about 28.7% and 26.3% over Refrence [Ref-25], and 15.2% and 13.9% over Reference [Ref-13]. Notably, the ASE values of the proposed method exhibit a more compact distribution across subjects, indicating lower inter-subject variability and greater consistency in assistive performance. Taken together, these results demonstrate that the developed scheme can simultaneously reduce operator burden, improve assistive efficiency, and enhance the maneuverability and coordination capability of the pHRI system.

[Fig. 15: Effort of the human operator for (a) circle drawing task and (b) obstacle avoidance task. '∗' indicates a statistically significant difference between the two methods ($p < 0.05$).]

[Fig. 16: Assistive efficiency for (a) circle drawing task and (b) obstacle avoidance task.]
