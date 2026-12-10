# G07 逻辑骨架：Neural Learning-Based Adaptive Force Tracking Control（AFTAC）

## 0. 基本信息
- 期刊：IEEE Transactions on Industrial Electronics, vol. 71, no. 12, 2024。
- 贡献类型：新控制器（内环：PPF 误差变换 + 有限时间 + 单参数 RBFNN）；观测器（外环：DOB 补偿环境未知项）；理论条件（有限时间一致最终有界）。
- PDF：D:\桌面\论文\Neural_Learning-Based_Adaptive_Force_Tracking_Control_for_Robots_With_Finite-Time_Prescribed_Performance_Under_Varying_Environments.pdf

## 1. 摘要逻辑
推进顺序：需求 → 整体方法与双环结构 → 内环构件与作用 → 内环附加机制与收益 → 外环构件与补偿对象 → 理论保证 → 实验。没有单独的“现有方法局限”句，局限隐含在需求句里（未知、时变的刚度与几何）。

| 句 | 功能 | 写到哪一层 | 引文 |
|---|---|---|---|
| 1 | 背景与需求，含应用举例 | 任务层，无方法 | "Endowing robots with the ability to maintain precise interaction force is critical for performing force control tasks in dynamic environments"（p.1） |
| 2 | 方法名 + 架构（外环力、内环位置） | 结构层，不讲机理 | "presents an adaptive force-tracking admittance controller (AFTAC), ensuring tracking performance through the meticulous design of both the force-based outer loop and the position-based inner loop"（p.1） |
| 3 | 内环构件 + 目的（暂态速度、稳态精度） | 构件名 + 作用，无公式 | "a finite-time controller based on the adaptive neural networks (NNs) and prescribed performance function (PPF) is proposed to improve the transient convergence speed"（p.1） |
| 4 | 内环附加机制 + 收益（计算量） | 概念层（单参数的想法），不说怎么做 | "The estimation of the robot dynamics model is based on the idea of single-parameter, which reduces the computational complexity of the entire process."（p.1） |
| 5 | 外环构件 + 补偿对象 | 构件组合 + 作用 | "an adaptive force controller combining the admittance model and a disturbance observer (DOB) is designed to compensate for both structural and nonstructural uncertainties"（p.1） |
| 6 | 理论保证 | 只给结论类型和工具 | "the uniform convergence of the system is proved by Lyapunov's method"（p.1） |
| 7 | 实验 | 平台名 + “有效”，无指标无对比对象 | "a series of experiments are conducted on the ROKAE platform of a multidegree-of-freedom robot, and the results show the effectiveness"（p.1） |

要点：组件顺序（先内环后外环）与 Method 小节顺序一致；摘要不出现公式、参数、数值，也不点名对比基线。

## 2. 贡献逻辑
贡献前有引导句，对比对象只笼统地说已有工作，具体对照放在前面几段引言里："Compared to existing works, the contributions of this article can be summarized as follows."（p.2）。三条贡献按结构切分：内环一条、外环一条、理论一条。

- 贡献 1（内环）：新在“误差变换 + 有限时间”组合与单参数逼近。"In the position-based inner loop, a robot trajectory tracking controller based on an error transformation mechanism and finite-time control is proposed"（p.2）；"to alleviate computational burdens, a single-parameter-based function approximation method is employed to estimate the dynamics model of the robot"（p.2）。
  - 相对谁、比在哪一层：引言给了 NN 逼近计算量大的机理（每个关节都要一组自适应律、积分运算多），比到了原理层："calculating the joint compensation torque for a multidegree-of-freedom robot entails numerous adaptive laws, resulting in a proliferation of intricate integral operations"（p.2）。有限时间这一点只比到性质层（渐近或 UUB 对比有限时间）："the majority of controllers typically ensure only asymptotic stability or uniform ultimate boundedness of the tracking error"（p.2）。
  - 证据是否对应：暂态和稳态精度有实验对比（PD 与文献 [26]），计算量下降没有计时数据，实验只展示单参数权值收敛："Fig. 7 illustrates the convergence of the single-parameter adaptive weight of the RBFNNs to a small neighborhood of zero."（p.6）。
