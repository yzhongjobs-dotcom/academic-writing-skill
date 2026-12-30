# VI. SIMULATION

We have developed a rough terrain with 6 m in length and 2 m in width in the robot simulation environment(Gazebo). The height function of the terrain is set as $y = \sum_{i=0}^{8} p_i x^i$, where $p_0 = -5$, $p_1 = 0.386$, $p_2 = -2.07$, $p_3 = 3.554$, $p_4 = -2.211$, $p_5 = 0.624$, $p_6 = 0.081$, $p_7 = 0.00385$, $p_8 = 1.646 \times 10^{-5}$.

We have also developed a virtual robot in Gazebo, which shares the same geometric and hydrodynamic parameters as the real robot. The parameters are provided in Tables II and III. The mass and buoyancy can be changed in Gazebo according to different simulation objectives. To verify the effectiveness of the proposed criterion and stability enhancement method, we let our robot walk on the surface of the rough terrain and carry out three groups of simulations.

TABLE II: GEOMETRIC PARAMETERS OF THE ROBOT

| $l_1$ | $l_2$ | $l_3$ | $l_4$ |
|---|---|---|---|
| 0.38 m | 0.2 m | 0.3 m | 0.45 m |
| **$d_1$** | **$d_2$** | **$r$** | **$r_c$** |
| 0.6 m | 0.2 m | 8.5 cm | $[0, -0.005, 0]^\top$ m |

TABLE III: HYDRODYNAMIC PARAMETERS OF THE ROBOT

| $\lambda_1$ | $\lambda_2$ | $\lambda_3$ | $\lambda_4$ | $\lambda_5$ |
|---|---|---|---|---|
| 5.7 kg | 8.6 kg | 6.8 kg | 0.19 kg·m$^2$ | 0.28 kg·m$^2$ |
| **$\lambda_6$** | **$c_x$** | **$c_y$** | **$c_z$** | **$m_x$** |
| 0.2 kg·m$^2$ | 48.2 kg/s | 76 kg/s | 63.2 kg/s | 3.7 kg/s |
| **$m_y$** | **$m_z$** | **$\mu_l$** | | |
| 5.6 kg/s | 4.4 kg/s | 0.1 Ns/(m·rad) | | |

## A. Stability Analysis With Different Relaxations, Accelerations, Torque Limits, and Friction Coefficients

This section aims to observe how different relaxations, accelerations, torque limits, and friction coefficient affect the robot's stability probability. The robot's mass and buoyancy are set as 15.63 kg and 151.2 N, and the vertical thrust is set as $F_{Ty} = -40$ N, $F_{Tx} = F_{Tz} = M_{Tx} = M_{Ty} = M_{Tz} = 0$. The robot is commanded to climb the terrain with a tripod gait. Then, we collect the corresponding motion data of one climbing process.

To verify the effectiveness of the vertical thrust based stability criterion in Section IV, we set nine types of relaxations: $\Omega_{F1} = [0,0,0]^\top$, $\Omega_{M1} = [0,0,0]^\top$, $\Omega_{F2} = [5,0,5]^\top$, $\Omega_{M2} = [1,0,1]^\top$, $\Omega_{F3} = [10,0,10]^\top$, $\Omega_{M3} = [2,0,2]^\top$, $\Omega_{F4} = [20,0,20]^\top$, $\Omega_{M4} = [4,0,4]^\top$, $\Omega_{F5} = [30,0,30]^\top$, $\Omega_{M5} = [6,0,6]^\top$, $\Omega_{F6} = [40,0,40]^\top$, $\Omega_{M6} = [8,0,8]^\top$, $\Omega_{F7} = [50,0,50]^\top$, $\Omega_{M7} = [10,0,10]^\top$, $\Omega_{F8} = [70,0,70]^\top$, $\Omega_{M8} = [14,0,14]^\top$, $\Omega_{F9} = [100,0,100]^\top$, $\Omega_{M9} = [20,0,20]^\top$. In addition, we decrease the accelerations of the collected data to its 0.5 and 0.25 to set three kinds of accelerations. That said, they are set as $a = a_0$, $a = 0.5a_0$, and $a = 0.25a_0$, where $a_0$ is the original acceleration. We set four types of torque limits, e.g., $\tau_{\max} = 12$ N·m, $\tau_{\max} = 8$ N·m, $\tau_{\max} = 4$ N·m, and $\tau_{\max} = 2$ N·m. Finally, the friction coefficients are set as four types, e.g., $\mu = 0.8$, $\mu = 0.4$, $\mu = 0.2$, and $\mu = 0.1$.

