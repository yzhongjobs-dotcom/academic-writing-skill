# 测试稿 B（第 5 轮）：贡献 (i) 与 III-A 条件集到学习律

检测到的轴：task = manuscript；paper_type = algorithmic；section = intro（B1 贡献项）+ method（B2）；language = zh-to-en；journal = generic（IEEE TCYB）。机器人为中心：B1 按 robotics-introduction-examples.md 的贡献路径读 E24–E26、P17 I08、robotics-contribution-examples.md（K04）及 robotics-writing-examples.md 作者要求 6–8；B2 读 robotics-main-text.md、robotics-writing-examples.md 的共用说明与作者要求、robotics-method-examples.md（M13、M14、M05、M09、M11）。

术语表（锁定，沿用稿件已有写法）：

| 规范写法 | 首次出现/定义 | 本稿处理 |
|---|---|---|
| ILC | Introduction 已定义 | 直接用 ILC；"the ILC in [18]" 指 \cite{ref19} 的方法 |
| fast-AGP / ILC-informed fast-AGP | Introduction 已展开 | 贡献项用 "the proposed ILC-informed fast-AGP"，方法中用 fast-AGP |
| sparse online Gaussian process | Introduction 第 3 段（未缩写） | 贡献项沿用全称，不引入 SOGP（SOGP 只出现在实验表中） |
| time--iteration memory | Introduction、III-A 开头、结论 | 概念名不变；B2 中指 $\widetilde X_t$ |
| sliding window $X_t$ / $X_{t-1}$ | 维护段用 $X_t$ | B2 定义 $X_{t-1}$（更新前）并给出 $\Lambda_s$，维护段的 $\Lambda_t$ 由此得到定义 |
| forward sample block，forward range $\ell$ | 附录已用 | B2 首次定义 |
| inducing set $r$，kernel matrix $K_{ab}$ | 维护段、附录直接使用 | B2 首次定义 |
| impedance label，robot state $\mathcal Z(t)$ | (13) 及其前后 | 沿用 |
| impedance learning law（eq:gp） | III-B、附录引用 | 沿用 "impedance learning law" |
| $\hat{\mathcal B}_d(t)$，$\hat{\mathcal S}_d(t)$ | III-B 的 eq:adamw 已用 | B2 定义为后验均值，统一写作 $\hat y(t)$ |

---

## B1 贡献 (i)

### 1. 使用的中文逻辑

1. [5]、[6] 中与 ILC 结合的稀疏在线高斯过程按核空间中的新颖度保留数据。
2. 本文的 ILC-informed fast-AGP 从时间–迭代记忆中预测阻抗参数，供 [18] 的 ILC 使用。
3. 效果（实验支持的强度）：ILC 用更少的迭代达到期望性能。

### 2. 范例、范例逻辑与选择性迁移

所选范例：K04（C01，Kronander and Billard, RA-L 2016, §I）为主卡，因为本条要点名最接近工作 [5]、[6]；K09 的长度规定与 K01/E25 的列表层级作为辅助；K04 中同一论文被否决的三条草稿及 A07 末尾的层级表作为本条的约束。范例原文见 robotics-contribution-examples.md 的 K04，这里按句位给出逻辑：

