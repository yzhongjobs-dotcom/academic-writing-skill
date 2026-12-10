# 测试稿 B（第 6 轮）：贡献 (i) 与 III-A 条件集到阻抗学习律

轴判定：task = manuscript；paper_type = algorithmic；section = intro（B1 贡献项）+ method（B2）；language = zh-to-en；journal = generic（IEEE TCYB）。
加载：nature-writing 的 always_load、上述五个 fragment 及 en.md；机器人共享层 robotics-introduction-examples.md（贡献部分：P17 I08、P05／Fuzzy 列项、E24–E26）、robotics-contribution-examples.md（K04、K09）、robotics-writing-examples.md（共用说明、作者要求 1–18、A07 末尾的已认可实现）、robotics-method-examples.md（M09、M11、M13、M14、M15）、robotics-main-text.md。

术语表（沿用稿件已有写法，不新造）：

| 规范写法 | 首次定义位置 | 本次处理 |
|---|---|---|
| ILC-informed fast-AGP | 引言第 4 段已给全称 | B1 直接用缩写 |
| time--iteration memory | 引言第 4 段、III-A 开头 | B1、B2 同一概念名 |
| forward sample block | 简报；附录已使用 | B2 首次引入，名称与附录一致 |
| sliding window $X_{t-1}$／$X_t$，长度 $T$ | 维护段、附录、实验设置 | B2 定义 $X_{t-1}$ 与 $T$ |
| $\Lambda_s$、遗忘因子 $\lambda$ | 维护段、附录、实验设置均使用 | B2 给通用定义，覆盖 $\Lambda_{t-1}$ 与 $\Lambda_t$ |
| inducing set $r$ | 维护段、Algorithm 1、附录使用 | B2 定义 |
| $\widetilde X_t$、$\ell$ | 附录复杂度使用 | B2 由 eq:cond_set 定义 |
| SOGP | 表格与 III-A 末使用 “SOGP”“IL-SOGP” | B1 写出全称并给缩写 |
| ILC in [18] | `\cite{ref19}`（参考文献表第 18 条） | B1 引用 |
| [5]、[6] | `\cite{ILSOGP2024,CAA}` | B1 引用 |

---

## B1 贡献 (i)

### 1. 采用的中文逻辑（每行一步）

1. [5]、[6] 把 SOGP 与 ILC 结合使用，SOGP 按核空间中的新颖度保留数据（对照工作的原理）。
2. 本文开发 ILC-informed fast-AGP，从时间–迭代记忆中预测阻抗参数，供 [18] 的 ILC 使用（本文设计及其功能）。
3. 效果（实验支持的强度）：ILC 用更少的迭代达到期望性能。

### 2. 范例、范例逻辑与选择性迁移表

主范例：K04（C01，Kronander and Billard, RA-L 2016, §I）。该项贡献需要点名最接近的工作 [5]、[6]，contribution 卡的使用说明规定这类条目走 K04。辅以 K04 下记录的同一论文已认可写法（用 “is developed to predict”、概念名 “time–iteration memory”，效果单独成短句 “This allows X to ...”）和 K09 的长度说明。

范例原文：

> In this work, we aim to combine the advantages of impedance control and a passive control system without dependency on time. In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy in directions that are irrelevant to the task. As we shall see, this allows to easily tune the mechanical impedance while ensuring passivity.

范例逻辑：s1 说明目标，把两种优势结合起来；s2 用 “In contrast to [x] which are based on” 只写出最接近工作的原理，主句给出本文结构及其原理；s3 用 “this allows ...” 单独写效果，并跟上保证。

