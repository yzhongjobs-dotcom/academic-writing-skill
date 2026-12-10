# 测试稿 NB（第6轮，testskill6）

## 0. 共用说明（skill 要求的报告项）

**检测到的轴值：** task=manuscript；paper_type=algorithmic；section=method；language=zh-to-en（另加载 en.md）；journal=generic（IEEE TCYB）。机器人控制为中心主题，因此加载了 robotics-writing-examples.md（共用说明与任务索引，以及 B04、B13 等正文卡）、robotics-method-examples.md（Method 卡 M01 至 M15）和 robotics-main-text.md。

**加载的文件：** nature-writing/SKILL.md、manifest.yaml、static/core/{stance, workflow, output-format}.md、static/fragments/{task/manuscript, paper_type/algorithmic, section/method, language/zh-to-en, language/en, journal/generic}.md、references/method.md；nature-shared/core/{reader-workflow, paper-type-taxonomy, ethics, terminology-ledger, scientific-expression, robotics-writing-examples, robotics-method-examples, robotics-main-text}.md。

**术语表（与稿件一致的规范形式）：**

| 规范术语 | 首次使用定义（稿件中已有） | 来源中的变体 | 决定 |
|---|---|---|---|
| CRBFNN | compensated RBFNN (CRBFNN)，III-C 首段已定义 | "compensated RBFNN (CRBFNN)" 在 (eq:control) 后再次展开 | 本段只用 CRBFNN |
| RBFNN | radial basis function neural network，摘要与引言已定义 | 无 | 直接用 RBFNN |
| adaptive phase compensation | 摘要与贡献 (iii) | "phase compensation"（结论） | 用 adaptive phase compensation |
| pure time delay | (eq:2) 的 where 从句 "ideal input vector with pure time delay" | 无 | 沿用 |
| $\bar{\varphi}^l_d$, $\hat{\theta}_{lp}$, $\theta_{\max}$, $N$, $s_l$, $\xi_l$, $\mu_l$, $S(\bar{\varphi}_d)$, $\hat{\bar{\varphi}}_d$ | 简报给出 | 附录用 $\varphi_{d_p}$，简报用 $\varphi_{dp}$ | 按简报式样不改；差异见第6项 |
| width / center | 实验段 "receptive field width $\xi$" | 无 | 用 width、center |
| K-means | 实验段 "the K-means algorithm" | 无 | 用 K-means，引用 [new_3] |
| adaptive moment-based optimization strategy | III-B 开头（作者已认可） | "adaptive optimization strategy"（摘要、引言） | 用 III-B 开头的全称 |
| first / second moment estimates $m^j_B(t)$, $m^j_S(t)$, $v^j_B(t)$, $v^j_S(t)$ | III-B 后文 | 无 | 沿用 |
| bias correction；decoupled weight decay；impedance-parameter drift | III-B 后文与 (eq:adamw) 的 where 从句 | "weight-decay terms" | 沿用 |
| same time instant | 引言 "at the same time instant" | 无 | 沿用 |

**独立审阅（要求17）：** 本测试中没有另起审阅者，交付前按要求18的顺序（逻辑与内容、概念层次、表达）做了一遍自审，并按 scientific-expression.md 做了词组、句子、上下文检查。

---

## NB1：Section III-C，TEST POSITION NB1（CRBFNN 神经元输入的构造）

### 1. 使用的中文逻辑（每步一行）

1. 为提高非线性逼近能力，所提 CRBFNN 对 RBFNN 隐层每个神经元的每一维输入做基于纯时延的自适应相位补偿。
2. 第 $l$ 个神经元的输入由各维参考信号分别按自己的时延平移得到，即式 (eq:s)：$\bar\varphi^l_d(t) = [\varphi_{d1}(t+\hat\theta_{l1}), \varphi_{d2}(t+\hat\theta_{l2}), \ldots, \varphi_{dp}(t+\hat\theta_{lp})]^T$；其中 $-\theta_{\max} \le \hat\theta_{lp} \le 0$ 是第 $l$ 个神经元第 $p$ 维输入的时延，$\theta_{\max} > 0$，$l = 1, \ldots, N$，$N > 1$ 为神经元个数。
3. 每个神经元用高斯激活函数，式 (eq:si(xrt))：$s_l(\bar\varphi^l_d) = \exp[-(\bar\varphi^l_d - \mu_l)^T(\bar\varphi^l_d - \mu_l)/\xi_l^2]$，$\xi_l$、$\mu_l$ 为宽度和中心；中心用 K-means [new_3] 从上一次迭代的参考轨迹数据中选取 [ref35]。
4. 所有基函数输出组成 $S(\bar\varphi_d) = [s_1(\bar\varphi^1_d), \ldots, s_N(\bar\varphi^N_d)]^T$；控制输入 (eq:control) 中用估计输入 $\hat{\bar\varphi}_d$ 代替 $\bar\varphi_d$。