- C01 s1（21 词）：目标句，说明要联合两种优点。
- C01 s2（41 词）：对比从句只承载最接近工作 [12]、[13] 的原理（沿运动方向重新分配动能）；主句是本文设计（一个控制结构），并用第二个 which 从句给出本文原理（选择性耗散与任务无关方向的能量）。
- C01 s3（15 词）：单独一句短句给作用（易于调节机械阻抗）并附保证（保持无源性）。
- 逻辑：最接近工作的原理 → 本文设计及其原理 → 作用。读者不需任何评价词即可看出差别。

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| "In contrast to ... which ..." 对比从句只放 [5]、[6] 的原理（按核空间新颖度保留数据），"combined with ILC" 作为限定留在对方一侧 | K04 的定义性特征；对应中文第 1 步 | C01 s1 的目标句 | 简报未确认目标步骤；本条位于列表引导句之后，目标已由 Introduction 交代 |
| 本文设计 "the proposed ILC-informed fast-AGP" 作主句主语，功能（为 [18] 的 ILC 预测阻抗参数）作主句谓语，概念名 time--iteration memory 作来源 | K04 "design as subject, function as main verb phrase"；作者要求 6、7（贡献给概念名与原理级对比）；对应中文第 2 步 | C01 s2 的 "we propose ... which is based on ..." 第一人称及与对方并列的 which 从句 | 列表中 (ii)、(iii) 都以设计作主语（"the proposed optimization strategy ... leverages"，"the developed controller integrates"）；K04 明确本文功能写成主谓语而非并列 which 从句 |
| 作用单独成短句 "This allows X to ..." | K04 及被否决草稿表（"Starting each update from this memory ..."、"such that fewer learning iterations are required" 被判冗长或不自然）；对应中文第 3 步 | "As we shall see" | 路标语，作者要求 3 与 scientific-expression 均要求省略 |
| 两句、约 50 词 | K09：带 K04 对比的条目 45–60 词，可长于列表其他条目 | "while ensuring passivity" 类保证 | 简报给的是实验支持的效果，没有证明；作者要求 8 规定效果强度随证据 |
| 原理对原理，不加评价词 | 作者要求 2：只写先前工作的原理，不夸大其缺陷 | 构造步骤（前向样本块、遗忘加权、[26] 来源） | K04 被否决草稿 1；作者要求 7：贡献层只给概念名与原理对比，构造留给 Method |

### 3. 英文正文（LaTeX）

```latex
\item In contrast to the sparse online Gaussian process combined with ILC in \cite{ILSOGP2024,CAA}, which retains data according to their novelty in the kernel space, the proposed ILC-informed fast-AGP predicts the impedance parameters for the ILC in \cite{ref19} from a time--iteration memory. This allows the ILC to reach the desired performance in fewer iterations.
```

排版后：

(i) In contrast to the sparse online Gaussian process combined with ILC in [5], [6], which retains data according to their novelty in the kernel space, the proposed ILC-informed fast-AGP predicts the impedance parameters for the ILC in [18] from a time–iteration memory. This allows the ILC to reach the desired performance in fewer iterations.

### 4. 中文翻译

(i) 与 [5]、[6] 中与 ILC 结合、按核空间中的新颖度保留数据的稀疏在线高斯过程不同，所提出的 ILC-informed fast-AGP 从时间–迭代记忆中为 [18] 的 ILC 预测阻抗参数。这使 ILC 能够用更少的迭代达到期望性能。

### 5. 逐句功能与对应范例句（词数：行内公式、引用各计 1 词）

| 句 | 功能 | 本句词数 | 对应主卡句 | 卡句词数 |
|---|---|---|---|---|
| s1 | 原理对原理：对比从句只含 [5]、[6] 的数据保留原理；主句给本文设计、它为 [18] 的 ILC 提供什么（阻抗参数预测）以及从何而来（时间–迭代记忆） | 41 | K04 C01 s2 | 41 |
| s2 | 作用：ILC 以更少迭代达到期望性能（实验强度，用 allows） | 12 | K04 C01 s3 | 15 |

全条 53 词，处于 K09 规定的 45–60 词区间。

### 6. 不清楚之处与简报/稿件差异（只报告）

skill 方面：K04 说对比从句"只含最接近工作的原理"，但没有说明当 Introduction 正文已用 "based mainly on novelty" 描述同一原理时，贡献项是否须保留 "mainly"；我按简报写作不带 "mainly"，作者若要与 Introduction 字面一致可加回。K09 规定条目长度，但没有说明效果句缺少显式比较对象（"fewer iterations" 相对谁）时是否要补；我按简报不补，比较对象由实验（Table 中 fast-AGP 7 次、SSGP/SVGP 9 次、SOGP 10 次达到阈值，以及与 [18] 的对比）承担。作者要求 16 要求列出"范例原文"，本稿按卡号与句位指向 skill 文件并给出逻辑，未整段转录。简报与稿件：简报的 [5]、[6]、[18] 与 bibliography 顺序一致（ILSOGP2024、CAA、ref19）；Introduction 称 [5]、[6] 的数据选择 "based mainly on novelty"，简报为"按新颖度保留"，两者强度略有差别；列表其余两项未用蓝色修订标记，本条若为修订新增，需按稿件惯例加 \textcolor{blue}。须同步检查的位置：无公式或编号改动；摘要（"recency-weighted and phase-consistent memory"）与结论（"serves as a time–iteration memory"）按作者要求 7 处于不同层级，概念名一致，不需改动。

