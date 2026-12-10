# 评审 B：测试稿 B 对照卡片的独立评审

评审范围：只读了测试稿B.md、简报B_TCYB.md、robotics-contribution-examples.md（K 卡）、robotics-method-examples.md（M 卡）和 robotics-writing-examples.md 的 "Author requirements" 一节。未读稿件、笔记或其他技能文件；涉及 SKILL.md、section/intro.md、scientific-expression.md、output-format.md 的判断只依据起草者的转述和本次读到的文件。

技能层标记：〔内容〕作者要求与简报内容；〔范例〕范例选择与覆盖；〔粒度〕模仿粒度；〔流程〕流程与路由。

---

## B1 贡献 (i)

起草稿两句，共约 56 词（句 1 约 43 词，句 2 约 13 词）。

### 1. 逻辑推进

- 简报三点（[5]、[6] 按核空间新颖度保留数据 → 本文从时间–迭代记忆预测阻抗参数供 [18] 的 ILC 使用 → 更少迭代达到期望性能）全部在场，顺序一致，没有加入简报以外的推理。
- 与 K04 的推进比较：K04 是"目标 → In contrast to [x] which are based on 原理A, we propose 结构 which is based on 原理B → this allows to 效果"。起草稿省掉 s1（目标），这在列表条目中合理；s2 与 s3 的对应关系正确。
- 差距：K04 的核心是"两个原理用同一语法形式并列"（卡片 What transfers："in the same grammatical form as the paper's principle"）。起草稿前半句用 K04 的 "which retains samples according to their novelty in the kernel space"，后半句换成 K01 的 "is developed to predict ... for the ILC in [18] from a time–iteration memory"，本文的原理（from a time–iteration memory）被放到句尾第三个介词短语里，与对方的 which 从句不再平行。读者看到的是"对方按什么保留样本"对"本文用来做什么"，原理级对照被削弱。〔粒度〕两张卡在句内拼接时，丢掉了主模仿卡的核心特征；技能只说"pick one or two cards ... imitate their logic, sentence count and wording together"，没有提醒拼接时要保留主卡的 What transfers。

### 2. 句子功能

- 句 1 同时承担"概念名 + 与最接近工作原理对照 + 用途（for the ILC in [18]）+ 信息来源"四件事。K04 s2 只承担"原理对原理"，用途不在其中；K01 条目只承担"设计 + 任务"，对照放在列表前的段落里。起草稿的句 1 等于把 K04 s2 和 K01 item 1 合成一句，功能偏重。
- 句 2 单一功能（作用），对应 K04 s3 与 K03 s5，位置和长度都合适。
- 〔范例〕卡片缺一个"编号条目内部必须点名最接近工作并做原理对照"的范例：K01 把对照移出列表，K02 item 2 点名先前工作但是作为被放宽的假设，K04 是段落体。简报要求对照写在条目 (i) 内，起草者只能拼卡，这是范例覆盖的缺口，不是起草者的失误。

### 3. 句式与措辞

- 长度：K09 规定条目约 20 至 40 词，同一列表各条细节相当；本稿 56 词，偏长约四成。主要多在"for the ILC in [18] from a time–iteration memory"这串叠加的介词短语（属于 M11 所说的 stacked modifiers 的同类问题）。
- 语态：列表内用被动 "is developed" 与 P05 一致；但 "In contrast to X, which ..., Y is developed to ..." 的结构把 K04 的主动 "we propose ... which is based on" 改成了被动不定式，平行的 which 从句因此消失。K07 "In contrast to [7]–[10], we present ..." 说明条目内用主动也有范例支持。
- 用词："retains samples according to their novelty in the kernel space" 是领域常用说法，客观描述、无评判，符合要求 2；"This design allows the ILC to reach the desired performance" 用词平实，无 guaranteed／proved，符合 K09。"the desired performance" 较泛，但在 ILC 文献中常见，可接受。
- 无程序性动词、无防御性或装饰性用语。

### 4. 内容准确性