In addition, to verify the effectiveness of the 6-D thrust based stability criterion in Section V, we set seven groups of allowable swing velocities $\Theta_{\min}, \Theta_{\max}$ and $\Upsilon_{\min}, \Upsilon_{\max}$. Specifically, $\Theta_{\max} = -\Theta_{\min} = \Upsilon_{\max} = -\Upsilon_{\min} = 9.6$, 4.8, 2.4, 1.2, 0.6, 0.3, or 0.01 rad/s. If the allowable swing velocity is set as 9.6 rad/s, we regard this as the seventh group. We regard it as the first group if it is set as 0.01 rad/s. $\chi_1 = 0.5$, $\chi_2 = 0.5$. The set of accelerations, torque limits, and friction coefficients is the same as the section of verifying the vertical thrust-based stability criterion. We set 76 search directions, which are described as

$$
\underbrace{\begin{bmatrix} 1 \\ 0 \\ 0 \\ 0 \\ 0 \\ 0 \end{bmatrix}, \cdots, \begin{bmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 0 \\ -1 \end{bmatrix}}_{\text{Along the axis } \vartheta_1^\top, \ldots, \vartheta_{12}^\top}, \underbrace{\begin{bmatrix} 0.4082 \\ 0.4082 \\ 0.4082 \\ 0.4082 \\ 0.4082 \\ 0.4082 \end{bmatrix}, \ldots, \begin{bmatrix} -0.4082 \\ -0.4082 \\ -0.4082 \\ -0.4082 \\ -0.4082 \\ -0.4082 \end{bmatrix}}_{\text{Between the axis } \vartheta_{13}^\top, \ldots, \vartheta_{76}^\top}.
$$

Fig. 9(a)–(c) shows stability probabilities under the vertical thrust-based stability criterion, where the probability $P_s$ equals the count of being stable divided by the total count of the climbing process. Fig. 9(a) shows that the greater relaxation results in the larger stability probability. When the acceleration reduces, the probability will be increased. Fig. 9(b) demonstrates that a smaller torque limit can result in a smaller stability probability because it will enhance the probability of legs collapsing. Fig. 9(c) shows that the stability probability gets smaller when the friction coefficient gets smaller. The probability differences caused by friction differences in the first few groups of relaxations are much larger than in the latter groups. The phenomenon arises because the friction coefficient is the dominant factor in determining the probability when relaxations are small. Fig. 9(d)–(f) provides the stability probabilities under the 6-D thrust based stability criterion with different accelerations, torque limits, and friction coefficients, respectively. The change of the stability probabilities response to accelerations, torque limits, and friction coefficients are similar to Fig. 9(a)–(c). Compared with the relaxations in vertical thrust-based criterion, the deduce of the allowable swing velocity cannot make the probability drop drastically because it is not the only factor to determine the $F_{\mathrm{low}}$, $F_{\mathrm{up}}$, $M_{\mathrm{low}}$, and $M_{\mathrm{up}}$. The magnitude of stability probabilities in Fig. 9 coincides with the actual experiences and verifies the two criteria' effectiveness.

[Fig. 9: Stability probability of robot climbing rough terrain under different relaxations, torque limits, friction coefficients, and accelerations.]

Fig. 10 presents the curves of the maximum vertical thrust $F_{Ty}^{\max}$, minimum thrust $F_{Ty}^{\min}$, and robot's thrust $F_{Ty}$ under the seventh relaxation. The trends of these curves contribute to clarifying how the factors, such as acceleration, maximum torque, and friction coefficient, affect the probability. Fig. 10(a)–(c) presents the $F_{Ty}^{\min}$, $F_{Ty}^{\max}$, and $F_{Ty}$ with three kinds of accelerations. We observe that smaller acceleration can result in a larger maximum vertical thrust and smaller minimum thrust, which contributes to forming a larger region of allowable thrusts because it does not need to suppress a force that is too large for inertia under the prescriptive constraints. Fig. 10(c)–(f) provides the thrust curves under the torque limits of 8 N·m, 12 N·m, 4 N·m, and 2 N·m, respectively. We find that the smaller torque limit can enlarge the value of the minimum thrust and reduce the probability. Furthermore, Fig. 10(c) and (d) shows that the increase of the limit cannot change the value of $F_{Ty}^{\max}$ and $F_{Ty}^{\min}$ significantly because their limits are large enough. Fig. 10(c) and (g)–(i) provides the $F_{Ty}^{\min}$, $F_{Ty}^{\max}$, and $F_{Ty}$ with four types of friction coefficients, e.g., $\mu = 0.8$, $\mu = 0.4$, $\mu = 0.2$, and $\mu = 0.1$.

[Fig. 10: Maximum, minimum, and robot's vertical thrust of seventh relaxation with different accelerations, maximum torques, and friction coefficients. (a) $a = 0.25a_0$, $\tau_{\max} = 8$ N·m, $\mu = 0.8$. (b) $a = 0.5a_0$, $\tau_{\max} = 8$ N·m, $\mu = 0.8$. (c) $a = a_0$, $\tau_{\max} = 8$ N·m, $\mu = 0.8$. (d) $a = a_0$, $\tau_{\max} = 12$ N·m, $\mu = 0.8$. (e) $a = a_0$, $\tau_{\max} = 4$ N·m, $\mu = 0.8$. (f) $a = a_0$, $\tau_{\max} = 2$ N·m, $\mu = 0.8$. (g) $a = a_0$, $\tau_{\max} = 8$ N·m, $\mu = 0.4$. (h) $a = a_0$, $\tau_{\max} = 8$ N·m, $\mu = 0.2$. (i) $a = a_0$, $\tau_{\max} = 8$ N·m, $\mu = 0.1$.]

The relaxations and accelerations are related to the smoothness of gait planning because nonsmooth gaits can lead to large leg-terrain interaction forces and a poor leg alternating character. In addition, the friction coefficient is related to the leg-terrain mechanics. Finally, the torque limit is determined by the chosen driving motor in the hip joint.

Figs. 11–13 present one motion state's extremal vertex (extremal and feasible 6-D thruster force) along the designed 76 search directions with different friction coefficients, torque limits, and upper bounds of unmodeled dynamics. Figs. 11 and 12 show that a smaller friction coefficient and torque limit result in a narrower convex set (stable region). That said, it raises the difficulty of finding a stable thrust vector. Fig. 13 shows that larger upper bounds of unmodeled dynamics can lead to a narrower stable region. Thus, the established force balancing model should be accurate enough to accurately judge and effectively enhance the robot's stability.

[Fig. 11: Extremal thruster forces along the set 76 search directions with three different friction coefficients.]

[Fig. 12: Extremal thruster force along the set 76 search directions with four different torque limits.]

[Fig. 13: Extremal thruster force along the set 76 search directions with four groups of upper bounds of unmodeled dynamics.]

## B. Stability Analysis With Different Robot Masses

In this section, we conduct two groups of simulations under four kinds of masses and buoyancies, where the four masses are set as 67 kg, 37 kg, 15.63 kg, and 5 kg, and the corresponding buoyancy is 2 N larger than the gravity. The torque limit and friction coefficient are set as $\tau_{\max} = 2.5$ N·m and $\mu = 0.8$. We use the two groups of simulations to observe the stability probability of the two criteria, and each group has four climbing tests. We collect the motion states of eight climbing tests and check the robot's stability by using the proposed two criteria. In vertical thrust based criterion, the relaxation is set as $\{\Omega_{F5}, \Omega_{M5}\}$. In the 6-D thrust-based criterion, the allowable swing velocities are selected as $\Theta_{\max} = -\Theta_{\min} = \Upsilon_{\max} = -\Upsilon_{\min} = 4.8$ rad/s.

Fig. 14 shows the stability probability of the four tests with different masses. When the mass is larger, the stability probability of the robot is smaller, and the robot can be more unstable. The large mass results in a large inertia force and may hinder the robot from suppressing it. The magnitude of stability probabilities in Fig. 14 coincides with the robot's swing and sliding degree, which verifies the two criteria' effectiveness. In addition, our stability criteria provide a necessary condition that combines the torque limit and the friction coefficient with the used thrust to design the robot mass for stable locomotion.

[Fig. 14: Stability probability under four different masses and relaxations.]

## C. Stability Enhancement

To verify the effectiveness of the stability enhancement method, we conduct 12 groups of simulations, where the robot's mass and buoyancy are set as 5 kg and 50 N, and each group consists of five climbing tests. The vertical thrusts of the groups 1 and 7, 2 and 8, 3 and 9, 4 and 10 are set as −8, −20, −40, and −80N, respectively. For these constant-thrust groups, the third relaxation, i.e., $\{\Omega_{F3}, \Omega_{M3}\}$, is used in groups 1–4, and the allowable swing velocities are selected as $\Theta_{\max} = -\Theta_{\min} = \Upsilon_{\max} = -\Upsilon_{\min} = 0.6$ rad/s in groups 7–10. The torque limit and friction coefficient are set as $\tau_{\max} = 2.5$ N·m and $\mu = 0.8$.

We use the vertical thrust-based criterion and stability enhancement method to execute the first six groups of simulations. Then, we use the 6-D thrust based criterion and method to perform the latter six groups. In groups 5 and 6, the vertical thrusts vary according to the calculated maximum and minimum forces, and we use the seventh relaxation, i.e., $\{\Omega_{F7}, \Omega_{M7}\}$, to calculate them. In groups 11 and 12, the 6-D thrusts are regulated with the allowable swing velocities $\Theta_{\max} = -\Theta_{\min} = \Upsilon_{\max} = -\Upsilon_{\min} = 4.8$ rad/s. Specifically, in the fifth group, the vertical thrust $F_{Ty}$ is designed as $F_{Ty} = 0.5(F_{Ty}^{\min} + F_{Ty}^{\max})$, which aims to force the robot owning largest stability margin. In the sixth group, the vertical thrust $F_{Ty}$ is equal to the one at the previous moment if the robot is stable. Otherwise, $F_{Ty}$ is designed to make the robot in a critical steady state. That said, it aims to make $\Psi = 0$ when the robot is unstable. Therefore, the vertical thrust is set as

$$
F_{Ty} = \begin{cases} F_{Ty}^{\min}, & \text{if } |F_{Ty}^{\min} - F_{Ty}'| < |F_{Ty}^{\max} - F_{Ty}'| \\ F_{Ty}^{\max}, & \text{else} \end{cases}
$$

where $F_{Ty}'$ is the vertical thrust of the previous moment. Similarly, the 11th and 12th groups use the stability enhancement methods in (37) and (38) to make the robot in a most steady state and critical steady state.

Table IV provides the stability probabilities of 12 groups of simulations. The average probabilities of the first four groups are 50.63%, 57.18%, 64.76%, and 37.11%, respectively. The average probability of group 4 is much less than groups 1, 2, and 3. The average probabilities of groups 5 and 6 are 79.50% and 85.00%, respectively, which are larger than those of the first four groups, and the probability of group 5 is smaller than that of group 6. Fig. 15 provides the robot's vertical thrust and the maximum/minimum vertical thrusts of the first test of each group. We find that the frequency of vertical thrust belonging to the region formed by maximum/minimum thrusts in the fifth and sixth groups is higher than in the first four groups. The mutual magnitude character of stability probabilities between the latter six groups is similar to the first six groups.

TABLE IV: STABILITY PROBABILITIES OF 12 GROUPS

| Group ID | Probability in Test 1[%] | Probability in Test 2[%] | Probability in Test 3[%] | Probability in Test 4[%] | Probability in Test 5[%] | Average probability |
|---|---|---|---|---|---|---|
| 1 | 50.34 | 51.62 | 51.36 | 47.78 | 52.05 | 50.63 |
| 2 | 61.47 | 56.72 | 58.53 | 54.37 | 54.83 | 57.18 |
| 3 | 66.59 | 64.68 | 54.36 | 67.88 | 70.29 | 64.76 |
| 4 | 38.99 | 36.54 | 44.11 | 24.67 | 41.26 | 37.11 |
| 5 | 75.73 | 81.58 | 78.63 | 81.26 | 80.28 | 79.50 |
| 6 | 86.71 | 85.17 | 85.05 | 83.37 | 84.71 | 85.00 |
| 7 | 31.32 | 29.90 | 27.77 | 28.41 | 25.74 | 28.63 |
| 8 | 48.33 | 50.35 | 44.58 | 49.25 | 47.62 | 48.03 |
| 9 | 54.71 | 57.85 | 55.83 | 55.56 | 53.03 | 55.40 |
| 10 | 33.43 | 27.91 | 26.76 | 24.30 | 31.78 | 28.84 |
| 11 | 53.65 | 52.74 | 60.62 | 60.35 | 52.80 | 56.03 |
| 12 | 66.51 | 66.26 | 65.19 | 61.15 | 67.59 | 66.34 |

[Fig. 15: Vertical thrust and maximum/minimum vertical thrusts of six different tests. (a) Test 1 in group 1. (b) Test 1 in group 2. (c) Test 1 in group 3. (d) Test 1 in group 4. (e) Test 1 in group 5. (f) Test 1 in group 6.]

Based on the abovementioned results, we obtain the following findings.

1) The average probabilities in group 4 show that the robot is probably unstable if the vertical thrust is too large. Specifically, the robot may fall because the torque limit is small, and the hip joint cannot provide enough torque.
2) Compared with the first four groups, the robot in the fifth and sixth groups has better stability, which verifies the effectiveness of the vertical thrust-based stability enhancement method. In addition, we observe that group 5, where the robot climbs with the maximum stability margin, has a lower probability than group 6 because it will lose part of its maneuverability, making it difficult to track the desired motion and reduce its stability flexibly.
3) The stability probabilities of ten tests in groups 5 and 6 are less than 87%, which cannot be improved to 100% because the robot's stability is enhanced by only relying on the vertical thrust. Concretely, the large leg-terrain interaction force can result in a large inertial force. Depending on the vertical thrust may not suppress the force, leading to the robot's instability. Reasonable planning the gait is a solution to improve the stability probability, but it cannot be 100%.
4) Theoretically, the 6-D thrust-based stability enhancement method can ensure the robot's one hundred percent stability by taking full advantage of 6-D thruster forces and torques. However, it depends on two preconditions: 1) the established model should be accurate enough; 2) the allowable swing velocities should match the robot's motion planner enough. Once they are inaccurate or match, the 6-D thrust based method will result in inaccurate extremal thruster forces. The established model in this article is based on four assumptions. Thus, the stability probability in group 12 cannot be 100%.