Claim-evidence map：Claim: ILC 用更少迭代达到期望性能 | Evidence: 稀疏 GP 方法比较表（达到代价阈值 1.5 的首次迭代）及与 [18] 的仿真/实验对比 | Status: supported（实验强度，未写成保证）。

---

## B2 III-A：从条件集到阻抗学习律

位置与作用：位于 (13) 的 GP 模型及其 where 从句之后、"After each impedance update" 维护段之前。按 M14 的算法依赖顺序，本段承担"预测所用的数据 → 由这些数据计算的预测 → 使用预测的更新律"三步，后面的维护段承担持久模型的维护。

### 1. 使用的中文逻辑

1. fast-AGP 的预测是以条件集为条件的后验均值，所以把 ILC 递推嵌入 GP 预测，就是构造这个条件集。
2. ILC 沿迭代学习，所以上一轮迭代的样本块构成迭代维；fast-AGP 的滑动窗口保留本轮最新的样本，构成时间维，阻抗通过它在相似状态之间共享；两者合起来就是时间–迭代记忆。
3. 以时间–迭代记忆为条件的后验均值给出阻抗预测，ILC 从这个预测出发更新阻抗（学习律）。

本文算法逻辑（写入正文的层次）：条件集 $\widetilde X_t$（式 eq:cond_set，含更新前窗口 $X_{t-1}$ 与前向样本块）→ 加权稀疏后验均值（新式 eq:post_mean，写出权重 $\widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t)$ 与 $\Lambda_s$）→ 前向样本块只用于预测 → 把 (12) 中的上一轮阻抗换成后验均值得到学习律（式 eq:gp）→（已有）维护段。

### 2. 范例、范例逻辑与选择性迁移

所选范例：主卡 M13（R13，Jin et al., T-RO 2023, §IV-A，用设计的数据集改写学习器的预测），配合 M14（T02、P05，学习小节按算法依赖排序）、M05（C01 §III-C，由洞见引出新构造）、M09（L03、T02，公式前一句、公式后一个 where 从句）、M11 中 L03 的推导句（"Substituting ..., we obtain the learning law"）。范例原文见 robotics-method-examples.md 对应卡片；逻辑如下：

- R13（M13）：先给基础模型及其后验；s1 说明原模型的输出；s2 "However" 给出该输出的局限；s3 把确定的样本加入数据集并给新集合命名；随后把联合分布改写到新集合上 (38)，按与原后验相同的形式计算新的后验均值 (39)，在一个 where 块 (40) 中用原有块与新增样本定义每个新项；s4 用新后验构成算法输出；s5 与 Proposition 6 给出新集合带来的性质。
- C01（M05）：s1–s3 说明原有限制何时才必要；s4–s6 给出洞见（耗散能量是未利用的裕度）；s7 "This fact can be exploited by augmenting ..." 把构造作为利用洞见的手段，并用其能力描述它；s8 说明构造使什么成为可能；s9 最后给概念名。
- M14：模型 → 预测所用数据 → 由数据算出的预测 → 用预测的更新律 → 持久模型的维护；每个量在使用它的公式之前定义。
- M09/M11：公式前一句给目的或输入，公式后一个 where 从句给符号的身份（上一轮数据只说明来源）；推导句以 "Substituting/Replacing ..., we obtain the learning law" 引出最终律。

