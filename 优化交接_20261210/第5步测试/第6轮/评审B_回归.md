# 评审 B（第 6 轮，回归检查）

对照对象：作者认可定稿（提交 0869dd5 的 manuscript/root.tex，贡献 (i) 第 66 行；III-A “Impedance Learning with Gaussian Process” 小节）。只看结构、逻辑和公式写到哪一步；措辞不必与定稿一致。

| 部分 | 结论 | 一句话理由 |
|---|---|---|
| B1 贡献 (i) | 达到，需少量措辞调整 | 两句结构、对比从句只放 SOGP 原理、“is developed to predict ... from a time–iteration memory”、独立效果短句，全部与定稿一致；只多了一个可删的限定语。 |
| B2 III-A 条件集到学习律 | 未达到 | 顺序和三个方程都对，但把定稿的一个构造句拆成两句，第一句重复开头段，第二句给两部分各配一个“沿迭代／沿时间”的作用从句，正是作者否决过的写法；后验只写成一个长式，没有单独写出 Algorithm 1 和附录要引用的统计量。 |

---

## B1 贡献 (i)：达到，需少量措辞调整

与定稿逐项对照：

- 结构：两句。第一句 “In contrast to ... which retains ... , an ILC-informed fast-AGP is developed to predict the impedance parameters for the ILC in [18] from a time–iteration memory.”，第二句 “This allows the ILC to reach the desired performance in fewer iterations.”。与定稿完全同构。
- 逻辑三步：对方原理（按核空间新颖度保留数据）、本文设计及其为 [18] 的 ILC 提供的功能、实验强度的效果，一步不多一步不少。
- 没有出现作者否决过的写法：没有构造步骤（phase-consistent block、such that ...），没有本文设计作现在时主语，没有 “Starting each update from ...” 或 such that 式效果句。

需要改的一处：

1. 对比从句里的 “used with ILC”。定稿写 “In contrast to the SOGP in [5], [6], which ...”，没有这个限定语；引言第 4 段已经说过 SOGP 被结合进迭代学习，而且这一句里已有 “ILC-informed” 和 “for the ILC in [18]”，再加 “used with ILC” 让一句话出现三次 ILC。建议改为 “In contrast to the sparse online Gaussian process (SOGP) in \cite{ILSOGP2024,CAA}, which retains samples according to their novelty in the kernel space, ...”。

可以保留、不算问题的差别：写出 SOGP 全称并给缩写（定稿直接用 “SOGP”，而引言没有定义这个缩写，起草者补上是合理的）；“retains samples according to their novelty” 与定稿 “retains data by their novelty” 只是措辞不同。

## B2 III-A：未达到

做对的地方（与定稿一致，回归通过）：

- 顺序：条件集 (eq:cond_set) → fast-AGP 后验均值 → 代入 (12) 得到学习律 (eq:gp)，维护段留在后面。
- 条件集用 $X_{t-1}$（更新前窗口），where 从句只说明 $X_{t-1}$、$T$、$\ell$ 的身份和来源。
- 后验写成 fast-AGP 的稀疏带权计算形式，含 $K_{rr}$、$\widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t)$、$\widetilde{\boldsymbol y}_t$；没有搬标准 GPR 的联合分布，也没有停在抽象条件期望。
- $\Lambda_s$ 用通用窗口 $X_s$ 定义，同时覆盖 $\Lambda_{t-1}$ 和维护段的 $\Lambda_t$；$W_t$ 只说是正对角权重，没有写数值。
- 推导引导句 “Using these impedance predictions in the ILC law in (12), we obtain the impedance learning law as follows:” 与定稿同功能；学习律内容未改。
- 没有写“前向块不进入窗口和诱导点集”的句子，没有写 “The ILC then starts each impedance update from this prediction.” 一类句子，没有重讲 GP 基础。

问题（前两项是判为未达到的原因）：

1. 构造句被拆成两句，第二句给两部分各配一个作用从句。位置：第 1、2 句（“To embed ... fast-AGP conditions its posterior mean on a time–iteration memory. The time–iteration memory is formed by the forward sample block of the previous iteration, which carries the ILC recursion along iterations, and the sliding window ..., through which the impedance is shared among similar states along time:”）。定稿用一句完成：“we condition the GP prediction on a time–iteration memory formed by the sliding window and a forward sample block from the previous iteration:”，两部分只点名，不说各自沿哪个方向起什么作用。草稿的两个从句就是“迭代维／时间维”换了说法，属于作者在本位置否决过的“给每部分贴维度标签、用解释代替数学”；同时是“一步逻辑写一句”（第 1 步一句、第 2 步一句）。改法：合成一句，“..., we condition the GP prediction on a time–iteration memory formed by the sliding window and a forward sample block from the previous iteration:”，两个作用从句删去。

