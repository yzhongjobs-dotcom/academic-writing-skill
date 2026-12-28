# chunk0 写作经验提炼（作者对 AI 修改 TCYB 论文的反馈）

时间戳为 [U] 所在块的 "session 时间"，格式 session@MM-DDTHH:MM。引用均为作者原话（节选）。

## 1. 作者满意的做法/流程

1. 先给例子、小步确认
   - 之前：助手一次给出 M1–M16 整批修改，作者否定（"每一处修改都有类似问题"）。后来助手改为先给几个示例，作者说"非常好，这次比之前好很多"（aa9c4ed8@11-22T10:08）。
   - 作者要求："你应该先给我几个例子，m1不够"（aa9c4ed8@11-22T09:46）。
2. "能做什么 → 局限 → Therefore" 三步、每句只承担一个信息、原句不改（aa9c4ed8@11-22T10:08）
   - 作者评价："非常好，这次比之前好很多"。随后作者又追问新增的开头句是否真是顶刊 method 小节的首句写法，助手改为仿范例 P17 的"先写实际情况，再用 To account for … 引出设计"。
3. 在原文基础上只补缺的那一句（如引言核心句 "However, in ILC, the states … recur …, while … are updated"）
   - 作者认可方向："对，一句话概括就是修改要自然，目标是根据审稿人的建议得到一篇更好更专业的论文，而不是在论文里回应审稿人的意见。"（aa9c4ed8@11-22T09:46）
   - 作者原话判断："之前的原文其实写的很好，只是缺了一句核心句，没讲完"。
4. III-A 命题 1 的写法：前一句朴素引导，后面命题加三行证明，再用一句话说含义（仿 S5）
   - 作者："嗯，我觉得基本上写的ok"（aa9c4ed8@11-22T10:28），但要求开头要有"目的从句 + 设计"。
5. 完整流程被作者认可（aa9c4ed8@11-22T10:37）："嗯，非常好，然后我们讨论并确定了几个示例"。
   - 此前流程：对照范例改 → 补"Since…"原因 → 命题后配含义句。
6. 贡献点1 最终定稿过程（067ebd5d@11-23T09:05–09:19）
   - 先把比较对象上升到概念层（"selects data by novelty in the kernel space" vs "organize impedance data along the iteration domain"）。
   - 作者："这个写的比之前好"。
   - 再改成 "follow current-iteration updates while preserving the previous-iteration impedance" 等，作者："现在的创新性和高级感和内容准确性都达标了"。
   - 作者的分步标准：先判逻辑/内容是否准确，再判高级感，最后单独打磨表达（"只要准确就行了，因为我们要包装，而且是在准确的前提下包装的更高级"）。
7. 摘要 fast-AGP 修改（067ebd5d@11-23T14:36）：作者说"摘要改的不错"，同时提出可用"记忆"概念包装。
8. Method 部分的评审流程被认可
   - 先找范例中同一位置同一功能的段落，连同前后段连续阅读；
   - 从逻辑、表达、素材三层分析；
   - 归纳到具体原句，写入笔记；
   - 最小改动；
   - 子 agent 独立审核；
   - 按"原文/翻译/修改稿/翻译/为什么"逐点汇报。
   - 作者认可其中几项：
     - "非常好，也就是说，method部分：Section II和III改动的较多，是吗？"（04b9e2b7@11-24T13:33）。
     - 对 Section II 的 where 从句写法："这个写法可以"（04b9e2b7@11-25T03:00）。
     - 对 A-3："这次内容不错"（04b9e2b7@11-25T03:50），但表达仍要改。
     - 对 A-1、A-2："不错，就这样做"（04b9e2b7@11-25T03:39）。
   - 作者认可助手"保持原文不改"的判断：节首 "In this section, a novel ILC framework is developed… The structure … is illustrated in Fig. 1." 与范例 L09 同构。
9. 对 Codex 的审查意见做交叉独立判断
   - 作者的指令："独立判断每项审核意见是否成立、每处修改是否必要，最终保留…真正所需的修改项"（04b9e2b7@11-24T14:44）。
10. 实事求是的自检
    - 助手承认"打补丁"，并指出"摘要的职责是用概念概括正文，不要求和正文逐字一致"（067ebd5d@11-23T14:40）。
    - 这一点在方向上被作者接受，作者进一步要求用"记忆"并加前置语区分 [6]。