# VII. EXPERIMENTS

## A. Experiment Setup

In this section, we experiment to evaluate the proposed stability criterion and its enhancement method. We present the experimental scenario in Fig. 16(a), where the robot is on the surface of a man-made rough terrain (curved ramp) and the terrain is on the bottom of a 10 m×10 m×8 m pool. The terrain consists of aluminum alloy skeletons and iron sheets; its length and width are 6 m and 2 m, respectively. The height function of the man-made terrain is similar to the one in the simulation, and it can be described as $y = \sum_{i=0}^{8} p_i x^i$, where $p_0 = -7.47$ and the parameters $p_1, \ldots, p_8$ are the same ones in simulation. In addition, the robot's geometric and hydrodynamic parameters are shown in Tables II and III. As shown in Fig. 16(b), we construct a stair using the aluminium alloy skeletons and iron sheets and then present it on the bottom of the pool. We experiment climbing a stair in an indoor pool, where the stair has 12 steps, each with a length 0.15 m, width 1.2 m, and height 0.1 m.

[Fig. 16: Experimental scenario. (a) Curved ramp. (b) Stair.]

In the experiment of climbing the curved ramp, the robot's mass and buoyancy are 37 kg and 364 N. The friction coefficient is $\mu = 0.6$. The torque limit is $\tau_{\max} = 16$ N·m, and the relaxation and allowable swing velocities of each group are the same as those of the corresponding group in Section VI-C. Similar to the settings in Section VI-C, we conduct 12 experimental groups to verify the effectiveness of the vertical thrust based and 6-D thrust based criteria and stability enhancement methods, each consisting of five climbing tests. The vertical thrusts of the groups 1 and 7, 2 and 8, 3 and 9, 4 and 10 are set as −8, −20, −40, and −80 N, respectively. The method of calculating the fifth, sixth, 11th, and 12th groups' thrusts is presented in Section VI-C. In the experiment of climbing the stairs, the robot mass, buoyancy, friction coefficient, and torque limit are the same as climbing the curved ramp. We use the method and relaxation in group 6 to check whether our stability enhancement method could make the robot climb more challenging rough terrain.

