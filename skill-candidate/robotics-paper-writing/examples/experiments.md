# 机器人论文实验部分：案例层

配合 [../sections/experiments.md](../sections/experiments.md)（经验层）使用。按功能查原句，学句型和逻辑，不照搬内容。
引文均逐字摘自原文实验部分，已用脚本对照 PDF 提取文本核实；页码为 PDF 页码。前八节按功能给出单句，第 9 节给出完整段落。

## 论文清单
| 编号 | 期刊、年份 | 论文 | 实验结构一句话 |
|---|---|---|---|
| E01 | TMECH 2018 | A DMPs-Based Framework for Robot Learning and Generalization of Humanlike Variable Impedance Skills | 切割任务先单维泛化（轨迹、刚度）→ 搬放任务双维泛化对照，给成功次数 |
| E02 | TRO 2011 | Human-Like Adaptation of Force and Impedance in Stable and Unstable Interactions | 仿真复现人类实验 → 多力场圆轨迹 → 只学前馈的 ILC 消融 → 1-DOF 到 7-DOF 真机 |
| E03 | TRO 2023 | Impedance Learning for Human-Guided Robots in Contact With Unknown Environments | 虚拟扰动（真值可知）→ 真实接触；每节先单名代表受试者的细节，再六名受试者统计 |
| E04 | 会议论文 | Learning Compliant Grasping and Manipulation by Teleoperation with Adaptive Force Control | 平台与单步耗时 → 四个难度递增的任务，前三个对比位置控制，最后加固定增益基线 |
| E05 | Mechatronics 2020 | Multi-Hierarchy Interaction Control of a Redundant Robot Using Impedance Learning | 底层控制器分工况验证（含 DOB 消融）→ 阻抗学习先仿真后真机 |
| E06 | TNNLS 2019 | Robot Learning System Based on Adaptive Neural Control and DMPs | 有无 NN 学习对照 → 权值范数解释 → 两个 DMP 任务验证泛化与学习 |
| E07 | TRO 2023 | Learning a Flexible Neural Energy Function With a Unique Minimum | 数据集上对比能量函数和示教学习方法 → 专项与消融 → 两个真机任务 |
| E08 | TNNLS 2022 | Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots | 仿真：轨迹 → 误差 → 逼近与权值收敛，对比 PID 与 NNLC |
| E09 | TII 2017 | Neural Control of Bimanual Robots With Guaranteed Global Stability and Motion Precision | 四段设置 → 一段结果，含两个去模块变体 |
| E10 | TIE 2018 | Physical Human–Robot Interaction of a Robotic Exoskeleton by Admittance Control | 硬件与增益 → 三名受试者结果 → 常阻抗对比 → 编号小结回指图号 |
| E11 | ICRA 2019 | Residual Reinforcement Learning for Robot Control | 先列研究问题，设置与结果逐节对应 |
| E12 | RA-L 2024 | Composite Learning Variable Impedance Robot Control With Stability and Passivity Guarantees | 五个连续任务 → 曲线与机理 → Table I 汇总四条优势 → 多受试者安全测试 |
| E13 | RAS 2023 | Model Predictive Impedance Control With Gaussian Processes for Human and Environment Interaction | 总览表把模块对应到小节 → 四个任务各自“设置段 + 结果段” |
| E14 | TCST 2022 | Impedance Learning-Based Adaptive Control for Human–Robot Interaction | 弹簧环境 → 真人；每节“设置与调参 → 轨迹与误差 → 内部变量” |
| E15 | TSMC 2025 | Human-Inspired Adaptive Optimal Control Framework for Robot–Environment Interaction | 三个模块分别仿真（含消融）→ 真机集成，工况逐级加难 |
| E16 | TRO 2018 | Force, Impedance, and Trajectory Learning for Contact Tooling and Haptic Identification | 仿真机理 → 真机分项（周期、切割、钻孔、触觉探索）→ 讨论边界 |
| E17 | JAS 2025 | Robot Impedance Iterative Learning With Sparse Online Gaussian Process | 平台与图例约定 → 收敛 → 泛化 → 鲁棒，后节复用前节设置只改一个条件 |
| E18 | TIE 2023 | Fixed-Time Neural Control of Robot Manipulator With Global Stability and Guaranteed Transient Performance | 仿真与真机镜像：设置（含公平性）→ 结果 → Remark 交代局限 |