（时延更新律 (eq:adaptive2) 在附录，不进入本段。）

### 2. 选用的范例、范例逻辑与选择性迁移表

**位置与作用：** 本段位于 III-C 中 CRBFNN 逼近式 (eq:2) 及其 where 从句之后、Theorem 1 之前。前文已给出控制输入 (eq:control) 和带纯时延理想输入的逼近式；本段给出新构造本身，即每个神经元的时延补偿输入、其高斯激活函数和基函数向量，从而定义 (eq:control) 中 $S(\hat{\bar{\varphi}}_d)$ 的计算方式。它是本小节的核心构造段。

**选用范例：** 主范例 M15（robotics-method-examples.md，Jiang et al., TNNLS 33(3), 2022，P05，§III-B "Composite Learning"，PDF p.6，从小节开头到式 (46)）。位置相同：紧接在 RBFNN 逼近式 (43) 及其 where 从句之后。功能相同：用目的从句引入一个以作用命名的新构造，给出公式，用 where 从句只交代新符号的身份，再由它构造下一个量。补充指导：M09（公式前一句给目的或输入，公式后一个 where 从句给每个符号的身份、取值或理由）和 M11（句式表与"省略什么"）。

**范例逻辑（按句，复述，原文见卡片）：**

| 范例位置 | 范例逻辑 |
|---|---|
| s1 至 s2 | 机器人动力学强非线性且实际不可得，因此引入 RBFNN 处理非线性 |
| (43) 与 where | RBFNN 被构造为逼近未知函数，where 从句说明 $S$ 是径向基函数向量、$\hat W$ 是 $W^*$ 的估计 |
| 目的句 + (44) | 以"为改善神经权值的学习性能"为目的，引入以作用命名的辅助项（用于设计学习律），$P$、$Q$ 首次出现在式中 |
| where（44 后） | 只交代新参数 $\gamma$ 的身份（遗忘常数） |
| Remark 4 | 遗忘因子的理由放进 remark |
| "Then" + (45) | 由辅助项构造学习律要用的新误差量 |
| "Note that" 一句 | 用一句说明 $Q$ 可由已知式计算，即构造只用可测信号 |
| (46) | 由式推导新量与权值误差的关系 |

**本文算法逻辑（与范例并列）：** 目的（提高非线性逼近能力）→ 构造（对每个神经元每一维输入做基于纯时延的自适应相位补偿）→ 第 $l$ 个神经元的输入式 (eq:s) 及 where → 由该输入计算的高斯激活 (eq:si(xrt)) 及 where → 中心的选取方式 → 基函数向量 $S$ → 该向量以估计输入的形式进入控制输入 (eq:control)。

**选择性迁移表：**

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| 目的从句开头，再以构造为主语、以动词说明构造做什么（P05 引入辅助项的那一句） | 简报第1步就是"为[目的]，CRBFNN 做[构造]"，与 P05 的目的加构造同构；要求12要求主语是方法、动词说明它做什么 | P05 s1 至 s2（动力学强非线性，因此引入 RBFNN） | 稿件 (eq:control) 和 (eq:2) 已引入 RBFNN 逼近，重复会成为已知内容的复述 |
| 构造按作用命名，符号首次出现在公式中，公式前用一个 "as" 引出（P05 的 (43)、(44) 引出句） | M09、M15 的"What transfers"：新构造在构造句中按作用命名，符号先出现在式中 | Remark 4（解释参数选取理由） | 简报未确认时延上界等的理由；按要求不加未确认内容 |
| 公式后一个 where 从句只给新符号的身份和取值范围（P05 "where γ is a forgetting constant"） | 简报第2、3步给的正是符号身份与范围；M09 规定 where 从句给身份、取值或理由 | "let us define a novel" 的措辞 | "let us"、"novel" 不是本稿件的语体，且 novel 无比较支持 |
| 由前一个量构造下一个量（P05 以 "Then" 开头、以 "as" 引出 (45) 的推进） | 简报第3步的激活函数以第2步的输入为自变量，是同样的构造依赖 | "Note that Q can be calculated" 的可测性说明及 (46) 的推导 | 简报未确认可计算性或误差关系的陈述；这些属于附录的证明 |
| 用一句把构造接到已有式子（P05 以 "Note that" 开头、指向 (32) 和 (43) 的一句式回接） | 简报第4步要把基函数向量接回 (eq:control)，一句足够 | P05 的科学内容（复合学习、遗忘因子、PPE） | 范例科学内容不迁移 |