本文逻辑与范例逐步对应：最接近工作的原理（按新颖度保留数据）对应 s2 的对比从句；本文设计及其为 [18] 的 ILC 提供的功能对应 s2 的主句；更少迭代对应 s3 的效果句。

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| s2 的 “In contrast to ... which ...” 对比从句，从句里只放 SOGP 的原理 | K04 的定义特征：读者只看两种原理的差别，不读到价值判断 | s1 的目标句 “we aim to combine ...” | 编号贡献列表里前文已有引导句，引言第 4 段也已交代动机；再写目标句会超出单条长度 |
| “used with ILC” 这个限定留在对比对象一侧 | K04 明确要求说明对方所处设定的限定语留在对方一侧 | C01 主句的 “we propose ... which is based on ...”，即在本文一侧再写一个平行的 which 从句 | K04 规定本文设计用 “is developed to + 功能”；作者否决过本文设计作现在时主语，也否决过构造步骤式写法 |
| 本文设计作主句主语，功能放在 “is developed to predict” 不定式中，概念名 “time–iteration memory” 放在介词宾语里 | K04 已认可写法：写功能和概念，不写构造步骤 | “As we shall see,” | 列表条目不预告正文；K04 迁移说明把效果改写为独立短句 |
| s3 的 “this allows X to ...” 单独成短句 | K04 及作者已认可写法；作者否决过 such that 和分词式效果句 | “while ensuring passivity” 一类保证 | 简报只确认了实验支持的效果，没有证明；按 K09，效果动词要与证据强度相符 |
| 两句共 45–60 词 | K09：带 K04 对比的条目为两句，约 45–60 词 | 与 (ii)(iii) 统一句式 “Different from / Unlike” | 作者要求 13 保留其他条目不动；K09 允许带 K04 对比的条目比其他条目长 |

### 3. 英文（直接放入 LaTeX）

```latex
\item In contrast to the sparse online Gaussian process (SOGP) used with ILC in \cite{ILSOGP2024,CAA}, which retains samples according to their novelty in the kernel space, an ILC-informed fast-AGP is developed to predict the impedance parameters for the ILC in \cite{ref19} from a time--iteration memory. This allows the ILC to reach the desired performance in fewer iterations.
```

（编译后为 “... used with ILC in [5], [6], which ... for the ILC in [18] from a time–iteration memory. ...”）

### 4. 中文翻译

[5]、[6] 中与 ILC 结合使用的稀疏在线高斯过程（SOGP）按样本在核空间中的新颖度保留样本；与之不同，本文开发了一种 ILC-informed fast-AGP，用于从时间–迭代记忆中为 [18] 的 ILC 预测阻抗参数。这使 ILC 能以更少的迭代次数达到期望性能。

### 5. 逐句功能、所循卡片句与词数

| 句 | 功能 | 所循卡片句或指导 | 词数 |
|---|---|---|---|
| s1 | 对比从句给出最接近工作 [5]、[6] 的原理（按核空间新颖度保留样本）；主句给出本文设计及其为 [18] 的 ILC 提供的功能（从时间–迭代记忆中预测阻抗参数），对应中文逻辑第 1、2 步 | C01 s2 “In contrast to [12] and [13] which are based on redistribution of kinetic energy ..., we propose a control structure ...”；K04 已认可写法 “is developed to predict”，用概念名代替构造步骤 | 42 |
| s2 | 效果，强度与实验证据相符（迭代更少），对应中文逻辑第 3 步 | C01 s3 “this allows to easily tune ...”，按 K04 写成 “This allows X to”；K04 已认可的独立短效果句 | 12 |
| 合计 | | K09：带 K04 对比的条目约 45–60 词 | 54 |

论断与证据对照：Claim：ILC 以更少迭代达到期望性能 | Evidence：第 IV 节仿真（Table：fast-AGP 7 次迭代达到代价阈值，SOGP 10 次；与 [18] 的收敛对比）及实验 | Status：supported（实验，已按此强度措辞）。

理由：K04 是本条唯一同位置、同功能的范例，作者对本文的否决记录也已规定概念层写法和效果句写法。
需要联动的位置：无须改其他条目；如作者采用 “SOGP” 缩写，第 III-A 节末的 “IL-SOGP \cite{CAA}” 与表格中的 “SOGP” 已与之相容。

---

## B2 III-A：从条件集到阻抗学习律

### 1. 采用的中文逻辑（每行一步）

1. fast-AGP 的预测是以条件集为条件的后验均值，所以把 ILC 递推嵌入 GP 预测，就是构造这个条件集。
2. ILC 沿迭代学习，所以上一轮迭代的前向样本块构成迭代维；滑动窗口保留本轮最新的样本，构成时间维，阻抗通过它在相似状态之间共享。两者合起来就是时间–迭代记忆。
3. 以时间–迭代记忆为条件的后验均值给出阻抗预测，ILC 从这个预测出发更新阻抗（学习律）。

