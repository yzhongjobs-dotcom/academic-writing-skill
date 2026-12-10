# 测试稿 B（TCYB 迭代学习阻抗控制）

检测到的轴：task = manuscript；paper_type = algorithmic；section = intro（B1）+ method（B2）；language = zh-to-en；journal = generic（IEEE TCYB）。

术语表（锁定）：ILC；impedance parameters（damping B_d, stiffness S_d）；sparse online Gaussian process (SOGP)；fast-AGP [26]；ILC-informed fast-AGP（核心构造名）；time–iteration memory（概念名）；sliding window；forgetting factor λ；conditioning set / augmented conditioning set；forward sample block；ILC recursion。

---

## B1 贡献 (i)

### 1. English

(i) In contrast to the sparse online Gaussian process (SOGP) in [5] and [6], which retains samples according to their novelty in the kernel space, an ILC-informed fast-AGP is developed to predict the impedance parameters for the ILC in [18] from a time–iteration memory. This design allows the ILC to reach the desired performance in fewer iterations.

### 2. 中文翻译

(i) 与文献 [5] 和 [6] 中按样本在核空间中的新颖度保留样本的稀疏在线高斯过程（SOGP）不同，本文开发了一种 ILC-informed fast-AGP，它从时间–迭代记忆中预测阻抗参数，供文献 [18] 的 ILC 使用。这一设计使 ILC 能以更少的迭代次数达到期望性能。

### 3. 模仿的卡片与逐句说明

所用卡片：K04（C01，Kronander and Billard，以原理对原理与最接近工作对照，主模仿）；K01／E25（P05 C1–C2，列项内“设计作主语 + is developed ... to ...”的被动句式）；K03／E24（P17 I08 A5，“This design enables ... to ...”的作用句）；K09（效果动词须与证据相符）。

- 句 1：功能是给出贡献的概念名，并在原理层面与最接近工作 [5]、[6] 对照（作者要求 7：贡献给概念名和与最接近工作的原理级对照）。前半句模仿 K04 s2 “In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy ...”：最接近工作只用其原理（按核空间新颖度保留样本）描述，不作评判；后半句的主语与谓语改用 K01／E25 C1 “A novel neural control framework is developed for dual-arm robot systems to perform asymmetric bimanual tasks ...”，使列项与 P05／Fuzzy 列项保持设计作主语的被动形式，“to predict ... for the ILC in [18] from a time–iteration memory”承接用途和信息来源。
- 句 2：功能是写出设计的作用（ILC 以更少迭代达到期望性能），单独成短句，对应 K04 s3 “this allows to easily tune the mechanical impedance while ensuring passivity”与 K03／E24 A5 “This design enables the robot to perform the learned motions steadily and more robustly in the real world.”；按 K09，效果动词用 “reach ... in fewer iterations” 描述实验可测的结果，不用 guaranteed／proved。

### 4. 对本任务不清楚或缺失之处

路由上有冲突：nature-writing 的 SKILL.md 与 section/intro.md 规定引言任务直接读 robotics-introduction-examples.md、不读 robotics-writing-examples.md，而该引言索引把贡献列项指向 E24–E26（P05／Fuzzy／P17），其中没有“以原理与最接近工作对照”的单条贡献写法；最贴合作者要求 7 的 K04 只在 robotics-contribution-examples.md 中，且只能经 robotics-writing-examples.md 的任务索引到达。本次因 B2 是 Method 才顺带读到 K 卡；若只写贡献，按规定路线会错过 K04。此外，引言索引要求整节（包括贡献项）排除“本研究的实验观察和结果”，而作者要求 8 要求贡献说明“依据什么证据”，简报又给出“实验支持强度”的效果；我把效果写成设计作用、不写“实验表明”，但两条规则怎样协调，技能里没有说明。最后，“更少的迭代”缺比较对象（相对 [18] 单独的 ILC，还是相对 [5]、[6]？），表达规则要求补比较对象或减弱措辞，但简报未给，我没有自行补充；fast-AGP 与 SOGP 的缩写是否已在引言前文定义、是否需要在本条附 [26]，也需作者确认。

---

## B2 III-A 节：滑动窗口到增广条件集

### 1. English

The sliding window mainly retains samples from the current iteration. If the prediction of fast-AGP is conditioned only on the window, the impedance updates at earlier time instants of the current iteration accumulate along time. The ILC recursion, however, updates the impedance parameters between iterations at the same time instant. To retain the impedance information passed on by the ILC recursion and to offset the bias of the window toward earlier time instants, we introduce the samples of the previous iteration at and after the same time instant into the conditioning set and obtain the augmented conditioning set

$$
\tilde{\mathcal{X}}_t = \mathcal{X}_t \cup \left\{ \left( Z^{j-1}(t+i),\; y^{j-1}(t+i) \right) : 0 \le i \le \ell \right\}
$$