| 模仿 | 理由 | 不模仿 | 理由 |
|---|---|---|---|
| M13 的数学组织：设计的数据集命名并写成公式 (eq:cond_set) → 在该集合上写出预测 (eq:post_mean) → 一个 where 块定义新项 → 算法输出取自新预测 (eq:gp) | 作者要求 4：核心构造要写到计算它的公式与统计量，不停在抽象条件期望 | R13 先写基础 GPR 联合分布与后验、再"改写" | 作者要求"直接写 fast-AGP 在本文中怎么用，不写它原本怎样、我们怎样扩展"；且本文学习器是加权稀疏形式，M13 表明标准 GPR 后验不迁移 |
| 预测写成实际使用的加权稀疏计算形式，并给出权重如何进入（$\widetilde\Lambda_t$、$\Lambda_s$、$W_t$） | M13 表格："written in the computational form of the learner the paper actually uses"；维护段的 $\Lambda_t$、$r$、$K_{ab}$ 未定义，需在此定义 | R13 s3 "This issue can be solved by introducing" | M13 明确不迁移；本段之前的小节开头已陈述问题（沿时间累积），此处不再提"问题" |
| C01 s7 的洞见到构造：s1 给事实（预测即条件后验均值），s2 "can be embedded ... by constructing" | 作者要求 12：句子以方法/概念作主语、动词说明它做什么；对应中文第 1 步 | C01 s1–s3 讲原限制的来历 | 会变成"它原本怎样、我们怎样扩展"，作者禁止 |
| 构造按其实现的概念命名（time–iteration memory），时间与迭代下标进入公式 | M03 作者批注："a sample set or memory is named by the concept it realizes, and its time and iteration indices go to the equation" | C01 s9 给借用名称及其来源 | 时间–迭代记忆是本文概念，无外部来源；[26] 已在小节开头交代 |
| 公式前一句点明两部分共同构成什么，where 从句只说明上一轮样本的来源 | M09 | R13 s5 与 Proposition 6 的性质声明 | 简报未确认任何性质；学习律的稳定性已在附录分析，正文已有一句指向附录 |
| 推导句 "Replacing ..., we obtain the impedance learning law" | M11 中 L03 的推导句；简报事实"由 (12) 把上一轮阻抗换成后验均值得到" | 遗忘因子、前向范围、$W_t$ 取值的理由 | 简报未确认理由；M13 不迁移"在开头已说明目的后再用文字重复选数据的理由" |
| L03 M09 s3 的"only ... are updated"限制句式，用于说明前向样本块只用于预测 | 附录复杂度区分 $|\widetilde X_t|\le T+\ell+1$ 与 $|X_t|\le T$，维护段只把新样本加入 $X_t$，后文使用此区分（M11 第 5 条的例外） | 先验均值设置 | 作者要求 4：工程设置放在实验设置中（稿件实验部分已写） |

### 3. 英文正文（LaTeX）

```latex
The prediction of fast-AGP is the posterior mean conditioned on a set of weighted samples. Therefore, the ILC recursion can be embedded into the GP prediction by constructing this conditioning set. Since the ILC learns along iterations, a forward sample block from the previous iteration forms the iteration dimension of this set. The sliding window of fast-AGP retains the latest samples of the current iteration and forms the time dimension, through which the learned impedance is shared among similar robot states. Together, the sliding window and the forward sample block form the time--iteration memory
\begin{equation}
	\widetilde X_t = X_{t-1} \cup \big\{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\big\}
	\label{eq:cond_set}
\end{equation}
where $X_{t-1}$ is the sliding window of length $T$ before the sample at time $t$ is incorporated, $\mathcal Z^{j-1}(t+i)$ and $y^{j-1}(t+i)$ are the robot state and the impedance label at time $t+i$ in the $(j-1)$th iteration, and $\ell$ is the forward range.

The posterior mean conditioned on the time--iteration memory gives the impedance prediction
\begin{equation}
	\hat y(t)=\sigma_n^{-2}k_{r*}^T\big(K_{rr}+\sigma_n^{-2}K_{r\widetilde X_t}\widetilde\Lambda_tK_{\widetilde X_tr}\big)^{-1}K_{r\widetilde X_t}\widetilde\Lambda_t\widetilde{\boldsymbol y}_t
	\label{eq:post_mean}
\end{equation}
where $\hat y(t)$ denotes $\hat{\mathcal B}_d(t)$ or $\hat{\mathcal S}_d(t)$, $r$ is the inducing set, $K_{ab}$ is the kernel matrix between the inputs in $a$ and $b$, $k_{r*}=K_{r\mathcal Z(t)}$, $\widetilde{\boldsymbol y}_t$ stacks the impedance labels in $\widetilde X_t$, and $\widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t)$ is the weight matrix of $\widetilde X_t$. A sliding window $X_s$ with $n_s=|X_s|$ samples ordered from the oldest to the latest is weighted by $\Lambda_s=\operatorname{diag}(\lambda^{n_s-1},\ldots,1)$ with the forgetting factor $0<\lambda\le1$, and the forward sample block is weighted by a positive diagonal matrix $W_t$. The forward sample block is used only in this prediction and enters neither the sliding window nor the inducing set. The ILC then starts each impedance update from this prediction. Replacing $\mathcal B_d^{j-1}(t)$ and $\mathcal S_d^{j-1}(t)$ in (\ref{eq:tradion_ilc}) with $\hat{\mathcal B}_d(t)$ and $\hat{\mathcal S}_d(t)$, we obtain the impedance learning law
\begin{equation}
	\left\{
	\begin{aligned}
		\mathcal B_d^j(t) &= \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T\\
		\mathcal S_d^j(t) &= \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T
	\end{aligned}
	\right.
	\label{eq:gp}
\end{equation}
```