- 漏掉一处简报内容：简报写最接近工作是"[5]、[6] 的 SOGP 与 ILC 的结合"，稿中写成 "the sparse online Gaussian process (SOGP) in [5] and [6]"，读起来像 [5]、[6] 提出了 SOGP。〔内容〕属要求 2"先例按其原理准确描述"的执行问题，规则已有，起草者压缩时漏掉。
- "fewer iterations" 无比较对象（相对 [18] 单独的 ILC，还是相对 [5]、[6]），简报也没给。起草者未自行补充，正确。〔内容〕需作者补。
- 要求 8 说贡献要交代"on what evidence"，稿中没有出现证据来源；效果动词与实验证据相称，没有过度声称。是否需要写出"in simulations and experiments"之类，见第 4 节对起草者第二条意见的评估。
- 没有新增简报以外的内容，没有过度声称。

### 判定：nearly

逻辑与内容基本忠实、效果句达到范例水平，但句 1 拼接两卡后失去 K04 的原理平行，且比列表条目范例长约四成。

### 专家作者仍会做的最小改动

1. 恢复平行的原理从句，改为 K04／K07 的主动形式：In contrast to the sparse online Gaussian process (SOGP) used with ILC in [5] and [6], which retains samples according to their novelty in the kernel space, we develop an ILC-informed fast-AGP, which predicts the impedance parameters for the ILC in [18] from a time–iteration memory.（中文：与文献 [5] 和 [6] 中与 ILC 结合使用、按样本在核空间中的新颖度保留样本的稀疏在线高斯过程（SOGP）不同，本文开发了一种 ILC-informed fast-AGP，它从时间–迭代记忆中预测文献 [18] 的 ILC 所用的阻抗参数。）若全列表统一用被动，可写成 "an ILC-informed fast-AGP is developed, which predicts ..."，但主动更顺。
2. 效果句补上作者确认的比较对象，例如 "in fewer iterations than ..."；对象未定前保留原句。
3. fast-AGP 若在引言中首次出现，按作者习惯附 [26]。

---

## B2 III-A 节：滑动窗口到增广条件集

正文五句加一个 where 从句：句 1 约 11 词，句 2 约 26 词，句 3 约 16 词，句 4（公式前）约 48 词，where 从句约 28 词，末句约 20 词。公式前三段逻辑约 100 词，高于 M04 所说的 50 至 80 词。

### 1. 逻辑推进

- 简报三句逻辑完全对应：句 1–2 对应逻辑 1，句 3 对应逻辑 2，句 4、公式、where 从句和末句对应逻辑 3。没有增删推理环节，"however" 对应简报的"而"。
- 与卡片推进比较：起草者以 M06／R13（现有构件 → 限制 → 引入什么进数据集并命名 → 公式）为主线，在中间插入 M04 的"However + 冲突事实"。拼接后的顺序是"现有构件 → 限制及后果 → However 冲突事实 → 目的 + 设计 + 命名 → 公式 → where → 概念归属"，比 R13 多一个冲突句和一个收束句，但每一步都由简报确认的逻辑支撑，拼接合理。
- 末句（窗口与前向样本块分别构成时间维和迭代维）在卡片中没有同功能句。起草者对应 M05 C01 s9，但 C01 s9 的功能是"借来的概念名及其出处"，与"把构件映射到概念的两个维度"不同，对应较勉强。〔范例〕缺"构造完成后把组成部分归到概念名之下"的句子范例；现稿的写法本身可接受。

### 2. 句子功能

- 句 1：现有构件保留什么，一件事，对应 R13 s1／L09 s1。合格。
- 句 2：限制及后果，对应 L09 s2–s3 合并，一件事。合格。
- 句 3：冲突事实，对应 M04 s2，一件事。合格。
- 句 4：两个目的 + 设计动作 + 给新集合命名。R13 s3 只有"设计 + 命名"，L03 的公式引导句只有一个目的。本句多出一个并列目的，句首目的状语约 25 词，主句推迟出现。〔粒度〕起草者分别模仿了 L03 的"目的在前"和 R13 的"introduce ... into ... and denote"，但没有按卡片的长度核对合成后的句子。
- where 从句：符号身份 + 给前向样本块命名 + 长度。M06 的 What transfers 写明"A new data set is named in the sentence that introduces it"，前向样本块是迭代维的核心构件，却在 where 从句中命名，位置偏低。简报把命名写在 where 部分，但简报给的是逻辑而非位置，起草者可以把命名移到句 4。〔粒度〕
- 末句：概念归属，一件事。合格。

### 3. 句式与措辞

