# 测试稿 A（第 6 轮）：A1、A2（论文 1，T-RO 示教学习）与 A3（论文 2，TIE 有限时间辨识）

## 0. 路由与加载记录

轴值：task = manuscript；paper_type = algorithmic（两篇都提出算法并做比较）；section = intro（A1 贡献条目）、method（A2、A3）；language = zh-to-en；journal = generic（T-RO、TIE 不在 Nature 系列分片内）。

已读取：nature-writing 的 SKILL.md、manifest.yaml、static/core 三件（stance、workflow、output-format）、task/manuscript、paper_type/algorithmic 与 methods、section/intro 与 method、language/zh-to-en 与 en、journal/generic；nature-shared/core 的 always_load 五件（reader-workflow、paper-type-taxonomy、ethics、terminology-ledger、scientific-expression）；A1 按 section/intro 的机器人引言路由读 robotics-introduction-examples.md、robotics-introduction-section.md（详略分配与第 6 节贡献）、robotics-introduction-paragraphs.md（P17 I08）、robotics-introduction-expression.md（E24–E26）、robotics-contribution-examples.md（K01–K09）及 robotics-writing-examples.md 的作者要求 6–8；A2、A3 读 robotics-writing-examples.md（共用说明、作者要求、任务索引、B 卡）、robotics-method-examples.md（M01–M15）、robotics-main-text.md；按需略读 references/method.md 开头。两篇论文分开处理，术语表分开建立。

### 术语表（论文 1，A1、A2 共用）

| 规范形式 | 首次出现定义 | 简报中的变体 | 决定 |
|---|---|---|---|
| dynamical system | first-order autonomous nonlinear dynamical system $\dot\xi=\hat f(\xi)$ | 动力系统、模型 | 正文统一写 the dynamical system in (9)；不与 model 混用 |
| GMM | Gaussian mixture model | 混合模型 | 引言前文应已展开，此处用缩写 |
| GMR | Gaussian mixture regression | 无 | A1、A2 未用到 |
| GMM parameters $\theta$ | $\theta=\{\pi_1\ldots\pi_K;\mu_1\ldots\mu_K;\Sigma_1\ldots\Sigma_K\}$ | 参数 θ、混合模型参数 | 统一 the GMM parameters $\theta$ |
| $A^k$, $b^k$ | 式 (9) 中第 k 个线性子系统的参数 | 无 | 保留符号 |
| global asymptotic stability / globally asymptotically stable | 定理 1 的保证 | 全局渐近稳定 | 与 local stability 是不同保证，不互换 |
| target $\xi^*$ | 目标点 | 目标点 | 统一 the target |
| SEDS | Stable Estimator of Dynamical Systems | 无 | 按简报写全称一次 |
| MSE | mean square error | 均方误差 | 首次展开 |
| BM [18] | 简报未给全称 | 无 | 沿用 BM，列为缺失输入 |

### 术语表（论文 2，A3）

| 规范形式 | 首次出现定义 | 简报中的变体 | 决定 |
|---|---|---|---|
| kinematic parameters $\theta\in\mathbb R^h$ | 未知运动学参数 | 参数 | 保留 |
| parameter estimate $\hat\theta$ | θ 的估计 | 估计 | 保留 |
| estimation error $\tilde\theta=\theta-\hat\theta$ | 估计误差 | 估计误差 | 保留 |
| filtered regressor $R_f$ | 式 (8) 的滤波回归矩阵 | 滤波回归量 | 保留 |
| filtered end-effector velocity $\dot x_f$ | $\dot x_f=(x-x_f)/l_1$，由 (9) | 无 | 保留 |
| auxiliary matrix $D$, auxiliary vectors $T$, $P$ | 式 (10) | 辅助矩阵、辅助向量 | 保留 |
| forgetting factor $\vartheta$ | 正常数 | 遗忘因子 | 保留；与 finite-time、PE、IE 的名称不混用 |
| update law | 参数更新律 | 更新律 | 统一 the update law |