## 1. 段落骨架范例
- **后节复用前节、只改一个条件**（E17 p7）：“To demonstrate the robustness of the proposed IL-SOGP, we choose the same cases and parameters as those in Section IV-B, except that the centripetal-Coriolis and friction compensation terms in the inner loop torque controller are ignored.” —— 先说本节检验什么，再说与哪一节相同、只改了什么。
- **外部表现之后接内部变量**（E06 p8）：先给有无 NN 学习的跟踪误差，再指出重力项受负载影响最大，专门展示其权值范数。
- **汇总表接编号小结**（E12 p7）：“These data quantitatively validate the following key merits of the proposed CL-VIC: 1) …” —— 表中每类指标对应一条优势。
- **先列研究问题，后续小节逐一回应**（E11 p3–p6）。
- **代表性单次与多次统计分开**（E03 p8–p13）：先用一名代表受试者展示轨迹和迭代细节，再用六名受试者的统计图检验普遍性。
- **单段内一个现象一个单元**（E12 p7，见 3.3 与 3.4 的两句）：权重 → 刚度阻尼 → 误差 → 接触力矩，每步都带方括号子图号。

## 2. 引出图表
- “The experimental results are depicted in Figs. 5–9.”（E05 p6）—— 总引一组图，再逐图展开。
- “Simulation results are presented in Fig. 2.”（E02 p5）
- “Figs. 11–15 show that the NN weight parameters converge to constant values in about 10 s, a time interval after which the overall tracking performance remains substantially unvaried.”（E08 p9）—— 同类图合并引用，句中直接给结论和数值。
- “Initial divergent trajectories become straight and successful after learning [see Fig. 2(a)].”（E02 p5）—— 结论作主句，图号放方括号。
- “From Fig. 5 we can see that the end-effector is holding at a fixed position in all directions in the free movement period.”（E05 p6）

## 3. 结果：现象、数值、原因
### 3.1 数值对比
- “The peak of the tracking error of the proposed controller is nearly 70% lower than the case of the NNLC controller.”（E08 p9）—— 指标 + 百分比 + 参照。
- “The average cost function value of our method is only 19.19% higher than that of LQR, whereas the other two methods show increases of 72.44% and 51.70%, respectively.”（E15 p9）—— 以有先验的理想方法为锚，用 whereas 并列其他方法。
- “This was five times larger than the steady-state amplitude of the deviation obtained using the proposed scheme demonstrated in Figs. 4 and 5.”（E14 p8）—— 倍数比较。
- “Consequently, ABBFNN combines these advantages, achieving the fastest convergence at 0.091 s with the smallest convergence error of 3.25 × 10−5 m and 7.01 × 10−5 m.”（E15 p11）—— 消融各项之后的合并结论，带数值。
- “It is shown that the IL-SOGP provides smaller mean values and variances, and after 3 iterations, it performs better than the classical IL after 10 iterations.”（E17 p6）—— 迭代方法用“几轮赶上几轮”比较。
- “From Fig. 25 we can further observe that the cost function decreases significantly when the iteration number increases, reaching about 5 times less than its first iteration.”（E05 p11）
- “The robot is required to perform the subtask five times under each one of the three conditions described above, resulting in a successful rate of 0/5, 1/5, and 5/5, respectively.”（E01 p6）—— 成功率型结果，含失败。

### 3.2 统计与对照
- “We conducted an analysis of the force sensor inside the surface boundaries, which exhibit a force of 0.0338 N in average with a standard deviation of 0.0088 N.”（E16 p9）
- “The value from outside the surface (when there is no contact) is 0.0151 N in average with a standard deviation of 0.0109 N, which is statistically smaller than the one inside the surface boundaries”（E16 p9）—— 用无接触对照排除传感器偏置。