- 主语与动词：句 1 "The sliding window ... retains"、句 3 "The ILC recursion ... updates"、句 4 "we introduce ... into the conditioning set"，主语是构件或方法，动词说明其作用，符合要求 12 与 M11 的 Level of a sentence；"introduce ... into ... set" 直接取自 R13，是好的模仿。
- 句 2 "If the prediction of fast-AGP is conditioned only on the window"：条件句把实际存在的限制写成假设。R13 s2 直接陈述限制。简报原话是"若只以窗口为条件预测"，所以内容上没错，但写法上可更直接。另外 "the prediction of fast-AGP" 缺冠词，宜作 "the fast-AGP prediction"。
- "accumulate along time"：不是常用搭配，通常说 "accumulate over time"；而且 III-A 开头已经写过"沿时间累积"，这里应沿用开头的英文原词。〔流程〕简报只给了开头段的中文，术语表也没收录"累积"这一说法，起草者无法对齐前文英文；技能的 Terminology Ledger 依赖前文已写英文，测试输入缺这一项。
- "at the same time instant"（句 3、句 4 各一次）：句 3 中"同一时刻"指每轮迭代的对应时刻，写成 "at each time instant" 更清楚；句 4 中可直接用符号 "at and after time t"，与公式 Z^{j−1}(t+i) 对应，也比 "the previous iteration" 更具体（"iteration j−1"）。
- 句 4 两个并列 "to" 目的状语叠加，约 48 词，是全段唯一偏长的句子，属 M11 所说的堆叠问题的轻度版本。
- where 从句 "y ∈ {B_d, S_d}" 是公式而非身份说明，宜写成 "y denotes B_d or S_d"，与 L03 "where positive scalars βC and βG represent the learning rates" 的形式一致。
- 公式引导：名词 "the augmented conditioning set" 后直接接公式、不加冒号，与 R13 "We can then rewrite (36) as" 一致，可行。
- 无程序性动词（obtain 可接受）、无防御性或装饰性用语。"mainly" 来自简报"主要"，不属于防御性措辞。

### 4. 内容准确性

- 与简报逐条对照，无增无减：窗口主要保留本轮数据、只以窗口为条件时较早时刻的更新沿时间累积、ILC 递推在迭代之间按同一时刻更新、两个目的、上一轮同一时刻及其后的样本、公式、where 内容、两个维度的归属，全部在场。
- 未把前文已讲的振荡、遗忘因子 λ 重复进来，范围控制得当。
- 起草者指出 0 ≤ i ≤ ℓ 含 ℓ+1 个样本、与"长度为 ℓ"不一致，这是真实的科学问题。〔内容〕需作者决定改下标（0 ≤ i ≤ ℓ−1）还是改说法。
- "the conditioning set" 在句 4 首次出现即用定冠词，读者要从句 2 的 "conditioned only on the window" 推断它就是窗口样本集合；where 从句随后定义 X_t，问题不大。
- 无过度声称。

### 判定：nearly

逻辑与内容完全忠实、主谓选择达到 R13／L03 水平，但句 4 偏长、前向样本块在 where 从句中才命名，另有 "along time"、"the same time instant" 等几处需要专家收紧的措辞。

### 专家作者仍会做的最小改动

1. 句 2：If the fast-AGP prediction is conditioned only on the window, the impedance updates at earlier time instants of the current iteration accumulate over time.（"over time" 或沿用 III-A 开头的原词。）（中文：若 fast-AGP 的预测只以该窗口为条件，当前迭代中较早时刻的阻抗更新会随时间累积。）
2. 句 3：The ILC recursion, however, updates the impedance parameters from one iteration to the next at each time instant.（中文：然而，ILC 递推在每个时刻上从一轮迭代到下一轮更新阻抗参数。）
3. 句 4 把命名提前、用符号定位样本：To retain the impedance information passed on by the ILC recursion and to offset the bias of the window toward earlier time instants, we introduce the samples of iteration j−1 at and after time t, termed the forward sample block, into the conditioning set and obtain the augmented conditioning set（中文：为保留 ILC 递推传递的阻抗信息，并抵消窗口偏向较早时刻的偏差，我们把第 j−1 轮迭代在时刻 t 及其之后的样本（称为前向样本块）加入条件集，得到增广条件集）
4. where 从句相应变为：where 𝒳_t is the set of samples in the sliding window, y denotes B_d or S_d, and ℓ is the length of the forward sample block.（中文：其中 𝒳_t 是滑动窗口中的样本集合，y 表示 B_d 或 S_d，ℓ 是前向样本块的长度。）ℓ 与 ℓ+1 的问题待作者确认后再定。
5. 末句保留不变；公式加编号。

