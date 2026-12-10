# G02 逻辑骨架：Spatial Iterative Learning Control for Robotic Path Learning

## 0. 基本信息
- 期刊与年份：IEEE Transactions on Cybernetics, Vol. 52, No. 7, July 2022（第 1 页页眉为 IEEE TRANSACTIONS ON CYBERNETICS）。
- 作者：Yang, Li, Huang, Xia, Zhou。
- 文件说明：任务中给的文件名 Spatial_Iterative_Learning_Control_for_Robots_in_Contact_with_Unknown_Environments.pdf 首页没有 TCYB 页眉（作者 Guo, Peng, Yu, Yang，为会议格式）；带 TCYB 2022 页眉的是另一份同名相近文件，故本骨架使用：D:\桌面\论文\Spatial_Iterative_Learning_Control_for_Robotic_Path_Learning.pdf
- 贡献类型：新学习器（空间域迭代学习律，更新参考轨迹）+ 理论条件（以空间周期性替代时间周期性）。控制器本身是常规的阻抗型跟踪控制器。
- 页码按 PDF 文件第 1 页起算。

## 1. 摘要逻辑
共 5 句，没有背景句和难点句，开门即方法。推进顺序：方法与目标 → 交互设定 → 假设与学习对象 → 与已有 ILC 的差异 → 理论与实验。

1. 方法是什么 + 目标：开门即给方法名和要学的东西（路径）。"A spatial iterative learning control (sILC) method is proposed for a robot to learn a desired path in an unknown environment."（p.1）
2. 交互设定：说明学习从哪里开始、力从哪里来。"the robot initially starts with a predefined trajectory so an interaction force is generated."（p.1）
3. 怎么做：先给假设（固定空间约束），再给更新对象（参考轨迹）与目的（期望交互力）。"By assuming that the environment is subjected to fixed spatial constraints, a learning law is proposed to update the robot's reference trajectory"（p.1）
4. 与已有做法对比：原理层（是否要求在时间上重复交互），并说明这放宽了环境假设。"this method does not require repeating the interaction with the environment in time"（p.1）
5. 保证 + 实验：收敛分析一笔带过，仿真与实验各点名应用场景，无数字。"simulation and experimental results in two applications of surface exploration and teaching by demonstration"（p.1）

层级：全部在概念层；未出现学习律形式、增益、速度变化幅度。难点没有单独成句，而是通过第 4 句的"不同于已有 ILC"反衬出来。

## 2. 贡献逻辑
没有编号贡献列表；贡献散在引言 p.2 的两段中。

- 新在哪里（一）：把运动控制领域已有的 sILC 首次引入机器人空间学习。"the present study introduces it to robotic spatial learning for the first time."（p.2）这是"跨领域引入"型新颖性，新颖点在应用对象而非学习律本身。
- 新在哪里（二）：每次试验中人的速度可以任意。"this approach is effective as the human partner's speed in each trial can be arbitrary"（p.2）
- 相对谁、在哪一层：
  - 相对力/阻抗学习与时间 ILC：前者要求环境参数时不变，后者要求时间周期。"these parameters are assumed to be periodic in time."（p.1）属假设层（原理层）对比。
  - 相对基于时间周期的轨迹学习：用人机协作搬运场景说明"人很难每次同速"，再指出空间约束不变。"it becomes possible for a robot to learn the human partner's spatial skills."（p.2）
  - 相对 [25] 与增量示教 [26]：指出它们更新的对象不同或只适合整体优化。"These methods are useful for task optimization, but not for local modification of tasks."（p.2）
- 强度与证据对应：
  - 收敛性由 Theorem 1 证明（证明型）。
  - "速度可任意"这一核心差异有直接对应的仿真对比：时间 ILC 在速度递增/递减时振荡甚至失稳。"the ILC based on time cannot deal with the case of uncertain speeds in different trials"（p.7）对比对象就是被批评的那一类，原理层主张与实验层证据对得上。
  - 实验中与 RBFNN 方法比较，并主动限定优势范围。"Note that we do not claim our method is more advantageous in all scenarios"（p.9）