**一句理由：** 本段是 III-C 唯一缺失的核心构造，M15 在相同位置以"目的、按作用命名的构造、公式、where 从句、下一个量"的顺序引入新构造，正对应简报四步。

**须随之修改的其他位置（仅报告）：** (eq:s) 左侧不带 hat 却用 $\hat\theta_{lp}$ 构造，与 (eq:control)、附录 (eq:7) 和 (eq:adaptive2) 中的 $\hat{\bar\varphi}_d$、$\hat{\bar\varphi}_d^l$ 及 (eq:2) 中的 $\bar\varphi^*_d$ 的记号关系需要作者统一（见第6项）；实验段的 K-means 中心说明（"based on input data generated from the reference trajectory"）未提"上一次迭代"，如作者确认简报说法，实验段可能需要相应表述。

**原文及其翻译：** 原文已在测试稿中删去，本段整段新写，故不加粗。

### 3. 英文正文（放入 LaTeX）

```latex
To improve the nonlinear approximation capability, the proposed CRBFNN applies adaptive phase compensation based on pure time delay to each input dimension of every neuron in the hidden layer of the RBFNN. The input of the $l$th neuron is obtained by shifting each dimension of the reference signal by its own time delay as
\begin{equation}
	\label{eq:s}
	\bar{\varphi}^l_d(t)=\left[\varphi_{d1}(t+\hat{\theta}_{l1}),\varphi_{d2}(t+\hat{\theta}_{l2}),\ldots,\varphi_{dp}(t+\hat{\theta}_{lp})\right]^T
\end{equation}
where $-\theta_{\max}\leq\hat{\theta}_{lp}\leq0$ is the time delay of the $p$th input dimension of the $l$th neuron, $\theta_{\max}>0$, $l=1,\ldots,N$, and $N>1$ is the number of neurons.
Each neuron uses the Gaussian activation function
\begin{equation}
	\label{eq:si(xrt)}
	s_l(\bar{\varphi}^l_d)=\exp\left[-\frac{(\bar{\varphi}^l_d-\mu_l)^T(\bar{\varphi}^l_d-\mu_l)}{\xi_l^2}\right]
\end{equation}
where $\xi_l$ and $\mu_l$ are the width and center of the $l$th neuron, respectively. The centers $\mu_l$ are selected by K-means \cite{new_3} from the reference trajectory data of the previous iteration \cite{ref35}. The outputs of all basis functions form the vector $S(\bar{\varphi}_d)=[s_1(\bar{\varphi}^1_d),\ldots,s_N(\bar{\varphi}^N_d)]^T$. In the control input (\ref{eq:control}), $\bar{\varphi}_d$ is replaced by the estimated input $\hat{\bar{\varphi}}_d$.
```

渲染后的阅读版：

To improve the nonlinear approximation capability, the proposed CRBFNN applies adaptive phase compensation based on pure time delay to each input dimension of every neuron in the hidden layer of the RBFNN. The input of the $l$th neuron is obtained by shifting each dimension of the reference signal by its own time delay as

$$\bar{\varphi}^l_d(t)=\left[\varphi_{d1}(t+\hat{\theta}_{l1}),\varphi_{d2}(t+\hat{\theta}_{l2}),\ldots,\varphi_{dp}(t+\hat{\theta}_{lp})\right]^T \qquad \text{(eq:s)}$$

