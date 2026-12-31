# 实验审计一｜原文逐段核对

固定学习仓库 0af9f4506aca2fdbe87ceb2c09186ecdb344efdc。以下按 PDF 首面为第 1 页。选材先看能否回答同一个实验问题。以学习组目录内的空间学习、变阻抗和力跟踪三篇为主，另读原分组允许精读的两篇 T-RO。用 GitHub 读取仓库原 PDF、从内存提取正文，双栏按小节和图号校顺。以下短语用于定位，完整原段留在授权文件中。每个序号内容依次给出该句新增的信息、衔接及英文构造。没有从审稿件、封存组或外网补入材料。

## 1. 不同路径上怎样公平地读力和位移

Lin Yang 等，*Spatial Iterative Learning Control for Robotic Path Learning*，IEEE Transactions on Cybernetics 52(7), 2022。文献资料/学习组/Spatial_Iterative_Learning_Control_for_Robotic_Path_Learning.pdf。工具曾提示 PDF 流解压告警，以下采用连续可读的正文，不据此读取曲线点值。

- 第 5 页（5793）结束式 (30)–(31) 的证明后，§IV 开篇四句。① “through simulation studies” 定证据类型。② 机器人接触未知形状表面，is expected to change 将改参考与目标力连起来。③ “different desired contact forces” 预告先换目标。④ “two comparative simulations” 引出两个比较对象。§IV-A 接坐标、速度和式 (17) 的倒数项。可借鉴的是在切换证据类型时交代问题、操作和对象。
- 第 6 页（5794）§IV-A Fig. 4 段完整四句。① “the case of” 锁定 1 N。② 主语 actual trajectory，动词 deviates，目的从句说明为什么离开表面原位。③ As 从句把恒力条件接到轨迹平行。④ “the bottom subfigure” 用力回验位移解释。下段 Fig. 5 改成位置相关目标，看起点偏离和终点重合。可用于 Fig. 2 的上下排互证，图的上下次序无需照搬。
- 第 6–7 页 §IV-B Figs. 6–7 的结果段。① 指明 time-based ILC 的图。② 说明转至空间域便于读。③ 一句 while 对举加速与减速。④ 写振荡。⑤ 用 “at the same time” 说明同一时刻触及不同位置。⑥ 再说速度变化较大时的趋势。⑦ 从观察推广到适用条件。⑧ 转向所提方法。⑨ 指定十次迭代后的颜色和两种速度下的两个量。取 ①–⑤、⑨ 的可追查性，⑦ 的普遍性措辞不移用。§IV-C 式 (32) 又单列阻抗基线，保留惯量与阻尼、改环境刚度，Fig. 8 同时给轨迹和力。下一节另起实物任务，不能把仿真当成实物复现。

## 2. 同一任务中哪些变化可以用来归因

Yongping Pan 等，*Composite Learning Variable Impedance Robot Control With Stability and Passivity Guarantees*，IEEE Robotics and Automation Letters 9(1), 2024，E12。文献资料/学习组/Composite_Learning_Variable_Impedance_Robot_Control_With_Stability_and_Passivity_Guarantees.pdf。

- 第 6–7 页（124–125）§III-C 的模式解释接 §IV，先把五项任务与模式对应。第 7 页设置段三句。① 主语 controller，列式 (8)、(3)、(9)、(17) 与参数。② “is obtained by simply setting” 把 CL-CIC 定义为给同一控制器固定两个权重。③ “after the convergence” 交代等价有条件，给下一段参照。
- 第 7 页 Figs. 7–8 完整结果段六句。① 估计范数在交互前已稳定，交互时保持。② 自由运动下相同权重 → 近似相同误差 → 回指 §III-C。③ “during contact” 换到 S3–S5，低刚度阻尼伴随较大误差及较小力矩，各附相应子图。④ 人介入时权重趋于 1，机器人切换模式。⑤ Hence 接力矩及可操作性。⑥ “decreases as” 用速度和阻尼的联动解释响应。可移用的是把不利方向、代价和伴随变量放在同一条件下。③ 负载很大，英文可拆句。
- 后段 Table I 分量列指标，再说明 S2 为什么缺基线、为什么不列误差。Fig. 9 另给十人测试，结论回到模式与适用对象。多任务编号与逐条列优点属个人组织。单一权重策略同时固定两个权重，整体效果不能直接分给其中一个。

## 3. 量化之前先划定时间窗

Chengguo Liu 等，*Neural Learning-Based Adaptive Force Tracking Control for Robots With Finite-Time Prescribed Performance Under Varying Environments*，IEEE Transactions on Industrial Electronics 71(12), 2024。文献资料/学习组/Neural_Learning-Based_Adaptive_Force_Tracking_Control_for_Robots_With_Finite-Time_Prescribed_Performance_Under_Varying_Environments.pdf。