---

## A1. 贡献 1（引言末尾编号列表第 1 条）

**位置与作用。** 引言结尾编号贡献列表的第 1 条，位于贡献引导句之后。它回收引言前文已建立的需要：已有回归方法不保证稳定，BM 与启发式方法只得到局部稳定且依赖数值检验。本条给出本文的理论贡献：对 GMM 参数的显式约束及其全局渐近稳定保证。

### 1. 使用的中文逻辑

1. 最接近的工作 BM [18] 与 [21]、[23] 的启发式方法只得到局部稳定，并且要靠数值方式检验或确定稳定性。
2. 本文对混合模型（GMM）参数给出显式约束，用来保证所学动力系统在目标点的稳定性。
3. 满足这些约束的参数可以被证明使系统全局渐近稳定（证据为定理 1 的证明）。

### 2. 范例、范例逻辑与选择性迁移

**主范例：K04（C01 s2–s3），按引言索引同时参照 E25／P05 C2 的条目写法与 K09 的长度说明。**

K04 原文（C01，Kronander and Billard, RA-L 2016, §I）：

> In this work, we aim to combine the advantages of impedance control and a passive control system without dependency on time. In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy in directions that are irrelevant to the task. As we shall see, this allows to easily tune the mechanical impedance while ensuring passivity.

范例逻辑：s1 目标（两种优势结合）→ s2 对照从句只放最接近工作的原理，主句由本文结构承担 → s3 用单独短句给作用及其保证。K04 还规定：最接近的两类工作只共享结果时，对照从句可把结果当作事实陈述（例如只保证局部稳定）；本文设计作主句主语，职责写成 "is developed to／is proposed to" 后的不定式；作用另起短句 "This allows X to"。K09：带 K04 对照的条目为两句、约 45–60 词。

本文逻辑：最接近工作（BM、启发式）只局部稳定、靠数值检验 → 本文推导 GMM 参数的显式约束 → 满足约束即可证明全局渐近稳定。

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| "In contrast to [x] ..., which ..." 对照从句只放最接近工作 | K04 的定义性特征；BM 与启发式方法只共享结果（局部稳定、数值检验），按 K04 写成事实 | C01 s1 目标句 | 条目位于列表中，目标由贡献引导句和前文承担；简报也没有确认单独的目标句 |
| 本文设计作主句主语，后接不定式给职责 | K04 与作者被拒稿表要求设计作主语、不定式写职责 | "we propose a control structure which is based on" 的 which 平行从句 | K04 明确不让本文一侧写成与对照方平行的 which 从句 |
| 作用单独一句，"This allows X to" | K04 与要求 10（this 承接上句全部事实） | "As we shall see" | 列表条目不预告后文；要求 3 简洁 |
| 两句、约 45–60 词 | K09 长度说明 | "while ensuring passivity" 的并列保证 | 简报只确认一项保证（全局渐近稳定），不再加第二项 |
| 证明支持的作用用 "proved" | 要求 8：证据体现为作用的强度 | 实验精度、泛化、真机结果 | 引言信息选择排除本研究的实验与结果；要求 8 不在条目中描述实验 |
| 动词选 "are derived to" | 显式约束是定理推导出的理论结果，"derived" 比 "developed／proposed" 更准确地说明来源 | "novel" | 非必需（K01 边界） |

### 3. English text

1) In contrast to BM [18] and the heuristic methods in [21] and [23], which achieve only local stability and evaluate it numerically, explicit constraints on the GMM parameters are derived to ensure the stability of the learned dynamical system at the target. This allows the dynamical system to be proved globally asymptotically stable for any parameters that satisfy these constraints.

### 4. 中文翻译

1）BM [18] 以及 [21] 和 [23] 中的启发式方法只能实现局部稳定，并以数值方式评估稳定性；与之不同，本文推导出 GMM 参数的显式约束，以保证所学动力系统在目标点的稳定性。这使得对于满足这些约束的任意参数，都可以证明该动力系统全局渐近稳定。