where $\mathcal{X}_t$ is the set of samples in the sliding window, $y \in \{B_d, S_d\}$, and the second set, termed the forward sample block, has length $\ell$. The sliding window and the forward sample block form the time and iteration dimensions of the time–iteration memory, respectively.

### 2. 中文翻译

滑动窗口主要保留当前迭代的样本。若 fast-AGP 的预测只以该窗口为条件，当前迭代中较早时刻的阻抗更新会沿时间累积。然而，ILC 递推是在各轮迭代之间、按同一时刻更新阻抗参数的。为保留 ILC 递推传递的阻抗信息，并抵消窗口偏向较早时刻的偏差，我们把上一轮迭代在同一时刻及其之后的样本加入条件集，得到增广条件集

$$
\tilde{\mathcal{X}}_t = \mathcal{X}_t \cup \left\{ \left( Z^{j-1}(t+i),\; y^{j-1}(t+i) \right) : 0 \le i \le \ell \right\}
$$

其中 $\mathcal{X}_t$ 是滑动窗口中的样本集合，$y \in \{B_d, S_d\}$，第二个集合称为前向样本块，长度为 $\ell$。滑动窗口和前向样本块分别构成时间–迭代记忆的时间维和迭代维。

### 3. 模仿的卡片与逐句说明

所用卡片：M06（R13，Jin et al.，“限制 → 向数据集加入什么 → 给新集合命名 → 直接进入公式”，主模仿）；M04（P11，“传统做法 → However 冲突事实 → 本文设计”，用于第 3 句的转折）；M09（L03／R13／T02，公式前一句给目的，公式后一个 where 从句给符号身份，上一轮数据只按来源说明）；M11（句式与省略）。

- 句 1：功能是说明滑动窗口实际保留了什么（本轮数据），为限制作铺垫；对应 R13 s1 “The estimation of the true ADS can be set as ẋ = μ(x) ..., which can be used as the original ADS.”，以现有构件作主语陈述其内容。
- 句 2：功能是给出限制及其后果（只以窗口为条件时较早时刻的更新沿时间累积）；对应 R13 s2 “However, we cannot ensure that the learned original ADS will have a desired equilibrium point.”与 L09 s2–s3 的“限制与后果”，用 if 条件句保留“只以窗口为条件”这一前提。
- 句 3：功能是给出与之冲突的事实（ILC 递推按同一时刻、在迭代之间更新）；对应 M04 P11 s2 “However, humans never repeat a movement with exactly the same time duration [27].”，冲突写成机制事实，however 置于主语后。
- 句 4（含公式）：功能是给出目的与设计，即把上一轮同一时刻及其后的样本加入条件集并得到新集合；对应 R13 s3 “This issue can be solved by introducing a determined input–output pair (0, 0) into the demonstration set, and we denote the novel demonstration set as D̄.”（introduce ... into ... set，并在同一句命名新集合后直接接公式），句首目的状语对应 M09 L03 “To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:”。
- where 从句：功能是给出各符号的身份及前向样本块的名称和长度；对应 M09 L03 “where positive scalars βC and βG represent the learning rates.”与 T02 “where νp−1(t) is the regression vector containing the signals recorded during the previous trial.”，上一轮样本只按来源（j−1 轮）说明，不解释截断方式（M11 省略第 5 条）。
- 末句：功能是把两部分对应到概念名的两个维度，收束时间–迭代记忆；对应 M05 C01 s9 “This concept, sometimes referred to as energy tanks, features prominently bilateral tele-manipulation [17]–[19] ...”，在构造说明之后给出概念归属。

### 4. 对本任务不清楚或缺失之处

技能对 where 从句的规定前后不一：M09 说 where 从句只给符号身份，作者要求 10 说一个 where 从句给“身份、取值和理由”，而简报要求在 where 部分同时交代前向样本块的命名和“时间维／迭代维”的归属；技能没有说明概念归属这类信息应放进 where 从句还是另起一句，我选择另起一句。公式编号未知（简报只给出学习律 (15)），故未编号。科学上还有一处需作者确认：集合下标 0 ≤ i ≤ ℓ 包含 ℓ+1 个样本，与“长度为 ℓ”不完全一致，我按简报保留。另外，scientific-expression.md 禁止非引言正文用冒号连接论断，但未明确公式前的引导冒号是否允许；我按 R13 的写法用名词直接接公式、不加冒号。技能的默认输出格式（output-format.md 的 Draft／Assumptions／Claim-evidence map）与作者要求 16 的报告格式（范例原文、原文与修改及其翻译、加粗改动）都不同于本次指定的格式，新写段落应采用哪一种，技能没有区分。作者要求 1 引用的中文来源文件 `正文写作补充要求.txt` 和 robotics-main-text.md 引用的 PDF 不在技能副本中，但卡片本身已足够完成本任务。
