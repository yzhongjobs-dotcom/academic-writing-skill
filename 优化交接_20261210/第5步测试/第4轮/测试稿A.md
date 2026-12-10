# 测试稿 A（第 4 轮）

检测到的轴：task = manuscript；paper_type = algorithmic；section = intro（A1 的贡献条目）、method（A2、A3）；language = zh-to-en；journal = generic。
读取路径：nature-writing 的 SKILL.md、manifest.yaml，always_load 的全部核心文件，task/manuscript、paper_type/algorithmic、section/intro、section/method、language/zh-to-en 与 en、journal/generic；共享层 robotics-introduction-examples.md（A1 的引言索引）及其指向的贡献部分（section #6、P17 I08、E24–E26）、robotics-contribution-examples.md、robotics-writing-examples.md（共用说明、作者要求 1–18、任务索引、B04–B08、B13）、robotics-method-examples.md、robotics-main-text.md。
字数统计方法：引用编号如 [18] 不计，每个行内公式计为 1 个词，"(13)" 这类式号计为 1 个词。

---

## A1 贡献 1（论文 1，T-RO，示教学习）

### 1. 中文逻辑

1. BM [18] 和作者团队之前的启发式方法 [21]、[23] 只能保证局部稳定，并且稳定性要靠数值检验来确定。
2. 与它们不同，本文对高斯混合模型（GMM）的参数给出了显式约束。
3. 在这些约束下，所学动力系统在目标点全局渐近稳定（由定理 1 证明，因此用"可以保证"）。

### 2. 英文

1) In contrast to BM [18] and our earlier heuristic methods [21], [23], which ensure local stability through numerical verification, we derive explicit constraints on the parameters of the Gaussian mixture model (GMM). Under these constraints, the global asymptotic stability of the learned dynamical system at the target can be guaranteed.

### 3. 中文翻译

1）BM [18] 和我们早期的启发式方法 [21]、[23] 通过数值检验来保证局部稳定性；与之不同，本文推导了高斯混合模型（GMM）参数的显式约束。在这些约束下，所学动力系统在目标点的全局渐近稳定性可以得到保证。

### 4. 模仿的卡片与逐句对照

所模仿的卡片：K04（C01，"原理对原理"，与最接近的工作对照的单条贡献，主锚点）；K02 / E26（Fuzzy2023 C1，设计后另起一句写保证）；K09（措辞与长度：带 K04 对照的条目为两句，约 45 到 60 词）；作者要求 6 到 8（贡献写与哪项工作相比新在哪里，效果动词与证据强度一致，不描述实验）。全条共 48 词。

- 第 1 句（30 词）。功能：只在对照从句里写最接近工作的原理（局部稳定、靠数值检验），本文的设计（显式参数约束）作主句。所仿卡句：C01 s2 "In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy in directions that are irrelevant to the task."（39 词）
- 第 2 句（18 词）。功能：单独一句短句写效果，用"can be guaranteed"，因为证据是证明。所仿卡句：Fuzzy2023 C1 第 2 句（E26 适配版）"Thus, the desired transient performance of the robot system can be guaranteed."（12 词）；功能位置同 C01 s3 "As we shall see, this allows to easily tune the mechanical impedance while ensuring passivity."（15 词）

### 5. 技能中不清楚或缺少的地方

K04 要求对照从句写出最接近工作的"原理"，而当这些工作属于两类时，写出它们共同的原理。这两项比较对象并不对称：BM 有解析的局部充分条件，只是稳定区域要靠数值确定；启发式方法则对整个模型做数值检验。技能没有说明，当共同原理只能部分概括其中一类时该怎么写（我用了 "local stability through numerical verification"）。作者要求 6 要求贡献给出核心构造的概念名称，但简报里贡献 1 只讲显式约束，SEDS 是另一个层次的算法。技能没有说明，名称属于后一条贡献时，前一条是否也要用它（我没有用）。另外，简报只给出缩写 BM，技能也没有说明贡献列表中未展开的缩写怎么处理。最后，引言索引把单条贡献的任务也导向整套引言材料（引导句、E24–E26、P17 I08），但没有说明只写一条时要不要写贡献引导句（我没有写）。

