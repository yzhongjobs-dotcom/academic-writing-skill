# 测试稿 B（第 4 轮）

检测到的轴：task = manuscript；paper_type = algorithmic；section = intro（B1 贡献点）、method（B2）；language = zh-to-en；journal = generic（IEEE TCYB）。加载：nature-writing 的 always_load 与上述片段；B1 另读 robotics-introduction-examples.md（贡献部分 P17 I08、P05／Fuzzy、E24–E26）、robotics-contribution-examples.md、robotics-writing-examples.md 的作者要求 6–8 与 A07；B2 另读 robotics-main-text.md、robotics-writing-examples.md（B04、B06、B07）与 robotics-method-examples.md。

术语表（沿用稿件）：ILC-informed fast-AGP（缩写已在引言前一段定义）；time--iteration memory；the ILC method in [18]（\cite{ref19}）；sparse online Gaussian process (SOGP)（\cite{ILSOGP2024,CAA}，正文首次出现缩写，在此定义）；conditioning set；forward sample block；sliding window；window length $T$；forgetting factor $\lambda$；impedance learning law（式 eq:gp）；impedance parameters；similar robot states。

---

## B1 贡献 (i)

### 1. 所用中文逻辑

1. [5]、[6] 中与 ILC 结合的 SOGP 按样本在核空间中的新颖度保留数据。
2. 本文的 ILC-informed fast-AGP 从时间–迭代记忆中预测阻抗参数，供 [18] 的 ILC 方法使用。
3. 效果：ILC 用更少的迭代达到期望性能。

### 2. 英文（放入 LaTeX 的完整文本）

```latex
\item In contrast to the sparse online Gaussian process (SOGP) used with ILC in \cite{ILSOGP2024,CAA}, which retains samples according to their novelty in the kernel space, the proposed ILC-informed fast-AGP predicts the impedance parameters for the ILC method in \cite{ref19} from a time--iteration memory. This allows the ILC to reach the desired performance in fewer iterations.
```

排版后：

(i) In contrast to the sparse online Gaussian process (SOGP) used with ILC in [5], [6], which retains samples according to their novelty in the kernel space, the proposed ILC-informed fast-AGP predicts the impedance parameters for the ILC method in [18] from a time–iteration memory. This allows the ILC to reach the desired performance in fewer iterations.

### 3. 中文译文

(i) 与 [5]、[6] 中与 ILC 结合使用、按样本在核空间中的新颖度保留样本的稀疏在线高斯过程（SOGP）不同，所提出的 ILC-informed fast-AGP 从时间–迭代记忆中为 [18] 的 ILC 方法预测阻抗参数。这使 ILC 能以更少的迭代达到期望性能。

### 4. 模仿的卡片与逐句对照

卡片：K04（C01，以原理对原理定位最接近工作，robotics-contribution-examples.md）为主；K09 的 Positioning 与 Effect 用词；E24／E25 用于项内“设计—作用”连续性；A07 末尾的分层表（贡献给概念名并与最接近工作作原理级对比）。字数不计引文编号。

| 句 | 功能 | 所随卡片主句 | 字数（本稿／卡片） |
|---|---|---|---|
| s1 | 对照子句只放最接近工作 SOGP 的原理（按核空间新颖度保留样本），"used with ILC" 留在其一侧；主句以本文设计为主语，主谓语给出其功能（为 [18] 的 ILC 预测阻抗参数）及所依靠的概念（时间–迭代记忆） | C01 s2："In contrast to [12] and [13] which are based on redistribution of kinetic energy along the desired direction of motion, we propose a control structure which is based on selective dissipation of energy in directions that are irrelevant to the task." | 41／39 |
| s2 | 单独短句给出效果，强度对应实验（迭代次数减少为测得结果） | C01 s3："As we shall see, this allows to easily tune the mechanical impedance while ensuring passivity."（按 K04 说明写作 "this allows X to"） | 12／15 |

合计 53 词；K04 说明 C01 s2–s3 约 56 词，带最接近工作对照的单项 45–60 词。

### 5. 技能中不清楚或缺失之处

