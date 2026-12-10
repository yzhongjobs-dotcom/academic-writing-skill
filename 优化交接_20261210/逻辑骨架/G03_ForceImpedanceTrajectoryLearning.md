# G03 逻辑骨架：Force, Impedance, and Trajectory Learning for Contact Tooling and Haptic Identification

## 0. 基本信息
- 期刊与年份：IEEE Transactions on Robotics, Vol. 34, No. 5, October 2018。
- 作者：Li, Ganesh, Jarrassé, Haddadin, Albu-Schaeffer, Burdet。
- 贡献类型：新学习器（力、阻抗、参考轨迹三者并发的迭代学习律）+ 新控制器（反馈线性化 + 自适应补偿的组合）+ 理论条件（收敛界）。另有"人类运动适应模型"的建模定位。
- PDF：D:\桌面\论文\Force_Impedance_and_Trajectory_Learning_for_Contact_Tooling_and_Haptic_Identification.pdf
- 页码按 PDF 文件第 1 页起算。

## 1. 摘要逻辑
共 6 句。推进顺序：人类能力（背景）→ 方法是什么 → 各部分分工 → 理论 → 仿真 → 实验。没有显式的"问题/难点"句。

1. 背景：从人类工具使用的能力出发，同时点出要调的三个量。"Humans can skilfully use tools and interact with the environment by adapting their movement trajectory, contact force, and impedance."（p.1）
2. 方法是什么：以"受人启发"承接，给出三量并发自适应的控制器。"we develop here a robot controller that concurrently adapts feedforward force, impedance, and reference trajectory"（p.1）
3. 怎么做：用一句话分配角色——轨迹负责限力并维持期望力，力与阻抗负责补偿环境。"the robot's reference trajectory is adapted to limit the interaction force and maintain it at a desired level"（p.1）
4. 保证：Lyapunov 分析给出收敛条件（措辞是"条件"而非"保证收敛"）。"An analysis of the interaction dynamics using Lyapunov theory yields the conditions for convergence"（p.1）
5. 仿真：证据指向"与人类适应相似"，对应建模定位。"Simulations exhibit adaptive properties similar to human motor adaptation."（p.1）
6. 实验：点名任务（钻、切、触觉探索），与"常规控制器"比较，不点名、无数字。"this controller can outperform conventional controllers in contact tooling."（p.1）

层级：概念与作用层；第 3 句写到"每个自适应量负责什么"，这是摘要里最具体的一层，但仍无公式。难点没有单列，由第 1 句"人能做到"隐含"机器人尚做不到"。

## 2. 贡献逻辑
没有编号列表；贡献分散在引言 p.1–2 的三段中。

- 缺口（相对自己的旧作 [13]，机理层）：旧控制器能适应环境，但参考轨迹上的障碍会使力无限增大。"an obstacle on the robot reference trajectory can lead the force to increase and become very large."（p.1）
- 引出解法的依据：人类实验发现参考轨迹会被接触面变形，从而限制力。"the reference trajectory is deformed by the interaction with the object's surface, which limits and regulates the interaction force."（p.2）
- 新在哪里：分析力/阻抗自适应与轨迹自适应之间的耦合，并声明"首次"。"the present paper analyzes for the first time the coupling between impedance and/or force adaptation and trajectory adaptation."（p.2）随后用一句说明耦合为何值得研究（双向依赖）。"conversely the updated reference trajectory is also used to adapt the impedance/force."（p.2）
- 相对更早的方法（引言第二段，原理层）：混合力位控制需要表面几何；定阻抗控制不能适应未知表面。"Good performance with this technique thus requires knowledge or good estimation of the surface geometry [2]."（p.1）
- 相对自己的会议版：说明初步结果已发表，本文给出扩展结果。"Initial results were reported in [19] and [20], while extensive results are presented and analyzed in this paper"（p.2）
- 强度与证据对应：
  - 耦合分析由 Theorem 1 支撑（证明型）。
  - 对 [13] 的缺口有直接对应的仿真对比（同一曲面打磨，旧控制器接触力约 20 N）。"To illustrate the difference of the new controller relative to the adaptive controller of [13]"（p.5）主张与证据同层。
  - 实验与定阻抗控制比较；但切削、钻孔实验关闭了轨迹自适应，三量并发只在刚性面适应与触觉探索两项中检验。"Qr was set as zero in the cutting and drilling experiments."（p.7）