## B. Experiment Results

Table V provides the stability probability of 12 groups of experiments. The average probabilities of the first four groups are 32.55%, 36.96%, 41.26%, and 28.22%, respectively. The average probabilities of groups 1 and 4 are less than those in groups 2 and 3. The average probabilities of groups 5 and 6 are 50.73% and 52.03%, respectively, which are larger than those of the first four groups, and the probability of group 5 is smaller than that of group 6. Fig. 17 presents six snapshots of each group's Test 1. The climbing phenomenons of each test are consistent with the probabilities in Table V. Specifically, the robot in group one easily slipped and could not complete the climbing task because using the small vertical thruster force. The large vertical force in group 4 can lead to the robot's shaking, and the robot cannot finish climbing. The robot in the other groups can climb the terrain smoothly using a relatively reasonable vertical force. Similar to Section VI-C, the experimental results in groups 7–12 are performed by the 6-D thrust-based stability enhancement method. Fig. 18 shows that the vertical thrust-based stability enhancement method can make the robot climb the stair successfully, and its stability probability is 50.27%. We can obtain the appropriate constant vertical thrust to successfully make the robot climb the stairs. However, many trials are needed to find the constant thrust. The stability enhancement method can overcome this issue by automatically adjusting based on the judged stability.

TABLE V: STABILITY PROBABILITY OF 12 GROUPS OF EXPERIMENTS

