# 测试稿 A（第 5 轮）：A1、A2（SEDS，T-RO）与 A3（P02，TIE）

本稿只依据 testskill5 技能副本与两份简报写成。两篇论文分开处理，互不借用术语或内容。

轴值（SKILL.md 第 2 步）：task = manuscript；paper_type = algorithmic；section = intro（A1，贡献条目）、method（A2、A3）；language = zh-to-en（另加载 en.md）；journal = generic（T-RO、TIE 未单独建模）。

加载顺序：nature-writing 的 SKILL.md、manifest.yaml、always_load 全部文件（reader-workflow、paper-type-taxonomy、ethics、terminology-ledger、scientific-expression、stance、workflow、output-format）；片段 task/manuscript、paper_type/algorithmic、section/intro、section/method、journal/generic、language/zh-to-en、language/en；机器人参考：robotics-introduction-examples.md（A1 的引言索引，读其 Contributions 一节、P17 I08、E24–E26），按该索引转入 robotics-contribution-examples.md（K04 等）与 robotics-writing-examples.md 的作者要求 6–8；A2、A3 读 robotics-writing-examples.md（共用说明、作者要求、任务索引、B04–B07 及 A07）、robotics-main-text.md、robotics-method-examples.md（M03–M14）。

字数统计规则：按空格分词，一个行内公式记 1 词，编号“1)”记 1 词，引文号随所在词计。

---

## A1　贡献 1（引言末尾编号贡献列表的第 1 条）

位置与作用：引言末尾贡献列表第 1 条；面向同行，说明相对最接近工作（BM 与启发式方法）新在哪里，以及证据支持的作用。

### 1. 所用中文逻辑

1. BM [18] 与启发式方法 [21]、[23] 只得到局部稳定，并依靠数值检验确定稳定性。
2. 与它们不同，本文对混合模型（GMM）的参数给出显式约束。
3. 这些约束保证所学模型全局渐近稳定（证据为第 IV 节定理 1 的证明，故用“guarantee”）。

### 2. 范例、范例逻辑与选择性迁移表

主范例：K04（C01，Kronander and Billard, *Passive Interaction Control With Dynamical Systems*, RA-L 2016, §I）的 s2–s3，原文为：“In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy in directions that are irrelevant to the task. As we shall see, this allows to easily tune the mechanical impedance while ensuring passivity.”

辅助范例：E26（Fuzzy2023 C1）“Thus, the desired transient performance of the robot system can be guaranteed.”，提供“证明之后用 guarantee 表述作用”的强度依据；E25／K01（P05）提供列项编号与条目长度参照。

范例逻辑：s1 说明目标（两种优点的结合）；s2 先用 “In contrast to [x] which are based on” 只写最接近工作的原理，主句以“we propose”给出本文设计；s3 另起短句写作用，并以 “while ensuring” 附带保证。读者不经评判即可看出原理差别。

| 模仿（及理由） | 不模仿（及理由） |
|---|---|
| s2 的对照从句只装最接近工作的原理：两类工作（BM、启发式）按 K04 写它们共有的特征“只提供局部稳定、依赖数值检验”，因为简报确认的定位正是这一点 | s1 的目标句：编号列表的第 1 条不承担全段目标，目标属于列表前的引导句，且简报未给本条目标句 |
| s2 主句以本文设计作宾语、作者为施事（we derive explicit constraints），因为简报的设计动作是“给出显式约束” | C01 的第二个 which 从句（本文原理）：本文设计本身就是“显式约束”，按 K04 说明直接作主句宾语，不再并列一个 which 从句 |
| s3 的独立短句写作用，与 s2 分开，因为 K04 要求作用单独成短句 | “As we shall see” 与 “easily”：本条作用来自定理证明，不是后文演示，也无“容易”方面的证据 |
| 作用动词按证据选 guarantee（E26 的 “can be guaranteed” 用于证明之后），因为全局渐近稳定由定理 1 证明 | 不写实验：要求 8 规定贡献条目不描述实验；引言索引也排除本研究实验结果 |
| 两句共约 45–60 词（K09 对 K04 型条目的长度） | 不提 SEDS 名称和第 V 节优化：简报对贡献 1 的定位只确认显式约束与全局稳定，算法属于其他条目 |

### 3. 英文

