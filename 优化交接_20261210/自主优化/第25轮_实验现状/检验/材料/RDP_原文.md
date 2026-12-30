# V. EXPERIMENTS

We design experiments to answer the following questions:

- **Q1**: Does tactile signals improve policy performance in contact-rich tasks?
- **Q2:** What are the capabilities of RDP?
- **Q3:** Are RDP applicable to different tactile / force sensors?
- **Q4:** Can RDP react immediately to external perturbations?
- **Q5:** Which design choices matter for RDP? Why can't we simply use small chunk size or temporal ensemble to increase closed-loop control frequency?
- **Q6:** How does tactile / force feedback in TactAR contribute to the data quality in teleoperation?
- **Q7:** How does data quality in teleoperation influence policy performance?

## A. Setup

### 1) Hardware:

The experimental platform consists of two Flexiv Rizon 4 [Ref-19] robotic arms with joint torque sensors and two Flexiv Grav [Ref-17] grippers. For single-arm tasks, we only use one Realsense D435 camera on the robot arm for the wrist view. For the bimanual task, we use two Realsense D435 cameras for wrist views and a fixed Realsense D415 camera in front of the robot workspace for external view. We use three different tactile / force sensors for experiments:

- **GelSight Mini** [Ref-20] (Robotics Package) optical tactile sensor with 8MP resolution at 25 FPS, and it has a $7 \times 9$ marker dot array on the surface.
- **MCTac** [Ref-48] optical tactile sensor with 2MP resolution at 30 FPS, and it has a $5 \times 7$ marker dot array on the surface. We have improved the original design of MCTac [Ref-48], including increasing the size of the marker, reducing the density of the marker, and using white lightning for better tracking stability of the marker. Please see the Appendix A for the hardware details of the improved MCTac sensor.
- Built-in **joint torque sensors** in Flexiv Rizon 4 [Ref-19] robotic arm. We use the estimated TCP force/torque calculated by Flexiv RDK [Ref-18] for experiments. We stream the sensor data at 120Hz and downsample it to 24 FPS. Note that the estimated TCP force / torque signals have relatively larger noise compared to the force sensor mounted on the robot end effector (*e.g.*, ATI mini 45[Ref-3]) due to inaccurate dynamics model, which further challenges the learning algorithm.

In order to evaluate policy performance under different tactile / force sensors, we attach MCTac and GelSight Mini to different fingertips of the same gripper. In this way, we can collect synchronized data from MCTac, GelSight Mini and force/torque sensors simultaneously. The TactAR teleoperation uses a Meta Quest 3 VR headset. All devices are connected to a workstation with an Intel Core i9-14900K CPU and an NVIDIA RTX 4090 GPU for both data collection and evaluation.

### 2) Baselines:

We use the following baselines for comparison:

- **Diffusion Policy**: vanilla implementation of Diffusion Policy [Ref-10] with only visual input (RGB images) and open-loop action chunking.
- **Diffusion Policy (tactile image)**: Diffusion Policy with raw tactile images and visual input.
- **Diffusion Policy (tactile embedding)** Diffusion Policy with tactile embeddings (PCA feature) and visual input.
- **Reactive Diffusion Policy (tactile embedding) (Ours)**: our slow-fast policy with high-frequency tactile embedding (PCA feature) and visual input.
- **Reactive Diffusion Policy (force) (Ours)**: our slow-fast policy with high-frequency wrench (force/torque) and visual input.

### 3) Tasks:

As shown in Fig. 7, we evaluate Reactive Diffusion Policy with three challenging contact-rich tasks.

[Fig. 7: Three experiment tasks including *Peeling*, *Wiping* and *Bimanual Lifting*.]