where $-\theta_{\max}\leq\hat{\theta}_{lp}\leq0$ is the time delay of the $p$th input dimension of the $l$th neuron, $\theta_{\max}>0$, $l=1,\ldots,N$, and $N>1$ is the number of neurons. Each neuron uses the Gaussian activation function

$$s_l(\bar{\varphi}^l_d)=\exp\left[-\frac{(\bar{\varphi}^l_d-\mu_l)^T(\bar{\varphi}^l_d-\mu_l)}{\xi_l^2}\right] \qquad \text{(eq:si(xrt))}$$

where $\xi_l$ and $\mu_l$ are the width and center of the $l$th neuron, respectively. The centers $\mu_l$ are selected by K-means [new_3] from the reference trajectory data of the previous iteration [ref35]. The outputs of all basis functions form the vector $S(\bar{\varphi}_d)=[s_1(\bar{\varphi}^1_d),\ldots,s_N(\bar{\varphi}^N_d)]^T$. In the control input (eq:control), $\bar{\varphi}_d$ is replaced by the estimated input $\hat{\bar{\varphi}}_d$.

### 4. 完整中文翻译

为提高非线性逼近能力，所提 CRBFNN 对 RBFNN 隐层中每个神经元的每一维输入施加基于纯时延的自适应相位补偿。第 $l$ 个神经元的输入由参考信号的每一维分别按其自身的时延平移得到，即

$$\bar{\varphi}^l_d(t)=\left[\varphi_{d1}(t+\hat{\theta}_{l1}),\varphi_{d2}(t+\hat{\theta}_{l2}),\ldots,\varphi_{dp}(t+\hat{\theta}_{lp})\right]^T \qquad \text{(eq:s)}$$

其中 $-\theta_{\max}\leq\hat{\theta}_{lp}\leq0$ 是第 $l$ 个神经元第 $p$ 维输入的时延，$\theta_{\max}>0$，$l=1,\ldots,N$，$N>1$ 为神经元个数。每个神经元采用高斯激活函数

$$s_l(\bar{\varphi}^l_d)=\exp\left[-\frac{(\bar{\varphi}^l_d-\mu_l)^T(\bar{\varphi}^l_d-\mu_l)}{\xi_l^2}\right] \qquad \text{(eq:si(xrt))}$$

其中 $\xi_l$ 和 $\mu_l$ 分别为第 $l$ 个神经元的宽度和中心。中心 $\mu_l$ 由 K-means [new_3] 从上一次迭代的参考轨迹数据中选取 [ref35]。所有基函数的输出构成向量 $S(\bar{\varphi}_d)=[s_1(\bar{\varphi}^1_d),\ldots,s_N(\bar{\varphi}^N_d)]^T$。在控制输入 (eq:control) 中，用估计输入 $\hat{\bar{\varphi}}_d$ 代替 $\bar{\varphi}_d$。

### 5. 逐句功能、所依据的范例句或卡片指导、词数

计数规则：行内公式记为1词，引用号不计，独立公式不计。

| 句 | 功能 | 依据的范例句或卡片指导 | 词数 |
|---|---|---|---|
| s1 | 目的与核心构造（简报第1步）：以 CRBFNN 为主语，"applies [compensation] to each input dimension of every neuron" 说明构造做什么 | M15 中 P05 的目的句（目的从句，再写以作用命名的构造）；要求12（主语为方法，动词说明其作用） | 32 |
| s2 公式引出 | 第 $l$ 个神经元输入的构造方式，引出 (eq:s)（简报第2步前半） | M15 中 P05 的 (43) 引出句（被动构造动词加 "as" 引出公式）；M09 公式前一句给构造 | 22 |
| s2 where | 新符号 $\hat\theta_{lp}$、$\theta_{\max}$、$l$、$N$ 的身份与范围（简报第2步后半） | M15 中 P05 (44) 后的 where 从句（只给新参数身份）；M09 一个 where 从句给身份与取值 | 24 |
| s3 公式引出 | 由上一式的输入构造激活函数，引出 (eq:si(xrt))（简报第3步前半） | M15 中 P05 以 "Then" 开头、以 "as" 引出 (45) 的句子（由前一个量构造下一个量） | 7 |
| s3 where | 宽度与中心的身份 | M15 中 P05 (43) 后的 where 从句（where 从句中用 "and" 并列 $S$ 与 $\hat W$ 两个符号的身份） | 14 |
| s4 | 中心的选取方式及来源引用（简报第3步后半） | M09 中 L03 的设计选择句（参数如何确定，附引用）；要求10（一个事实一句，引用贴在所属对象） | 17 |
| s5 | 基函数向量 $S$ 的组成（简报第4步前半） | M15 中 P05 (43) where 从句对 $S$ 的命名（"a vector of the radial basis function"）；M09（多部分组成的整体在构造句中命名） | 10 |
| s6 | 把构造接回控制输入，估计输入代替 $\bar\varphi_d$（简报第4步后半） | M15 中 P05 "Note that Q can be calculated from (32) and (43)" 的一句回接已有式子；M13 s4（算法输出取自新构造） | 13 |
| 合计 | | | 139 |