1) In contrast to BM [18] and the heuristic approach in [21] and [23], which provide only local stability and rely on numerical stability checks, we derive explicit constraints on the parameters of the Gaussian mixture model. These constraints guarantee that the learned dynamical system is globally asymptotically stable at the target.

### 4. 中文翻译

1）BM [18] 以及 [21] 和 [23] 中的启发式方法只能提供局部稳定性，并依赖数值稳定性检验；与之不同，本文对高斯混合模型的参数推导出显式约束。这些约束保证所学习的动力系统在目标点处全局渐近稳定。

### 5. 逐句功能与对应范例句

- S1（37 词）：对照最接近工作的原理并给出本文设计（显式约束）。主对应 C01 s2（41 词）“In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy in directions that are irrelevant to the task.”
- S2（15 词）：设计的作用及其保证强度（由证明支持）。主对应 C01 s3（15 词）“As we shall see, this allows to easily tune the mechanical impedance while ensuring passivity.”；措辞强度参照 E26 C1 第 2 句。

条目合计 52 词，在 K09 对 K04 型条目给出的 45–60 词范围内。

其他须同步之处：贡献列表的引导句与其余条目须保持相同的“显式约束”名称；第 IV 节、摘要和结论中该构造的名称须一致（要求 7）。

改写理由（一句）：按 K04 只把最接近工作的原理放进对照从句，本文设计作主句宾语，作用以证明支持的 guarantee 单独成句。

术语表：BM（沿用简报写法，未展开全称）；Gaussian mixture model（未用缩写，因不知引言是否已定义 GMM）；globally asymptotically stable；target（不在贡献中写符号 ξ*）。

假设或缺失输入：BM 的全称及引言中是否已定义 GMM 未知；“[21] and [23]”按简报写为同一启发式方法。

论断—证据：“these constraints guarantee that the learned dynamical system is globally asymptotically stable at the target” | 证据：第 IV 节定理 1 及二次 Lyapunov 函数证明 | 状态：supported。“BM 与启发式方法只局部稳定、依赖数值检验” | 证据：简报对 [18]、[21]、[23] 的描述 | 状态：supported（按作者描述）。

### 6. 技能中不清楚或缺失之处

贡献条目同时受三处材料约束：引言索引要求以 E25／E26 写引导与列项，K01／E25 规定条目为 20–30 词、以设计作主语的被动句（“is developed / designed”），K04 则用主动的 “we propose” 主句、两句 45–60 词。对一条必须点名最接近工作的单条目，K04 优先这一点只能从 K09 的长度说明间接推断，技能没有直接写明优先顺序。其次，K04 说两类最接近工作“names the principle they share”，但本例两类工作共有的是结果（只局部稳定、靠数值检验），各自的原理并不相同（BM 是局部充分条件，启发式是反复加分量重训）；技能没有说明共有特征是结果而非原理时，这样写算不算 K04 所禁止的“评判”。最后，要求 6 说核心构造要有一个概念名，但对于“理论条件”型贡献，概念名应是算法名（SEDS）还是“显式约束”本身，技能没有示例。

---

## A2　第 V 节开头段（写到引出优化问题 (19) 的句子为止）

位置与作用：第 V 节“学习全局渐近稳定的模型”的开头段；承接第 IV 节定理 1 的结果，引出 SEDS 与其优化问题 (19)。

### 1. 所用中文逻辑

1. 第 IV 节给出了全局渐近稳定的充分条件 (13)。
2. 剩下的是计算参数 θ，使模型 (9) 满足这些条件。
3. 本文提出学习算法 SEDS（Stable Estimator of Dynamical Systems），以条件 (13) 为约束求解优化问题来计算 θ。
4. 目标函数有两个候选：对数似然与均方误差（MSE）。
5. 两者在第 VI-A 节比较。
6. 以对数似然为目标函数时，优化问题为式 (19)（本段止于引出 (19) 的句子）。

### 2. 范例、范例逻辑与选择性迁移表

主范例：M12（K16，Kronander and Billard, *Stability Considerations for Variable Impedance Control*, T-RO 2016, §IV-B 开头三句；R13，Jin et al., T-RO 2023, §IV 开头两句），即“从前一节结果开启新的一节”。K16 原文为：“The stability conditions presented in the previous section are constraints only on the stiffness and damping profiles. This means that it can be directly incorporated in an optimization or learning procedure, which is often utilized to generate impedance profiles. The outcome of these algorithms can hence be guaranteed to result in stable control.” R13 原文为：“In this section, we first learn an original ADS ẋ = o(x) with a desired equilibrium point, i.e., o(0) = 0, using a modified Gaussian process regression (GPR) algorithm [47]. Then, we introduce an approach to formulate a GAS ADS by combining the original ADS and the NEUM learned in the previous section.”