- 贡献 2（外环）：新在把 DOB 引入导纳力控外环。写到意图层："Specifically, the observer aims to compensate for the geometric and dynamic uncertainties associated with the varying interaction environment."（p.2）。
  - 相对谁：引言列举 [30]–[33]（自适应、滑模、小波 NN、LQR），共同缺口写成“两者没有同时兼顾”，是组合层的缺口，不是逐个机理比较："the simultaneous consideration of the robot interaction with dynamic environments and the guarantee of finite-time convergence is not realized in the abovementioned works"（p.2）。
  - 证据：力实验只和传统导纳控制（AC）比，没有和 [30]–[33] 比："Fig. 9 shows the force-tracking performance comparison between the proposed AFTAC and the traditional admittance control (AC)"（p.7）；效果用 RMSE 倍数表述："the AFTAC significantly enhances the steady-state tracking accuracy, surpassing the performance of the AC by more than twofold."（p.7）。
- 贡献 3（理论）：单列一条。"The proposed controller can guarantee the uniform ultimate boundedness of the system within finite-time intervals by Lyapunov analysis method."（p.2）。证据为附录定理与证明。
- 与摘要分工：摘要讲构件的作用和收益（暂态、计算量、补偿）；贡献补上构件在哪一环和机制名（error transformation），去掉实验；两者大面积重叠，贡献没有比摘要多出数值或具体对照文献。
- 与已有工作的实验比较方式：位置环把文献方法与本文设成相同参数，以示公平："For fairness, all the design parameters of the controller in [26] are the same as the proposed method in this study."（p.6）；另加 PD 作为基线："the proposed method is compared with the PD controller"（p.6）。

## 3. Method 整节组织
- II. Problem Formulation and Preliminaries：A 控制目标（三条要求）→ B 机器人动力学（Assumption 1、Property 1–2）→ C 力跟踪导纳控制（导纳模型、环境模型、稳态误差推导，推出 k=0 的选择）。
- III. Controller Design：A 位置内环（状态空间 → PPF 约束与误差变换 → V1 与虚拟控制 → 滑模面与 V2 → RBFNN 逼近未知项 → 单参数化 + Lemma 1 → 控制输入 (29) → 自适应律 (30) → V2 导数不等式 (31)）→ B 力外环（把未知期望轨迹导数视为扰动 → DOB (33) → 估计误差动态 (34) → Assumption 2 → 框图 Fig. 2）。
- 顺序依据：信号流是外环生成指令轨迹 xc、内环跟踪 xc，但文章先写内环。原因在 II-C：外环分析以“内环跟踪足够好”为前提，"The position tracking performance of the robot is considered excellent"（p.3）。所以排序依据是分析上的前提依赖（先保证 x≈xc，再谈力），不是信号流。
- 理论位置：设计与李雅普诺夫推导交织在 III-A（由 V1、V2 的导数逐步推出 α 和 τ，回推式写法）；Lemma 1 在用到的地方插入；Theorem 1 及完整证明、Lemma 2–5 全放在结论之后的附录："Theorem 1: Consider the n-DOFs robotic system described by (1) with unknown dynamics parameters"（p.7）。
- Remark：全文没有 Remark。

## 4. 小节开头
- II-C 直接定义："The admittance model in the workspace can be given as"（p.3）。紧接着通过稳态误差推导出设计选择，见第 5 节。
- III-A 直接从模型变形开始，没有“已有做法 → 局限”的铺垫（铺垫都在引言）："Converting (1) to the state-space expression"（p.3）。
- III-B 承接前面的式子：回到 (8)，指出其中未知的量，再把它重新定义为扰动："are unknown and associated with the dynamics of the environment. Treating them as external disturbances"（p.5）。属于“承接前式 → 发现未知量 → 换个身份 → 上观测器”的变体。放在这里合理，因为未知量正是 II-C 推导中设 k=0 后才暴露出来的。
- 小节内部的子构件用一句目的开头：滑模面 "In addition, the sliding-mode control is incorporated into the proposed finite-time control framework to enhance the robustness and convergence speed"（p.4）；单参数化 "In the following design process, we adopt a single-parameter approach to minimize the computational cost of the adaptive parameters in the controller."（p.4）。