本文算法逻辑（来自简报的算法事实，即正文要写到的计算层次）：预测在时刻 $t$ 的样本产生之前进行，使用更新前的窗口 $X_{t-1}$（长度 $T$）；条件集为 $X_{t-1}$ 与上一轮从同一时刻起的 $\ell+1$ 个样本（前向样本块）的并集；窗口样本从旧到新排列，遗忘权重为 $\Lambda_s=\mathrm{diag}(\lambda^{n_s-1},\ldots,1)$，前向块权重为正对角矩阵 $W_t$；fast-AGP 在诱导点集 $r$ 上计算带权后验均值；两个通道 $y\in\{\mathcal B_d,\mathcal S_d\}$ 的后验均值替换 (12) 中的上一轮阻抗，得到学习律。前向块只参与预测，不进入持久窗口和诱导点集（这一事实由 skill 决定不写进正文，见下表）。

### 2. 范例、范例逻辑与选择性迁移表

主范例：M13（R13，Jin et al., T-RO 2023, §IV-A，式 (34)–(40)），即用设计的数据集改写学习器的预测，与本位置功能相同。辅以 M14（学习小节按算法依赖排序：数据 → 预测 → 更新律 → 维护）、M09（式前一句给目的或输入，式后一个 where 从句给身份；T02 “where νp−1(t) is the regression vector containing the signals recorded during the previous trial.”），以及 M13 下记录的本位置作者已认可写法（一个构造句，推导引导句 “Using the posterior means in the ILC law in (12), we obtain the impedance learning law as follows:”）。

范例原文（M13 所引改写数据集的段落，式子从略为编号）：

> The estimation of the true ADS can be set as ẋ = μ(x) = [μ1(x), . . . , μdx(x)]ᵀ, which can be used as the original ADS. However, we cannot ensure that the learned original ADS will have a desired equilibrium point. This issue can be solved by introducing a determined input–output pair (0, 0) into the demonstration set, and we denote the novel demonstration set as D̄. We can then rewrite (36) as (38) and compute the novel mean function of the posterior as (39) where (40). We can then formulate the original ADS as ẋ = o(x) = [μ′1(x), . . . , μ′dx(x)]ᵀ. We will show that the original ADS has the desired equilibrium point, i.e., o(0) = 0.

范例逻辑：先有原模型的输出，"However" 句指出它的局限；接着把设计的样本加入数据集并给新集合命名；(38) 写出加入样本后的联合分布，(39) 用与 (37) 相同的形式写新的后验均值，(40) 用原有块和新增样本定义各个新项；最后由新后验构成算法输出，并宣布、证明新集合带来的性质。

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| 数学组织：先命名设计的数据集并写成方程，再在该集合上重写预测，接着定义每个新项，最后从新预测取出算法输出 | M13 “What transfers” 第 1 行；与简报三步顺序一致 | “However, we cannot ensure ...” 局限句与 “This issue can be solved by introducing” | III-A 开头已给出理由（沿时间累积）；作者否决过用该句式开头（M03） |
| 预测写成 fast-AGP 实际的稀疏带权计算形式（$K_{rr}$、$K_{r\widetilde X_t}$、$\widetilde\Lambda_t$），读者能把前向块和权重一路追到预测式里 | 作者要求 4 与 M13：不能停在抽象的条件期望 | 标准 GPR 联合分布 (36)/(38) 和原数据上的基础后验 (37) | 本文学习器不是标准 GPR；作者要求直接写 fast-AGP 在本文中怎么用，不写“原本怎样再扩展” |
| 新项给独立符号（$\widetilde\Lambda_t$、$\widetilde{\boldsymbol y}_t$），在一个 where 块里由已有量定义 | M13：R13 用 k′、K′，便于 Algorithm 1 和附录引用 | Proposition 6 及其证明 | 本文理论在附录（稳定性与复杂度），不在此处 |
| 一个构造句：目的从句，再把预测条件于概念名，概念由两部分构成；下标交给方程 | M13 已认可替换写法；M09 “What several parts form together is named in the construction sentence before the equation” | 把第 1 步写成独立的“后验均值由条件集决定，所以……”句，再给两部分各配一个维度标签句 | 作者在本位置否决过这种四句写法（“not high-level”）；第 1 步由目的从句和动词 “conditions ... on” 承载 |
| 由新后验得到算法输出：后验均值作为阻抗预测，再进入 (12) 的 ILC 律 | R13 s4 “We can then formulate the original ADS as”；作者认可的引导句 | “The ILC then starts each impedance update from this prediction.” | 作者否决过（措辞和逻辑别扭）；学习律方程本身体现“从预测出发” |
| 持久模型的维护放在后文（M14 的最后一步） | M14；维护段已是作者原文 | 说明前向块不进入窗口和诱导点集的句子 | M13 表：“A sentence saying in which steps the added data are not used” 不迁移，由维护段和 Algorithm 1 体现 |
| 来自上一轮的数据在 where 从句中只说明来源 | M09 | 解释为何取前向块、为何加权的说明句 | M11 省略项 1、2；理由超过一个从句时放 remark，简报未要求 remark |