排版后（式号按 (13) 为 GP 模型推算）：

The prediction of fast-AGP is the posterior mean conditioned on a set of weighted samples. Therefore, the ILC recursion can be embedded into the GP prediction by constructing this conditioning set. Since the ILC learns along iterations, a forward sample block from the previous iteration forms the iteration dimension of this set. The sliding window of fast-AGP retains the latest samples of the current iteration and forms the time dimension, through which the learned impedance is shared among similar robot states. Together, the sliding window and the forward sample block form the time–iteration memory

$$\widetilde X_t = X_{t-1} \cup \big\{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\big\} \qquad (14)$$

where $X_{t-1}$ is the sliding window of length $T$ before the sample at time $t$ is incorporated, $\mathcal Z^{j-1}(t+i)$ and $y^{j-1}(t+i)$ are the robot state and the impedance label at time $t+i$ in the $(j-1)$th iteration, and $\ell$ is the forward range.

The posterior mean conditioned on the time–iteration memory gives the impedance prediction

$$\hat y(t)=\sigma_n^{-2}k_{r*}^T\big(K_{rr}+\sigma_n^{-2}K_{r\widetilde X_t}\widetilde\Lambda_tK_{\widetilde X_tr}\big)^{-1}K_{r\widetilde X_t}\widetilde\Lambda_t\widetilde{\boldsymbol y}_t \qquad (15)$$

where $\hat y(t)$ denotes $\hat{\mathcal B}_d(t)$ or $\hat{\mathcal S}_d(t)$, $r$ is the inducing set, $K_{ab}$ is the kernel matrix between the inputs in $a$ and $b$, $k_{r*}=K_{r\mathcal Z(t)}$, $\widetilde{\boldsymbol y}_t$ stacks the impedance labels in $\widetilde X_t$, and $\widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t)$ is the weight matrix of $\widetilde X_t$. A sliding window $X_s$ with $n_s=|X_s|$ samples ordered from the oldest to the latest is weighted by $\Lambda_s=\operatorname{diag}(\lambda^{n_s-1},\ldots,1)$ with the forgetting factor $0<\lambda\le1$, and the forward sample block is weighted by a positive diagonal matrix $W_t$. The forward sample block is used only in this prediction and enters neither the sliding window nor the inducing set. The ILC then starts each impedance update from this prediction. Replacing $\mathcal B_d^{j-1}(t)$ and $\mathcal S_d^{j-1}(t)$ in (12) with $\hat{\mathcal B}_d(t)$ and $\hat{\mathcal S}_d(t)$, we obtain the impedance learning law