### 3.3 归因
- “As the CL-VIC has low stiffness and damping (due to a large ωs and a small ωd) during contact [see Fig. 7(c), (d) and 8(c), (d)], it shows a larger e in the contact tasks (S3-S5)”（E12 p7）—— 原因作状语从句在前，现象在后，括号给机制来源。
- “This larger deviation using the previous method [44] is due to the lack of consideration of robot and environment uncertainties.”（E14 p8）—— 基线较差的原因指向它缺少的机制。
- “Unlike residual RL, the pure RL approach needs to learn the structure of the position control problem from scratch, which explains the difference in sample efficiency.”（E11 p4）—— which explains 收束差异。
- “When all the external force fields are released at period 91, a large tracking error appears in the reverse direction due to the memory of learned feedforward force”（E02 p7）
- “Note that the level reached is slightly less than Fc=20 N, probably due to the assistance that is provided by increased impedance during these periods.”（E02 p7）—— 推测性原因用 probably 标出。
- “The estimation accuracy of the interaction force can be explained according to (14) and (15).”（E10 p8）—— 回指前文公式。
- “The oscillations seen in the closed-loop system’s response were due to the tracking of repetitive trajectories of the motion and fluctuation of the error around zero, and not because of the chattering phenomenon.”（E14 p11）—— 主动排除审稿人可能的另一种解释。

## 4. 不利结果、代价与局限
- “Also, the IL-SOGP exhibits more sharp changes of [Bd] and [Kd], which is caused by the low frequency of the admittance control part …”（E17 p5），随后用 But 说明这些变化幅值小、不在力和位置上引起突变 —— 承认 → 原因 → 影响范围。
- “However, the human joint cost did not improve the vibration suppression as significantly as the disturbance cost as seen in Table 3.”（E13 p10）
- “This was typically accompanied by infeasible optimization problems (i.e., no solution meeting constraints could be found).”（E13 p9）
- “When the velocity-dependent interaction force Fv is introduced, we see that the tracking performance worsens (observe the few periods starting from the 60th).”（E02 p7）
- “While some peaks occurred in the robust gains at the beginning of this interaction in following the triangular trajectory (depicted by black circles in Fig. 18) compared to the previous case …”（E14 p12）—— 难工况的局部退化在图上圈出。
- “However, in Fig. 2(a), the updated feedforward force and impedance do not converge to the values of the environment.”（E16 p5）—— 随后在下一节引入解决办法。
- “In fact, better control performance can be obtained with more proper designed parameters in the two comparative controllers during the process of our massive repeated experiment.”（E18 p8）—— 承认基线仍有调优空间。
- “It should be noted that the learning results for these compared approaches might be slightly different from their original articles due to the different optimization algorithms and initial (hyper)parameter settings.”（E07 p14）
- “Larger controller learning rates (QF, QK, QD, Qr) may enable it to adapt to fast changing environments, although too large learning rates may reduce the system robustness.”（E16 p10）—— 参数取舍的边界。
- “This reference trajectory slightly deviates from the 10 cm radius circle, due to the H-MAN sensing error from cable deformation and to the variability of exerted force.”（E03 p7）—— 平台带来的偏差先交代，避免读者归咎于方法。
- “One limitation of our approach is the lack of tactile feedback.”（E04 p7）

## 5. 参数、调参与公平性
- “To be fair, all the physical parameters, the predefined output constraints, and the desired trajectory of the robot system are set the same as that in the above simulation study.”（E18 p7）
- “To conduct fair comparisons, the optimization algorithms for the CLF-DM, τ-SEDS, and CDSP are both chosen as the “trust-constr” …”（E07 p13）
- “Hyperparameter settings for the compared data-driven energy functions are determined according to their article descriptions.”（E07 p12）
- “For further comparative analysis, a previous impedance-varying strategy proposed in [44] was implemented with the same resistive force field (see Fig. 2) and circular trajectory.”（E14 p8）接 “The same approach was employed to adjust the gains of this controller as the one introduced at the beginning of this section and demonstrated in Fig. 3.”（E14 p8）—— 条件对齐 + 调参流程对齐。
- “These values were determined by trial-and-error and performing initial experiments to achieve optimal tracking and flexibility performance of the pHRI system.”（E14 p7）—— 如实交代试凑。
- “… only the MPC parameters relating to the chance constraint (… chosen by hand tuning) and well-damped constraint (ξ = 1.2) are changed.”（E13 p8）
- “The same set of adaptation gains of β = 0.01, QF = 5, QS = 120, and Qr = 0.01 was used during all the experiments in order to test the versatility of the adaptive controller …”（E16 p7）—— 统一参数作为论据。
- “The force/torque sensor was used for the purpose of recording but not used in the proposed controller.”（E16 p8）
- “In order to well approximate the robot dynamics and considering both the accuracy and the computational efficiency, we divide the inputs of RBFNN into two groups …”（E09 p7）—— 给参数设计的理由。
- “In all simulation plots, we use 10 random seeds and report a 95% confidence interval for the mean.”（E11 p3）—— 重复次数与统计口径。
- “The other parameters use the previous definitions.”（E15 p12）