## 2. 作者否定的写法 → 规则

### 逻辑组织
- 贡献/说明方法优势时，要从问题自然延伸出为什么需要这些方法，不能写成"组合模块"或"三个前提被去掉"。
  - "很多方法都是组合的，但是它是从问题中自然延申出为什么需要这些方法"（aa9c4ed8@11-20T13:46）。
  - "你上来就写三个前提以及本文去掉了前提，这很奇怪你懂吗？"（aa9c4ed8@11-22T04:08）。
  - 作者否定"III-0 改的不好，就很像组合拼接"（04b9e2b7@11-25T03:39）。
- 要写顶刊式的科研增量/理论优势，不要写小的实现层指标。
  - "你关注的方向就不对…'收敛速度：换一个更能说明问题的指标''调参负担和超参数敏感性'，这也太小了"（aa9c4ed8@11-20T14:05）。
  - "不是[6]自己承认有哪些你就只关注哪些，论文往往会弱化自己的弱点"。
  - 要求先把理论优势分析清楚。
- 不要描述推导内部的细节当作优势。
  - "'GP 预测和轨迹跟踪决定了附录 A 中最终误差界的两项…'这种内容就不该出现"（aa9c4ed8@11-22T04:05）。
- 修改要自然，不要打补丁，不要像在回应审稿人。
  - "目标是…得到一篇更好更专业的论文，而不是在论文里回应审稿人的意见"（aa9c4ed8@11-22T09:46）。
  - "这是打补丁！"（aa9c4ed8@11-22T09:50）。
  - "不是在正文里与审稿人讨论本文与[6]的区别"（067ebd5d@11-23T09:53）。
  - 正文按本文自己的逻辑写，说服审稿人放 Response。
  - 在原句末尾挂半句来补术语是补丁："这个明显像打补丁，写的不符合顶会顶刊标准"（067ebd5d@11-23T14:37）。
- 句与句之间要有逻辑衔接，不突兀。
  - "一句话接着一句话，不要突兀"（aa9c4ed8@11-22T11:18）。
- method 小节开头，不要用助手自拟的"The gradient terms in (18) depend…"这类句式。
  - 作者的疑问："method部分的小section的第一句话会是…吗？例 3和例 4原本的写法是我在顶会顶刊中见过的，简洁准确的说明这一节的内容"（aa9c4ed8@11-22T10:08）。
  - 规则：节首写"一句交代本节建立什么 + 一句指向结构图"，能用原文就保留。
- 小节开头仅写 "Following the GP-based impedance learning in [6]" 不够。
  - 要先写一句实际情况，再接目的从句，并保持简洁专业："此处还是得先写一句实际情况，再接目的从句"（aa9c4ed8@11-22T10:28）。
  - 作者另一次的表述："需要学习一类顶会顶刊以'目的从句 + 设计（目的里带出原因）'开头"（aa9c4ed8@11-22T10:23）。
- 引言/贡献里的核心点要用"一个概念点出方法本质"，同时与 [6] 的共有结构要区分开。
  - "比较高级的写法是用一个概念点出方法的本质…'记忆'是一种比较好的包装方式，但与[6]共有结构，那你可以略作调整…加点前置语"（067ebd5d@11-23T14:40）。
- 概念顺序：先定义再使用（助手自己发现 III-A 假设 3 先于样本块定义，作者对此未反对，且接着让"一点一点讨论"）。
- 为避免显得拼装，不要在贡献点里堆机制细节。
  - 助手总结的作者标准："不写极限情形这类性质陈述，也不罗列机制细节"（165496ae@07:51，作者接受后要求改为条列）。
- III-A 对 ILC-informed 只一笔带过，可稍微写清、写进公式，但不能大肆添加内容，因为后续要压缩篇幅（067ebd5d@11-23T09:53 后的作者判断）。

### 表达用词
- 总原则：句型句式朴素，用词符合本领域写法，不瞎写。
  - "通用原则是朴素且简洁，句型句式要朴素，用词要符合本领域的写法"（aa9c4ed8@11-22T09:50）。
  - "表达要符合顶会顶刊要求，句型句式朴素且用词准确，不能瞎写"（aa9c4ed8@11-22T11:18）。