| Group ID | Probability in Test 1[%] | Probability in Test 2[%] | Probability in Test 3[%] | Probability in Test 4[%] | Probability in Test 5[%] | Average probability |
|---|---|---|---|---|---|---|
| 1 | 21.58 | 41.18 | 31.1 | 32.71 | 36.19 | 32.55 |
| 2 | 40.46 | 36.41 | 35.35 | 44.92 | 27.68 | 36.96 |
| 3 | 53.03 | 37.07 | 34.22 | 41.16 | 40.81 | 41.26 |
| 4 | 29.9 | 25.74 | 29.12 | 28.26 | 28.22 | 28.22 |
| 5 | 53.18 | 55.56 | 47.37 | 48.70 | 48.85 | 50.73 |
| 6 | 57.3 | 44.03 | 47.06 | 53.87 | 57.88 | 52.03 |
| 7 | 27.32 | 25.79 | 35.35 | 28.77 | 26.89 | 28.82 |
| 8 | 34.89 | 35.49 | 29.68 | 36.29 | 31.26 | 33.52 |
| 9 | 45.28 | 40.56 | 39.41 | 36.57 | 45.26 | 41.41 |
| 10 | 24.35 | 29.38 | 30.58 | 29.27 | 25.48 | 27.81 |
| 11 | 56.32 | 52.37 | 50.24 | 46.29 | 46.51 | 50.35 |
| 12 | 55.30 | 50.26 | 56.34 | 50.28 | 53.29 | 53.09 |