---

## A2 第 V 节开头段（论文 1）

### 1. 中文逻辑

1. 第 IV 节的定理 1 已经给出模型 (9) 在目标点 ξ* 全局渐近稳定的充分条件 (13)。
2. 剩下的问题是计算参数 θ，使模型满足这些条件。
3. 本节提出学习算法 SEDS（Stable Estimator of Dynamical Systems），它以条件 (13) 为约束求解一个优化问题来计算 θ。
4. 这个问题的目标函数有两个候选：对数似然和均方误差（MSE），二者在第 VI-A 节比较。
5. 以对数似然为目标函数时，优化问题为 (19)，其约束 (20) 包括稳定性条件 (13a)、(13b) 和 GMM 自身的三条约束（Σ^k 正定、0 < π_k ≤ 1、先验之和为 1）。本段到引出 (19) 为止。

### 2. 英文

Theorem 1 in Section IV provides the sufficient conditions (13) for the global asymptotic stability of the model (9) at the target $\xi^*$. The remaining problem is to compute the parameters $\theta$ such that the model satisfies these conditions. In this section, we propose a learning algorithm, called the Stable Estimator of Dynamical Systems (SEDS), which computes $\theta$ by solving an optimization problem with the conditions (13) as constraints. We consider two candidate objective functions for this problem, the log-likelihood and the mean square error (MSE), and compare them in Section VI-A. With the log-likelihood as the objective function, the optimization problem is formulated as (19), and its constraints (20) consist of the stability conditions (13a) and (13b) and the three constraints of the GMM, namely $\Sigma^k \succ 0$ and $0 < \pi_k \le 1$ for every $k$ and $\sum_{k=1}^{K} \pi_k = 1$:

### 3. 中文翻译

第 IV 节的定理 1 给出了模型 (9) 在目标点 $\xi^*$ 全局渐近稳定的充分条件 (13)。剩下的问题是计算参数 $\theta$，使模型满足这些条件。本节提出一种学习算法，称为动力系统稳定估计器（SEDS），它以条件 (13) 为约束求解一个优化问题来计算 $\theta$。我们为该问题考虑两个候选目标函数，即对数似然和均方误差（MSE），并在第 VI-A 节对二者进行比较。以对数似然为目标函数时，优化问题写成式 (19)，其约束 (20) 包括稳定性条件 (13a) 和 (13b)，以及 GMM 自身的三条约束，即对每个 $k$ 有 $\Sigma^k \succ 0$ 和 $0 < \pi_k \le 1$，并且 $\sum_{k=1}^{K} \pi_k = 1$：

### 4. 模仿的卡片与逐句对照

所模仿的卡片：M12（K16、R13，从前一节结果开头的章节，主锚点）；M09 / M01（L03，先说目的和设计，再用一句话引出公式）；B13（P12，章节入口指出前一节的结果怎样支撑本节构造）；作者要求 10、11。全段共 134 词。

- 第 1 句（23 词）。功能：按"类型"陈述前一节的结果（充分条件），不复述全文。所仿卡句：K16 s1 "The stability conditions presented in the previous section are constraints only on the stiffness and damping profiles."（17 词）
- 第 2 句（16 词）。功能：说明这个结果留下了什么要做（计算 θ），为设计作铺垫。所仿卡句：K16 s2 "This means that it can be directly incorporated in an optimization or learning procedure, which is often utilized to generate impedance profiles."（22 词）
- 第 3 句（30 词）。功能：本节的设计，给出概念名称，并说明它怎样使用前一节的条件。所仿卡句：R13 §IV s1 "In this section, we first learn an original ADS ẋ = o(x) with a desired equilibrium point, i.e., o(0) = 0, using a modified Gaussian process regression (GPR) algorithm [47]."（25 词）
- 第 4 句（23 词）。功能：给出目标函数的候选，比较留到后面的小节。所仿卡句：L03 s2 "We denote this cost function as Γ(t) and explain it later."（11 词）
- 第 5 句（42 词）。功能：选定目标函数，给出约束的组成，并以冒号引出式 (19)。所仿卡句：L03 末句 "To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:"（21 词）