K04 同时要求“保留平行的原理子句”这一卡片特征，又要求本文一侧以主句动词短语写功能、不要写成与对方平行的 which 子句；两条要求之间的平衡（平行到什么程度）只能靠作者被拒稿表推断。K09 规定同一列表各项细节程度一致（约 20–40 词），而 K04 型单项为 45–60 词；本稿 (ii)、(iii) 各约 33–35 词，技能未说明此时应缩短 (i) 还是接受不等长。技能也未说明正文首次出现的缩写（SOGP）能否在贡献项中定义，以及“更少迭代”这类测得效果在 K09 中应配哪种动词（表中只有 "can be proved／guaranteed" 与 "This design enables"）。

---

## B2 III-A：从条件集到阻抗学习律

### 1. 所用中文逻辑

1. fast-AGP 的阻抗预测是以条件集为条件的 GP 后验均值，所以把 ILC 递推嵌入 GP 预测，就是构造这个条件集。
2. ILC 沿迭代学习，所以上一轮迭代的前向样本块构成条件集的迭代维。
3. fast-AGP 的滑动窗口保留本轮最新的样本，构成时间维。
4. fast-AGP 通过滑动窗口在相似的机器人状态之间共享阻抗。
5. 前向样本块与滑动窗口合起来就是时间–迭代记忆，即 fast-AGP 的条件集（式 eq:cond_set）；滑动窗口长度为 T，前向样本块为从同一时刻 t 起的 ℓ+1 个样本，y ∈ {B_d, S_d}；窗口内较近的样本用遗忘因子 λ 加权。
6. 以时间–迭代记忆为条件的后验均值给出阻抗预测。
7. 按照 (eq:tradion_ilc)，ILC 从这个预测出发更新阻抗参数，得到阻抗学习律（式 eq:gp）。

（步骤 2–5 为简报第 2 步按句展开，顺序不变；步骤 6–7 为简报第 3 步。）

### 2. 英文（放入 LaTeX 的完整文本，位于 GP 建模式的 where 从句之后、$S_{tot}$ 段之前）

```latex
The impedance predicted by fast-AGP is the GP posterior mean conditioned on a set of samples, referred to as the conditioning set. Hence, the ILC recursion is embedded into the GP prediction by constructing this conditioning set. Since the ILC learns along iterations, a forward sample block from the previous iteration forms the iteration dimension of the conditioning set. The sliding window of fast-AGP retains the latest samples of the current iteration and forms the time dimension. Through this window, fast-AGP shares the impedance among similar robot states. The forward sample block and the sliding window together form the time--iteration memory, which is used as the conditioning set of fast-AGP:
\begin{equation}
	\widetilde X_t = X_t \cup \{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\}
	\label{eq:cond_set}
\end{equation}
where $X_t$ is the set of samples in the sliding window of length $T$, the second set is the forward sample block of the $\ell+1$ samples from time $t$ onward, and $y\in\{\mathcal B_d,\mathcal S_d\}$. In $X_t$, more recent samples are weighted by a forgetting factor $\lambda$.

Given the time--iteration memory $\widetilde X_t$, the impedance parameters at $\mathcal Z(t)$ are predicted by the posterior means of $\mathcal F_{\mathcal B_d}$ and $\mathcal F_{\mathcal S_d}$:
\begin{equation}
	\hat{\mathcal B}_d(t) = \mathcal F_{\mathcal B_d}(\mathcal Z(t)), \quad \hat{\mathcal S}_d(t) = \mathcal F_{\mathcal S_d}(\mathcal Z(t))
\end{equation}
Following (\ref{eq:tradion_ilc}), the ILC updates the impedance parameters from this prediction, and the impedance learning law becomes
\begin{equation}
	\left\{
	\begin{aligned}
		\mathcal B_d^j(t) &= \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T \\
		\mathcal S_d^j(t) &= \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T
	\end{aligned}
	\right.
	\label{eq:gp}
\end{equation}
```

排版后（式子以渲染形式写出）：