辅助范例：M09（L03，Li and Ge, TCST 2014, §III-B）提供目标函数的引入与后文说明，以及公式前的引出句：L03 第 1–2 句“To develop impedance learning, a cost function to measure the interaction performance is usually defined. We denote this cost function as Γ(t) and explain it later.”；同段第 4 句（第 3 句为 Md(t) 的选择理由，与本段无关）“To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:”

范例逻辑：K16 s1 按“类别”复述前节结果（只是关于刚度与阻尼曲线的约束）；s2 说这一类别允许什么（可直接放进优化或学习过程）；s3 说用这一结果得到的保证。R13 s2 以“we introduce an approach”给出本节方法并点名前节产物作输入。L03 先定义代价函数并把细节推到后文，再用目的从句引出公式。

| 模仿（及理由） | 不模仿（及理由） |
|---|---|
| K16 s1 以“前一节结果按其类别”开段：写成“前一节给出了充分条件 (13)”，因为简报第一步即前节结果 | K16 s1 的“constraints only on the stiffness and damping profiles”：本段需要说明的是条件保证全局稳定，而“只约束某些参数”不是简报确认的步骤 |
| K16 s2“结果允许/留下什么”：写成“剩下的是计算 θ”，因为简报第二步正是剩余任务 | K16 s3 的保证句：简报未确认在本段单独写“所学结果因此稳定”，不添加 |
| R13 s2 以 we 为施事提出本节方法，并在同句交代方法怎样使用前节产物（以 (13) 为约束），因为简报确认 SEDS 的这一做法 | R13 s1 的 “In this section, we first learn an original ADS” 路线图：本段只有一个方法，不需要先后两步的导读 |
| L03 s1–s2：先引入目标函数，再把细节推到后文；对应“两个候选目标函数”与“在 VI-A 比较”两步 | L03 s3 的设计选择理由（because 从句）：简报未给选择对数似然的理由 |
| L03 末句的公式引出句（以方法或问题作主语，冒号接公式） | M12 所说“新问题的约束与目标放到公式及其后”：简报确认在本段提到两个目标函数，按作者逻辑保留；约束组成与 SQP 求解按简报留到 (19)(20) 之后 |

### 3. 英文

The previous section provides sufficient conditions (13) under which the model (9) is globally asymptotically stable at the target $\xi^*$. It remains to compute the parameters $\theta$ such that the model (9) satisfies these conditions. To this end, we propose a learning algorithm, called the Stable Estimator of Dynamical Systems (SEDS), which computes $\theta$ by solving an optimization problem with (13) as its constraints. Either the log-likelihood or the mean square error (MSE) can be used as the objective function of this problem. The two objective functions are compared in Section VI-A. With the log-likelihood as the objective function, the optimization problem of SEDS is formulated as follows:

（下接式 (19)；简报未给出 (19) 的具体形式，本稿不代写。）

### 4. 中文翻译

上一节给出了充分条件 (13)，在这些条件下模型 (9) 在目标点 $\xi^*$ 处全局渐近稳定。剩下的问题是计算参数 $\theta$，使模型 (9) 满足这些条件。为此，我们提出一种学习算法，称为动力系统稳定估计器（Stable Estimator of Dynamical Systems，SEDS），它以 (13) 为约束求解一个优化问题来计算 $\theta$。对数似然或均方误差（MSE）都可以作为该问题的目标函数。两种目标函数在第 VI-A 节进行比较。以对数似然作为目标函数时，SEDS 的优化问题表述如下：

### 5. 逐句功能与对应范例句

- S1（20 词）：按类别复述前节结果（全局渐近稳定的充分条件）。主对应 K16 s1（17 词）“The stability conditions presented in the previous section are constraints only on the stiffness and damping profiles.”
- S2（15 词）：前节结果留下的任务（计算 θ 使模型满足条件）。主对应 K16 s2（22 词）“This means that it can be directly incorporated in an optimization or learning procedure, which is often utilized to generate impedance profiles.”
- S3（29 词）：提出 SEDS 及其做法（以 (13) 为约束的优化）。主对应 R13 s2（23 词）“Then, we introduce an approach to formulate a GAS ADS by combining the original ADS and the NEUM learned in the previous section.”
- S4（19 词）：引入两个候选目标函数。主对应 L03 s1（15 词）“To develop impedance learning, a cost function to measure the interaction performance is usually defined.”
- S5（9 词）：把两者的比较推到第 VI-A 节。主对应 L03 s2（11 词）“We denote this cost function as Γ(t) and explain it later.”
- S6（16 词）：引出对数似然形式的优化问题 (19)。主对应 L03 引出句（21 词）“To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:”

