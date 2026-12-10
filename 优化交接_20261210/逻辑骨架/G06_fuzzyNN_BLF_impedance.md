# G06 逻辑骨架：Adaptive Fuzzy Neural Network Control for a Constrained Robot Using Impedance Learning

## 0. 基本信息
- 期刊与年份：IEEE TNNLS，2018（vol. 29, no. 4）。
- 贡献类型：新控制器（模糊 NN 逼近未知动力学＋tan 型 BLF 处理约束＋由阻抗模型生成期望轨迹）＋理论条件（输出约束与全状态约束两种情形下的有界性，后者借助 Nussbaum 型引理）。正文中的「阻抗学习」实际上是一个在线滤波器，由阻抗模型生成期望轨迹，不是参数学习。
- PDF：D:\桌面\论文\Adaptive_Fuzzy_Neural_Network_Control_for_a_Constrained_Robot_Using_Impedance_Learning.pdf
- 章节：I Introduction → II Problem Formulations and Preliminaries（A System Descriptions／B Fuzzy Neural Networks／C Preliminaries）→ III Control Design（A Output Constraint／B All State Constraints）→ IV Application Studies（仿真四个工况）→ V Conclusion → 附录（Lemma 2 的证明、Theorem 1–2 的界的推导）。

## 1. 摘要逻辑
共 7 句。第一句列出三项困难，后面每个组件对应一项困难。
1. 研究对象＋三项困难：方法名之后，紧接着用 subject to 列出三项困难，"subject to unknown system dynamics, the effect of state constraints, and the uncertain compliant environment with which the robot comes into contact"（p.1）。概念层。
2. 组件一对应困难一（未知动力学）："A fuzzy NN learning algorithm is developed to identify the uncertain plant model."（p.1）
3. 组件一的特点（相对一般学习方法省掉了什么）："The prominent feature of the fuzzy NN is that there is no need to get the prior knowledge about the uncertainty"（p.1）。这是「需要什么、不需要什么」层面的比较，不是机理比较。
4. 组件二对应困难三（环境交互）："impedance learning is introduced to tackle the interaction between the robot and its environment"（p.1），并说明它产出期望轨迹。
5. 组件三对应困难二（约束）："A barrier Lyapunov function is used to address the effect of state constraints."（p.1）
6. 理论保证：稳定性经 Lyapunov 理论得到，并且"the tracking performance is guaranteed under the condition of state constraints and uncertainty"（p.1）。
7. 验证："Some simulation studies are carried out to illustrate the effectiveness of the proposed scheme."（p.1）。只有仿真，没有对比方法，也没有数字。
- 推进顺序：问题与困难清单 → 每个困难配一个组件（顺序与困难清单不完全一致）→ 保证 → 仿真。摘要的骨架就是「困难—组件」配对表。

## 2. 贡献逻辑
- 缺口分三处铺垫，每处对应一类已有工作的「没考虑」。模糊 NN 控制，"the approaches proposed previously are not considered the effect of constraint or the interaction with its unknown environment"（p.1）。阻抗控制，"those approaches are based on the assumption that the robotic dynamics is known"（p.2）。BLF，"However, this method aims to handle with output constraint merely."（p.2）。缺口全部是「覆盖面不足」型，不是「机理失效」型。
- 贡献没有编号，用 First / Next / Moreover / Finally 串成一段，开头一句"Compared with the existing work, the main contributions are highlighted as follows."（p.2）
  - 第一点（约束处理）：唯一点名对比对象的一点，"with respect to the traditional BLFs utilized in [50] and [52], a tan-type Lyapunov function is developed to handle the unknown state constraints"（p.2）。但对比只到「换了一种 BLF 形式」，没有说明 tan 型在机理上解决了什么。这种一般性的论证要到预备节的 Remark 1 才给出。
  - 第二点（学习）：不需要动力学知识，"a learning approach for robotic control systems is presented, which does not require knowledge of robotic dynamics"（p.2）。效果写成「省掉了什么需求」。
  - 第三点（稳定性）：用 Lyapunov 定理保证。证据是证明。
  - 第四点（误差界）："the bounds of fuzzy approximation errors are not necessarily known for control design"（p.2）。这是设计条件层的放宽。
- 效果与证据的对应：贡献全部是「能处理什么、不需要什么、能保证什么」，证据是 Lyapunov 推导和定理。仿真只展示所提方法在四个工况下的表现，没有基线，"The simulation results are shown in Fig. 3 with the proposed controller (23)."（p.9）。因此贡献里也没有任何「比某方法更好」的表述，效果强度与证据类型是一致的。
- 与摘要的分工：摘要按「困难—组件」配对；贡献按「相对已有工作省掉或放宽了什么」组织，多出「误差界不必已知」这类设计条件层面的点。