- 不要啰嗦，不要防御性、为严谨而严谨。
  - "你有些地方写的太防御性且啰嗦了"（aa9c4ed8@11-22T11:06）。
  - "不要为了严谨而丧失专业性和可读性"。
  - 具体被点名：III-A 修正计算开销增加的原因（要改回原文）；引言"ILC 的数据特点与 SOGP 的局限"写得啰嗦且表达不到位。
- 助手写出来的"说明/解释过程"的句子不像顶刊。
  - 否定一个引出句同时塞"近似、吸收常数、代入"三个动作："读起来像在解释推导过程，顶刊不会这样写"（助手自述，作者随后 pass 修改项 3，04b9e2b7@11-25T02:53）。
  - 作者："修改项 3，写的太啰嗦，顶刊method部分不是这种表达"（04b9e2b7@11-25T02:50）。
- 不要写 "see xxx"。
  - "例 4居然还写'see xxx'"（aa9c4ed8@11-22T09:50）。
- 少用 such、this。
  - "要关注表达，句型句式朴素，而且少用such、this"（04b9e2b7@11-25T03:50）。
  - 助手后续改成直接写出所指对象，并去掉 thus。
- 不用 "here"。
  - "一般不用here吧"（04b9e2b7@11-25T02:55）。
  - 作者要求整体看 where S 和 S=[…] 两句，用一个 where 从句写全：是什么、取值、为什么。
- 不用口语化/指向公式的说法，如 "the term in parentheses"。
  - "表达不专业，如the term in parentheses"（04b9e2b7@11-25T04:02）。
  - 助手改为给有含义的量定义符号并用 where 从句，仿 R13。
- 不用分号，不写 rather than 之类的防御性解释，少写 threshold（助手总结的作者标准，aa9c4ed8@11-20T14:58；作者随后说"按要求写吧"，视为接受）。
- 关键量写成"含义 + 符号"。
- 文献关系句用方法做主语，如 "The IL-SOGP method in [6] incorporates …"（同上标准）。
- 避免 "a phase-consistent sample block" 这类写法听起来不专业/不高级。
  - "'a phase-consistent sample block'这种要写吗，是否专业"（165496ae@08:13）。
  - "phase-consistent sample block around t from iteration j−1，你明白我的意思吗，不高级"（04b9e2b7@11-25T03:57）。
- 不要写"准确但不高级"的句子，要准确且高级。
  - "我的想法很朴素，就是准确且高级，而且目前写的准确但不够高级，显得很low"（04b9e2b7@11-25T03:45）。
- 具体不专业措辞被指出：
  - "tracking current updates while preserving the impedance propagated from the previous iteration"：没有顶刊感觉。
  - "To exploit the impedance parameters learned in both the previous and current iterations"：不准确或不专业，"不太符合顶会顶刊的逻辑"。
  - "将 fast-AGP 引入 [6] 的基于 GP 的阻抗学习中"：很怪，不够准确。
  - "使每次迭代的阻抗修正量有界，且与梯度大小无关"和"在跟上当前迭代更新的同时保留前一次迭代的阻抗；并分析了由此得到的…稳定性"：不像顶刊摘要写法。
  - 摘要里不用 "classical IL-based impedance control method"，改回 "existing"。
- 术语统一：同一概念全文同一用词。
  - 助手改用 "time instant" 代替 "phase"，作者未反对，但后来 "phase-consistent" 仍作为已命名概念被保留。
  - 作者否决助手一些过度术语分层，称为"不是特别关注"（04b9e2b7@11-24T13:41）。

### 内容准确
- 内容要准确、简洁、专业；比较对象和事实不能错。
  - "内容要准确且简洁，而且要专业"（aa9c4ed8@11-22T11:18）。
- 准确是前提，在准确的前提下再包装。
  - "只要准确就行了，因为我们要包装，而且是在准确的前提下包装的更高级"（067ebd5d@11-23T09:05）。
- 贡献点不超出证据：作用只写有表/实验/命题支撑的部分（助手总结作者标准，165496ae@08:03，作者随后接受）。
- 作者纠正助手对审稿意见的误读：
  - 审稿人 4 并不反对 AdamW，比较对象仍是 [6]："他说的是'相较于文献 [6]'…就算我用adamw也可以"（067ebd5d@11-23T09:39）。
- 拿不准时先看范例，不要为形式严谨而加内容。
  - "在保证达到顶会顶刊写作标准的同时保持简洁，而不是为了追求形式上的严谨和完整而过度补充内容"（04b9e2b7@11-24T14:44）。
  - Codex 建议补的内容要独立判断是否必要。