- 贡献与摘要分工：摘要只给"不要求时间重复"这一条原理差异；引言把它展开为具体场景、对比对象和"首次引入"的定位。Discussion 再以过去时复述一遍贡献。

## 3. Method 整节组织
方法相关内容为 II Problem Formulation（A 机器人与环境，B 机器人控制器）与 III Path Learning（A 时域到空间域变换，B 学习律，C 稳定性分析）。

- II-A：动力学 (1) → 环境力模型 (2) → Remark 1（人机交互下符号含义）→ 空间周期假设 (3) → Remark 2（与 [7] 的时间周期对比）。
- II-B：由力模型读出目标 → 目标 F=Fd (4) → 假设存在期望轨迹 (5) → 力误差 (6)(7) → 控制器 (8) → 闭环 (9)，并指出其为阻抗模型形式 → Remark 3（为何引入速度 v、仅讨论单方向）→ 标量化 (10)。
- III 开头：路线图，并先解释为何用"路径"一词替代"轨迹"（强调学习不依赖时间周期）。同段可核实："the system dynamics will be first transformed to the space domain from the time domain."（p.3）
- III-A：链式法则 (11) → 空间微分算子 (12)（借自 [24]）→ t 与 s 双射论证 → Assumption 1（单向运动且 v>0）→ 空间域闭环 (13) → Remark 4（v 接近 0 时的处理）。
- III-B：重申目标 → 以滤波信号改写 (14)(15) → 单方向力误差 (16)(17) → 参考轨迹设计 (18) → 误差关系 (19) → 期望轨迹空间周期 (20) → 学习律 (21) → 实现说明与 Fig. 1。
- III-C：Theorem 1（力误差渐近收敛、信号有界）→ 证明（正文内，Lyapunov 泛函 + 两种情形讨论）。

排序：严格按依赖排列——模型与假设 → 控制器得到闭环 → 把闭环变到空间域 → 在空间域上设计学习律 → 分析。学习律所需的每个量（e′f、ev、ef、周期 S）都在前文已定义。

理论位置：Assumption 1 放在变换小节中、紧跟它所保证的双射论证；唯一定理单列为方法节最后一个小节，证明在正文，无附录。Remark 共 4 个，全部紧跟所评论的式子或假设。

## 4. 小节开头
- II 开头：先界定系统和力的测量方式，属"直接设定"。"The interaction force between the environment and the robot arm can be directly measured with a force sensor"（p.2）
- II-A 开头：直接给动力学（引文献），无动机。
- II-B 开头：从环境模型读出一个性质，再推广为一般目标，属"由模型性质引出目标"。"From (2), it is found that F = 0 when X = X0."（p.3）随后："In a more general case, one may expect the robot to maintain a desired force on the environment"（p.3）
- III 开头：路线图三步（变换 → 学习律 → 收敛）。"Then, a learning law will be proposed to update the robot's path."（p.3）
- III-A 开头：直接说明要讨论的关系，属"直接定义"。"First, we discuss the relationship between the spatial and temporal coordinates."（p.3）
- III-B 开头：承接前文，重申目标与待设计量，属"承接 + 目标重述"。"According to the previous analysis, the control goal of this article is to make"（p.4）
- III-C 开头：一句预告定理。"we show that the control objective is achieved with the proposed learning algorithm, which is summarized in the following theorem."（p.4）
- 全部小节都没有"已有做法 → 局限"的开头；这类对比集中在引言和 Remark 2，方法小节只做推导。