### 5. 逐句功能与所依据的范例句

字数口径：按空格分词，引用编号 [xx] 不计，每个行内公式或式号计 1 词。

| 句 | 词数 | 功能 | 所依据的范例句或指导 |
|---|---|---|---|
| S1 | 39 | 对照从句只放 BM 与启发式方法共享的结果（只局部稳定、数值评估）；主句以本文设计（GMM 参数的显式约束）作主语，不定式给职责（保证目标点稳定） | C01 s2（39 词）"In contrast to [12] and [13] which are based on ..., we propose a control structure which is based on ..."；K04 关于共享结果可写成事实、设计作主语加不定式的指导 |
| S2 | 18 | 单独短句给作用，以 "proved" 表示证明支持的全局渐近稳定，并使 local 与 global 的差别显现 | C01 s3（15 词）"this allows to easily tune ... while ensuring passivity"，按 K04 改为 "This allows X to"；要求 8 的证据强度 |

合计 57 词（范例 C01 s2–s3 为 54 词）。

**一句理由。** 采用 K04 是因为本条必须点名最接近工作，而两者差别在保证的范围（局部对全局）和保证的形式（数值检验对显式约束）。

**需联动修改之处。** 贡献引导句（列表前一句）；若贡献 2 写 SEDS 学习算法，需与本条分工，不重复"显式约束"；摘要中的同一概念应以作用和描述短语出现（要求 7）；第 IV 节定理 1 的表述应与 "explicit constraints on the GMM parameters" 一致。

**假设与缺失输入。** BM 的全称未给出，假定引言前文已定义；GMM 假定已在前文展开。Claim: 显式约束保证全局渐近稳定 | Evidence: 定理 1 及其二次 Lyapunov 函数证明 | Status: supported。

### 6. 本条在 skill 中不清楚或缺失之处

要求 6、7 规定贡献给出"概念名"，但简报的贡献 1 是稳定性约束（定理），算法名 SEDS 更像贡献 2 的概念名；skill 没有说明理论性贡献（条件、定理）应以什么作为概念名，我只能用 "explicit constraints on the GMM parameters" 作描述性名称。K04 规定职责写在 "is developed to／is proposed to" 之后，但没有说明定理类结果是否可用 "are derived to"。K04 要求作用另起一句，但当简报只确认一项保证时，作用句容易与 S1 的职责重复；skill 没有给出此时怎样分配职责与作用（我让 S1 只写 stability at the target，S2 写 global asymptotic stability）。另外，使用说明称 "the approved realizations in M13 and K04"，但 K04 卡中只有被拒稿表，没有完整的作者认可实现，无法对照。

---

## A2. 第 V 节开头段（到引出优化问题 (19) 为止）

**位置与作用。** 第 V 节"学习全局渐近稳定的模型"的首段。它接住第 IV 节定理 1 的结果（充分条件 (13)），说明剩余任务是计算 θ，提出 SEDS 以 (13) 为约束求解优化问题，交代两种候选目标函数及其比较位置，并引出 (19)。约束 (20) 的组成与 SQP 求解在后续段落。

### 1. 使用的中文逻辑

1. 第 IV 节给出了全局渐近稳定的充分条件 (13)，它们是对式 (9) 参数的约束。
2. 剩下的是计算参数 θ，使模型满足这些条件。
3. 本文提出学习算法 SEDS：以条件 (13) 作为约束，求解优化问题来计算 θ。
4. 目标函数有两个候选：对数似然与均方误差（MSE），两者在第 VI-A 节比较。
5. 以对数似然为目标，引出优化问题 (19)。

### 2. 范例、范例逻辑与选择性迁移

**主范例：M12（K16 §IV-B 前三句，R13 §IV 开头两句），公式引入句参照 M09／M11。**

K16 原文（Kronander and Billard, T-RO 2016, §IV-B）：