其他须同步之处：(19) 之后的段落须沿用“optimization problem of SEDS”“objective function”“log-likelihood”“MSE”的名称；第 VI-A 节标题与比较对象须与 S4–S5 一致。

改写理由（一句）：按 M12，从前一节结果的类别起笔，两句完成过渡，随即提出 SEDS 并引出 (19)。

术语表：SEDS（Stable Estimator of Dynamical Systems，本段再次展开，见第 6 项）；model (9)；parameters θ；target ξ*；sufficient conditions (13)；log-likelihood；mean square error (MSE)；globally asymptotically stable。

假设或缺失输入：式 (19) 的具体形式未给，段末以冒号停在引出句；引言是否已定义 SEDS、MSE 未知。

论断—证据：“(13) 下模型 (9) 全局渐近稳定” | 证据：定理 1 | 状态：supported。“两种目标函数在 VI-A 比较” | 证据：第 VI-A 节 | 状态：supported（按简报）。

### 6. 技能中不清楚或缺失之处

M12 规定“新问题的细节（约束、目标）放到公式及其后的文字”，而简报确认本段要提到两个候选目标函数和它们在第 VI-A 节的比较；方法范例文件的使用说明第 1 条（确认的步骤都要出现）可以解决这一冲突，但 M12 自身没有提到这种情况，需要读者自己判断优先顺序。K16 s2 的“this means that it can be incorporated”与简报的“剩下的是计算 θ”功能相近但不相同（一个说结果允许什么，一个说还剩什么任务），技能没有给出“剩余任务”型过渡的范例句。另外，方法名 SEDS 很可能已在引言定义，术语表规定缩写只在首次出现时展开，但节首是否重新展开方法全称，技能没有说明。最后，段落止于公式引出句、公式本身未给时应如何交付，技能也没有说明。

---

## A3　第 III-A 节：引入辅助矩阵与辅助向量 (10) 的段落

位置与作用：第 III-A 节中引入新构造的段落；前文已给出滤波回归式 (8)、(9) 与 PE、IE 条件，本段从构造依据写到 (10) 及其 where 从句，为后文 P = Dθ̃ 的推导与更新律提供量。

### 1. 所用中文逻辑

1. 要让参数估计在有限时间内收敛，更新律需要用到估计误差 θ̃ = θ − θ̂ 的信息。
2. 但 θ 未知，θ̃ 不能直接得到。
3. 对 (8) 的滤波回归量做带遗忘因子的积分，可以构造只含可测信号的量。
4. 由 (8) 可知其中一个量等于 Dθ。
5. 因此它与 Dθ̂ 之差就是 Dθ̃，携带了估计误差的信息。
6. 为此引入辅助矩阵 D ∈ ℝ^{h×h} 和两个辅助向量 T、P ∈ ℝ^h，即式 (10)。
7. 其中 h 为运动学参数个数（θ ∈ ℝ^h）；ϑ 是正常数，是滤波矩阵的遗忘因子，用来平衡鲁棒性与收敛速度。

### 2. 范例、范例逻辑与选择性迁移表

主范例：M08（L03，Li and Ge, TCST 2014, §III-B）“缺口及其原因”：“Because the environment dynamics are unknown, the gradient of reinforcement ∂Γᵏ(t)/∂fᵏ(t) is not available. The betterment scheme in Lemma 1 is adopted to cope with this problem in the following.”；M05（C01, §III-C）“由洞见引入新构造”：“This fact can be exploited by augmenting the state vector with a virtual state that is capable of storing energy that would otherwise be lost in dissipation. This stored energy can then be released in order to implement control actions that would be non-passive in the original system without the storage element.”；M14 中 P05（*Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots With Relative Motion*, TNNLS 2022, §III-B）的辅助项引出句：“To improve the learning performance of the neural weights, the following auxiliary term is introduced to design the learning law:”（随后为带遗忘常数 γ 的 P、Q (44)）；M09 的 where 从句（L03）：“where positive scalars βC and βG represent the learning rates.”