---

## 起草者第 4 节意见的评估

### B1 部分

1. 路由冲突（引言任务按规定只读 robotics-introduction-examples.md，到不了 K 卡）：**真实缺口，〔流程〕**。本次读到的文件可以佐证：robotics-contribution-examples.md 自称 "selected from the task index of robotics-writing-examples.md"，而 robotics-writing-examples.md 的 "Introduction reference selection" 一节把引言任务整体转到引言索引。如果 SKILL.md 和 section/intro.md 又规定引言不读 writing-examples，K04 就只能碰巧读到。应在引言索引的贡献项下直接链接 K 卡，或在 intro 路由中把"贡献点"单列出来。SKILL.md 与 intro.md 的原文我没有读，以起草者的转述为准。
2. "引言排除实验观察和结果"与要求 8"依据什么证据"的冲突：**部分真实，〔内容〕措辞问题**。K09 已经给出处理方法（效果动词与证据强度相称，measured improvements follow experiments），P05、Fuzzy2023 的条目也都只写效果、不写"实验表明"，起草者的做法与此一致。所以实际上不冲突；但要求 8 的 "on what evidence" 容易被读成"要写出证据来源"，宜改写为"效果的措辞与证据强度相称"或明确"无需写出实验"。
3. "更少迭代"缺比较对象：**不是技能缺口**。这是简报内容不全，技能的要求 1（先由作者确认逻辑）和起草者不自行补充的做法都正确。
4. 缩写是否已定义、是否附 [26]：**不是技能缺口**，属于全文上下文问题，需作者确认。

### B2 部分

5. where 从句规定不一（M09 只给身份；要求 10 给身份、取值和理由）：**真实但轻微，〔内容〕**。M09 同时说"需要理由的设计选择在公式前用 because 从句给出"，与要求 10 让 where 从句给理由确实不一致，应统一（例如：where 从句给身份和取值，理由在公式前的 because 从句）。至于"概念归属放哪里"，技能没有专门规定，但 M06 的"新集合在引入它的句子里命名"已能推出命名不该放在 where 从句；起草者把概念归属另起一句是合理选择，这一点不算缺口。
6. 公式编号未知：**不是技能缺口**，测试输入所限。
7. ℓ 与 ℓ+1：**不是技能缺口**，是值得作者处理的科学细节，起草者发现得好。
8. 公式前冒号是否违反 scientific-expression.md 的冒号禁令：**基本不是缺口**。M09 与 M11 的范例（"the following learning law is proposed:"、"we present the following neural energy function ...:"）已经示范公式引导用冒号是允许的；若 scientific-expression.md 的禁令写得过宽，可加一句"公式引导除外"，属文字层面的小修。
9. 输出格式冲突（output-format.md、要求 16、本次指定格式）：**真实，〔流程〕**。要求 16 已覆盖新段落（"an entirely new paragraph not bolded"），但技能没有说明它与 output-format.md 的默认格式谁优先、何时用哪一种；应在路由中写明：作者要求场景下按要求 16，其他按 output-format.md。
10. 中文来源文件与 PDF 不在副本中：**不是本任务的缺口**。robotics-writing-examples.md 明确说卡片自足、PDF 只是可选查证；起草者也承认卡片已够用。只是副本中留有失效路径，可作打包整理。

### 起草者没有提到、评审发现的缺口

- 〔粒度〕多卡拼接时主卡的核心特征会丢失（B1 的原理平行），技能应在"How to use the cards"中加一句：拼接后用主卡的 What transfers 逐条核对。
- 〔粒度〕合成句没有按卡片长度复核（B1 句 1 约 43 词、B2 句 4 约 48 词）；"How to use the cards"第 3 步已要求按同一细节层次比较长度，起草者对各句的说明只做了功能对应，没做长度对照，属于执行不到位，规则本身已有。
- 〔范例〕缺"编号条目内点名最接近工作并做原理对照"和"把构件归到概念的两个维度"两类句子的范例。
- 〔流程〕测试输入只给了 III-A 开头的中文，术语表缺前文已写的英文说法（如"沿时间累积"），导致 "along time" 与前文可能不一致；起草时应把相邻已写段落的英文交给起草者。