The impedance predicted by fast-AGP is the GP posterior mean conditioned on a set of samples, referred to as the conditioning set. Hence, the ILC recursion is embedded into the GP prediction by constructing this conditioning set. Since the ILC learns along iterations, a forward sample block from the previous iteration forms the iteration dimension of the conditioning set. The sliding window of fast-AGP retains the latest samples of the current iteration and forms the time dimension. Through this window, fast-AGP shares the impedance among similar robot states. The forward sample block and the sliding window together form the time–iteration memory, which is used as the conditioning set of fast-AGP:

$$\widetilde X_t = X_t \cup \{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\} \qquad (\text{eq:cond\_set})$$

where $X_t$ is the set of samples in the sliding window of length $T$, the second set is the forward sample block of the $\ell+1$ samples from time $t$ onward, and $y\in\{\mathcal B_d,\mathcal S_d\}$. In $X_t$, more recent samples are weighted by a forgetting factor $\lambda$.

Given the time–iteration memory $\widetilde X_t$, the impedance parameters at $\mathcal Z(t)$ are predicted by the posterior means of $\mathcal F_{\mathcal B_d}$ and $\mathcal F_{\mathcal S_d}$:

$$\hat{\mathcal B}_d(t) = \mathcal F_{\mathcal B_d}(\mathcal Z(t)), \quad \hat{\mathcal S}_d(t) = \mathcal F_{\mathcal S_d}(\mathcal Z(t))$$

Following (eq:tradion_ilc), the ILC updates the impedance parameters from this prediction, and the impedance learning law becomes

$$\mathcal B_d^j(t) = \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T, \quad \mathcal S_d^j(t) = \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T \qquad (\text{eq:gp})$$

### 3. 中文译文

fast-AGP 预测的阻抗是以一组样本为条件的 GP 后验均值，这组样本称为条件集。因此，通过构造这个条件集，ILC 递推被嵌入 GP 预测之中。由于 ILC 沿迭代学习，来自上一轮迭代的前向样本块构成条件集的迭代维。fast-AGP 的滑动窗口保留本轮迭代最新的样本，构成时间维。通过这个窗口，fast-AGP 在相似的机器人状态之间共享阻抗。前向样本块与滑动窗口合起来构成时间–迭代记忆，它被用作 fast-AGP 的条件集：

$$\widetilde X_t = X_t \cup \{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\}$$

其中 $X_t$ 是长度为 $T$ 的滑动窗口中的样本集，第二个集合是从时刻 $t$ 起的 $\ell+1$ 个样本组成的前向样本块，$y\in\{\mathcal B_d,\mathcal S_d\}$。在 $X_t$ 中，较近的样本用遗忘因子 $\lambda$ 加权。

给定时间–迭代记忆 $\widetilde X_t$，$\mathcal Z(t)$ 处的阻抗参数由 $\mathcal F_{\mathcal B_d}$ 与 $\mathcal F_{\mathcal S_d}$ 的后验均值预测：

$$\hat{\mathcal B}_d(t) = \mathcal F_{\mathcal B_d}(\mathcal Z(t)), \quad \hat{\mathcal S}_d(t) = \mathcal F_{\mathcal S_d}(\mathcal Z(t))$$

按照式 (eq:tradion_ilc)，ILC 从这个预测出发更新阻抗参数，阻抗学习律变为

$$\mathcal B_d^j(t) = \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T, \quad \mathcal S_d^j(t) = \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T$$

### 4. 模仿的卡片与逐句对照

卡片：M05（C01，由洞见引出新构造）为主；M06（R13，向数据集加入样本并命名新集合、随即入式）；M09（L03／R13／T02，式前一句给目的或输入、式后 where 从句给符号身份）；M11（式前引导句型与省略清单）；B04（P01，数据—作用的信息链）；M03 作者认可的 III-A 开头用于沿用 "embeds the ILC recursion into the GP prediction through a time–iteration memory" 的概念名。