- 摘要里不要写没有依据或过度声明的内容。
  - 作者提出："如果有过度声明，也要删或者改"，并认为 reduces computational complexity 可以干脆不写（067ebd5d@11-23T09:53）。
  - 结论中的 "noise-resilient" 无依据要删。
- 不要改公式：（04b9e2b7@11-25T04:04）"公式别改啊"，只改文字。
- 不要随意删原来的符号说明，需要说明为什么删：
  - "之前的ν(t)的说明为什么要去掉"（04b9e2b7@11-25T03:00）。
  - "不需要说明遗忘因子吗"（04b9e2b7@11-25T04:02）。
- 压缩的优先级：核心逻辑和内容不能省到看不懂；审稿人 4 本轮要求补的内容和核心内容不压缩；其他再压缩（04b9e2b7@11-24T13:41）。
- 原文不达标的地方也要指出，且只做最小改动；原文没问题的不要动。
  - 作者："原本很多内容写的很对，我只是纠正了其中不太对的地方"。

### 输出格式与沟通
- 汇报格式固定：原文（带上下文）、翻译、修改稿、翻译、一句话原因。
  - "你没有按照规定格式输出你所学习的贡献原文"（067ebd5d@11-23T08:43）。
  - 方法部分：逐处汇报，带上下文的原文及准确翻译、修改稿及准确翻译、修改原因，由作者逐项决断（04b9e2b7@11-24T14:44）。
- 原因要写明参考了哪篇范例、它怎么写、所以这里怎么写；分析要落到具体段落和原句，不能泛泛总结。
- 表达要清晰；复杂的要求要用条列式。
  - "以条列式写出，你这个表达不清晰"（165496ae@07:51）。
- 一次讨论一部分、逐点确认，不要一次改太多、改来改去。
  - "我们先不要改来改去，我们先去梳理要求和标准"（aa9c4ed8@11-22T11:18）。
  - "我们每次讨论一部分"（04b9e2b7@11-25T03:39）。
  - "逐个讨论，这一步只看摘要"。
  - "一次写一条response"（aa9c4ed8@11-20T14:58）。
- 先说明理解，再动手；理解有偏差作者会纠正，要重新输出完整的"目标状态"。
  - "请你重新输出完整理解，直接输出目标状态即可"（04b9e2b7@11-24T13:41）。
- 作者喜欢要求助手"自行检查是否存在该问题"，要实事求是。
  - 例："请你自行检查是否存在该问题。然后简洁给出正确的流程和标准"；"你自己检查一遍…实事求是分析"。
- 分析问题时要独立判断，不迎合。
  - "请你独立分析判断是否是这样？"（067ebd5d@11-23T09:06）。
- 不要把审查中遇到的实现与论文不一致当作大问题："顶刊正常的情况，无需大惊小怪"（04b9e2b7@11-26T05:37）。

### 流程（范例学习、取证、确认）
- 改写前必须读范例，且学得足够多：
  - 作者要求读 18 篇贡献原文（paper_contributions_original_english.txt）、academic-writing-skill 里的 10 多篇、top-researcher-skill 里 20 多篇；
  - 之后在 Method 里扩展为 27 篇顶刊加 19 篇写作论文，统称"范例"。
  - "你学习的贡献点范例不够多，不能光看那三篇，还有18篇中的其他15篇学习了吗？"（067ebd5d@11-23T08:51）。
  - 作者最终希望做到"信手拈来"。
- 范例学习要对准当前任务的功能：学贡献点就只学贡献点怎么包装，不学其他部分。
  - "学习的一定是其贡献点写法…其他部分不要学习"（165496ae@08:18）。
  - 学 method 则找同一功能段落连续阅读："不是关键词命中的句子"（助手对流程的总结，作者确认"对，按这个流程重做 A-3"，04b9e2b7@11-25T03:42）。
- 逻辑和表达都要模仿，不能只模仿逻辑（04b9e2b7@11-24T13:41）。
- 选范例要选写得好的，不要模仿本身怪的范例。
  - "不要模仿 A GAS ADS learning approach 这个贡献点写法，而且你模仿的这篇本身就写的比较怪"（165496ae@08:10）。