- 第 5–6 页（16342–16343）式 (32)–(34) 后 §IV 指明硬件、传感和频率，A 先验内环。B 首段四句。① “three experimental cases” 指向 Fig. 8。② 展开平面、斜面、复杂表面。③ 指定未知量。④ 参数集中交代。紧接着的一个复句把接触建立、去程、返程按 5 s 分开。
- 第 7 页（16344）§IV-B 结果段。① Fig. 9 指明两法和平面。② 分别谈瞬态和稳态。③ Figs. 10–11 转两种更复杂的表面。④ 先写 AC 的变化。⑤ 用相同条件接 AFTAC。⑥ Fig. 12 回看 DOB 补偿。⑦ “within the time range of” 为 RMSE 划出 5–45 s。⑧ Fig. 13 给比较量级。⑨ Overall 推广。后接 §V 将收敛时间限制回指式 (52)。借鉴 ⑦，合并值、阶段值须指清纳入样本。⑧ 的倍数措辞和 ⑨ 的宽泛评价不照用。原文给出 1000 Hz 控制频率，未由此得到时延分布。

## 4. 先把阶段变化和对照的相同部分说清

Chenguang Yang 等，*Human-Like Adaptation of Force and Impedance in Stable and Unstable Interactions*，IEEE Transactions on Robotics 27(5), 2011，E02。文献资料/Human-Like_Adaptation_of_Force_and_Impedance_in_Stable_and_Unstable_Interactions.pdf。

- 第 6–7 页（923–924）§III-B 在 Fig. 4 前设四阶段。第 7 页速度项加入和撤去段。① “When … is introduced” 标出跟踪变差的时刻。② “while … is learned” 接阻尼与恢复。③ 再用平均误差及约十周期核对。④ 第 91 周期卸载，前馈记忆与误差反向相接。⑤ 指明随后回落。下段回查刚度与前馈，“probably due to” 区分解释与观察。
- §III-C 完整三句。① “the same simulation while adapting only” 定义对照，括号保留未重置的条件。② Fig. 5 分两种发散场说明只学前馈的结果。③ 交代传统迭代重置与本文连续运行的区别。§III-D 概括仿真，§IV 才给理论。借鉴重置语义和时刻，不能移用其收敛结论。

## 5. 同一优势在哪些条件下消失

Xueyan Xing 等，*Impedance Learning for Human-Guided Robots in Contact With Unknown Environments*，IEEE Transactions on Robotics 39(5), 2023，E03。文献资料/Impedance_Learning_for_Human-Guided_Robots_in_Contact_With_Unknown_Environments.pdf。

- 第 7–8 页 §V-B 式 (27)、(28) 限制末次迭代，Fig. 5 从轨迹、误差与付出转到辨识扰动。§V-C 由同一受试者改变扰动等级，式 (29) 设积分区间，式 (30)–(31) 以关闭控制为分母，随后交代参数沿用。
- 第 9 页（3713）Fig. 6 相邻两段。① “of five trials” 指明均值来源。② “does not offer an obvious advantage” 先说小扰动下优势有限。③ “in both” 把两个任务共同的变化接上。④ “no further improvement” 仅指 Fig. 6(b) 的高等级段。下段① 改看付出，仍分两类任务。② 指明两控制器的差异。§V-D 才换为六人汇总。可学条件限定，不能把同一条历史中的复访写成独立重复。

## 横向结论与证据缺口

三篇以上共同出现的做法有三项。其一，用任务和变化条件规定结果读法（五篇）。其二，将外部表现与同条件的第二种量或机制相互核对（Yang 两篇、Liu、Pan、Xing）。其三，把迭代阶段或统计范围放回指标（两篇 Yang、Liu、Xing）。各篇有的先给基线，有的先给所提方法，图号作主语和句末引图均成立。图表取舍依据是是否增加了读者能检查的关系。

本轮推论为先说明比较改变了什么，再决定能把多大的差距归给什么。它不是五篇都写过的口号。时间预算、延迟回放及超时分母来自本项目代码，未从这五篇归纳出硬实时写法。学习组中的 IL-SOGP.pdf 首页为 *Gaussian Process-Enhanced Impedance Iterative Learning for Robot Interaction Control*，IEEE CAI 2024，不能以它核验 E17 的 JAS 2025 原句。相近题名的 Guo 论文为 ICIT 2024，也未计入期刊篇数。E14 与调试清单 D2 同题，未读取其原文。请负责人核对 E17 原始路径及 E14 的数据隔离后再安排相应测试，当前不改旧例库。