## 5. 新构造如何引出
- 空间周期假设 (3)：由"重复交互"这一任务性质引出，式后马上给现实性说明，并用 Remark 2 与时间周期假设比较。"As we consider the robotic learning by repeating the interaction, we can assume that the environment parameters are periodic with a spatial distance"（p.2）；"spatial periodicity is a more relaxed assumption than temporal periodicity."（p.3）
- 速度 v 进入控制器 (8)：式中出现 v，引出理由放在 Remark 3（为把动力学转到空间域）。"System dynamics will be converted from the time domain to the space domain."（p.3）
- 空间域变换 (11)–(13)：按步骤写（链式法则 → 算子 → 双射条件 → 假设 → 变换后方程），属借用 [24] 的工具。"The spatial differentiator, or the ▽operator [24], is defined below"（p.3）
- 学习律 (21)：由一条推导链引出——设计 xr = e′f + x̂d 使力误差只取决于 x̂d 的误差；若期望轨迹已知则目标立即达成；但它未知；不过它空间周期。"From this equation, we can clearly see that"（p.4）；"However, xd is unknown due"（p.4）；"Nevertheless, we know that xd is periodic with S, as ke and x0 are periodic with S"（p.4）构造由"未知 + 周期"这一任务性质引出，按"是什么"给出（分段的周期更新式）。

## 6. 公式前后
- 控制器 (8)：式前一句目的（为实现目标），式后交代 E、K、v 的身份，再把闭环 (9) 与阻抗模型对应。"Equation (9) has a same form of the impedance model in impedance control [28]"（p.3）
- 学习律 (21)：式前一句"利用周期性设计 x̂d 使力误差趋零"；式后只交代 λ 为正标量，然后说明计算流程与时间尺度分离。"where λ is a positive scalar."（p.4）；"Note that the trajectory xr is updated iteratively while the controller u is calculated continuously in time."（p.4）
- 省略：(21) 中含 1/v 的速度项为何出现、起什么作用，方法节没有解释；"1/v 使速度不能为零"这一实现约束推迟到仿真节才说明。"It is worth noting that (1/v) is included in the learning rate"（p.5）
- 省略：v=0 的处理放进 Remark 4，只给工程性做法（不迭代、保持上一位置）。"so we do not iterate at v = 0, and keep the position the same as the"（p.4）
- 层级：学习律写到实际计算式（分段更新）；借用的空间域变换写到算子与变换后方程。控制器是常规设计，写到完整计算式但不讨论增益选择。无算法框，无附录。

## 7. 性质与 Remark
- 主性质用一个 Theorem，紧跟学习律之后的独立小节，结论为两条（力误差渐近收敛、信号有界）。"The interaction force error asymptotically converges to"（p.4）
- 证明结尾把结论逐条翻译为物理含义（实际轨迹跟踪参考轨迹、参考轨迹趋于期望轨迹、期望接触力达到）。"which indicates that the desired contact force is achieved."（p.5）
- Remark 分工：
  - Remark 1：符号在人机交互场景下的身份（解释型）。"Ke is the human arm stiffness"（p.2）
  - Remark 2：与已有工作的假设比较，并给出"已有时间方法不适用"的判断（对比型）。"the existing methods in the literature that are time based are not applicable"（p.3）
  - Remark 3：引入 v 的原因与只讨论单方向的范围限定（动机 + 适用范围）。"This article only discusses the iteration in a single direction."（p.3）
  - Remark 4：速度过零的处理（实现细节 + 局限）。
- 多维推广这一局限放到 Discussion 末尾。"In fact, the method proposed in this article can be used in more dimensional spaces"（p.9）

## 8. 可迁移的逻辑规律
1. 在关键假设之后立即放一个对比型 Remark，把"本文假设比已有假设弱"写成一句判断：原理层对比贴着形式化假设出现，引言中的口头主张在方法里有了落点。
2. 新学习律用"设计一个结构使误差只取决于某未知量 → 若已知则完成 → 未知 → 但有某性质 → 据此学习"的推导链引出：新构造的必要性由推导自然逼出，不靠铺陈。
3. 需要先变换表达域时，把变换单列为学习律之前的小节，并把变换所需条件写成 Assumption：依赖顺序清楚，假设出现在它被用到的地方。
4. 方法节的小节开头都是承接或直接定义，局限与对比留给引言和 Remark：方法节只负责推导，节奏紧凑。
5. 实验对比对象选被批评的那一类方法（时间 ILC），并在对比后主动限定优势范围：主张与证据同层，削弱审稿人对过度声称的质疑。