> The stability conditions presented in the previous section are constraints only on the stiffness and damping profiles. This means that it can be directly incorporated in an optimization or learning procedure, which is often utilized to generate impedance profiles. The outcome of these algorithms can hence be guaranteed to result in stable control.

R13 原文（Jin et al., T-RO 2023, §IV）：

> In this section, we first learn an original ADS ẋ = o(x) with a desired equilibrium point, i.e., o(0) = 0, using a modified Gaussian process regression (GPR) algorithm [47]. Then, we introduce an approach to formulate a GAS ADS by combining the original ADS and the NEUM learned in the previous section.

公式引入句（M09／M11）："To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:"（L03）；"Given a demonstration set D, we present the following neural energy function to capture demonstration preferences:"（R13）。

范例逻辑：K16 s1 按类别陈述前节结果（只作用于刚度和阻尼曲线的约束）→ s2 这类对象允许什么（可直接放入优化或学习过程）→ s3 使用该结果得到什么保证。R13 s1–s2 说明本节先做什么、再做什么，并把前一节的构造作为输入点名。M12 规定两到三句完成过渡，不完整复述前节结果，新问题的约束和目标放到公式及其后文。M03 指出：从前节结果继续的一节按 M12 开头，而不是按"方法类别—局限—设计"。

本文逻辑：充分条件 (13) 是对参数的约束 → 剩余任务是计算 θ → SEDS 把 (13) 作为约束求解优化问题 → 两种目标函数，VI-A 比较 → 似然形式的优化问题 (19)。

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| K16 s1：前节结果按类别（约束）写，并点明约束对象 | M12 的首句功能与本段相同 | K16 s1 的 "only" | 简报没有确认"只作用于参数"这一强调 |
| K16 s2：说明这一结果使什么成为下一步 | 与作者逻辑第 2 步（剩下的是计算 θ）同一位置 | "This means that it can be directly incorporated" 原句 | 原句的 it 与复数 conditions 不一致；作者第 2 步是"剩余任务"，不是"可以放入"，故写成 "It then remains to" |
| R13 s2：方法作主语，"by + 动名词"给做法 | M11 "Method already proposed in the Introduction" 用方法作主语；要求 12 主语是方法、动词说明它做什么 | R13 s1 "In this section, we first ..." | scientific-expression 要求省去 Here 类导引；标题已说明本节对象 |
| 公式前一句给条件和对象，以冒号接式 (19) | M09、M11 的公式引入句 | K16 s3 的保证句 | 简报未确认此处写保证；SEDS 的保证由第 IV 节定理与后文约束承担 |
| 两到三句完成过渡 | M12 | M12 "目标放到公式及其后文" | 作者已确认第 4 步（两种目标函数与 VI-A 比较）在 (19) 前，按作者逻辑保留 |

### 3. English text

The sufficient conditions for global asymptotic stability in (13) are constraints on the parameters $A^k$ and $b^k$ of the dynamical system in (9). It then remains to compute the GMM parameters $\theta$ such that the dynamical system in (9) satisfies these constraints. The proposed learning algorithm, the Stable Estimator of Dynamical Systems (SEDS), computes $\theta$ by solving an optimization problem with the conditions in (13) as constraints. Two objective functions are considered for this optimization, namely the log-likelihood and the mean square error (MSE), and they are compared in Section VI-A. With the log-likelihood as the objective function, the optimization problem is formulated as follows:

### 4. 中文翻译

(13) 中关于全局渐近稳定的充分条件，是对式 (9) 中动力系统参数 $A^k$ 和 $b^k$ 的约束。接下来剩下的工作是计算 GMM 参数 $\theta$，使式 (9) 中的动力系统满足这些约束。所提出的学习算法，即动力系统稳定估计器（SEDS），以 (13) 中的条件作为约束，通过求解一个优化问题来计算 $\theta$。该优化考虑两种目标函数，即对数似然和均方误差（MSE），二者在第 VI-A 节中进行比较。以对数似然作为目标函数时，优化问题表述如下：