---

## NB2：Section III-B，TEST POSITION NB2（AdamW 策略开头段之后的概述段）

### 1. 使用的中文逻辑（每步一行）

1. 该策略用矩估计、偏差修正和解耦权重衰减，在动态环境下迭代调整阻抗参数。
2. 第 $j$ 次迭代中，一阶矩 $m^j_B(t)$、$m^j_S(t)$ 以指数衰减累积过去各次迭代中同一时刻的梯度，给出平滑的更新方向。
3. 二阶矩 $v^j_B(t)$、$v^j_S(t)$ 以同样方式累积梯度的平方，给出在每个时刻对更新做归一化的缩放因子。
4. 偏差修正用于校正零初始化带来的偏差。
5. 解耦权重衰减用于防止参数漂移。

### 2. 选用的范例、范例逻辑与选择性迁移表

**位置与作用：** 本段位于 III-B 开头三句（作者已认可的 M04 实现，止于 "inspired by AdamW [25]."）之后、梯度项 (eq:gradient_following_terms) 之前。开头段已给出固定学习率的问题和所用策略；本段在公式之前概述该策略由哪些部分组成、各部分对更新起什么作用，后面各式依次给出梯度项、一阶矩、二阶矩、偏差修正、矩归一化项和更新律。

**选用范例：** 没有卡片在相同位置具有完全相同的功能。最接近的是 B04（robotics-writing-examples.md，P01，§II.A "EMG-Based Variable Stiffness Estimation" 首段全段，PDF p.2）：它是方法小节在首个公式之前的概述段，每句换一个主语，依次说明模块目的、先求的量、所用信号的用途、输出的去向。功能相同（公式前概述一个模块的组成与各部分作用），位置相近（小节首个公式之前），但 B04 是一条前后相接的估计链，本段是一个策略的并列组成部分，且本段之前已有开头段。按 robotics-method-examples.md 用法第3条，先确定简报逻辑，再用 B04 的段落推进与句法、M11 句式表和 scientific-expression.md 的指导来写，不从多张卡片拼句。

**范例逻辑（按句，复述，原文见卡片）：**

| 范例句位 | 主语与谓语 | 逻辑 |
|---|---|---|
| s1 | 模块 → is developed to enable | 模块的目的及其所处阶段（示教中） |
| s2 | 人体端点刚度 → is estimated first | 实现目的须先得到的量 |
| s3 | EMG 信号 → are used to monitor | 所用信号的作用及其服务的估计 |
| s4 | 估计的刚度曲线 → is transferred [to the robot] as gains | 输出量最终进入控制器的方式 |

**本文算法逻辑（与范例并列）：** 策略整体用三种机制迭代调整阻抗参数 → 一阶矩：累积方式与作用（平滑的更新方向） → 二阶矩：累积方式与作用（每个时刻的归一化缩放因子） → 偏差修正：所校正的偏差 → 解耦权重衰减：所防止的漂移。顺序与后续公式的计算顺序一致（M14：按算法依赖排序）。