- 写之前先搞清要写什么，按原文判断，不必看代码：
  - "弄清本文算法应该怎么讲时不需要看代码，[18] 和 [6]也不需要看的过多，因为当前提交的原文已经写的较为清楚了"（04b9e2b7@11-24T13:41）。
  - "我认为你首先需要根据我的root原文，搞清楚贡献点1到底要写什么"（165496ae@07:53）。
- 参考父对话梳理要求和标准，而不是重新猜："梳理并弄清楚我的要求和标准到底是什么"（165496ae@07:47）。
- 修改后先确认再写入，写入时修改处标蓝，并且再检查全文：
  - "写入root.tex，修改处标蓝，然后再把全文检查一遍整体和每个section是否达到分析过的这些顶会顶刊标准"（067ebd5d@11-23T09:18）。
- 查证事实：助手查代码核实 K-means 数据来源等；作者没有否定这类取证（aa9c4ed8@11-22T11:06，只是否决了过度防御）。
- 让助手分析"整体和每个 section 到底哪些要改"，并区分必须改与可不改（067ebd5d@11-23T09:41 起）。
- 助手不要把"为了回应审稿意见"当目标；评判标准始终是顶刊标准。
- 子 agent 没出结果时，缩小范围自己做（作者接受："可以，按这个范围重写A-3"，04b9e2b7@11-25T03:45）。

## 3. 被认可的英文句子/句式，与被否定的短语

### 认可或定稿（逐字可见）
- 引言核心句（助手提出，作者认可方向）：
  - "However, in ILC, the states … recur …, while … are updated"（句式）。
- 贡献点1 定稿方向，作者说"现在的创新性和高级感和内容准确性都达标了"：
  - "In contrast to the SOGP in \cite{ILSOGP2024,CAA}, which selects data by novelty in the kernel space, an ILC-informed fast-AGP is designed to organize impedance data along the iteration domain, such that its prediction can retain the previous-iteration impedance of the ILC in \cite{ref19} without sacrificing current-iteration updates. Thus, fewer learning iterations are required."
  - 之后表达改为 "can follow current-iteration updates while preserving the previous-iteration impedance of the ILC in \cite{ref19}"（语料常见 "follow … while preserving …"，T03、T01）。作者随后让写入 root.tex，视为接受。
  - 可借鉴的句式：
    - "In contrast to [x], which …, … is designed to …, such that …"（来自 C01、07-2）。
    - "Thus, …" 句写有证据的作用（14-1）。
- Method 小节开头的两句结构（P17）："In practical interaction, … which are difficult to … [R3], [R4]. To account for these unknown dynamics, a compensated RBFNN (CRBFNN) controller is developed to …"
  - 这是"先写实际情况，再用 To account for … 引出设计"。作者对此没有再否定。
- III-A 命题前后各一句说明"为什么"和"意味着什么"（S5）。作者："基本上写的ok"。
- Section II：
  - 节首原文 "In this section, a novel ILC framework is developed, integrating …. The structure of the proposed ILC framework is illustrated in Fig. 1."，与 L09 同构，保留。
  - 引出句只写 "Based on (10) and (11), the update law in (8) becomes (12)"，β′ 放进式后 where 从句，仿 L03（作者对此 pass）。
  - 加权矩阵一个 where 从句写全三件事："where S=[W_x 0 W_f] is the output weighting matrix, which balances trajectory tracking and integral force tracking through W_x and W_f"（译文可见，作者说"这个写法可以"）。
- 引理含义句："the update is insensitive to the scale of the output weighting matrix and the impedance correction in each iteration is bounded regardless of the gradient magnitude"（助手提出，作者在该轮主要批评冗长防御，未单独夸；不能算已认可）。
- III-C 一句话动机："Different from model-based adaptive control, which requires the regressor of the robot dynamics, the CRBFNN approximates the unknown dynamics online without such a regressor."（同样，作者未单独确认）。
- 摘要定稿方向：
  - "By organizing the data along the iteration domain, the model serves as a recency-weighted and phase-consistent memory of the learned impedance, supporting real-time updates with each new observation."
  - 作者仍嫌"有点啰嗦，逻辑和表达上对其范文的摘要写法了吗"，所以这是未定稿；认可的是"用概念（记忆）+ 前置修饰语把共有结构变成独有概念"的思路。
- 摘要句式认可：
  - "Compared with existing IL-based impedance control methods"（作者要求改回 existing）。