- 贡献与摘要分工：摘要讲"做了什么、各部分作用"；引言负责"旧作缺什么、人类给出什么启示、首次分析耦合"。

## 3. Method 整节组织
方法相关内容为 II（三小节）+ III（定理解读，三小节）+ 附录 A/B（证明）。

- II 开头：一句说明本节做什么、环境如何刻画、用什么工具，并指向符号表 Table I。"we derive a general ILC for the interaction of a robot with an environment solely characterized by its stiffness and damping, using Lyapunov theory."（p.2）
- II-A Controller Design：动力学 (1) → 控制输入拆为 v + w (2) → v 的反馈线性化设计 (3)–(5) → w 的作用 → 环境粘弹性模型 (6) → 时间周期假设 (7) 与其现实性说明 → 改写 (8) → w 的形式 (9)，并预告下一段如何调 F、KS、KD。
- II-B Force and Impedance Adaptation：闭环 (10) → 从闭环读出残差 → 残差代价 (11) → 更新律 (12) → 跟踪代价 (13) → 合并代价 (14)。
- II-C Trajectory Adaptation：人类实验依据 → 期望力与期望轨迹 (15) → 未知但周期 → 辅助量 (16) → 轨迹更新律 (17) → 为耦合修改前馈力律 (18) → 求解 Δxr (19)(20) → 总代价 (21) → Theorem 1 (22) → 证明指向附录 A → Fig. 1。
- III Interpretation of Theorem 1：A 参数收敛（期望力达到、轨迹收敛；参数未必收敛到环境值，需 PE）；B 重要特例（零力、忽略阻尼时的简化律 (26)(27)，证明见附录 B）；C 隐式与显式力感知（不需力传感器；有传感器时的取舍）。
- 附录 A：四步证明（接触力误差 → 阻抗残差 → 跟踪误差 → 总代价），附录 B：忽略阻尼情形。

排序：按算法依赖——跟踪控制部分 v（补偿机器人动力学）→ 补偿环境的 w 与其自适应 → 依赖前两者的轨迹自适应 → 耦合修正 → 定理。每一步都以"代价函数最小化"串联（Jc → Je → J → Jr），代价函数是贯穿全节的组织线索。

理论位置：Theorem 1 放在 II-C 末尾（全部构造之后），证明整体移到附录；正文紧跟一个完整的解读节 III。没有 Remark 环境，Remark 的职能由 III 的三个小节承担。

## 4. 小节开头
- II-A 开头：直接给动力学，属"直接定义"。动机已由引言与 II 开头交代。
- II-B 开头：承接 II-A，把控制输入代入得到闭环，再从闭环读出目标，属"承接前式 + 读出目标"。"we see that the feedforward force F, stiffness"含符号；可核实："Therefore, the objective of force and impedance adaptation is to minimize these residual errors."（p.3）
- II-C 开头：以人类实验发现开头，再说"为模拟此行为"做出假设，属"外部洞察 → 目的 → 设计"。"The investigation of adaptation to stiff and compliant environments of [14] has shown that humans tend to apply a constant force on the surface"（p.3）；"To model this behavior, we assume that the trajectory is adapted to maintain a desired contact force"（p.3）放在此处合理：轨迹自适应是本文相对 [13] 的新增部分，需要单独的依据。
- III-A 开头：明确声明以"宽松表述"简化定理解读。"To simplify the interpretation of Theorem 1, let us loosely state that"（p.4）
- III-B 开头：直接进入特例，无铺垫。
- III-C 开头：与传统表面跟随方法对比（原理层：是否需要力反馈）。"force sensing is not required in the above framework."（p.4）这是方法区唯一以"已有做法 → 本文不同"开头的小节，位于定理之后，作为性质解读而非设计动机。

## 5. 新构造如何引出
- 控制输入拆分 (2)：先拆，再分别在式前写出每部分的任务。"v is designed using a feedback linearization approach to track the reference trajectory"（p.2）；"is to adapt impedance and force in order to compensate for the unknown interaction dynamics with the environment"（p.2）按"能做什么"描述。
- 力与阻抗更新律 (12)：从闭环残差出发——残差即目标 → 写成代价 → 更新律最小化代价。"This can be carried out through minimizing the cost function"（p.3）式后把它定位为借用的人类运动适应模型。"corresponds to the computational model of human motor adaptation of [11]–[13]."（p.3）
- 轨迹更新律 (17)：由人类实验洞察引出；中间推导链与 G02 相同（期望轨迹存在 → 未知 → 但周期）。"Nevertheless, we know that xd is periodic with T"（p.3）先定义辅助量 (16) 再给更新律，构造按"是什么"给出，式后说明它最小化什么、细节见附录。"This update law is developed to minimize the error between the desired force"（p.3）
- 耦合修正 (18)：以目的句引出，修改的是已有律而非新造一个。"To consider the coupling of adaptation of force and impedance and trajectory adaptation, we modify"（p.3）
- 求 Δxr (20)：只写"由求解此式得到"，按步骤描述但停在隐式方程层。"by solving"（p.3）