辅助范例：M09 L03 s1“To develop impedance learning, a cost function to measure the interaction performance is usually defined.”（目的＋所需量）；M11 推导句“Comparing (16) and (17), we obtain”（由已有式得出关系）。

范例逻辑：先写目的需要什么量（L03 s1），再写这个量因何不可得（M08 s1）；随后用一个构造获得它，构造按其能力描述（C01 s7），下一句写构造使什么成为可能（C01 s8）；最后用目的式引出句引入辅助量与公式（P05），公式后一个 where 从句给出各符号的身份、取值和理由（M09）。

| 模仿（及理由） | 不模仿（及理由） |
|---|---|
| L03 s1 的“目的—所需量”句：对应简报第 1 步“有限时间收敛需要 θ̃ 的信息” | L03 s1 的 “is usually defined”：本段所需量是作者论证的需要，不是惯常做法 |
| M08 s1 的 “Because the environment dynamics are unknown, the gradient of reinforcement is not available” 原因句：简报第 2 步与之功能、结构相同 | M08 s2 的 “is adopted” 借用工具句：本段的辅助量是作者构造，不是借用的引理 |
| C01 s7 的被动“can be exploited by augmenting”结构与“按能力描述构造”：写成“只含可测信号的量可以通过积分构造出来” | C01 s7 的 “This fact can be exploited by”：本段没有前置的“事实/洞见”句，只有缺口句，直接写构造方式更贴合 |
| C01 s8 的“构造使什么成为可能”：写成“该量与 Dθ̂ 之差即 Dθ̃，携带估计误差信息” | C01 s9 的借用名称及其来源（energy tanks）：简报未给辅助量的借用来源，不添加来源或“inspired by” |
| P05 的 “the following auxiliary term is introduced” 目的式引出句，冒号后接 (10) | P05 引出句末的 “to design the learning law”：更新律在后面的段落，本段不预告 |
| M09 的单个 where 从句给出 h 的身份与 ϑ 的身份、取值（正常数）和理由（平衡鲁棒性与收敛速度） | M11 所列的口头解释参数作用、重述公式：(10) 的各项不再用文字复述；P = Dθ̃ 的推导按简报留到后文 |

### 3. 英文

For the parameter estimate to converge in finite time, the update law must use information on the estimation error $\tilde{\theta}=\theta-\hat{\theta}$. Because $\theta$ is unknown, $\tilde{\theta}$ is not directly available. Quantities that contain only measurable signals can be constructed by integrating the filtered regressor in (8) with a forgetting factor. By (8), one of these quantities is equal to $D\theta$, where $D$ is the matrix among them. The difference between this quantity and $D\hat{\theta}$ is therefore $D\tilde{\theta}$, which carries the information on the estimation error. For this purpose, the auxiliary matrix $D\in\mathbb{R}^{h\times h}$ and two auxiliary vectors $T,P\in\mathbb{R}^{h}$ are introduced as follows:

$$
\begin{aligned}
\dot{D} &= -\vartheta D + R_f^{\mathsf T} R_f, \quad D(0)=0,\\
\dot{T} &= -\vartheta T + R_f^{\mathsf T}\,\frac{x-x_f}{l_1}, \quad T(0)=0,\\
P &= T - D\hat{\theta},
\end{aligned}
\tag{10}
$$

where $h$ is the number of kinematic parameters, i.e., $\theta\in\mathbb{R}^{h}$, and the positive constant $\vartheta$ is the forgetting factor of the filtering matrix, which balances robustness and convergence speed.

### 4. 中文翻译

要使参数估计在有限时间内收敛，更新律必须利用估计误差 $\tilde{\theta}=\theta-\hat{\theta}$ 的信息。由于 $\theta$ 未知，$\tilde{\theta}$ 无法直接得到。对 (8) 中的滤波回归量做带遗忘因子的积分，可以构造出只含可测信号的量。由 (8) 可知，这些量中有一个等于 $D\theta$，其中 $D$ 是这些量中的那个矩阵。因此，该量与 $D\hat{\theta}$ 之差就是 $D\tilde{\theta}$，它携带了估计误差的信息。为此，引入辅助矩阵 $D\in\mathbb{R}^{h\times h}$ 和两个辅助向量 $T,P\in\mathbb{R}^{h}$，如下：