**选择性迁移表：**

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| 首句以模块为主语、动词加目的不定式、末尾加适用条件（B04 s1 的 "is developed to [purpose] during demonstrations" 结构） | 简报第1步是"策略用[三种机制]在动态环境下迭代调整阻抗参数"，与 B04 s1 的"模块、目的、条件"同构 | B04 s1 的 "enable" 和 "proper" | language/en.md 与 algorithmic.md 将 enable 列为营销动词；proper 无信息 |
| 每句换一个具体主语，依次为策略、一阶矩、二阶矩、偏差修正、权重衰减（B04 的"四种主语、连续对象链"） | B04 卡片的可迁移实现：各句可变换主语，主语为当前被说明的量；本段每步正好对应一个量 | B04 s2 的 "To do so" 和 "first"，s4 的 "Subsequently" | 本段各部分是并列组成，不是时间上的先后步骤，顺序已由后续公式承担 |
| 每个量的句子写"它对什么做什么、产生什么作用"（B04 s3 "are used to monitor [quantity] for [purpose]"） | 简报第2、3步都给出"累积什么、给出什么"，需要动作与作用落在同一句 | B04 把估计输出"作为增益"传给控制器的参数映射 | 本段不涉及输出到控制器的映射，更新律已在后面 (eq:adamw) 给出 |
| 普通主动句与被动句并用（B04 的语态变化） | robotics-main-text.md：不规定语态比例，按当前主张选主语 | 在本段写出公式或参数解释 | M11"省略什么"第1条：where 从句已给出的参数作用不在正文复述；本段只给简报确认的作用 |

**一句理由：** 开头段只给了动机和策略名称，本段在公式之前说明该策略三种机制各自对阻抗更新的作用，使后续六个式子有清楚的阅读顺序。

**须随之修改的其他位置（仅报告）：** 本段第4句与后文 "are initialized at zero, which introduces bias in the early iterations" 内容重叠，第5句与 (eq:adamw) where 从句 "introduced to suppress impedance-parameter drift" 重叠；按 workflow 第9步的删除检查，作者可考虑是否保留后文的这两处说明（见第6项）。

**原文及其翻译：** 原文已在测试稿中删去，本段整段新写，故不加粗。

### 3. 英文正文（放入 LaTeX）

```latex
The adaptive moment-based optimization strategy uses moment estimates, bias correction, and decoupled weight decay to iteratively adjust the impedance parameters in dynamic environments. In the $j$th iteration, the first moment estimates $m^{j}_B(t)$ and $m^{j}_S(t)$ accumulate the gradients at the same time instant over past iterations with exponential decay and thus provide a smooth update direction. The second moment estimates $v^{j}_B(t)$ and $v^{j}_S(t)$ accumulate the squared gradients in the same way and provide a scaling factor that normalizes the update at each time instant. Bias correction compensates for the bias introduced by the zero initialization of the moment estimates. Decoupled weight decay is used to prevent impedance-parameter drift.
```

渲染后的阅读版：

The adaptive moment-based optimization strategy uses moment estimates, bias correction, and decoupled weight decay to iteratively adjust the impedance parameters in dynamic environments. In the $j$th iteration, the first moment estimates $m^{j}_B(t)$ and $m^{j}_S(t)$ accumulate the gradients at the same time instant over past iterations with exponential decay and thus provide a smooth update direction. The second moment estimates $v^{j}_B(t)$ and $v^{j}_S(t)$ accumulate the squared gradients in the same way and provide a scaling factor that normalizes the update at each time instant. Bias correction compensates for the bias introduced by the zero initialization of the moment estimates. Decoupled weight decay is used to prevent impedance-parameter drift.

### 4. 完整中文翻译

自适应矩优化策略利用矩估计、偏差修正和解耦权重衰减，在动态环境下迭代调整阻抗参数。在第 $j$ 次迭代中，一阶矩估计 $m^{j}_B(t)$ 和 $m^{j}_S(t)$ 以指数衰减的方式累积过去各次迭代中同一时刻的梯度，从而给出平滑的更新方向。二阶矩估计 $v^{j}_B(t)$ 和 $v^{j}_S(t)$ 以同样的方式累积梯度的平方，给出在每个时刻对更新进行归一化的缩放因子。偏差修正用于补偿矩估计零初始化所带来的偏差。解耦权重衰减用于防止阻抗参数漂移。

### 5. 逐句功能、所依据的范例句或卡片指导、词数

计数规则同上（行内公式记为1词）。