## 6. 公式前后
- 环境模型 (6)：式后交代符号身份，并说明可覆盖被动环境与主动环境（人或另一机器人）。"which can be either passive with the force component"（p.3）
- 周期假设 (7)：式后立即给现实性理由与例子（同一表面每次相同；常数参数也是周期的）。"The periodicity of the environment parameters is a realistic assumption for a repeatable interaction task"（p.3）
- 更新律 (12)：式后交代初始化和衰减因子 β 的身份，然后给出与人类模型的对应关系；β 的作用（导致有界而非收敛）推迟到定理中体现。
- 轨迹更新律 (17)：式前一句"下面设计更新律学习 xd"；式后交代增益身份与最小化目标，并把推导细节放附录 A。
- Theorem 1 (22)：式后用一句把不等式转成设计含义（增大增益可使误差任意小；β=0 时收敛）。"can be made arbitrarily small by choosing sufficiently large"（p.4）
- 省略：(20) 含 Δẋr，如何在离散实现中求解没有写；增益选取原则方法节不写，Discussion 中作为未解决问题。"The interesting meta learning issue of choosing the appropriate learning rates and initial parameters need to be investigated in further studies."（p.10）
- 层级：三条更新律写到实际计算式；v 的反馈线性化（借用模块）写到计算式但一句带过身份辨识方法。"which can be identified using, e.g., nonlinear adaptive control [25]."（p.2）

## 7. 性质与 Remark
- 主性质：一个 Theorem，放在全部构造之后，结论是误差的渐近界（非精确收敛），证明在附录 A，正文只给"基于 Lyapunov"一句和框图。"A proof of Theorem 1 is given in Appendix A, which is based on the Lyapunov theory."（p.4）
- 附录证明前有四步路线图。"A Lyapunov-like analysis of the closed-loop learning control is carried out here in four steps."（p.10）与旧作相同的步骤只概述。"which is similar to that in [13]. For completeness, we outline this in the following."（p.11）
- 定理之后用整节（III）解读，承担三类 Remark 职能：
  - 结论的物理含义与局限：参数不一定收敛到环境值，需要 PE。"the analysis of Appendix A does not show that F, KS"（p.4）；"the signals x and ẋ need to satisfy the condition of persistent excitation"含符号，改引："as in traditional adaptive control [26]. This will be illustrated in Section IV."（p.4）
  - 特例与简化版本（忽略阻尼），证明放附录 B。"The interaction dynamics analysis, similar to the case with damping, is detailed in Appendix B."（p.4）
  - 实现选择（是否用力传感器）的利弊。"the potential advantages of a force sensor depend on the quality of its signal, its cost, and the difficulty of its installation and use."（p.5）
- 局限（周期性不满足、学习率与初值）集中放在 Discussion。"If the environment parameters keep changing and the periodicity condition is not satisfied"（p.10）

## 8. 可迁移的逻辑规律
1. 在控制器设计的第一步把输入拆成若干部分，并在各自公式之前写出该部分的任务：后续每个小节对应一个部分，读者从一开始就知道整体分工。
2. 用"从闭环读出残差 → 残差即目标 → 写成代价 → 更新律最小化代价"引出自适应律：更新律的存在理由来自闭环结构本身，并用逐步累加的代价函数串起全节。
3. 相对旧作新增的模块（轨迹自适应）单独成小节，并以外部证据（人类实验）开头：新增部分需要独立依据，放在小节开头最醒目。
4. 定理放在全部构造之后、证明移附录，正文紧跟一个"定理解读"节，依次写物理含义、未保证的内容（参数辨识需 PE）、特例与实现取舍：既保持方法节的连贯，又把局限主动写在审稿人会追问的位置。
5. 与已有方法的原理层对比（是否需要力传感器、是否需要几何信息）放在引言与定理解读节，而不打断设计推导：设计段只讲"做什么、为什么这样写"。