[Fig. 17: Snapshot of climbing a rough terrain. (a) Test 1 in group 1, where the robot cannot walk due to legs' skidding. (b) Test 1 in group 2. (c) Test 1 in group 3. (d) Test 1 in group 4, where the robot cannot complete the climbing task. (e) Test 1 in group 5. (f) Test 1 in group 6. (g) Test 1 in group 11. (h) Test 1 in group 12.]

[Fig. 18: Snapshot of climbing a stair.]

## C. Discussion

We find the results between simulations in Section VI-C and experiments are different, and they arise from the differences in the chosen parameters, such as the robot's mass, friction coefficient, and torque limit. Then, we will introduce the two reasons accounting for the parameters' difference.

1) In the experiment, the rough terrain's surface is made of an iron sheet, which is only three millimetres thick and can deform slightly under pressure. The buffer caused by the deformation can reduce the leg-terrain impact forces. The simulation's terrain is hard and can result in larger leg-terrain impact forces. Then, in the simulation, we reduce the robot's mass to 5 kg because the smaller mass can result in smaller impact forces, generating smaller inertia forces that can be suppressed easily.
2) Since the mass in the simulation is small, we only need to use much smaller torque limits to steer the legs. Thus, the torque limit in simulation is set as 2.5 N·m, which is much smaller than the value of 16 N·m in the experiment.