## 3. Method 整节组织
- 第 II 节（问题表述与预备）：
  - II-A 系统描述：以问题清单开头，"The problem in this paper to be discussed is how to identify the unknown plant model, how to handle the effect of state constraints"（p.2）→ 笛卡尔动力学 (1) → 约束 (2) 与两类约束集 → 控制目标，"to make the constrained robot to respond to the contact force according to impedance learning"（p.2）→ 阻抗模型 (3) → 期望轨迹方程 (4)，并说明它的身份，"It should be noted that (4) may be interpreted as a simply filter and xd is obtained online"（p.3）。
  - II-B 模糊 NN：结构 (5)(6) → 逼近能力引文献，"It has been proven that the fuzzy NN (6) has a learning capacity to identify any continuous functions to any degree of accuracy [58]."（p.3）→ 逼近式 (7)。
  - II-C Preliminaries：tan 型 BLF (8) → Remark 1（退化为二次型，说明一般性）→ Lemma 1 → Nussbaum 函数定义 (10)(11) → Lemma 2（证明放附录）。
- 第 III 节开头：先讲难度，再给路线，"it is nontrivial to build a control scheme to handle the effect of constraints. The problem is further complicated to tackle all state constraints."（p.3），接着"control schemes are proposed to solve control design with output constraint and full state constraints, respectively"（p.3）。然后定义反步误差 (13)(14)，并给出系统结构图。
  - III-A 输出约束：状态空间形式 (15) → 虚拟控制 (16) → Remark 2（无奇异）→ 动力学已知时的模型控制 (18) → 误差动力学 (19) → Lyapunov (20)–(22) → 动力学未知，所以改用模糊 NN → 自适应控制 (23)＋自适应律 (24)–(26) → 逼近关系 (27)–(29) → 闭环 (30) → Lyapunov (31)–(39) → Theorem 1。
  - III-B 全状态约束：开头说明它与 III-A 的关系和增加的难度 → Moore–Penrose 关系 (40) → 模型控制 (41) → 误差动力学 (42) → Lyapunov (43)–(47)，借助 Lemma 2 → 模糊 NN 控制 (48) → 闭环 (49) → Lyapunov (50)–(55) → Theorem 2。
- 排序依据：两个小节按难度递进（输出约束 → 全状态约束），后者复用前者的结构与自适应律。每个小节内部是固定的四步：「理想模型控制＋证明 → 指出不可实现 → 逼近器替换＋自适应律 → 证明＋定理」。
- 理论的位置：Lyapunov 推导穿插在设计之中，定理放在每个小节的末尾，作为该小节的结论。定理中的最终界的推导以及 Lemma 2 的证明放在附录，"The proof of Theorem 1 is given in the Appendix."（p.5）
- 预备节集中放分析工具（BLF、Nussbaum、引理），Method 中用到时直接引用编号。

## 4. 小节开头
- II-A：问题清单式开头（见上）。先把要回答的三个「如何」列出来，后面每一部分对应回答其中一个。
- II-B：直接定义借用工具，"A fuzzy NN consists of four parts"（p.3），没有动机。
- II-C：目的＋构造＋来源，"A tan-type BLF is introduced, modified from the one presented in [59]"（p.3）。动机只有一句（处理约束问题），没有对已有 BLF 局限的机理分析。
- III 节开头：难度陈述＋双方案路线图（见上）。这里代替了「局限 → 目的」的位置。
- III-A：直接改写模型，没有动机句。动机出现在小节中部，即从理想控制转向自适应控制的那一刻："the model-based control (18) may be not be realizable. Therefore, fuzzy NN is used to approximate the uncertainties via the online learning."（p.4）
- III-B：先承接前一小节，再说明本节的增量难度，"although the control design is similar to the control (23) due to the use of backstepping design and fuzzy approximations"（p.5），以及"In this sense, the control problem is more challenging than before."（p.5）。这是「承接＋难度递增」型开头，放在递进式结构的第二小节很自然。