## 6. 消融与部件对比
- “A composite learning constant impedance controller (CL-CIC) is obtained by simply setting ωd = 1 and ωs = 0 in (8) of the proposed CL-VIC for comparisons.”（E12 p7）—— 变体由所提方法退化得到，其余不变。
- “In addition, comparative experimental results based on two modified controllers are shown in Fig. 7(d)–(f) (u1(t) controller without NN adaptation; u2(t) controller without both transient and …”（E09 p7）
- “To illustrate the difference of the novel control with respect to traditional ILC, we performed the same simulation while adapting only the feedforward force, which corresponds to ILC …”（E02 p7）
- “Next, to demonstrate the effectiveness of bias and adaptive gain adjustment, an ablation study is conducted, and the tracking errors for bias BFNN (BBFNN) and adaptive BFNN (ABFNN) are shown …”（E15 p10）
- “Clearly, compared to the baseline, the bias effectively mitigates post-convergence oscillations, reducing the tracking error.”（E15 p10）与 “Meanwhile, adaptive gain adjustment reduces the overall tracking error throughout the process, effectively accelerates the rate of convergence, and minimizes the convergence time.”（E15 p10）—— 每个模块对应一种改善。
- “Without the position constraint, the corresponding reproduction trajectory (represented by the blue dashed line) will also pass through the cylinder.”（E07 p16）

## 7. 计算时间与实时性
- “The average updating time at each time step is 0.036s.”（E04 p5）
- “Also, the well-damped constraint was found empirically to have lower computational cost, with an average MPC rate of 22 compared with 13 for the chance constraint (Table 2).”（E13 p9）—— 计算代价与控制效果放在同段比较。
- “It should be noted that although the PA needs to online solve the optimization problem described in (46) and (47), the real-time property could be ensured due to the succinct QP formulation.”（E07 p15）接 “As a result, the sampling period is set as 5 ms in the experiment.”（E07 p15）—— 先说为何可实时，再给周期。
- “The proposed adaptation algorithm runs on top of a low-level controller with 1-kHz rate [34]–[36] and directly commands the desired feedforward torque and impedance to it.”（E02 p9）

## 8. 小结句
- “In summary, compared to the classical IL, the proposed IL-SOGP has better position tracking and faster iterations in Case 1 and has a smaller interaction force …”（E17 p6）—— 对照对象 + 分工况结论。
- “The simulation results show that the performance of the hand-engineered controller decreases as the block rotation angle increases, whereas our control method maintains a constant average performance.”（E11 p5）—— 用趋势对比作结论。
- “Thus, as a conclusion, using fewer demonstration trajectories may improve the reproduction accuracy due to the reduced disturbances.”（E07 p15）—— 结论带原因和情态限定。
- “This result suggests the potential for RL to address practical issues in automation such as sensor drift.”（E11 p6）—— 外推用 suggests the potential。

**不宜学的小结**：“Therefore, the proposed controller demonstrates better control performance than the other two controllers.”（E08 p9）、“So the superiority of the proposed control scheme has been shown in the aspect of the transient performance.”（E18 p7）、“In summary, from these results we can see that our proposed control approach is effective …”（E10 p8）—— 没有数值和条件，读者从句子本身得不到新信息。

## 9. 完整段落
前八节是单句，这里给出完整的段落，看一段怎样由头写到尾。[body.md](body.md) 的 B10（区分指标与显著性）、B12（消融前先交代保持不变的因素）、B14（比较后解释原因）也是完整片段。

**节首与设置**（E03 p6，两段；第一段其余的伦理和受试者信息略）：先说要检验控制器的哪两项能力，再写平台；最后一句说明这样设置保证了什么。

> To test the ability of the proposed impedance controller to identify the environmental disturbances and stably compensate for it, an experiment was implemented on a planar H-MAN robot with a virtual, software designed disturbance.
>
> The experimental setup with the planar H-MAN robot is shown in Fig. 3. A graphical user interface (GUI) is designed to display the target trajectory and the cursor indicating the handle's position. In the experiment, the human operator holds the handle and guides the robot to track the target trajectory with the cursor on the GUI. The H-MAN robot is equipped with an ATI Mini 40 force/torque sensor at the handle. Since the virtual disturbance is introduced in software as a part of the control input of the robot (instead of stemming from interaction with a physical environment), the force measured by the load cell is only from the human.

**对比结果**（E03 p6–p7）：参照 → 不控制时的影响 → 已有方法改善到哪里、缺什么 → 所提方法 → 原因，并用另一幅子图作证据。

> Fig. 4(a) shows the trajectories of a representative subject in one trial. In Fig. 4(a), the dashed black line, corresponding to the subject guiding the robot without control and without disturbance, serves as a reference for best possible guidance. This reference trajectory slightly deviates from the 10 cm radius circle, due to the H-MAN sensing error from cable deformation and to the variability of exerted force. We see in Fig. 4(a) that in the control off condition the disturbance largely affects the tracking error performance so that an effective control strategy is necessary to mitigate this negative effect. Although the velocity-based impedance adaptation improves the tracking performance, there is still tracking error with this method which does not model the environment interaction. Fig. 4(c) and (d) suggests that the proposed impedance learning controller yields a better tracking performance while decreasing the effort to drive the robot for tracking the moving target. This arises as this controller accurately identifies the virtual environment. Fig. 4(b) indeed shows that the disturbance $d$ is well identified.

**条件逐级改变**（E03 p9，相邻两段）：先写没有优势的条件，再写优势随条件怎样变化，最后说明为何不再改善。

> Fig. 6 shows the average percentage index $P_E$ and $P_F$ of five trials in different tasks. As we see in Fig. 6(a) and (b), impedance learning does not offer an obvious advantage over the velocity-based method to reduce the tracking error for an environmental disturbance of small amplitude. However, in both the nonrepetitive and repetitive tasks, the tracking performance benefits increase with the disturbance level, exhibiting less tracking error at higher levels. Due to the limited capability of controllers in improving trajectory tracking performance and the limitation of the robot platform, no further improvement over $L = 3$ is observed in Fig. 6(b).
>
> Fig. 6 shows that the effort reduction with both the velocity-based and impedance learning control increases with the disturbance level in the nonrepetitive and repetitive tasks. However the benefits of the impedance learning approach are larger compared to the velocity-based approach.

**多个工况的机理**（E12 p7）：先写两者相同的工况，再写不利的误差和它换来的好处，每个现象后面紧跟原因。

> Experimental results by the two controllers are demonstrated in Figs. 7 and 8, in which the parameter estimate norm $\|\hat W\|$ converges to a certain constant under the IE condition before performing the interaction tasks, and it remains unchanged even during the execution of the interaction tasks [see Fig. 7(a)]. The usage of the weights $\omega_s = 0$ and $\omega_d = 1$ during the free motion (S1) [see Fig. 7(c), (d)] results in almost the same tracking errors $e$ for the CL-VIC and CL-CIC [see Fig. 7(e)], which is consistent with the analysis of the robot-dominant mode in Section III-C. As the CL-VIC has low stiffness and damping (due to a large $\omega_s$ and a small $\omega_d$) during contact [see Fig. 7(c), (d) and 8(c), (d)], it shows a larger $e$ in the contact tasks (S3-S5) [see Figs. 7(f) and 8(b)], which is advantageous to keep the contact torque $\tau_e$ small in both the stiff and damping contact environments, avoiding damage to equipment [see Figs. 7(b) and 8(a)]. Besides, the robot transitions into the human-dominant mode when the human intervenes, as $\omega_s$ rapidly increases to 1 [see Fig. 7(c)]. Hence, the human can freely operate the robot with a safe $\tau_e$ [see Fig. 7(b), (c)]. Moreover, $\omega_d$ decreases as the robot velocity $\dot q$ increases [see Fig. 7(d)], which makes the robot respond faster to human instruction in the human-dominant mode.