## 5. 新构造如何引出
- 导纳模型 k=0：由分析引出。先推稳态力误差，得出零误差需要的条件："To ensure that the steady-state error of the closed-loop system would converge to zero, the following conditions must be satisfied"（p.3）；再说条件中的量测不准："Generally, precise measurement of equilibrium position and stiffness for interaction environments is challenging."（p.3）；于是取 "Therefore, k = 0 is usually set to meet the desired performance"（p.3）。链条是“推导 → 条件 → 不可行 → 取舍”。
- PPF 与误差变换：由目的引出（误差保持在规定区域），先写约束不等式，再给 PPF 的定义和参数含义，再为便于设计做变换："To facilitate the design of the controller, we convert z1 to an unconstrained form by the following error transformation"（p.3）。按“是什么”给定义，参数含义写在定义后。
- 单参数 θ：由目的（降低自适应参数计算量）引出 → 定义 θ（各权值范数平方的最大值）→ Lemma 1 放缩 → 解释意义："Thus, we simplify the complex, high-dimensional weight matrix W into a single-parameter variable"（p.4）。解释放在放缩式之后。
- DOB：由未知量引出，借用标准 DOB 结构，写到完整公式，没有给出处，只用一句引入："Let us use a DOB to compensate for the effects of"（p.5）。

## 6. 公式前后
- 公式前多为一句目的（第 5 节所引的 To facilitate the design of the controller、to minimize the computational cost 即属此类），或者没有交代，直接写 defined as 或 designed as。
- 公式后交代符号含义和取值范围，比如 PPF 参数："is a design parameter related to the convergence speed of error"（p.3）；控制律后给鲁棒项条件。
- 省略的部分：自适应律 (30) 的形式（含分数幂泄漏项）为何这样取，正文只说参数为正："where χ1, χ2 > 0 is the designed parameter."（p.4），理由留给附录证明。外环里 DOB 估计值如何进入指令轨迹 xc 的生成，正文没有写成式子，只用框图收尾："Based on the above analysis, the proposed control framework as shown in Fig. 2."（p.5）。定理把 DOB 直接称为力控制器："the action of the adaptive force controller (33)"（p.8）。
- 写到的层级：核心构造（误差变换、α、τ、θ 的自适应律）写到实际计算式；借用模块（DOB、RBFNN）也写到完整公式，但 RBFNN 只交代被逼近项："is the unknown nonlinear term approximated by RBFNNs"（p.4），中心、方差等实现参数放在实验节。

## 7. 性质与 Remark
- 性质用定理表述，只有一条（Theorem 1），放在结论之后的附录，离构造很远；正文 III-A 只留下不等式 (31) 作为中间结果，没有命题化。
- 定理表述比贡献 3 强（定理说所有信号有限时间收敛，而贡献 3 说的是有限时间内一致最终有界）："all signals of the closed-loop nonlinear system converge in finite time"（p.8）。
- 没有 Remark。局限写在结论里，指向证明中的收敛时间式："indicates that the convergence time is influenced by the initial state of the system."（p.7）。

## 8. 可迁移的逻辑规律
1. 在 Problem Formulation 末尾用一段稳态分析推出设计取舍（推导 → 零误差条件 → 条件中的量测不到 → 取 k=0），让后面的外环设计有明确的出发点；放在这里，是因为它同时定义了外环要补偿的未知量。
2. 小节排序按分析前提，不按信号流：外环分析假设内环跟踪好，所以内环先写；可以在前提出现的地方用一句话说明这个假设。
3. 每个子构件（滑模面、单参数化）在小节内部用一句“目的”开头，构件动机不再单独成段，长段动机都放在引言。
4. 设计与李雅普诺夫推导交织，控制律由导数项逐步“抵消”推出；正式定理和完整证明后置到附录，正文只保留推导链，读者按设计顺序读，不被证明打断。
5. 贡献按结构（内环／外环／理论）各列一条，引言里按同样的三块组织文献缺口，贡献与缺口一一对应；但实验对照只选传统基线，比引言批评的范围窄。