| 句 | 功能 | 依据的范例句或卡片指导 | 词数 |
|---|---|---|---|
| s1 | 策略总述：三种机制与其共同目的、适用条件（简报第1步） | B04 s1（模块为主语，目的不定式，句末条件）；要求12（主语为方法，动词说明其作用） | 23 |
| s2 | 一阶矩：在迭代域的累积方式与作用（简报第2步） | B04 s3（具体量为主语，动作对象与所服务的作用在同一句）；scientific-expression.md（显式科学主语与有限动词；"thus" 只用于确有的推出关系） | 32 |
| s3 | 二阶矩：同样方式累积平方梯度，给出逐时刻归一化的缩放因子（简报第3步） | B04 s3 同一推进（换主语承接下一个量）；"in the same way" 回指 s2 的累积方式，避免重复条件 | 28 |
| s4 | 偏差修正的作用（简报第4步） | B04 s4（后续处理环节为主语，说明它作用于前面得到的量）；scientific-expression.md（直接命名对象 "the moment estimates"） | 15 |
| s5 | 解耦权重衰减的作用（简报第5步） | B04 卡片的可迁移实现（每句换为当前被说明的量作主语）；M11 句式表"理由"一栏的被动用途句 | 9 |
| 合计 | | | 107 |

---

## 6. skill 中不清楚或缺失之处，以及简报与稿件的不一致（仅报告）

**skill 方面：** (a) robotics-method-examples.md 用法第3条要求"草稿每句对应一张卡的一个主句"，但没有说明草稿步数多于范例句数时怎么办（NB1 有两个公式和两个 where 从句，M15 只有一个公式加 where；NB2 有五步，B04 只有四句），我把多出的句子改为依据卡片指导，这是否合规不明确。(b) 没有卡片覆盖"已认可的小节开头之后、首个公式之前，概述一个借用优化器各并列组成部分作用"的段落；B04 是前后相接的估计链，B13 是章节路线图，都只是部分匹配；而 M11"省略什么"第1条（where 从句已说明的参数作用不在正文复述）与这种概述段本身存在张力，skill 未说明简报已确认时如何取舍。(c) 要求16要求给出"范例原文"，但本次交付须遵守版权引用限制，我只给了卡片位置和逐句逻辑复述，skill 可考虑明确允许以卡片定位代替原文。(d) 要求17的"独立审阅"在单代理测试中如何执行未说明，我以自审代替。(e) skill 未规定未编号的整体向量（如 $S$）应写成行内式还是不带编号的独立公式，也未规定序数写法（"$l$th"），我按稿件已有的 "$j$th" 和行内式处理。(f) references/method.md 以计算机视觉流水线为例（Overview、Section 3.1 等），对控制论文作用有限，路由中仍把它列为 method 的按需参考。

**简报与稿件的不一致：** (1) 记号：简报 (eq:s) 用估计时延 $\hat\theta_{lp}$ 构造的输入记为不带 hat 的 $\bar\varphi^l_d$，而简报第4步又说在 (eq:control) 中用"估计输入" $\hat{\bar\varphi}_d$ 代替 $\bar\varphi_d$；稿件 (eq:2) 的理想输入记为 $\bar\varphi^*_d$，附录 (eq:adaptive2) 写 $s_l(\hat{\bar\varphi}_d^l)$ 和 $\varphi_{d_p}(t+\hat\theta_{lp})$。按 (eq:s)，$\bar\varphi^l_d$ 本身已是估计量，三者关系（理想、估计、不带标记）需要作者统一。(2) 简报 (eq:s) 中 $p$ 既是一般维度下标（"第 $p$ 维"）又是最后一维的编号，且输入维数未定义（$\varphi_d=[q_r,\dot q_r,\ddot q_r]^T$ 对应 $3n$ 维）。(3) 简报说中心取自"上一次迭代的参考轨迹数据"，而实验段只说中心由参考轨迹生成的输入数据经 K-means 确定，未提迭代；CRBFNN 本身是时域自适应控制器，Theorem 1 也不涉及迭代。(4) 简报第5步"防止参数漂移"与稿件 (eq:adamw) where 从句的 "suppress impedance-parameter drift" 强度不同；且仿真设 $\delta=0$，权重衰减的作用未在所报告的实验中检验（要求2：未经检验的主张应删去）。我按简报用了 "prevent"，请作者决定。(5) NB2 第4、5句与 III-B 后文的零初始化说明和 (eq:adamw) where 从句重复，见上。(6) Theorem 1 引用的 (eq:adaptive1)、(eq:adaptive2) 只在附录出现，正文读者在定理中首次遇到这两个编号；此点不影响本段，仅报告。