$$
\begin{aligned}
\dot{D} &= -\vartheta D + R_f^{\mathsf T} R_f, \quad D(0)=0,\\
\dot{T} &= -\vartheta T + R_f^{\mathsf T}\,\frac{x-x_f}{l_1}, \quad T(0)=0,\\
P &= T - D\hat{\theta},
\end{aligned}
\tag{10}
$$

其中 $h$ 为运动学参数的个数，即 $\theta\in\mathbb{R}^{h}$；正常数 $\vartheta$ 是滤波矩阵的遗忘因子，用于平衡鲁棒性与收敛速度。

### 5. 逐句功能与对应范例句

- S1（20 词）：有限时间收敛这一目的需要 θ̃ 的信息。主对应 L03 s1（15 词）“To develop impedance learning, a cost function to measure the interaction performance is usually defined.”
- S2（9 词）：缺口及原因（θ 未知，θ̃ 不可得）。主对应 M08 s1（14 词）“Because the environment dynamics are unknown, the gradient of reinforcement ∂Γᵏ(t)/∂fᵏ(t) is not available.”
- S3（20 词）：构造方式（带遗忘因子的积分得到只含可测信号的量）。主对应 C01 s7（27 词）“This fact can be exploited by augmenting the state vector with a virtual state that is capable of storing energy that would otherwise be lost in dissipation.”
- S4（17 词）：由 (8) 得出其中一个量等于 Dθ。主对应 M11 推导句 L03（6 词，句首部分）“Comparing (16) and (17), we obtain”。
- S5（18 词）：构造使估计误差信息可得（差值为 Dθ̃）。主对应 C01 s8（25 词）“This stored energy can then be released in order to implement control actions that would be non-passive in the original system without the storage element.”
- S6（16 词）：引入 D、T、P 并引出 (10)。主对应 P05 辅助项引出句（20 词）“To improve the learning performance of the neural weights, the following auxiliary term is introduced to design the learning law:”
- S7，where 从句（29 词）：给出 h 的身份与 ϑ 的身份、取值和理由。主对应 L03 where 从句（10 词）“where positive scalars βC and βG represent the learning rates.”

其他须同步之处：后续推导 P = Dθ̃ 与更新律须沿用 “auxiliary matrix/vectors”“forgetting factor”“estimation error θ̃”的名称；若后文的 Remark 讨论遗忘因子，where 从句中的理由不再重复展开。

改写理由（一句）：按 M08 先写缺口及原因，按 C01 写构造的能力与作用，再以 P05 式引出句和 M09 的 where 从句给出 (10)。

术语表：estimation error θ̃ = θ − θ̂；filtered regressor R_f（来自 (8)）；auxiliary matrix D、auxiliary vectors T、P；forgetting factor ϑ（不与 P05 的 γ 混用）；finite time（有限时间，不写作 fixed time）；h（运动学参数个数）。

假设或缺失输入：“filtering matrix”按简报原词翻译，简报未说明它是否就是 D；若作者所指为 D，where 从句可写成“the forgetting factor of D”。

论断—证据：“D、T 只含可测信号” | 证据：(10) 只用 R_f、x、x_f、l_1 | 状态：supported。“该量与 Dθ̂ 之差为 Dθ̃” | 证据：由 (8)、(9)，推导在后文 | 状态：supported（推导后置）。

### 6. 技能中不清楚或缺失之处

简报确认的顺序要求在 (10) 定义 D 之前就说“其中一个量等于 Dθ”，而 M14 规定“每个量在使用它的公式之前定义”；技能没有给出在正式定义之前先提到某个符号时的写法范例，本稿只好用“where D is the matrix among them”临时指明。M14 只把 P05 的辅助项引出句作为表格片段引用，没有给出 P05 引入辅助项的完整段落，因此“由可测量间接携带未知误差信息”这一最贴切的段落功能没有完整范例，只能拼合 M08、C01 和 P05 三张卡片。另外，scientific-expression.md 对机器人 Method 允许动名词开句，但 C01 s7 的“This fact can be exploited by”在没有前置“事实”句时如何改写，M05 没有给出变体。where 从句在 M09 中写明“给出身份、取值或理由”，与 M11 所列“不用文字解释参数作用”之间的界线（ϑ 平衡鲁棒性与收敛速度算理由还是算解释）技能也没有说清。