$$\left\{\begin{aligned}\mathcal B_d^j(t) &= \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T\\ \mathcal S_d^j(t) &= \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T\end{aligned}\right. \qquad (16)$$

### 4. 中文翻译

fast-AGP 的预测是以一组加权样本为条件的后验均值。因此，通过构造这个条件集，就可以把 ILC 递推嵌入 GP 预测。由于 ILC 沿迭代学习，来自上一轮迭代的前向样本块构成该集合的迭代维。fast-AGP 的滑动窗口保留本轮迭代最新的样本并构成时间维，学得的阻抗通过它在相似的机器人状态之间共享。滑动窗口与前向样本块共同构成时间–迭代记忆

$$\widetilde X_t = X_{t-1} \cup \big\{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\big\} \qquad (14)$$

其中 $X_{t-1}$ 是时刻 $t$ 的样本加入之前、长度为 $T$ 的滑动窗口，$\mathcal Z^{j-1}(t+i)$ 和 $y^{j-1}(t+i)$ 是第 $j-1$ 次迭代中时刻 $t+i$ 的机器人状态和阻抗标签，$\ell$ 为前向范围。

以时间–迭代记忆为条件的后验均值给出阻抗预测

$$\hat y(t)=\sigma_n^{-2}k_{r*}^T\big(K_{rr}+\sigma_n^{-2}K_{r\widetilde X_t}\widetilde\Lambda_tK_{\widetilde X_tr}\big)^{-1}K_{r\widetilde X_t}\widetilde\Lambda_t\widetilde{\boldsymbol y}_t \qquad (15)$$

其中 $\hat y(t)$ 表示 $\hat{\mathcal B}_d(t)$ 或 $\hat{\mathcal S}_d(t)$，$r$ 为诱导点集，$K_{ab}$ 为 $a$ 与 $b$ 中输入之间的核矩阵，$k_{r*}=K_{r\mathcal Z(t)}$，$\widetilde{\boldsymbol y}_t$ 由 $\widetilde X_t$ 中的阻抗标签堆叠而成，$\widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t)$ 为 $\widetilde X_t$ 的权重矩阵。含有 $n_s=|X_s|$ 个按从旧到新排列的样本的滑动窗口 $X_s$ 以 $\Lambda_s=\operatorname{diag}(\lambda^{n_s-1},\ldots,1)$ 加权，其中 $0<\lambda\le1$ 为遗忘因子；前向样本块以正对角矩阵 $W_t$ 加权。前向样本块只用于这一预测，既不进入滑动窗口，也不进入诱导点集。随后，ILC 从这一预测出发进行每次阻抗更新。将 (12) 中的 $\mathcal B_d^{j-1}(t)$ 和 $\mathcal S_d^{j-1}(t)$ 替换为 $\hat{\mathcal B}_d(t)$ 和 $\hat{\mathcal S}_d(t)$，得到阻抗学习律