| 句 | 功能 | 所随卡片主句 | 字数（本稿／卡片） |
|---|---|---|---|
| s1 | 洞见：fast-AGP 的预测是以条件集为条件的后验均值，同时引出"条件集"一词 | M05 C01 s6："This dissipated energy provides in a sense a passivity margin — the system would be passive even if W(t1) = W(t0)." | 22／19 |
| s2 | 由洞见得出构造：嵌入 ILC 递推即构造条件集 | M05 C01 s7："This fact can be exploited by augmenting the state vector with a virtual state that is capable of storing energy that would otherwise be lost in dissipation." | 15／27 |
| s3 | 迭代维：因 ILC 沿迭代学习，上一轮前向样本块被加入条件集 | M06 R13 s3："This issue can be solved by introducing a determined input–output pair (0, 0) into the demonstration set, and we denote the novel demonstration set as D̄." | 22／26 |
| s4 | 时间维：滑动窗口保留本轮最新样本（数据及其角色） | B04 P01 s3："The EMG signals extracted from the tutor's arm are used to monitor the muscle activation for the stiffness estimation." | 18／19 |
| s5 | 时间维的作用：在相似机器人状态之间共享阻抗 | M05 C01 s8："This stored energy can then be released in order to implement control actions that would be non-passive in the original system without the storage element." | 11／25 |
| s6 | 两部分合成的概念在式前命名为时间–迭代记忆，并作为条件集入式 (eq:cond_set) | M05 C01 s9："This concept, sometimes referred to as energy tanks, features prominently bilateral tele-manipulation [17]–[19] and has also been applied to variable stiffness control [20]."（命名位置按 M09：合成物在式前构造句中命名） | 22／21 |
| where | 符号身份：$X_t$ 与窗口长度 $T$，第二个集合为前向样本块及其来源（从时刻 $t$ 起的 $\ell+1$ 个样本），标签取值 | M09 T02："where νp−1(t) is the regression vector containing the signals recorded during the previous trial." | 34／14 |
| s7 | 遗忘因子 $\lambda$ 的身份（后文 $S_{tot}$ 段使用） | M09 L03："where positive scalars βC and βG represent the learning rates." | 12／10 |
| s8 | 以时间–迭代记忆为输入，后验均值给出阻抗预测，引出式 (b) | M09 R13 s1："Given a demonstration set D = {x_{t,n}, ẋ_{t,n}}, we present the following neural energy function to capture demonstration preferences:" | 20／18 |
| s9 | 按 (eq:tradion_ilc)，ILC 从该预测出发更新，引出阻抗学习律 (eq:gp) | M09 L03："To gradually decrease Γ(t) by updating Cd(t) and Gd(t), the gradient-following scheme is employed and the following learning law is proposed:" | 17／21 |

### 5. 技能中不清楚或缺失之处

M03 的作者拒稿表要求时间与迭代两个方向由概念名承载、不作为两个动词短语并列，且"时间与迭代下标放进公式"；而本简报作者确认的第 2 步正是分别写出迭代维与时间维。技能规定"作者确认的每一步都要出现"，但没有说明这条规则与 M03 拒稿表冲突时以哪个为准（本稿按确认逻辑写出两维，各用一句、以构造为主语）。M06／M11 说明集合的样本数或截断方式不在正文解释，除非后文用到，而简报把"共 ℓ+1 个样本"列为必须保留的事实；技能未说明是否可只靠式中 $0\le i\le\ell$ 体现（本稿放进 where 从句）。对于不出现在本式中、但后段要用的参数（如 $\lambda$），技能没有说明应放在 where 从句中还是单独成句。M09 认可以 "Given" 开头的式前句，而 scientific-expression.md 禁止非引言正文用分词开头，两者的边界未说明。没有一张卡片直接对应"预测即后验均值，故嵌入递推即构造条件集"这种从估计器性质推出构造的两句推理，M05 是最接近的。另外，output-format.md 的默认输出（Draft、Claim-evidence map 等）与本测试要求的格式不同，本稿按测试格式交付。稿件本身也有一处与简报不一致，建议作者核对：附录写"phase-consistent sample block contains at most $2\ell+1$ samples"，Algorithm 1 称 $\ell$ 为 "block radius"，而简报与式 (eq:cond_set) 为从时刻 $t$ 起的 $\ell+1$ 个前向样本。