### 5. 技能中不清楚或缺少的地方

M12 要求把新问题的细节（约束、目标函数）放到公式和公式后的文字里；作者要求 11 要求开头三到四句、约 50 到 80 词。但简报确认约束 (20) 的组成属于本段，而本段又停在 (19) 之前，所以第 5 句只好用文字列出约束。这样写违反了 M11"不要用文字复述公式"，全段也写到 134 词。技能没有说明，作者确认的逻辑与"细节进公式"冲突时以哪个为准，也没有说明作者要求 11 的字数是否适用于 M12 这类章节开头。L03 的"explain it later"是我能找到最接近"有两个候选目标、后文比较"的卡句，但任何卡片都没有直接写到前向引用实验小节的情况。另外，scientific-expression.md 不允许 Here 式的提示语，而 R13 的 "In this section, we ..." 又是被认可的卡句，技能没有说明两者的界线。

---

## A3 第 III-A 节引入辅助矩阵与辅助向量 (10) 的段落（论文 2，TIE）

### 1. 中文逻辑

1. 要让参数估计在有限时间内收敛，更新律需要用到估计误差 θ̃ = θ − θ̂ 的信息。
2. 但 θ 未知，θ̃ 不能直接得到。
3. 对 (8) 的滤波回归量做带遗忘因子的积分，可以构造只含可测信号的量。
4. 由 (8) 可知，其中一个量等于 Dθ。
5. 因此它与 Dθ̂ 之差就是 Dθ̃，携带了估计误差的信息。
6. 为此引入辅助矩阵 D ∈ R^{h×h} 和两个辅助向量 T ∈ R^N、P ∈ R^N，即式 (10)；其中 ϑ 是正常数，是滤波矩阵的遗忘因子，用来平衡鲁棒性与收敛速度。

### 2. 英文

To achieve finite-time convergence of the parameter estimate $\hat{\theta}$, the update law requires information about the estimation error $\tilde{\theta} = \theta - \hat{\theta}$. Because $\theta$ is unknown, $\tilde{\theta}$ is not directly available. This issue can be solved by integrating the filtered regressor in (8) with a forgetting factor, which yields quantities that contain only measurable signals. Given (8), one of these quantities equals $D\theta$, where $D$ is the auxiliary matrix defined in (10). The difference between this quantity and $D\hat{\theta}$ is therefore $D\tilde{\theta}$, which carries information about the estimation error. For this purpose, the auxiliary matrix $D \in \mathbb{R}^{h\times h}$ and two auxiliary vectors $T \in \mathbb{R}^{N}$ and $P \in \mathbb{R}^{N}$ are introduced as

$$
\begin{aligned}
\dot{D} &= -\vartheta D + R_f^{\top} R_f, & D(0) &= 0,\\
\dot{T} &= -\vartheta T + \frac{R_f^{\top}\,(x - x_f)}{l_1}, & T(0) &= 0,\\
P &= T - D\hat{\theta},
\end{aligned}
\tag{10}
$$

where the positive constant $\vartheta$ is the forgetting factor of the filtering matrix and is used to balance robustness and convergence speed.

### 3. 中文翻译