- **Peeling.** The robot needs to grasp the peeler, approach a cucumber held midair by a human hand, then begin peeling. This task requires the following capabilities: (1) **Precision.** The robot needs to finish the task under environment uncertainties (*e.g.*, different tool grasp locations, different cucumber pose) with high precision (millimeter-level). (2) **Fast response**. The robot needs to react instantly to human perturbations.
- **Wiping.** The robot needs to grasp the eraser, approach the vase held midair by a human hand, then begin wiping. This task requires the following capabilities: (1) **Adaptive force control with rotation.** The robot needs to adaptively track the curved vape surface with different environment uncertainties (*e.g.*, tool grasp locations, vase pose). (2) **Fast response**. The robot needs to react instantly to human perturbations.
- **Bimanual Lifting.** The two robot arms need to grasp the handlers, approach the paper cup, clamp the paper cup with the two handlers, carefully lift the cup along the trajectory of the curve without squeezing it. This task requires the following capabilities: (1) **Precise force control.** The two robots must apply precise force during the task execution. It is crucial to avoid exerting excessive force that could squeeze the cup while also ensuring that the force is sufficient to prevent the cup from slipping. (2) **Bimanual coordination**. (3) **Multi-modality.** As shown in Fig. 7, in the expert data, there are two upward lift trajectories, indicating the presence of multi-modality.

### 4) Evaluation Protocols:

We use *similar initial states* across all methods for both the robots and the objects, by manually aligning the scene with the pre-defined images. There are three test-time variations for *Peeling* and *Wiping* tasks: (a) *No perturbation.* The object is fixed with a random 6D pose in the air. (b) *Perturbation before contact.* The human evaluator will move the object right before the tool makes contact. (c) *Perturbation after contact.* The human evaluator will move the object after the tool makes contact to break the contact state. There are two test-time variations for *Bimanual Lifting* task: (a) *soft paper cup.* (b) *hard paper cup.* We run 10 trials for each test-time variation.

For *Peeling* task, we calculate the score based on the proportion of the peeled cucumber skin to the total length of the cucumber, normalized by the average score of the demonstration data. For *Wiping* task, we calculate the score based on the size of the remaining handwriting compared to the demonstration data. If the residue reaches the human demonstration level, the score is 1; If there is minor residue (less than one third of the handwriting length), the score is 0.5; If significant residue remains, the score is 0. For *Bimanual Lifting* task, if the paper cup is lifted into the air following the designated trajectory without significant compression, the score will be 1; If the paper cup is partially compressed in the air, the score will be 0.5; If the cup is not lifted up, or dropped in the air, the score will be 0. Please see Appendix E for more details of the evaluation protocal.

### 5) Implementation Details:

The Diffusion Policy and our slow policy (LDP) predict open-loop 12 FPS action sequences for each action chunk. The low-frequency observation of LDP includes both visual inputs and tactile / force inputs. The fast policy (AT) takes tactile / force observations at 24 FPS and update new action predictions at 24 FPS. Note that we use 24 FPS because we are constrained by the frame rate limitation of GelSight [Ref-20], which is 25 FPS. Our RDP algorithm can also be applied to higher frequency tactile / force signals in theory. Please see Appendix D, F and I for more details on data collection, the inference process and the hyperparameters.

## B. Results

**Simply adding tactile signals into observation may NOT improve performance for complex contact-rich tasks (Q1).** We have compared the performance of Diffusion Policy using raw tactile images (DP w. tactile img.) v.s. low-dim tactile embedding (DP w. tactile emb.) in Tab. II. Although the performance of both methods is similar, low-dimensional tactile embedding demonstrates greater robustness to texture changes resulting from gel damage or gel replacements during the evaluation process. Therefore, we use tactile embedding in most of our experiments.

TABLE II: Policy Performance for Peeling Task

| | No Perturb. | Perturb. before Contact | Perturb. after Contact | All |
|---|---|---|---|---|
| DP | 0.56 | 0.58 | 0.19 | 0.44 |
| DP w. tactile img. | 0.60 | 0.49 | 0.16 | 0.41 |
| DP w. tactile emb. | 0.48 | 0.55 | 0.15 | 0.39 |
| RDP (GelSight) | 0.98 | 0.93 | 0.80 | 0.90 |
| RDP (MCTac) | **1.00** | 0.84 | 0.79 | 0.88 |
| RDP (Force) | 0.99 | **0.98** | **0.88** | **0.95** |

