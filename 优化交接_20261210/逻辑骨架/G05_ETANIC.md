# G05 逻辑骨架：Event-Triggered Adaptive Neural Impedance Control of Robotic Systems

## 0. 基本信息
- 期刊与年份：IEEE TNNLS，2024（vol. 35, no. 10）。
- 贡献类型：新控制器（把事件触发机制嫁接到自适应神经阻抗控制上，并配事件时刻的离散 NN 更新律）＋理论条件（事件触发下的 UUB 稳定性、最小触发间隔、排除 Zeno 行为）。
- PDF：D:\桌面\论文\Event-Triggered_Adaptive_Neural_Impedance_Control_of_Robotic_Systems.pdf
- 章节：I Introduction（含贡献、章节路线、记号）→ II Preliminaries and Problem Formulation（A 机器人动力学／B 神经网络）→ III ETANIC Design and Stability Analysis（A Impedance Control／B Controller Design／C Stability Analysis）→ IV Simulations and Experimental Tests（含 IV-C Discussion）→ V Conclusion → 附录（仿真用的模型与参数）。

## 1. 摘要逻辑
共 5 句。没有背景句和缺口句，第一句直接给方法名，并把核心效果与前提写进同一句。
1. 方法是什么＋组合带来的效果＋前提：先给方法名，"This article presents an event-triggered adaptive neural impedance control (ETANIC) scheme for robotic systems"（p.1）。同句接着说组合的效果，"can significantly reduce the computational burden and the communication cost under the premise of ensuring the stability and tracking performances"（p.1）。写到概念层，效果是定性的。
2. 组件一的作用："The IC is used to achieve the compliant behavior of the robotic systems in response to the environment."（p.1）
3. 组件二＋它是怎么得到的：RBFNN 估计不确定性，"the update laws for RBFNN are derived from the designed Lyapunov function"（p.1）。这里点明更新律的来源是 Lyapunov 设计，而不是写出更新律本身。
4. 理论保证：闭环稳定性用 Lyapunov 理论分析，触发条件的设计目标是"the event-triggered conditions are designed to avoid the Zeno behavior"（p.1）。
5. 实验与对比：仿真＋实验，对比对象点名，"better efficiency for controlling the robotic systems to perform the interaction tasks with the environment in comparison to the adaptive neural IC (ANIC)"（p.1）。没有数字。
- 推进顺序：总方法＋总效果 → 组件逐个配作用（IC 管柔顺，NN 管不确定性；事件触发管效率已在第 1 句说过）→ 理论 → 验证与基线。每个组件只配一个职责，各句之间没有重叠。

## 2. 贡献逻辑
- 缺口在引言的两处铺垫。一是已有自适应阻抗控制的机理性代价，"the weight or parameter matrices in controllers and the system states need to be continuously updated with a constant sampling period"（p.1）。二是应用层上没有这个必要，"in practical applications such as human–robot interactions, it is not necessary for continuous feedback on the current states"（p.1）。
- 新颖性的口径是「首次组合」，不是机理对比："no previous work has been reported on integrating ETC into the compliant control framework for robotic systems"（p.2）。
- 贡献 1（组合）：说清楚组合中每个部件各负责什么，"the compliance of robotic systems is achieved by the IC, and the uncertainties and disturbances can be addressed by the adaptive NN"（p.2）。相对谁：连续采样的 AIC/ANIC。对比停在「部件职责」层，没有说明事件触发为什么不破坏阻抗行为。
- 贡献 2（理论）：写到了分析方法层，即在触发区间和触发时刻分别分析，"by analyzing the UUB of state errors in event-triggered interval and weight errors of RBFNN at event-triggered instant"（p.2）。并说明最小触发间隔的作用，"the minimal triggered interval is calculated to avoid the Zeno behavior successfully"（p.2）。证据类型：证明（Theorem 2），强度与证据对应。
- 贡献 3（验证）：两连杆仿真＋UR5（CoppeliaSim 虚拟平台）。除了跟踪与鲁棒性，还专门讨论触发率随参数的变化，"the trigger rates under different event-triggered conditions are also discussed"（p.2）。效果写成"can achieve position and force tracking with less computational and communication"（p.2）。证据类型：仿真＋虚拟实验。
- 与摘要的分工：摘要给「组件—作用」和「有理论、有实验」；贡献条目把理论的拆分方式（区间与时刻）和验证内容（鲁棒性、触发率）写得更具体。两者都没有给数字。引言末尾另有一段章节路线和一段记号说明。