### 5. 逐句功能与所依据的范例句

字数口径同 A1。

| 句 | 词数 | 功能 | 所依据的范例句或指导 |
|---|---|---|---|
| S1 | 23 | 按类别陈述前节结果：充分条件 (13) 是对 $A^k$、$b^k$ 的约束 | K16 s1（17 词）"The stability conditions presented in the previous section are constraints only on the stiffness and damping profiles." |
| S2 | 19 | 这一结果留下的任务：计算 θ 使 (9) 满足约束 | K16 s2（22 词）"This means that it can be directly incorporated in an optimization or learning procedure ..." |
| S3 | 25 | 设计：SEDS 作主语，以 (13) 为约束求解优化问题来计算 θ | R13 s2（23 词）"Then, we introduce an approach to formulate a GAS ADS by combining ..."；M11 "Method already proposed in the Introduction"；要求 12 |
| S4 | 24 | 两种候选目标函数及其比较位置 | 无同位置范例句；按 scientific-expression 的直接陈述（不用冒号、分号）与 M11 写法 |
| S5 | 14 | 给出目标函数的选择并以冒号引出 (19) | M09／M11 公式引入句：L03（21 词）"To gradually decrease Γ(t) ..., the following learning law is proposed:"；R13（19 词）"Given a demonstration set D, we present the following ...:" |

合计 105 词。

**一句理由。** 本段从第 IV 节定理接到算法，位置与功能都与 M12 相同，因此按 K16 先陈述结果类别、再说明剩余任务，然后给出 SEDS 与公式引入。

**需联动修改之处。** 第 VI-A 节须确有对数似然与 MSE 的比较；(19) 之后的段落须给出约束 (20) 与 SQP 求解，并说明 MSE 形式在何处给出；若引言已展开 SEDS 全称，此处可只写 "The proposed SEDS"（需作者决定）。

**假设与缺失输入。** 假定 $A^k$、$b^k$ 由 θ 经 GMR 计算（简报写"经 GMR 得到 (9)"，未单列公式）。Claim: SEDS 以 (13) 为约束计算 θ | Evidence: 第 IV 节定理 1 与第 V 节优化问题 | Status: supported。

### 6. 本段在 skill 中不清楚或缺失之处

要求 11 规定 Method 小节开头写"已有做法或方法类别—目的—本文设计"、3–4 句约 50–80 词，但没有在要求本身注明例外；例外只写在 M03 的 What transfers 末尾（从前节结果继续的一节按 M12）。两处应互相指明。M12 规定新问题的目标放到公式及其后文，而作者确认的逻辑把"两种目标函数及 VI-A 比较"放在 (19) 之前；skill 没有说明作者逻辑与卡片分工冲突时这一句该用什么范例句，只能按通用规则写，篇幅因此超出 M12 的两到三句和要求 11 的 80 词。M12 的 R13 例句以 "In this section" 开头，与 scientific-expression 的"省去 Here 类导引"冲突，skill 没有说明是否允许。K16 s2 的 "it" 与复数主语不一致，卡片未标出。此外，引言已提出的方法在 Method 首次出现时是否再展开全称，skill 没有说明。

---

## A3. 论文 2 第 III-A 节：引入辅助矩阵与辅助向量 (10) 的段落

**位置与作用。** 第 III-A 节中，在滤波回归式 (8)、(9) 以及 PE／IE 定义之后，引入新构造的段落。它从有限时间收敛对估计误差信息的需要出发，说明构造的依据，给出 (10) 及 where 从句。P = Dθ̃ 的推导与更新律在后续段落。

### 1. 使用的中文逻辑