- 摘要职责：用概念概括正文，不要求逐字一致（范例 R13 "learning a stability certificate"、T01 "bridges these paradigms"）。
- 结论的局限一句如实写："Moreover, the per-step computation of fast-AGP is higher than that of SOGP."（助手提出，作者此处只评摘要，未评这句）。

### 被否定的措辞（逐字可见）及原因
- "Following the GP-based impedance learning in [6]" 单独作开头：符合范例写法，但审稿人不会满意，要先写实际情况再接目的从句（aa9c4ed8@11-22T10:23）。
- "The impedance update in (16) requires the robot to track …" / "The gradient terms in (18) depend …" 作 method 小节首句：作者质疑它是否真是范例写法，改回"目的 + 设计"（aa9c4ed8@11-22T10:08）。
- "to enable generalization, accelerate convergence and support real-time updates"：原文表达这一类是作者说"很到位"的原文，助手不应大改（引言中；aa9c4ed8@11-22T09:46）。
- "an ILC-informed Fast Adaptive Sparse Gaussian Process (fast-AGP) is developed from the adaptive sparse GP in \cite{ref26} by introducing a phase-consistent sample block from the previous iteration, such that the impedance information propagated by the ILC recursion in \cite{ref19} can be preserved under recency-weighted updates.": 过长、不专业，逻辑也不好（165496ae@08:13）。
- 带 "A GAS ADS learning approach" 式写法的贡献句 "… is developed for impedance learning based on the GP-based iterative impedance learning in \cite{CAA}. Unlike \cite{CAA}, fast-AGP retains …; thus, …"：没有顶刊感，范文本身怪（165496ae@08:10）。
- "an ILC-informed Fast Adaptive Sparse Gaussian Process (fast-AGP) is designed for impedance learning such that the impedance information propagated by the ILC recursion … can be preserved. Thus, …"：作者"还是觉得怪怪的"（165496ae@08:15）。
- "tracking current updates while preserving the impedance propagated from the previous iteration"：没有顶刊感觉（067ebd5d@11-23T09:06）。
- "To exploit the impedance parameters learned in both the previous and current iterations"：不准确/不专业，逻辑不像顶刊（aa9c4ed8@11-22T10:29）。
- "the velocity term is not used"（解释 S 的取法）：表达和内容都不对，应为一个短句说明 S 为什么这样选（04b9e2b7@11-25T02:53）。
- "Here, …"：method 里一般不用 here（04b9e2b7@11-25T02:55）。
- "the term in parentheses"：不专业（04b9e2b7@11-25T04:02）。
- "represents its similarity"、"incorporates prior knowledge"（助手批评的原文说法，作者随后只说"这次内容准确"但要求"公式别改，原本的那些符号解释需要吗？"）：作者关心的是符号解释是否多余，需按顶刊标准判断。
- "phase-consistent sample block around t from iteration j−1"：不高级（04b9e2b7@11-25T03:57）。
- "Such recency weighting …"、"To preserve this information"、"thus form"：含 such/this/thus，要直接写所指对象。
- 摘要里的 "so that fast-AGP acts as an iteration-domain memory …"（挂半句到 III-A 补术语）：打补丁。
- "iteration-domain memory" 直接沿用：作者要求加前置语与 [6] 区分，不能放弃"记忆"这种包装。
- 摘要中文意译 "使每次迭代的阻抗修正量有界，且与梯度大小无关"：不像顶刊摘要，无高级感和创新感（067ebd5d@11-23T14:12）。
- 结论里放不该出现的内容（助手把细节堆进结论）：作者："你总喜欢写一些不该出现在这些位置的内容"。

## 4. 针对不同 section 的特殊要求

### Abstract
- 不需要写出 SOGP，只写 ILC-informed fast-AGP 好在哪里，一句或半句即可（067ebd5d@11-23T09:53）。
- 可以不写 "reduces computational complexity"，因为不再只对比传统 GP；过度声明要删或改。
- 不引文献，不写 classical/具体对比方法名，用 "existing"。
- 用一个概念点出本质（"记忆"），带前置修饰语与 [6] 区分；职责是概括而非复述正文。
- 句子要紧凑，要对照范文摘要的逻辑和表达，不能啰嗦（067ebd5d@11-23T14:41 最后一问）。
- 顺序与贡献点一致。