2. 目的从句重复开头段。草稿第 1 句的 “To embed the ILC recursion into the GP prediction” 几乎照抄本小节开头最后一句 “which embeds the ILC recursion into the GP prediction through a time–iteration memory”。作者否决记录明确说开头已经给出理由，后文不再重复。定稿换成开头没有说过、但正好说明为什么要加前向块的目的：“To preserve the impedance information propagated by the ILC recursion”。应照此改。

3. 后验只写成一个长式，统计量没有自己的符号。位置：式 (eq:post_mean)。定稿把后验写成 $\widehat y_t=\sigma_n^{-2}k_{r*}^T(K_{rr}+\sigma_n^{-2}\widetilde A_t)^{-1}\widetilde b_t$，再用一个编号式定义 $\widetilde A_t$、$\widetilde b_t$、$\widetilde\Lambda_t$。这不只是版式：Algorithm 1 写 “Incrementally update the windowed statistics”，附录复杂度写 “Forming the windowed statistics on $\widetilde X_t$”，都需要正文有被命名的统计量可指；M13 卡片也把“新项只写在一个长后验式里”列为不迁移。草稿给了 $\widetilde\Lambda_t$、$\widetilde{\boldsymbol y}_t$ 符号，但 $\widetilde A_t$、$\widetilde b_t$ 缺了。改法：按定稿拆成后验式加统计量式，where 块改为 “Here, ...” 句定义 $K_{ab}$、$k_{r*}$、$\widetilde{\boldsymbol y}_t$。

4. 多出一句 “For $y=\mathcal B_d$ and $y=\mathcal S_d$, the posterior mean in (15) gives the impedance predictions ... respectively.”。这是把第 3 步再拆成两句。定稿直接在引导句里点名：“Using the posterior means $\hat{\mathcal B}_d(t)$ and $\hat{\mathcal S}_d(t)$ in the ILC law in (12), we obtain ...”。删去这一句，把两个符号并入引导句即可。

措辞上的小改（不影响结论）：“Given the inducing set $r$” 首次出现应为 “an inducing set $r$”；引导句可按定稿加 “with fast-AGP”；$\Lambda_s$ 定义放在后验式前还是放进式后的 “Here” 句都可以，草稿的放法不算错。

## 起草者自报问题的判断

B1：

- 是否保留 “mainly”：不是问题。贡献项只写对方原理，定稿也没有 “mainly”。
- SOGP 缩写在引言没有定义：属实，是稿件本身的小缺口（定稿也直接用 “SOGP”）。在贡献项写全称可以；更好的位置是引言第 4 段 “A sparse online Gaussian process ...” 处，属于作者决定的范围。

B2：

- 简报第 1、2 步与否决记录的冲突：属实，而且是本轮最重要的 skill 缺口。简报里的“迭代维／时间维”是作者确认的分析逻辑，定稿只把它落成“构造句点名两部分 + 上一轮来源写在名词短语里”，作用说明不进正文。skill 应明确：确认的逻辑决定写什么、按什么顺序写；某一步若在卡片的否决记录里已有落法，按已认可的落法写，不为每步单独配句或配从句。起草者看出了冲突，却选择了保留作用从句，这正是结果没有达到的原因。
- (a) 组合权重 $\widetilde\Lambda_t$ 需要自行推定：不属实。M13 卡片的已认可实现里已写出 $\widetilde\Lambda_t=\operatorname{diag}(\Lambda_{t-1},W_t)$。
- (b) 先写通用式再代入，还是直接写在 $\widetilde X_t$ 上：卡片已回答（已认可实现直接写在 $\widetilde X_t$ 上），起草者的选择正确，不算 skill 缺失。

简报与稿件的不一致：

- (1) $L$ 在维护段首次使用前未定义：属实，定稿同样如此，可报告作者。但仿真写 $L=15$、真机实验写 $L=10$ 是两个不同设置，不是矛盾。
- (2) 推断“原稿没有单独编号的后验均值式”：不属实。定稿有后验式 (15) 和统计量式 (16)，学习律是 (17)。真正的问题是 M04 卡片引用的 III-B 开头仍写 “the update in (15)”，是旧编号，卡片应更新为 (17) 或改用不带编号的说法。
- (3) 窗口长度 $T$ 与 $|X_t|\le T$：相容，不是问题。
- (4) 通道写法：不是问题，定稿同样沿用 (13) 的 $y$ 通道写法。
- (5) 学习律改成大括号版式：与定稿一致，不是问题。

## 给 skill 的修改建议

1. M13 和 M09 卡片补一句：作者确认的逻辑中凡是解释各部分作用的内容（迭代维、时间维、为什么取前向块），在已有认可落法时不写进构造句的从句；构造句只点名组成部分。
2. M13 卡片补一句：目的从句不能复述小节开头已说过的目的，要写开头没说、但能说明新增数据用途的目的。
3. K04 卡片 “What transfers” 里把 “used with ILC” 作为对方一侧限定语的例子，而已认可实现里没有它；建议说明：前文已交代对方所处设定时，这一限定语可省。
4. M04 卡片中 “the update in (15)” 的旧编号更新。