## 3. Method 整节组织
- 第 II 节（预备与问题表述）：
  - II-A 动力学：关节空间模型 (1) → Assumption 1（参数等于已知名义部分加有界不确定部分，理由是"In practical applications, there are inevitably measured errors caused by environmental and payload variations"（p.2））→ Property 1–2 → 运动学 (2)–(4) → 任务空间模型 (5) 与集总不确定项 (6) → Lemma 1（证明引文献，"The proof of this Lemma has been given in [17]."（p.3））。
  - II-B 神经网络：借用的 RBFNN 结构 (7)(8)、逼近式 (9)、理想权重 (10)、Assumption 2（逼近误差与基函数有界）。开头直接是"The uncertainties of dynamic systems are estimated by the following RBFNN"（p.3）。
- 第 III 节开头是一段路线图：先划分任务空间并得到参考轨迹，"will be defined according to the constraint in this section, and the reference trajectory input can be obtained"（p.3）；然后"Then, according to the reference trajectory, the procedure of the controller design is given and the stability is analyzed and proved accordingly."（p.3）
  - III-A Impedance Control：自由空间与接触空间的目标阻抗 (11)(12) → Remark 1（参考轨迹如何覆盖整个任务空间）→ 参考加速度分段式 (13)。产物是参考轨迹 Xr。
  - III-B Controller Design：滤波误差 (14) → 改写的误差动力学 (15) → NN 逼近 (16)(17) → 连续采样基线 ANIC (18) → 闭环 (19) → Remark 2（为什么用名义模型）→ 动机段（连续采样的代价）→ ETANIC (20)(21) → 闭环 (22) → Remark 3（触发时刻与零阶保持的机制，附结构图）。
  - III-C Stability Analysis：Theorem 1（ANIC，连续更新律 (23)，证明引文献）→ Theorem 2（ETANIC，离散更新律 (24)＋触发条件 (25) 写在定理陈述里）→ 完整证明（区间内、触发时刻、合并、Zeno 下界 (37)–(42)）→ Remark 4（触发与不触发时系统各在做什么）。
- 排序依据：严格按信号依赖排。参考轨迹（阻抗）→ 跟踪误差 → 连续基线控制器 → 事件触发版本 → 稳定性。采用「先基线、后改造」的两步结构，基线 ANIC 既是改造对象，也是实验对比对象。
- 理论的位置：单独成一个小节（III-C），紧接在设计之后。NN 更新律和触发条件这两个新构造并不在设计小节里出现，而是首次出现在 Theorem 2 的陈述中，所以设计与保证在定理里合为一体。
- Remark 的分布：III-A 一个，III-B 两个，证明后一个，每个都紧贴它所解释的公式。

## 4. 小节开头
- III 节开头：路线图（见上），交代先得到参考轨迹、再设计、再证明。
- III-A：直接划分任务结构，"The whole task space of the robotic manipulator is divided into the free space and the contact space."（p.3）。属于「直接定义」型开头，因为阻抗部分是标准做法，不需要动机。
- III-B：直接定义，"Define a filter error vector as"（p.4）。小节开头没有动机。动机段出现在小节中部，也就是从基线转向新构造的那一刻：先说基线的代价，"the states have to be continuously updated, which need continuous sampling and communication"（p.4），再说"However, this generally leads to high computation burden and communication cost, which can be improved by the ETC."（p.4）。也就是说，「局限 → 改进 → 设计」的完整链条被放在小节内部，正好放在新构造出现之前。
- III-C：路线图式开头，"The stabilities of two controllers, ANIC and ETANIC, will be analyzed and proven by the Lyapunov stability theorems."（p.4）
- II-B：直接给出借用的网络，没有动机（动机在引言）。

## 5. 新构造如何引出
- ETANIC 控制律 (20)：引出它的是基线 ANIC 的代价（连续采样与通信）。引出方式是「在基线上替换」，"according to the event-based sampling states and ANIC (18), ETANIC can be designed as follows"（p.4）。按「是什么」描述：把基线中的状态换成采样保持值，并在 (21) 中定义采样误差。触发时刻与零阶保持的具体机制放到 Remark 3，"The event-triggered instant tk is generated entirely by the event-triggered condition."（p.4），以及"Otherwise, the zero-order hold (ZOH) is used to hold the state vectors"（p.4）。
- 在基线中引入名义模型（不是纯 NN 建模）：用 Remark 2 与 [14][17][18] 作原理层对比。理由是一般性判断"In general, more knowledge of the system model considered in the controller design contributes to better control performances."（p.4），并点明它在全文中的角色，"the ANIC with constant sampling is designed for subsequent development of ETANIC with event-based sampling"（p.4）。
- 事件时刻的离散 NN 更新律 (24) 与触发条件 (25)：没有单独的引出段，直接写进 Theorem 2 的陈述，带参数关系（α1、β1 与 µ、K 的关系）。为什么这样设计，要到证明中才显现，例如区间内权重不更新，"since NN weight is not updated during this time interval"（p.5）。触发条件用来压住 Young 不等式中的采样误差项。也就是说，这两个构造的设计理由被放进证明里交代。
- 触发规则的含义与作用：在 Remark 4 以「运行时发生什么」的方式补足，"the controller’s output is held, and the robotic system is controlled by the torque input calculated at the last trigger instant"（p.6）。