## 5. 新构造如何引出
- tan 型 BLF：在预备节中由「处理约束」这一目的引出，标明改自 [59]。之后只给出一般性论证，没有与 log 型 BLF 作机理对比。论证落在一个极限性质上，"if there is no constraint requirement, we can simply replace the BLF with the quadratic form"（p.3），并据此得出"Therefore, the tan-type BLF analysis for robot systems is a general approach."（p.3）。描述方式是「是什么＋具有什么性质」。
- 含约束项的虚拟控制 (16)：不作引出，直接给出。随后用 Remark 2 排除奇异，"Therefore, singularity for this term will not occur in (16)."（p.4）。即「先给式子，再补可实现性检查」。
- 模型控制 → 模糊 NN 自适应控制：用「理想假设 → 不可实现」引出。先假设，"supposing the dynamics is completed known, by adding the contact force Fe, the model-based control is"（p.4），证明理想情形稳定，再说因不确定性不可实现，于是换成模糊 NN。全状态约束小节也重复这一步，"Thus, we employ the learning ability from the fuzzy NN structure to identify the uncertainties."（p.6）。这是全文最主要的引出方式。
- 全状态约束项（Moore–Penrose 逆＋Nussbaum 分析）：直接给出，"According to the Moore–Penrose inverse, there is"（p.5），然后在推导中说明为什么需要 Lemma 2，"According to Lemma 2, it can be concluded that V3(t), z1, and z2 are all bounded"（p.6）。工具的必要性由推导显现，而不是事先论证。
- 「阻抗学习」：在问题表述中引出，按「是什么」描述（阻抗模型解出期望轨迹，相当于在线滤波器），在 Method 中不再展开。

## 6. 公式前后
- (16) 之前：给出误差约束的假设。之后：设计矩阵的身份＋Remark 2 的奇异性检查。
- (18) 之前：理想假设（动力学已知）。之后：增益矩阵的身份 → 代入得误差动力学 → Lyapunov 函数 → 导数不等式 → 增益条件。即「理想控制 → 立即证明 → 给出参数条件」。
- (23) 之前：不可实现性 → 用模糊 NN。之后：未知权重与估计的身份 → 自适应律 (24)–(26)，其中 σ 修正项的作用一句带过，"are small position constants for improving the robustness [63]"（p.4）→ 逼近关系 → 闭环 → Lyapunov → 不等式中的常数定义 → 增益条件 → Theorem 1。
- 定理的结论写成"it can be concluded that the target impedance is achieved and the errors will eventually converge to a small neighborhood around zero"（p.5），并给出跟踪误差收敛到的紧集。
- 特殊情形的处理：z2 为零向量时，导数式另行处理，"Then, the stability of the system can still be drawn by Barbalat’s lemma in [64]."（p.6）。也就是在推导中就地处理边界情况，不另立引理。
- 写到哪一层：控制律、自适应律都写到显式计算式；借用工具（模糊 NN、Nussbaum 定义）在预备节写全。被省略或外置的：Lemma 2 的证明、定理中界的推导放附录；仿真用的机器人模型放在实验节。

## 7. 性质与 Remark
- 性质的形式：每个设计小节结尾有一条正式定理。定理前面紧接着完整的 Lyapunov 推导，所以定理更像对前文推导的总结。附录只补最终的界。
- 预备节有两条引理（Lemma 1 引文献，Lemma 2 自证并放附录），在设计中按编号调用。
- Remark 只有两个，都是技术性检查或说明：Remark 1 论证 BLF 的一般性（退化为二次型）；Remark 2 排除虚拟控制的奇异性。没有设计讨论，也没有局限。
- 全文没有局限讨论。仿真节以四个工况逐一描述现象，先说明所有工况都不给环境和动力学信息，"As for all the cases, there is no information about the environment and the unknown plant dynamics."（p.8）

## 8. 可迁移的逻辑规律
1. 「理想控制 → 不可实现 → 逼近器替换」：在每个设计小节内，先在模型已知的假设下给控制律并立即证明稳定，再用一句「因不确定性不可实现」引出逼近器版本。理想版的推导为自适应版提供了骨架，读者能看清自适应项各自替换了什么。
2. 难度递进的小节划分：当问题有一个弱情形（输出约束）和一个强情形（全状态约束）时，按弱 → 强分两个小节。第二小节开头先说明「与前一节哪里相同、哪里更难」，只展开增量部分。
3. 分析工具集中前置：BLF、Nussbaum 函数、引理统一放在预备节，并配一个 Remark 说明工具的一般性。设计小节中只按编号调用，推导就不会被工具介绍打断。
4. 摘要按「困难—组件」配对：第一句列出全部困难，后面每句给一个组件并点明它对应哪项困难，最后一句给保证。适合组件多、每个组件职责单一的控制论文。
5. 定理收尾，附录补界：每个设计小节以定理收束，定理前给出完整的 Lyapunov 推导，冗长的界的推导或引理证明放附录，保证正文的推导链连续。