### 3. 英文（直接放入 LaTeX，接在 (13) 的 where 从句之后、维护段 “After each impedance update” 之前）

```latex
To embed the ILC recursion into the GP prediction, fast-AGP conditions its posterior mean on a time--iteration memory. The time--iteration memory is formed by the forward sample block of the previous iteration, which carries the ILC recursion along iterations, and the sliding window of the latest samples in the current iteration, through which the impedance is shared among similar states along time:
\begin{equation}
	\widetilde X_t = X_{t-1} \cup \big\{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\big\}
	\label{eq:cond_set}
\end{equation}
where $X_{t-1}$ is the sliding window of length $T$ before the update at time $t$, and $\ell$ is the forward range of the samples taken from the $(j-1)$th iteration. For a window $X_s$ with $n_s=|X_s|$ samples ordered from oldest to newest, the forgetting weights are $\Lambda_s=\operatorname{diag}(\lambda^{n_s-1},\ldots,1)$, where $0<\lambda\le 1$ is the forgetting factor. Given the inducing set $r$, the posterior mean of fast-AGP conditioned on $\widetilde X_t$ is computed as
\begin{equation}
	\hat y(t)=\sigma_n^{-2}k_{r*}^T\left(K_{rr}+\sigma_n^{-2}K_{r\widetilde X_t}\widetilde\Lambda_tK_{\widetilde X_tr}\right)^{-1}K_{r\widetilde X_t}\widetilde\Lambda_t\widetilde{\boldsymbol y}_t
	\label{eq:post_mean}
\end{equation}
where $K_{ab}$ is the kernel matrix between the inputs in $a$ and $b$, $k_{r*}=K_{r\mathcal Z(t)}$, $\widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t)$ with a positive diagonal matrix $W_t$ weighting the forward sample block, and $\widetilde{\boldsymbol y}_t$ stacks the labels of $y$ in $\widetilde X_t$. For $y=\mathcal B_d$ and $y=\mathcal S_d$, the posterior mean in (\ref{eq:post_mean}) gives the impedance predictions $\hat{\mathcal B}_d(t)$ and $\hat{\mathcal S}_d(t)$, respectively. Using these impedance predictions in the ILC law in (\ref{eq:tradion_ilc}), we obtain the impedance learning law as follows:
\begin{equation}
	\left\{
	\begin{aligned}
		\mathcal B_d^j(t) &= \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)\big(\dot\nu^j(t)-\dot\nu_d(t)\big)^T\\[1mm]
		\mathcal S_d^j(t) &= \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)\big(\dot\nu^j(t)-\dot\nu_d(t)\big)^T
	\end{aligned}
	\right.
	\label{eq:gp}
\end{equation}
```

（(\ref{eq:tradion_ilc}) 编译为 (12)；三式依次编号为 (14)、(15)、(16)。学习律的数学内容与简报给定式完全相同，只按 (12) 和 (\ref{eq:adamw}) 的大括号 aligned 版式排版。）

### 4. 中文翻译

为把 ILC 递推嵌入 GP 预测，fast-AGP 将其后验均值条件于一个时间–迭代记忆。时间–迭代记忆由两部分构成：上一轮迭代的前向样本块，它沿迭代方向承载 ILC 递推；本轮迭代中由最新样本组成的滑动窗口，阻抗通过它沿时间方向在相似状态之间共享：

$$\widetilde X_t = X_{t-1} \cup \big\{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\big\} \qquad (14)$$

其中 $X_{t-1}$ 是时刻 $t$ 更新之前、长度为 $T$ 的滑动窗口，$\ell$ 是取自第 $j-1$ 轮迭代的样本的前向范围。对于含 $n_s=|X_s|$ 个样本、按从旧到新排列的窗口 $X_s$，遗忘权重为 $\Lambda_s=\mathrm{diag}(\lambda^{n_s-1},\ldots,1)$，其中 $0<\lambda\le 1$ 为遗忘因子。给定诱导点集 $r$，fast-AGP 以 $\widetilde X_t$ 为条件的后验均值按下式计算：