1. 要让参数估计在有限时间内收敛，更新律需要用到估计误差 θ̃ = θ − θ̂ 的信息，但 θ 未知，θ̃ 不能直接得到。
2. 对 (8) 的滤波回归量做带遗忘因子的积分，可以构造只含可测信号的量；由 (8) 可知其中一个量等于 Dθ，因此它与 Dθ̂ 之差就是 Dθ̃，携带了估计误差的信息。
3. 为此引入辅助矩阵 D ∈ R^{h×h} 和两个辅助向量 T、P ∈ R^h（h 为运动学参数个数，θ ∈ R^h），即式 (10)；其中 ϑ 是正常数，是滤波矩阵的遗忘因子，用来平衡鲁棒性与收敛速度。

### 2. 范例、范例逻辑与选择性迁移

**主范例：M15（P05 §III-B，从小节开头到 (46)）；缺口句参照 M08（L03），目的句参照 M09（L03），where 从句参照 M09。**

M15 原文（Jiang et al., TNNLS 2022, §III-B；式 (43) 在第三句后，式 (44) 在第四句后）：

> It should be emphasized that the robot dynamics f(xc) is strongly nonlinear and often not available in practice. Therefore, an RBFNN is introduced to address the nonlinearity. The RBFNN is constructed to approximate f(xc) as f(xc) = ŴᵀS (43) where S is a vector of the radial basis function, and Ŵ is the estimation of W∗. To improve the learning performance of the neural weights, the following auxiliary term is introduced to design the learning law:

$$P=\int_0^t e^{-\gamma(t-\tau)}S(x_c(\tau))S(x_c(\tau))^{\top}d\tau,\quad Q=\int_0^t e^{-\gamma(t-\tau)}S(x_c(\tau))\big(S(x_c(\tau))^{\top}W^*+\varepsilon\big)d\tau \quad (44)$$

> where γ is a forgetting constant. [Remark 4] Then, let us define a novel predication error as ϵ = Q(t) − P(t)Ŵ (45). Note that Q can be calculated from (32) and (43) as Q = ∫₀ᵗ e^{−γ(t−τ)} S(SᵀW∗ + ε)dτ = ∫₀ᵗ e^{−γ(t−τ)} Sτ′dτ, where τ′ = Nᵀτd. The combination of (44) and (45) yields ϵ = P(t)W̃ + εa (46) where εa = ∫₀ᵗ e^{−γ(t−τ)} S(xc(τ))ε(τ)dτ and W̃ = W∗ − Ŵ.

M08（L03）："Because the environment dynamics are unknown, the gradient of reinforcement ∂Γᵏ(t)/∂fᵏ(t) is not available."
M09（L03）："To develop impedance learning, a cost function to measure the interaction performance is usually defined."

范例逻辑：什么量未知 → 引入的工具 → 目的从句加按职责命名的辅助项，符号首次出现在公式中 → where 从句只给新参数身份 → 遗忘因子理由放 Remark → 用辅助项定义新误差 → "Note that" 一句说明辅助项可由可测信号计算 → "The combination of (44) and (45) yields" 从公式推出它携带权值误差。

本文逻辑：更新律需要 θ̃ 的信息而 θ 未知 → 带遗忘因子积分得到只含可测信号的矩阵和向量，向量等于矩阵乘 θ，故与矩阵乘 θ̂ 之差携带 θ̃ → 引入 D、T、P 即 (10)，where 从句给 h 与 ϑ（含理由）。

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| 先写更新所需而不可测的量 | M15 s1 与 M08 的缺口位置；作者第 1 步 | "It should be emphasized that" | 空泛强调，要求 3 简洁 |
| 缺口句写成"原因 + 不可得" | M08："Because ... are unknown, ... is not available" | RBFNN 引入与 (43) | 本文没有逼近器，科学内容不迁移 |
| 目的从句 + 按职责命名的辅助项 + 冒号接公式，符号首次出现在公式 | M15 s4、M09 | "to design the learning law" 的尾部目的 | 目的已在句首 "To use this difference in the update law" 给出，不重复 |
| 一个公式写全部辅助项，where 从句给新符号身份 | M15、M09 | 遗忘因子理由放 Remark | 作者第 3 步把理由（平衡鲁棒性与收敛速度）放在 where 从句；M09 允许 where 从句给出取值理由，且理由只需一个短语 |
| 可测性与 θ̃ 关系由公式关系支撑（"By (8)"） | M15 "Note that Q can be calculated from ..."、"The combination of ... yields" 的"由式推出"写法 | 把可测性与 θ̃ 关系放在公式之后 | 作者确认的第 2 步是构造依据，必须在 (10) 之前；P = Dθ̃ 的正式推导按简报留到后段 |
| 新构造以"矩阵""向量"称呼，符号 D、T、P 首次出现在 (10) | M09：符号首先出现在公式中 | 在 (10) 前用 D 写出 "Dθ" | 会让符号先于定义出现；改用"该矩阵乘以 θ"表达同一关系 |