$$\left\{\begin{aligned}\mathcal B_d^j(t) &= \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T\\ \mathcal S_d^j(t) &= \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T\end{aligned}\right. \qquad (16)$$

### 5. 逐句功能与对应范例句（词数：行内公式、引用、式号各计 1 词）

| 句 | 功能（对应中文逻辑） | 本句词数 | 对应主卡句 | 卡句词数 |
|---|---|---|---|---|
| s1 | 事实：fast-AGP 的预测是条件后验均值（第 1 步前半） | 15 | M13 R13 s1（原模型输出是什么） | 28 |
| s2 | 洞见到构造：嵌入 ILC 递推即构造条件集（第 1 步后半） | 16 | M05 C01 s7（"This fact can be exploited by augmenting ..."） | 27 |
| s3 | 迭代维：ILC 沿迭代学习 → 上一轮前向样本块（第 2 步） | 21 | M13 R13 s3（加入数据集的样本），因果从句辅以 M08 L03 s1 | 26 |
| s4 | 时间维：滑动窗口保留本轮最新样本，阻抗在相似状态间共享（第 2 步） | 29 | M05 C01 s8（构造部件使什么成为可能） | 25 |
| s5 | 命名：两者共同构成时间–迭代记忆，引出式 (14)（第 2 步结论） | 13 | M09 / M05 C01 s9（部件之后给概念名，并按 M09 放在公式前） | 23 |
| s6 | (14) 后 where 从句：$X_{t-1}$ 的身份（预测在当前样本加入前）、上一轮样本只说明来源、$\ell$ | 41 | M09 T02 where 从句 | 14 |
| s7 | 以记忆为条件的后验均值给出阻抗预测，引出式 (15)（第 3 步前半） | 12 | M13 R13 "and compute the novel mean function of the posterior as" | 10 |
| s8 | (15) 后 where 从句：$\hat y$、$r$、$K_{ab}$、$k_{r*}$、$\widetilde{\boldsymbol y}_t$、$\widetilde\Lambda_t$ | 39 | M09 L03 where 从句（与 M13 的 where 块 (40) 同一功能） | 10 |
| s9 | 权重：窗口的遗忘加权 $\Lambda_s$ 与前向样本块的 $W_t$（同时定义维护段的 $\Lambda_t$） | 36 | M09 L03 where 从句（值与身份） | 10 |
| s10 | 范围限定：前向样本块只用于预测，不进入窗口与诱导点集（衔接维护段） | 20 | M09 L03 s3（"only ... are updated"） | 29 |
| s11 | ILC 从预测出发更新（第 3 步后半，高层句） | 10 | M13 R13 s4（用新后验构成算法输出） | 18 |
| s12 | 推导：把 (12) 的上一轮阻抗换成后验均值，得到学习律 (16) | 16 | M11 L03 "Substituting (11) and (18) to (10), we obtain the learning law" | 11 |

两处 where 从句明显长于卡句，原因是本段一次定义了维护段与附录要用的全部符号（$r$、$K_{ab}$、$\Lambda_s$），这些符号在稿件其他位置均无定义。

### 6. 不清楚之处与简报/稿件差异（只报告）

skill 方面：M03 记录作者否决过 "Since the GP prediction is determined by its conditioning set, the ILC recursion can be embedded by organizing this set ..." 作为小节开头；本次简报第 1 步确认的正是这一逻辑，只是位置改在 (13) 之后。skill 没有说明这条否决是只针对开头位置，还是也针对该句的包装；我按简报写入并改用 M05 的"事实 → can be embedded ... by constructing"句式，作者可据此判断。M13 的组织是"先写基础后验、再改写到新集合"，而简报要求"不写原本怎样、我们怎样扩展"，skill 未说明两者冲突时是否可以跳过基础后验；我直接在 $\widetilde X_t$ 上写后验。M11 第 5 条把集合截断等实现性质移出正文，"除非后文用到"；前向样本块只用于预测这一点由附录复杂度与维护段间接使用，我据此保留一句，但 skill 对"间接使用"是否算"用到"未作界定。作者要求 16 要求范例原文，本稿给卡号和句位，未整段转录。skill 没有规定修订颜色标记，本稿未加 \begingroup\color{blue}，若按稿件惯例需外加。

简报与稿件：(1) 实验部分写明 "The prior mean of fast-AGP is set to the initial impedance parameters"，而 (13) 与简报给出的后验均值均为零均值；按作者要求 4 先验均值属实验设置，但读者对照 (15) 时会看到不一致，可能需要在实验设置中说明标签先减去先验均值。(2) $W_t$ 只确认为正对角矩阵，稿件实验部分没有给出 $W_t$ 与前向范围 $\ell$ 的取值（只给了 $T=3$、$\lambda=0.999$、$L$），复现需要补充。(3) Algorithm 1 的输入列出 $T$、$L$、$S_{\mathrm{th,tot}}$，未列 $\ell$、$\lambda$、$W_t$。(4) 小节开头说沿时间共享会使更新逐时刻累积，而第 2 步保留时间维共享；简报未确认时间–迭代记忆怎样避免这种累积（例如遗忘加权或 $W_t$ 的作用），正文没有添加，审稿人可能追问。(5) 符号重叠：$W_t$ 与输出权 $W_x$、$W_f$ 及 CRBFNN 附录中的 $W^*$、$\tilde W$；遗忘权 $\Lambda_s$ 与核长度尺度 $\Lambda'$；简报中通用集合 $S$ 与 $\mathbf S$、$\mathcal S_d$、$S_{\mathrm{tot}}$ 冲突，因此正文没有使用 $S$，直接写在 $\widetilde X_t$ 上。(6) 新增式 eq:post_mean 使 eq:gp 由 (15) 变为 (16)（skill 中 M04 认可稿引用的 "(15)" 对应旧编号）；稿件全部用 \ref 引用，编号自动更新，无需手改。须同步检查的位置：维护段的 $\Lambda_t$、$r$、$K_{X_tr}$ 现已在本段定义，不需改；附录复杂度中的 $|\widetilde X_t|\le T+\ell+1$ 与 "windowed statistics on $\widetilde X_t$" 和本段一致；附录稳定性分析中 "the impedance labels in the sliding window and the forward sample block" 与本段一致；附录中的 $R_a$ 使用 $n_t$，与本段 $n_s$ 的定义一致。

Claim-evidence map：Claim: 嵌入 ILC 递推等价于构造条件集 | Evidence: 后验均值的定义 (15) | Status: supported（构造性陈述）。Claim: 阻抗在相似状态间经滑动窗口共享 | Evidence: 核函数加权的后验均值 | Status: supported（机制陈述，未声称效果）。

一句理由：本段按 M14 的依赖顺序把简报三步写到计算预测的公式层次，并定义维护段与附录所需而稿件中缺失的符号。

To redirect me：指出哪一句或哪一项逻辑不对，我只改那一处，其余保持不变。