$$\hat y(t)=\sigma_n^{-2}k_{r*}^T\left(K_{rr}+\sigma_n^{-2}K_{r\widetilde X_t}\widetilde\Lambda_tK_{\widetilde X_tr}\right)^{-1}K_{r\widetilde X_t}\widetilde\Lambda_t\widetilde{\boldsymbol y}_t \qquad (15)$$

其中 $K_{ab}$ 为 $a$ 与 $b$ 中输入之间的核矩阵，$k_{r*}=K_{r\mathcal Z(t)}$，$\widetilde\Lambda_t=\mathrm{diag}(\Lambda_{t-1},W_t)$，正对角矩阵 $W_t$ 为前向样本块的权重，$\widetilde{\boldsymbol y}_t$ 由 $\widetilde X_t$ 中 $y$ 的标签堆叠而成。对 $y=\mathcal B_d$ 和 $y=\mathcal S_d$，(15) 中的后验均值分别给出阻抗预测 $\hat{\mathcal B}_d(t)$ 和 $\hat{\mathcal S}_d(t)$。将这些阻抗预测代入 (12) 的 ILC 律，得到如下阻抗学习律：

$$\begin{cases}\mathcal B_d^j(t) = \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)\big(\dot\nu^j(t)-\dot\nu_d(t)\big)^T\\ \mathcal S_d^j(t) = \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)\big(\dot\nu^j(t)-\dot\nu_d(t)\big)^T\end{cases} \qquad (16)$$

### 5. 逐句功能、所循卡片句与词数

（行内公式按一个词计。）

| 句 | 功能 | 所循卡片句或指导 | 词数 |
|---|---|---|---|
| s1 “To embed ... fast-AGP conditions its posterior mean on a time–iteration memory.” | 中文逻辑第 1 步：嵌入 ILC 递推，就是决定后验均值以什么为条件。由目的从句和动词 “conditions ... on” 承载，不单独解释 GP 基础 | M13 已认可替换写法 “One construction sentence: a purpose clause, then the prediction conditioned on the concept”；M15 “To improve the learning performance of the neural weights, the following auxiliary term is introduced ...”；作者要求 12（方法作主语，动词说明它做什么） | 18 |
| s2 “The time–iteration memory is formed by ...:” | 中文逻辑第 2 步：前向样本块（沿迭代承载 ILC 递推）与本轮最新样本的滑动窗口（阻抗沿时间在相似状态间共享）合成该记忆；引出方程 | R13 s3 后半 “and we denote the novel demonstration set as D̄”（给新集合命名）；M09 “What several parts form together is named in the construction sentence before the equation” | 44 |
| (14) eq:cond_set | 新增样本进入条件集的位置；下标由方程承载 | R13 (38) “We can then rewrite (36) as” 的功能：写出新增样本进入哪里 | — |
| s3 where 从句 | 给出 $X_{t-1}$、$T$、$\ell$ 的身份；上一轮数据只说明来源 | M09 T02 “where νp−1(t) is the regression vector containing the signals recorded during the previous trial.” | 29 |
| s4 “For a window $X_s$ ... forgetting factor.” | 在使用它的预测式之前定义遗忘权重；通用定义同时供维护段的 $\Lambda_t$ 和附录的 $\lambda^{n_t-i}$ 使用 | M15 “where γ is a forgetting constant”（只写新参数的身份）；M14（每个量在使用它的方程之前定义） | 23 |
| s5 “Given the inducing set $r$, the posterior mean ... is computed as” | 引出以记忆为条件、按 fast-AGP 计算形式写的后验均值 | R13 “and compute the novel mean function of the posterior as” (39)；M11 “Given a demonstration set D, we present ...” | 16 |
| (15) eq:post_mean | 前向块及其权重如何进入预测，即所用学习器的稀疏带权形式 | R13 (39)；作者要求 4（把核心构造写到计算它的公式） | — |
| s6 where 块 | 用已有量定义新项 $\widetilde\Lambda_t$、$\widetilde{\boldsymbol y}_t$，以及 $K_{ab}$、$k_{r*}$、$W_t$ | R13 (40) “where” 块（新项由原有块和新增样本写出） | 35 |
| s7 “For $y=\mathcal B_d$ and $y=\mathcal S_d$, ... gives the impedance predictions ...” | 中文逻辑第 3 步前半：以记忆为条件的后验均值给出阻抗预测 | R13 s4 “We can then formulate the original ADS as ẋ = o(x) = [μ′1(x), ..., μ′dx(x)]ᵀ”（由新后验得到输出） | 16 |
| s8 “Using these impedance predictions in the ILC law in (12), we obtain the impedance learning law as follows:” | 中文逻辑第 3 步后半：ILC 从预测出发更新阻抗，得到学习律 | M13 已认可引导句 “Using the posterior means in the ILC law in (12), we obtain the impedance learning law as follows:”；L03 “Substituting (11) and (18) to (10), we obtain the learning law” | 18 |
| (16) eq:gp | 学习律，按简报原式，不作改动 | M14（更新律在预测之后，维护在其后） | — |
| 合计（不含方程） | | | 199 |