We also find that Diffusion Policy (DP) incorporates tactile embedding (DP w. tactile emb.) performs similarly compared to DP with purely visual inputs in the three tasks (see Tab II, Tab III and Tab IV). However, despite similar performance, these two DP baselines exhibit different failure modes. We observe that DP with pure visual input frequently predicts inaccurate trajectories and results in large contact forces (*e.g.*, failure case 2 in Fig. 8 (b)), necessitating the human evaluators to move their hands to prevent sensor damage. In contrast, DP with tactile embedding rarely brings large contact forces. It may get stuck when making contact with the object (*e.g.*, failure case 2 in Fig. 8 (a) & failure case in Fig. 8 (c)). This may be because it learns some reactive behavior from the data (*e.g.*, slightly move up when making contact; move down when loose contact). However, since it executes action chunks in an open-loop manner, it lacks the capability for finer adjustments. Consequently, it might quickly transition to a different contact state and repeatedly switch between various contact states. In conclusion, we need a better way to incorporate tactile signals into the policy.

TABLE III: Policy Performance for Wiping Task

| | No Perturb. | Perturb. before Contact | Perturb. after Contact | All |
|---|---|---|---|---|
| DP | 0.75 | 0.70 | 0.25 | 0.57 |
| DP w. tactile emb. | 0.60 | 0.75 | 0.15 | 0.50 |
| RDP (GelSight) | 0.85 | **0.95** | 0.50 | 0.77 |
| RDP (Force) | **0.95** | 0.85 | **0.80** | **0.87** |

TABLE IV: Policy Performance for Bimanual Lifting Task

| | Soft Paper Cup: Clamp | Soft Paper Cup: Lift | Soft Paper Cup: Score | Hard Paper Cup: Clamp | Hard Paper Cup: Lift | Hard Paper Cup: Score | All: Score |
|---|---|---|---|---|---|---|---|
| DP | 0% | 0% | 0.00 | 0% | 0% | 0.00 | 0.00 |
| DP w. tactile emb. | 10% | 10% | 0.10 | 20% | 10% | 0.05 | 0.08 |
| RDP (GelSight + MCTac) | **100%** | **100%** | 0.55 | **90%** | 80% | 0.40 | 0.48 |
| RDP (Force) | **100%** | 90% | **0.80** | **90%** | **90%** | **0.60** | **0.70** |

[Fig. 8: Evaluation results and failure cases of baselines. Please see the website for more details.]

**RDP can perform challenging contact-rich tasks that require precision, adaptive and precise force control, or bimanual coordination (Q2).** As shown in Tab. II, Tab. III and Tab. IV, RDP improves the overall score by a large margin ($> 35\%$) compared to various Diffusion Policy baselines in all three tasks. These tasks require different capabilities, including precision (*Peeling*), adaptive force control with rotation (*Wiping*) and precise force control with bimanual coordination (*Bimanual Lifting*). We believe that these capabilities are highly related to closed-loop adjustments with high-frequency tactile / force feedback.

We have performed some case studies and visualization to analyze how RDP works during these contact-rich tasks in Fig. 9. We have observed that RDP indeed learns reactive behaviors similar to those of humans. For instance, in Case Study 1, when a peeler suddenly comes into contact with a cucumber, the contact force increases abruptly. The fast policy then applies an upward adjustment to the action chunk predicted by the slow policy to reduce the contact force. In Case Study 2, as the peeler approaches the end of the cucumber, the fast policy predicts a downward corrective action, allowing the peeler to closely follow the cucumber's surface and remove more skin. In Case Study 3, when two handlers attempt to clamp the paper cup, the fast policy swiftly predicts an outward corrective action once contact is made, preventing the cup from being squeezed. The magnitude of these reactive behavior adjustments is at the sub-millimeter level, which might appear small but significantly impacts the overall performance of these contact-rich tasks. These minor reactive actions are hard to learn accurately for a policy with open-loop action chunking, but much easier to learn for our fast policy with high-frequency tactile / force control.