### 3. English text

To make the parameter estimate $\hat\theta$ converge in finite time, the update law needs information about the estimation error $\tilde\theta=\theta-\hat\theta$. However, $\tilde\theta$ cannot be obtained directly because $\theta$ is unknown. Integrating the filtered regressor $R_f$ and the filtered end-effector velocity $\dot x_f$ in (8) with a forgetting factor yields a matrix and a vector that contain only measurable signals. By (8), the vector equals the matrix multiplied by $\theta$. The difference between the vector and the matrix multiplied by $\hat\theta$ is therefore the matrix multiplied by $\tilde\theta$, which carries the information about $\tilde\theta$. To use this difference in the update law, the following auxiliary matrix $D\in\mathbb{R}^{h\times h}$ and auxiliary vectors $T,P\in\mathbb{R}^{h}$ are introduced:

$$
\begin{aligned}
\dot D &= -\vartheta D + R_f^{\top}R_f, & D(0)&=0,\\
\dot T &= -\vartheta T + R_f^{\top}\frac{x-x_f}{l_1}, & T(0)&=0,\\
P &= T - D\hat\theta, &&
\end{aligned}
\qquad (10)
$$

where $h$ is the number of kinematic parameters, i.e., $\theta\in\mathbb{R}^{h}$, and $\vartheta$ is a positive constant that serves as the forgetting factor of the filtering matrix to balance robustness and convergence speed.

### 4. 中文翻译

为使参数估计 $\hat\theta$ 在有限时间内收敛，更新律需要估计误差 $\tilde\theta=\theta-\hat\theta$ 的信息。然而，由于 $\theta$ 未知，$\tilde\theta$ 无法直接得到。对 (8) 中的滤波回归矩阵 $R_f$ 和滤波末端速度 $\dot x_f$ 做带遗忘因子的积分，可以得到只含可测信号的一个矩阵和一个向量。由 (8)，该向量等于该矩阵乘以 $\theta$。因此，该向量与该矩阵乘以 $\hat\theta$ 之差就是该矩阵乘以 $\tilde\theta$，它携带了 $\tilde\theta$ 的信息。为了在更新律中利用这一差值，引入如下辅助矩阵 $D\in\mathbb{R}^{h\times h}$ 和辅助向量 $T,P\in\mathbb{R}^{h}$：

$$
\begin{aligned}
\dot D &= -\vartheta D + R_f^{\top}R_f, & D(0)&=0,\\
\dot T &= -\vartheta T + R_f^{\top}\frac{x-x_f}{l_1}, & T(0)&=0,\\
P &= T - D\hat\theta, &&
\end{aligned}
\qquad (10)
$$

其中 $h$ 为运动学参数的个数，即 $\theta\in\mathbb{R}^{h}$；$\vartheta$ 为正常数，作为滤波矩阵的遗忘因子，用于平衡鲁棒性与收敛速度。

### 5. 逐句功能与所依据的范例句

字数口径同 A1。