为使参数估计 $\hat{\theta}$ 在有限时间内收敛，更新律需要用到估计误差 $\tilde{\theta} = \theta - \hat{\theta}$ 的信息。由于 $\theta$ 未知，$\tilde{\theta}$ 无法直接得到。这个问题可以通过对 (8) 中的滤波回归量做带遗忘因子的积分来解决，这样得到的量只含可测信号。由 (8) 可知，其中一个量等于 $D\theta$，其中 $D$ 是 (10) 中定义的辅助矩阵。因此，这个量与 $D\hat{\theta}$ 之差就是 $D\tilde{\theta}$，它携带了估计误差的信息。为此，引入辅助矩阵 $D \in \mathbb{R}^{h\times h}$ 和两个辅助向量 $T \in \mathbb{R}^{N}$、$P \in \mathbb{R}^{N}$，如下：

$$
\begin{aligned}
\dot{D} &= -\vartheta D + R_f^{\top} R_f, & D(0) &= 0,\\
\dot{T} &= -\vartheta T + \frac{R_f^{\top}\,(x - x_f)}{l_1}, & T(0) &= 0,\\
P &= T - D\hat{\theta},
\end{aligned}
\tag{10}
$$

其中正常数 $\vartheta$ 是滤波矩阵的遗忘因子，用来平衡鲁棒性与收敛速度。

### 4. 模仿的卡片与逐句对照

所模仿的卡片：M08（L03，缺口加上弥补它的手段）；M06 / M11（R13，"This issue can be solved by introducing"）；M05（C01，新构造由一个事实引入，再说明它能做什么）；M10（R13，"Given Proposition 1, we can state"）；M09（L03、R13，目的、构造、公式和 where 从句）。正文共 125 词（不计公式 (10)）。

- 第 1 句（19 词）。功能：用目的从句说明更新律需要什么信息，并定义 θ̃。所仿卡句：L03 s1 "To develop impedance learning, a cost function to measure the interaction performance is usually defined."（15 词）
- 第 2 句（9 词）。功能：用原因说明缺口。所仿卡句：L03 M08 s1 "Because the environment dynamics are unknown, the gradient of reinforcement ∂Γᵏ(t)/∂fᵏ(t) is not available."（14 词）
- 第 3 句（24 词）。功能：说明对 (8) 做了什么操作，以及得到什么样的量。所仿卡句：R13 s3 "This issue can be solved by introducing a determined input–output pair (0, 0) into the demonstration set, and we denote the novel demonstration set as D̄."（26 词）
- 第 4 句（17 词）。功能：用前面的关系式说明其中一个量等于什么。所仿卡句：R13 M10 "Given Proposition 1, we can state that a Cartesian space vector x must have a corresponding polarlike space vector (r, θ)."（20 词）
- 第 5 句（17 词）。功能：说明这个构造能带来什么（估计误差的信息）。所仿卡句：C01 s8 "This stored energy can then be released in order to implement control actions that would be non-passive in the original system without the storage element."（25 词）
- 第 6 句（17 词）。功能：在构造句中给出各对象的名称和维数，引出式 (10)。所仿卡句：R13 §III "Given a demonstration set D = {x_{t,n}, ẋ_{t,n}}, we present the following neural energy function to capture demonstration preferences:"（16 词）
- where 从句（22 词）。功能：交代 ϑ 的身份、取值范围和设置理由。所仿卡句：L03 "where positive scalars βC and βG represent the learning rates."（10 词）

### 5. 技能中不清楚或缺少的地方

简报的第 2 步在第 3 步定义 D 之前就用到了 Dθ。技能没有说明，一个符号在定义式之前就要使用时该怎么处理；我用了 "where D is the auxiliary matrix defined in (10)" 这种前向引用，导致第 6 句又重复介绍了一次 D。卡片中没有一张对应"估计误差信息不可得，于是构造可测的替代量"的方法段；最接近的复合学习写法（P05）只出现在引言材料里，所以我从 M08、M06、M05 中各取了一部分。简报中的维数也有矛盾：D ∈ R^{h×h} 与 T、P ∈ R^N 只有在 h = N 时，P = T − Dθ̂ 才成立。技能只要求在正文之外标出这类问题，但没有说明在只能依据简报、不能询问作者的测试模式下要做什么。我保留了简报中的记号，请作者核对。