[Fig. 9: Visualization of the RDP inference process. The red (left) and blue (right) dots can be seen as the predicted action chunk of the slow policy. The green arrow represents the correction direction and magnitude (scaled up for better visibility) of the reactive action predicted by the fast policy during inference. Please see the videos on the website for more details.]

Particularly, in *Bimanual Lifting* task, we have observed the multi-modal behavior of the RDP model with force input, which indicates that our slow policy (LDP) remains the powerful modeling capabilities of diffusion model.

**RDP are applicable to different tactile / force sensors (Q3).** As shown in Tab. II, the performance of RDP with the two optical tactile sensors (GelSight Mini [Ref-20] and MCTac [Ref-48]) are very close (0.9 vs 0.88) on *Peeling* task. Furthermore, we surprisingly find that RDP can perform well using different tactile sensors (MCTac on the left gripper and GelSight on the right gripper) at the same time for the *Bimanual Lifting* task (see Tab. IV). Note that GelSight Mini and MCTac have different LED colors (RGB vs white), different gel material (hard vs soft), different marker arrays ($7 \times 9$ vs $5 \times 7$), different resolutions (8MP vs 2MP) and different frame rates (25 FPS and 30 FPS). This validates the effectiveness of our tactile representation and the versatility of the RDP algorithm.

RDP is also applicable for force / torque sensors. Tab. II, Tab. III and Tab. IV have shown that RDP with simple force input without any additional design achieves the best results in all three tasks. Despite the significant noise associated with the force sensor during rapid robot movements (as evidenced in the TactAR part of the supplementary video), the RDP algorithm successfully identifies useful patterns from the noisy data. We hypothesize that the force sensor may yield better results due to its lower latency and reduced dimensionality compared to optical tactile sensors, which potentially facilitates easier learning by the network.

**RDP can react immediately to external disturbances (Q4).** We find that the slow-fast design of RDP significantly improved the model's response speed to external disturbances. For example, in Tab. II, RDP (GelSight) achieves a score of 0.8 on the hardest setting (Perturbation after Contact) in *Peeling* task, while the DP baseline with tactile embedding only achieves a score of 0.15. In the *Wiping* task (see Tab. III), we find that RDP also achieves a higher score compared to DP baselines under human perturbations. Fig. 8 has shown some typical failure cases for DP baselines under human perturbations (*e.g.*, failure case 1 in *Peeling* (a) task and *Wiping* (b) task). When the robot loses contact with perturbations (*e.g.*, moving down), the DP baselines will execute the remaining trajectory in the action chunk in an open-loop manner, resulting in broken cucumber peels and residual handwriting on the vase that were not completely wiped off. In contrast, the RDP algorithm can immediately change the predicted trajectory with the fast policy in a closed-loop manner, which leads to better results.

**Slow-fast hierarchy, relative trajectory and latency matching are essential for RDP performance (Q5).** As shown in Fig. 5, there are two ways to increase the closed-loop control frequency without our slow-fast hierarchy: (1) reducing action chunk size. (2) using temporal ensemble. However, experiments in Tab. V have proved that these two options both have significant side effects. We can see from Tab. V that when the action chunk size is reduced from 8 to 2, the DP baseline tends to get stuck before grasping (failure case 4 in Fig. 8 (b)), which makes the grasp success rate drop from $100\%$ to $20\%$. Policy with small chunk size is very sensitive to non-Markovian behaviors (*e.g.*, pauses in the air) commonly found in human demonstration data, so we can not simply reduce chunk size.

TABLE V: Effects of Chunk Size and Temporal Ensemble

| | action chunk size | temporal ensemble [Ref-40] factor | Wiping, Perturb. after Contact: Grasp | Wiping, Perturb. after Contact: Score |
|---|---|---|---|---|
| DP w. tactile emb. | 8 | - | **100%** | 0.15 |
| DP w. tactile emb. | 2 | - | 20% | 0.10 |
| DP w. tactile emb. | 8 | $\tau$=0.2 | 30% | 0.05 |
| DP w. tactile emb. | 8 | $\tau$=0.5 | 0% | 0.00 |
| DP w. tactile emb. | 8 | $\tau$=0.8 | **100%** | 0.15 |
| RDP (GelSight) | 8 | - | **100%** | **0.50** |