## 6. 公式前后
- (11)(12) 之前：空间划分与接触空间的控制目标（力误差为零）。之后：矩阵的身份。(12)(13) 之间插入 Remark 1，说明 Fe 在两个空间中的取值与参考轨迹的来历，"the reference position trajectory Xr in the whole task space can be obtained"（p.3）。
- (14)：之前没有交代，之后定义 v、E、λ。这是标准的滤波误差构造，作者把它当作公共工具，不作解释。
- (18)：之前一句"Design the adaptive neural IC (ANIC) as"（p.4）；之后只给 K 的性质，然后立即代入得闭环 (19) 并定义权重误差。基线写到实际计算式。
- (20)：之前是动机段＋「基于 (18) 改造」；之后定义采样误差 (21)，代入得闭环 (22)，再用 Remark 3 解释机制。
- Theorem 2 的陈述内含新的更新律与触发条件，结论写成"the proposed ETANIC strategy can guarantee that the tracking and adaptive parameter errors are locally UUB, and the Zeno behavior is also successfully avoided"（p.5）。
- 证明的开头先交代路线，说明本证明与常规采样系统证明的区别在哪里，"the proof of the ETANIC system will be analyzed by the UUB of state errors in the event-triggered interval"（p.5）。证明结尾给出 Zeno 结论，"the lower bound of the time interval of the trigger exists and is greater than zero so that the Zeno behavior can be successfully avoided"（p.5）。
- 写到哪一层：控制律、更新律、触发条件都写到可实现的显式式。借用模块 RBFNN 在预备节完整写出。被省略的：Theorem 1 的证明，"The proof of Theorem 1 follows a similar approach to that presented in [15] and [17]."（p.4）；仿真用的动力学模型放在附录。实际 UR5 只接受位置和速度指令，力矩到关节指令的转换放在实验节。

## 7. 性质与 Remark
- 性质的形式：两条正式定理。基线的定理（Theorem 1）只陈述、不证明；新方案的定理（Theorem 2）给出完整证明。证明内部按「区间 → 时刻 → 合并 → Zeno」分段。定理紧贴在设计小节之后，单独成小节。
- 预备节中的 Assumption、Property、Lemma 都在模型或网络定义之后立即给出，Lemma 的证明引文献。
- Remark 的功能：Remark 1 交代参考轨迹的来历（澄清）；Remark 2 论证设计选择，并与已有工作对比；Remark 3 讲机制细节（触发时刻、零阶保持、误差定义）；Remark 4 在证明后解释运行行为。没有一个 Remark 讲局限。
- 局限在全文基本缺席。IV-C 的讨论只解释现象，例如两平台触发率不同，"the reason being different robotic systems used in numerical simulation and experimental tests"（p.9）。

## 8. 可迁移的逻辑规律
1. 「先基线、后改造」：在设计小节里，先写出连续版（或常规版）控制器及其闭环，再用一段「基线代价 → 可被某机制改进」引出新版本，新版本写成对基线的替换。这样新构造的增量一目了然，基线也自然成为实验对比对象。
2. 动机段放在新构造出现的那一刻：小节开头可以直接定义，「局限 → 改进 → 设计」的完整链条放在小节中部，紧挨新公式。动机离公式越近，读者越清楚它针对哪一项。
3. 证明前先交代证明路线：新机制让证明与常规证明不同时（这里是事件触发造成的「区间与时刻」两段），证明第一段先说明「与常规证明有何不同、分几段」。
4. 在定理里一并给出新的律或条件：当更新律与触发条件的理由只能从 Lyapunov 推导中看出时，把它们写进定理陈述，理由交给证明，运行含义交给随后的 Remark。这样不需要先给出无理由的公式。
5. 摘要和贡献按「组件—职责」逐一配对：每个组件只配一个职责（柔顺、不确定性、效率），理论与验证各占一句或一条。新颖性用「首次组合」时，用具体的分析方法（区间与时刻分开分析）来支撑理论贡献的分量。