The application prospects of our methods are list as follows.

1) The presented stability criterion and enhancement method can be expanded to other thruster-assisted legged robots with some modifications. For example, our methods can be applied to judge and enhance the stability of aerial thruster-assisted legged robots, such as the robot in [Ref-41]. We need to remove the fluid forces applied to the robot's body and legs and modify the contact matrices in Section II-D because its legs are not C-shaped. In addition, our criterion can also be used to judge the stability of wheeled robots but not tracked robots because the wheeled robots touch the terrain with a discrete support manner. We only need to rederive the contact matrices according to the specific form-position relationship between the wheels' touching points and the robot's CoM in Section II-D.
2) Our stability criteria can be used as a constraint while designing the gait planner and controller. In addition, we can use our stability enhancement method to obtain the desired stability margin by suppressing the external disturbances and model uncertainties.
3) Our stability criteria relate to robot mass, torque limits of driving joints, leg-terrain friction coefficient, legs' shape, and thruster forces. Then, our criterion can be applied to guide the design of the robot's design parameters, such as robot mass and geometric parameters. It can also be used to guide the choice of joints' motors and thrusters to obtain the rational torque limits and thrusts and achieve the desired locomotion.
4) Our stability enhancement method provides a solution to maintain the robot's stability by regulating the thruster forces and joint torques separately.