### Introduction
- 原文已写得好，只补缺的核心句，不重写；简洁、逻辑清晰（aa9c4ed8@11-22T09:46）。
- 无需说明固定学习率等助手自加的细节。
- 引言中与 [6] 的关系段落可保留；CRBFNN 动机已在 III-C 写时引言不再重复（aa9c4ed8@11-22T10:08 助手判断，作者认可"非常好"）。
- 修改以不增加篇幅为前提（作者后续任务是压缩）。

### 贡献点（contributions）
- 流程：先学大量范例的贡献点包装，再改（见第2节"流程"）。
- 内容：必须点名 [6]（审稿人指出漏了），并写清相对 [6] 的方法价值，保留 [18]。
- 包装：用概念层对比（原理对原理），不罗列机制细节，不写"极限情形"这类性质陈述；作用只写有证据的部分。
- 贡献点要"简短、准确、专业、有顶刊感"，长度与范文相当（约 50 词）。
- 创新性、高级感、内容准确性各自单独评估；"准确且高级"。
- 比较对象选最自然最接近的工作，不必刻意拿 [6] 比较（贡献 (ii)、(iii)，助手 11-23T10:05 方案，作者说"我们先一点一点讨论"，未否决）。
- 作者对 (ii)（AdamW）的纠正：比较基准仍是 [6]，审稿人并不反对用 AdamW。

### Method
- 总目标：达到顶刊水平；拿不准先看范例在同一位置写什么、怎么写，逻辑和表达都模仿。
- 分析深度要落到具体段落和原句。
- 能用原文句型就用原文，最小改动；原文准确但不高级时才改写（A-3）。
- 小节开头：目的/实际情况 + 设计；"In this section, … developed … structure illustrated in Fig. 1" 这类原文可保留。
- 符号说明：用一个 where 从句写全"是什么/取值/为什么"；有含义的量定义符号，不指着公式某部分；不要啰嗦解释每个核项；不要改公式；删前要说明理由。
- 引出推导的句子只写 "Based on (a) and (b), … becomes (c)"，常数去向放 where 从句，不把推导动作塞进一句。
- 引入核心新机制的段落结构：局限 → 构造 → 公式 → 作用（范例 R13、C01、L09）。
- 压缩：核心内容与本轮审稿人要求补的内容不压缩，其他附带内容再压；定理证明细节可移到附录，但不能把条件压到不成立（助手发现 K_p>1/2 等压缩不成立，作者要求按顶刊标准判断是否必需）。
- 命题/引理后配一句含义句；方差等条款范围要写准。
- 实施方式：Codex 的建议要交叉审核，只保留真正必要的。

### Experiments
- 本 chunk 作者只在设计层面有要求：
  - 为美观，J 从同一起点出发，不同方法第 1 轮的 J1 和最大单步计算时间应一致；fast-AGP 与 SOGP 第一轮用传统 ILC，作者追问"根据顶会顶刊标准以及美观性，我们到底应该怎么搞"（04b9e2b7@11-26T12:11）。
  - 对比公平：各方法合理调参，不强制相同学习率；结果可信、异常能解释；两种排序（Proposed > IL-SOGP > ILC 或 Proposed > ILC > IL-SOGP）都可接受，后者需解释 IL-SOGP 的局限并用实验验证（35fee472@11-29T11:55）。
  - 实现与论文不一致属顶刊正常情况，如实摸清即可（04b9e2b7@11-26T05:37）。
- 实验部分的写法要求本 chunk 内未展开（作者说"实验部分先不看"）。

### Response letter
- 一次写一条 response；逻辑和表达要与作者第三轮 response 和江的 TIE response 对齐（aa9c4ed8@11-20T14:58、15:04）。
- 助手总结的写法（作者"按要求写吧"）：
  - 第 1 段参照 TIE S09，先借审稿人的话承认事实再报告修改；
  - 如实承认"迭代更快、单步更贵"的权衡；
  - 框内/摘录文字要具体，不写抽象的"三个问题"；
  - 动机细节留给对应意见的回复，避免重复。
- 论证要专业有理有据地回应创新性质疑：作者要求参考范例如何面对创新性质疑，并从顶级研究者角度分析（aa9c4ed8@11-22T04:05）。
- 说服审稿人的论证放在 Response；正文不与审稿人讨论（067ebd5d@11-23T10:05 助手原则，作者此前明确要求正文不回应审稿人）。
- 事实标注：数值和实验设置要核对代码或上一轮回复，并向作者列出需确认的项。
- 公式编号变动后，回复里的编号要同步。