Temporal ensemble [Ref-70, Ref-40] can perform semi-closed-loop control by averaging predictions from multiple timesteps. We have also tried different temporal ensemble factors $\tau$ in HATO [Ref-40], and the experiments in Tab. V have shown that the model performance is very sensitive to $\tau$. When $\tau = 0.2$, the average weight will focus more on the newest predictions, which makes the model behavior similar to the policy with small chunk size and causes low grasp rate ($30\%$). When $\tau = 0.8$, the average weight will focus more on the oldest predictions, which makes the model behavior over-smoothed and hurt reactive ability (failure case 3 in Fig. 8 (b)). Thus, it is very hard to balance temporal consistency and reactivity with temporal ensemble.

As shown in Fig. 10, the relative trajectory prediction performs much better compared to the absolute action prediction in *Peeling* Task. It may be because relative trajectory are easier to learn for a smaller, fast policy, which brings a more generalizable reactive strategy from tactile feedback. In addition, the relative trajectory also compresses the latent space, facilitating the learning process of the latent diffusion policy. We also find that latency matching also contributes a lot to the policy performance (see Fig. 10) by ensuring smooth action transition between action chunks and reducing out-of-distribution (OOD) behaviors.

[Fig. 10: Ablation Study.]

Please see Appendix G for more ablation results.

**Tactile / force feedback in TactAR improves data quality in contact-rich tasks by improving the stability of contact forces (Q6).** We have conducted a user study on how tactile / force feedback in TactAR helps the data collection process. We invited 10 users with different levels of experience in VR teleoperation or Imitation Learning (IL). Please see Appendix H for more details of the user study. We perform $10 \times 10 \times 2 = 200$ trials in total for quantitative analysis. As shown in Fig. 11, most of the users ($\geq 70\%$) found that tactile / force AR feedback is very helpful in data collection, regardless of whether they were acting as the teleoperator or the person holding the cucumber. In Fig. 12, we can see that tactile / force feedback in TactAR can greatly improve the data quality from both the normalized peeling length ($0.72 \rightarrow 0.91$) and the ratio of stable contact force ($0.58 \rightarrow 0.87$).

[Fig. 11: User study results among 10 users on teleoperation w./w.o. tactile / force feedback in *Peeling* task.]

[Fig. 12: Teleoperation data quality of 10 users on *Peeling* task (no perturb.) w./w.o. tactile / force feedback.]

For a more detailed quantitative analysis of contact forces, we collect data (10 demos) for *Peeling* task with the same user by VR teleoperation and TactAR respectively, then we calculate the Rolling Standard Deviation of the recorded force curve with a window size of 10 steps, and the results are shown in Fig. 13. We can observe that using TactAR to collect data helps avoid a large rolling standard deviation, indicating reduced temporal fluctuations and more stable contact forces.

[Fig. 13: The stability of contact forces with different teleoperation systems in *Peeling* task. Data collected with TactAR has higher stability of contact forces compared to traditional VR teleoperation.]

**High-quality data will help the model to discover useful patterns more easily (Q7).** We have collected the same number of demonstrations (60) for *Peeling* task with traditional VR teleoperation without tactile / force feedback and trained RDP (force) with these data. The results in Fig. 14 show that data quality has a large influence on policy performance (the score decreases by more than $30\%$). We observe that policies trained with low-quality data exhibited more unstable performance, such as more unstable force during peeling and a higher likelihood of breaking halfway through. A possible explanation is that the Fast Policy in RDP is designed to identify associations between tactile / force signals and trajectories from the data and learn reactive behavior. When contact forces in the data are highly unstable, the Fast Policy struggles to identify reasonable associations, which reduces performance.

[Fig. 14: How data quality influences policy performance of RDP (force) in *Peeling* task.]