理由：M13 是唯一与本位置同功能的范例（用设计的数据集改写学习器预测），作者对本位置的否决与认可记录又规定了构造句的写法和推导引导句。
需要联动的位置：(1) 维护段和 Algorithm 1 已用 $X_t$、$\Lambda_t$、$r$，现已在此定义，不必改；(2) 附录复杂度中的 $\widetilde X_t$、$\ell$、“forward sample block” 已在此定义，一致；(3) 新增编号式 (15) 后，eq:gp 编号由 (15) 变为 (16)，文中均用 `\ref`，自动更新；(4) 简报未给 $L$ 的定义，见下节。

---

## 6. skill 中不清楚或缺失之处，以及简报与稿件的不一致（仅报告）

B1：K04 给出的模式完整，作者否决记录也很具体，基本没有歧义。不清楚的一点是：K04 要求对比从句只放对方原理，但没有说可否保留稿件引言里的程度词 “mainly”（“its data selection is based mainly on novelty”）。简报没有 “mainly”，我按简报写，没有加。另外，SOGP 缩写在引言里没有定义，表格和 III-A 末却直接使用 “SOGP”“IL-SOGP”，所以我在 B1 补了全称并给出缩写；skill 没有说贡献项是否适合首次定义缩写。

B2：skill 与简报之间有张力。简报的第 1 步（后验均值由条件集决定，因此嵌入即构造条件集）和第 2 步（两部分各自构成迭代维和时间维）几乎就是 M13 所记、作者在本位置以 “not high-level” 否决的四句草稿内容，而任务又要求每个确认步骤按序出现。我按卡片 “a step is carried by what it says, not by a sentence of its own” 处理：第 1 步由目的从句和动词 “conditions ... on” 承载；第 2 步用一个构造句承载，两部分各带一个作用从句（“carries the ILC recursion along iterations”“through which the impedance is shared among similar states along time”），没有单独写维度标签句。即便如此，这两个作用从句仍接近 M13 否决表中 “each part gets a dimension label” 的情形，skill 没有说明作者重新确认的逻辑与过去否决记录冲突时以哪一方为准。还有两处 skill 缺失：(a) M13 只示范一个数据集，本文的条件集由两个权重不同的部分组成，组合权重 $\widetilde\Lambda_t$ 的写法需要我自行推定；(b) 简报给的是任意带权集合 $S$ 上的通用后验式，skill 没有说应先写通用式再代入，还是直接写在 $\widetilde X_t$ 上。我选后者，以符合 “直接写本文怎么用”。

简报与稿件的不一致：(1) 维护段 “removed if $|r|>L$” 和 Algorithm 1 用到 $L$，但测试位置之前没有定义（附录写 $|r|=m\le L$，实验写 “maximum size of the inducing set is limited to $L=15$”，第 IV-B 节又写 “fixed inducing-set size $L=10$”）；简报未给 $L$，我没有添加。(2) M04 卡片中作者已认可的 III-B 开头引用 “the update in (15)”，说明作者原稿的 eq:gp 是 (15)，即原稿没有单独编号的后验均值式；按作者要求 4 和 M13 写出计算式后，eq:gp 变为 (16)。稿件用 `\ref`，没有实际冲突。(3) 简报说窗口 “长度为 $T$”，附录写 $|X_t|\le T$（迭代初期窗口未满），两者相容，正文用 “of length $T$”。(4) 简报中 $y\in\{\mathcal B_d,\mathcal S_d\}$ 是矩阵通道，附录按标量阻抗预测计算，正文沿用 (13) 的通道写法，没有展开到逐元素。(5) 简报把学习律写成逗号分隔的两式，稿件 (12) 与 (\ref{eq:adamw}) 用大括号 aligned 版式；我只改了排版，没有改式子内容。