| 句 | 词数 | 功能 | 所依据的范例句或指导 |
|---|---|---|---|
| S1 | 20 | 目的（有限时间收敛）与更新律所需的信息（θ̃） | M09 L03 s1（15 词）"To develop impedance learning, a cost function ... is usually defined."：目的从句 + 所需对象 |
| S2 | 10 | 缺口及其原因：θ 未知，θ̃ 不可得 | M08 L03（14 词）"Because the environment dynamics are unknown, the gradient ... is not available." |
| S3 | 28 | 构造依据（一）：带遗忘因子积分得到只含可测信号的矩阵与向量 | P05 "Note that Q can be calculated from (32) and (43) ..."（26 词）的可测性功能，按作者顺序移到公式前，不用 "Note that" |
| S4 | 10 | 构造依据（二）：由 (8)，向量 = 矩阵 × θ | P05 同一 "Note that ... calculated from (32) and (43)" 句的"由式推出"写法 |
| S5 | 24 | 构造依据（三）：差值 = 矩阵 × θ̃，携带 θ̃ 的信息 | P05 "The combination of (44) and (45) yields ϵ = P(t)W̃ + εa"（25 词）：辅助项与未知误差的关系 |
| S6 | 19 | 目的从句 + 按职责命名的辅助矩阵与向量，冒号引出 (10) | P05 s4（20 词）"To improve the learning performance of the neural weights, the following auxiliary term is introduced to design the learning law:" |
| where | 32 | 给 h 与 ϑ 的身份，ϑ 的取值性质与理由 | P05 "where γ is a forgetting constant."（6 词）；M09：where 从句给身份、取值和理由 |

正文合计 111 词，where 从句 32 词。

**一句理由。** 本段的科学任务是让不可测的估计误差变得可用，与 M15 同位置同功能，因此按其"缺口—按职责命名的辅助项—一个公式—where 从句"组织，并把作者确认的构造依据放在公式之前。

**需联动修改之处。** 后续段落须给出 $T=D\theta$ 与 $P=D\tilde\theta$ 的推导（与本段 S4、S5 的文字一致，不重复论证）；更新律须使用 $P$；若需要更多遗忘因子理由（例如有界性），放到 Remark；Remark 1 中 IE 条件之后若讨论 $D$ 的正定性，应与本段符号一致。

**假设与缺失输入。** "滤波矩阵"所指对象不明确（可能是 $D$，也可能是 (8) 的滤波器），英文保留 "the filtering matrix"，请作者确认；$R_f$ 是否含关节速度、关节速度是否可测，简报只说"估计只需位置信息"，S3 的 "measurable signals" 依据简报第 2 步。Claim: D、T、P 只由可测信号构成，且差值携带 θ̃ | Evidence: 式 (8)–(10)，推导在后段 | Status: supported。

### 6. 本段在 skill 中不清楚或缺失之处

M15 与 M09 规定"辅助项与未知误差的关系在公式之后由公式推出，符号先在公式中出现"，而作者确认的逻辑把构造依据（含 "Dθ"）放在 (10) 之前；skill 规定作者逻辑优先，但没有给出在符号定义之前用文字表达这类关系的范例句，我只能以"该矩阵、该向量"代替符号。M15 把可测性写成公式后的 "Note that" 句、把遗忘因子理由放到 Remark，而 M09 又允许 where 从句给理由；两张卡对"理由放哪里"的界线是"超过一个从句"，但没有说明作者已指定位置时怎样处理。另外，scientific-expression 允许 Method 中用动名词开头（"Using ... in (12), we obtain"），S3 以 "Integrating ..." 作主语，是否属于允许范围，skill 只举了引入公式的例子，没有说明动名词短语作主语的情况。

---

## 自检说明

按要求 18 的顺序自检：逻辑与内容（每条确认步骤按序出现、未加入简报以外的科学内容），包装层次（A1 的对照只放最接近工作的结果，作用用 "proved"），然后是表达（术语表一致、无分号连接论断、无破折号、无省略号、公式已渲染）。要求 17 的"独立审阅"未执行：本次测试只允许读取指定文件，且未获准启动子代理，因此只做了自检。
