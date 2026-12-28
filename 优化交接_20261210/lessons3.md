# 作者写作经验提取（chunk3，2026-11-25 至 2026-12-09）

说明：引文为作者原话（[U]），时间为 session 时间戳（月-日 时:分）。仅依据 chunk3 文本，未做推测。

---

## 1. 作者满意的做法/流程

作者明确认可（或基本认可）的情形，及其之前助手做了什么：

1. 「这次还行」「我觉得这次写的很好，但是仍然有点难懂」（12-09 10:41）
   - 前序：助手先把 Method 开头的三句骨架（做了什么 / 局限及原因 / 本文做法）列成中文，作者说「可以，按范例句型写英文」（10:29）；随后助手用 P03 的三步（前人做了什么 → However + due to ignoring → In this paper）写出英文。
   - 做法要点：先定中文逻辑骨架 -> 作者确认 -> 再套范例句型写英文；每句注明仿的哪条范例原句。
2. 「这次逻辑基本上对了」（12-09 11:15）；「除了这句……其余都ok」（11:21）
   - 前序：助手把句子拆成"优势 / 问题 / 后果 / 解决办法"四个功能，每个功能占固定位置，并写明各句对应的功能。11:21 版本第 2 句补上了"为什么会累积"的原因（each update is inherited by the next instant），作者只否定了最后一个从句。
3. 「写的很好，我只是略微有点疑问」（12-09 14:04，III-A 条件集段）
   - 前序：助手给出原文 + 修改稿 + 译文 + 一句修改理由 + "随之要改的地方"清单；先条件集后预测的顺序使预测有了"以什么为条件"的依据，并删去重复说明和补丁句。
4. 「这个逻辑基本正确」（12-09 14:17）
   - 前序：助手承认上一版第 2 句是错的（ILC 只沿迭代学习，时间维来自 GP 在相似状态间的共享），改后给出三句中文逻辑，并说"如果还不对，请你用中文写出你心中的这三句，我照着改成英文"。
5. 「这次我扫了一眼，有小瑕疵，不过还行」（12-08 17:09）
   - 前序：作者前两次批评格式（未加粗、废话多）；助手改为"原文 + 译文 + 修改稿 + 译文"的对照格式，只列标题与首句，证明正文沿用前文并写明"内容不变"。
6. 「逻辑基本正确，但细节真的对吗？」（12-09 10:04）：助手把 Method 开头改为"性质 -> 对 GP 的要求 -> 本文方案"的链，并用公式把链画出来；作者认可逻辑链，仍嫌写得多。
7. 「这个可以作为skill的改进方法，后面再优化。现在先回到正文修改」（12-09 09:12）：助手诚实说明"不能真正自我改进，只能靠文件（skill、memory）形成循环"，并提出"提炼指南 -> 自查 + 独立子代理挑错 -> 作者纠正写回"。
8. 作者对 Response 流程的肯定回忆（12-08 07:32）：「先与我逐条揣摩审稿意见，然后等待确认后模仿范例response写法开始写……一段一段写？……逻辑和表达从各个层面上对齐范例，就像是出自同一个人之手」。助手随后还原的有效循环：你给逻辑 -> 列范例原文模仿 -> 中英对照 -> 你逐句改。
9. 助手主动认错并修正事实后，作者没有再追究（如 11-25 14:06 指出"the replacement of inducing points"两种算法都有，不能作为原因；12-09 11:10 承认"新颖度维护不是根因"）。

---

## 2. 作者否定的写法 → 规则

### 2.1 逻辑组织

- 规则：先把"问题 -> 改进"用几句话讲清，不要铺一大堆杂项。
  - 「最终的问题-改进到底是啥，其实就是几句话就能写清楚，准确清晰简洁，不要写这么一大堆杂七杂八的内容」（12-08 15:26）
- 规则：未采用或属于工程层面的内容不进正文（去掉回拉、按力检索自我抵消等）。
  - 「有些最后没采用或者不需要放入正文，比如去掉回拉，比如'按力检索造成学习自我抵消'是工程问题吧？」（12-08 15:26）
  - 「这是算法改进还是工程优化……比如镜像下降就不在method部分写」（12-08 11:25）
- 规则：不要什么都放入正文（命题、引理）；只放核心保证，设计细节用一个目的从句。
  - 「你不能什么都放入论文，比如命题1（b）到底是什么呢……你总是喜欢写一大堆命题，但后来都被我否决了，因为之前那些放入正文不合适，而且顶会顶刊也没有这么写的」（12-08 15:00）
  - 助手随后核对：11-25 已删 III-A 命题 1、III-B 引理 1；范文 R13、K16、L02 只给核心保证。
- 规则：Method 一个 section 要有整体逻辑，不能只改一段。作者给出的 Method（III-A）顺序：一句为什么用 GP -> 一句 [6] 的问题 -> 因此引入 ILC-informed fast-AGP -> 具体做法；并问条件集放在哪里（作者理解：先 GP 建模，再用 GP 预测更新阻抗，再用 S_tot 更新 GP）。
  - 「从整个section的逻辑组织层面，我认为逻辑不顺」（12-09 09:31）
  - 「我不清楚这一部分在整个section处于什么位置，以及逻辑是什么」（12-09 09:15）
- 规则：分析范例要看 section 的整体逻辑，不能只读一段。
  - 「现在要分析的是method的section的逻辑要怎么写，你光看一段干什么」（12-09 09:39）
- 规则：指出前人（如 IL-SOGP）的问题，是为了自然引出本文方法；问题与对策要一一对应、顺。
  - 「讲il-sogp的问题是为了自然的引出proposed，你觉得这个逻辑真的顺吗」（12-09 11:10）
  - 「你没有点出来sogp为什么更新会沿时间累积」（12-09 11:17）
- 规则：要说明"为什么必须用 fast-AGP 而非 SOGP"、怎样解决问题，以及要把难懂概念（相位滞后）讲得易懂。
  - 「为什么必须是fast-agp而非sogp没有说明；其次，到底用什么方法解决过度继承也写得不好；还有，相位滞后晦涩难懂」（12-08 15:31）
- 规则：创新点要写出来，哪怕方法（fast-AGP）不是自己提出的，也要写出"用得好、用得自然"。
  - 「虽然fast-agp不是我提出的，但是我们用的好、用的自然，你要写出创新性」（12-09 14:04）
  - 「直接写怎么用，而无需先写它原本怎么用，然后我们怎么扩展？」（12-09 14:04）
  - 「你对此处的创新点如何表述也不理解」（12-09 14:21）
- 规则：每个模块分"方法本身"和"理论"两层来梳理改进（作者自己的结构）。
  - fast-AGP：Method 是对称块改前向块；Theory 是跨轮继承/降噪、前向块抵消相位偏差、GP-ILC 收敛性（12-08 11:25 / 14:12 附近）。
- 规则：附录只放必要内容；作者认为是：复杂度（审稿人提了）、外环完整收敛性、CRBFNN 稳定性；AdamW/fast-AGP 并入"外环完整收敛性"。
  - 「为什么是式 (adamw) 的收敛性分析，难道不是外环完整的收敛性分析吗」（12-08 16:58）
  - 「我想证明的就是ilc融入终版的fast-agp和adamw方法后仍然能收敛，到底是不是证明这个啊」（12-08 16:11）
- 规则：消融实验的取舍与基线要对照顶会顶刊标准，且作者要的是单一明确结论。
  - 「应该是哪种符合顶会顶刊标准，就用哪种」（12-07 13:06）；「消融实验需要这么多吗，这符合顶会顶刊标准吗？」（12-07 13:39）
  - 「fast-agp的消融到底与sogp对比还是与无gp对比呢……顶会怎么做的呢，审稿人的审稿意见怎么说的呢（原文）」（12-07 13:46）
  - 「消融的表格顶会一般怎么填？……proposed，去掉模块a，去掉模块b这几行具体填啥」（12-08 14:18）

### 2.2 表达用词

- 规则：必须简洁，一句只说一件事，不在句末挂 "and thus…"、"so…"、"which…" 从句。
  - 「不行，太啰嗦了」（11-25 14:06）；「还是太啰嗦，而且这根本不是顶刊写法」（12-09 10:12）
  - 助手自述上一版问题："一句话里塞了两三层意思，又在句尾挂 'and thus…'、'so…'、'which…'，还用了 anchor、retrieve 这类生硬的词"（12-09 10:25，作者未反驳但仍不满意）
- 规则：Method 开头首段篇幅控制在 50~80 词，把逻辑准确简洁清晰说完。
  - 「如果首段放在method部分，不能写的这么啰嗦，50~80个词就应该把这个逻辑准确简洁清晰的说清楚……这才是顶刊method开头部分的要求」（12-09 10:58）
  - 「这种表达明明三四行就能写完，准确清晰简洁」（12-09 10:07）
- 规则：要"专业但专业的人看得懂"。
  - 「写的需要很专业，但是也需要让专业的人看懂而且尽可能简洁清晰的把逻辑说明白」（12-09 10:42）
- 规则：避免"扎眼"的啰嗦短语和自造说法。被点名的有：
  - "the previous-iteration impedance at the same time instant"：「这个表达极其扎眼」（12-09 10:50）
  - "the ILC updates the impedance at each time instant from its value in the previous iteration"：「极其扎眼」（12-09 11:10）
- 规则：要"高级感"，不能口语/拼凑。
  - 「which predicts the impedance from the previous iteration at the same time instant while sharing it among adjacent time instants. 这个表达很不高级」（12-09 11:15）
  - 「'learn the impedance along iterations and share it along time.' 不高级，你懂不懂什么叫高级感」（12-09 11:17）
  - 「这个逻辑对，但是不高级，而且不简洁，还不如上一版」（12-09 11:19）
  - 「你对本文方法认识不深刻啊，不高级」（12-09 11:21）
  - 「我觉得不够高级，你觉得呢？先讨论一下」（12-09 14:19）
- 规则：用词要朴素。
  - 「adjacent这个用词不够朴素」（12-09 11:15）；助手改为 successive 后作者没再批评该词。
- 规则：不过度批评前人。
  - 「'over-update'把对方批评的过头了」（12-09 11:00）
- 规则：不要无依据套用 "Inspired by"。
  - 「我们不是受[6]启发」（12-09 10:34）
- 规则：术语写全称，不写缩写口语。
  - 「GP写成高斯过程方法」（12-09 10:34）；「开头仍然用Gaussian process methods」（12-09 11:04）
- 规则：不要把作者否决的"理由句"放进 Method（如 "Since the window contains the samples before $t$, the block is taken from…"）。
  - 「这个理由写的很差」（12-08 14:53）；目的从句并入已有句子是更优解（见 §3）。
- 规则：Method 里不能放不需要的"二次解释/复述保证和条件"。
  - 「你还是写了很多废话，比如……'若有效增益比有界……阻抗参数本身的收敛性不能保证……'」（12-08 17:05）
- 规则：同一术语不要在相邻段落重复（助手自查的冗余，作者对此提出整体逻辑重排而非局部删）。（12-09 09:31）

### 2.3 内容准确

- 规则：不能把没核实的事当结论；先核对运行记录/原文再下结论。
  - 助手自认：「第二条说'已经是 [6] 口径的 2×2'是错的，我只看到代码里有这些方法名就下了结论，没有核对运行记录」（12-07 13:06 A-tail；作者随后要求按顶会标准重新分析）
- 规则：引文必须和描述一致。
  - 助手发现：「贡献 (ii) 把 [Pierallini2023] 称为 'gain-selection-based'，引言里却把它描述为前馈 ILC」（11-25 13:59）
  - 「III-A 写 'higher than that of the SOGP in \cite{CAA}'，但 CAA 是 [6]，SOGP [5] 是 ILSOGP2024」（12-08 11:25 任务描述）
- 规则：摘要中的对比对象要与实际实验一致。
  - 「摘要写的是'相比现有 IL 方法'，但目前的泛化实验只和 [18] 比过」（11-25 13:59）
- 规则：声称要有出处，不凭印象；作者怀疑助手没有真正分析就下判断。
  - 「顶会顶刊中到底是怎么写的你分析过吗，我从你的汇报看不出来你是分析过再判断的」（12-08 15:03）
- 规则：收敛/理论结论只写证明能支撑的强度（条件性、局部），不写全局，不新增命题编号。（助手计划 12-08 16:11，作者认可方向，但嫌啰嗦）
- 规则：方法关系要如实归属（[18] 的框架与更新律，[6] 的 GP 结构，本文换成 fast-AGP + AdamW + CRBFNN）。（12-07 13:46 / 12-08 14:27，作者要求先厘清再写）
- 规则：事实性错误（如"时间维是 ILC 的学习维度"）一出现作者就会指出，ILC 只沿迭代学习，时间维来自 GP 在相似状态间共享。（12-09 14:17 助手自认）

### 2.4 输出格式与沟通

- 规则：汇报必须简洁，找得到核心点，不要长篇铺陈。
  - 「你写的太啰嗦了，我找不到核心点」（12-07 13:46）
  - 「太啰嗦了，到底是啥，准确简洁清晰说明」（12-08 15:08）
  - 「你写的过于啰嗦」（12-08 14:12）；「还是过于啰嗦，我看到这么一大段文字就头疼」（12-08 15:26）；「真啰嗦，不想看」（12-08 15:44）
  - 「看不懂啊，你这个没讲清楚，而且啰嗦，不符合我的阅读理解习惯」（12-08 15:02）
- 规则：公式要渲染，不要用 LaTeX 原文展示给作者看。
  - 「公式也不用latex形式展示，看起来很难受」（12-08 14:12）
- 规则：改稿呈现格式 = 原文 + 译文 + 修改稿 + 译文，修改处加粗（整段都是修改则不加粗），批准后才写入。
  - 「给出原文+翻译+修改稿+翻译（修改处加粗，如果整段都是修改处则不加粗），等我批准后写入root.tex」（12-08 16:52）
  - 「修改处没加粗啊，而且输出格式也不对」（12-08 17:05）
- 规则：按作者喜欢的输出逻辑：先说结论/整体位置，再讲逻辑，再给内容；不要让作者"看得很累"。
  - 「我不清楚这一部分在整个section处于什么位置，以及逻辑是什么……你没有按照我期望的输出格式输出，导致我看的很累，你知道我喜欢以什么逻辑输出吗」（12-09 09:15）
  - 「我就想知道范例逻辑是什么，以及你对本文的理解，以及本文的这个section怎么写，而且带公式」（12-09 09:39）
- 规则：每次先用一句话回答作者问的核心问题（是/不是）再展开。
  - 「简言之就是可以消除部分相位滞后，是不是？这个需要进一步解释吗？」（12-08 14:57）
  - 「到底是不是证明这个啊」（12-08 16:11）
- 规则：作者想先"讨论"，不要直接动稿。
  - 「我们先讨论，请你最好能找到范例依据，然后回到这篇文章的算法，搞清楚此处的核心点是什么，与我讨论逻辑到底怎么写」（12-09 09:31）
  - 「我们逐条讨论」（12-08 14:53）；「先讨论一下」（12-09 14:19）
- 规则：作者没想好时，可请其用中文写出粗糙版本，助手只做最小修改再译英。（助手 12-09 10:25 提议、12-09 14:17 再提；作者本人在 10:25 回应「我也没想好怎么写，但是我知道你写的很差，没按要求写」，并给出自己的初步中文想法）
- 规则：关键句要作者中文先行（见记忆：key-sentences-user-draft-first）。作者给出自己的中文逻辑后，助手应以此为准套范例句型。（12-09 10:25）
- 规则：要实事求是，不隐藏不利结果。（助手 12-08 07:32 的总结；作者对"实事求是"的汇报未否定，但要求简洁）

### 2.5 流程（范例学习、取证、确认）

- 规则：写之前必须走既定流程：先从大量顶会顶刊分析中找可模仿的 -> 读完 -> 理解本文算法 -> 再写。
  - 「我记得好像是根据大量顶会顶刊的分析，然后找到可模仿的，然后读完后再理解本文算法，再写？你先去找之前改论文的要求和流程，就在同项目的其他对话里」（12-09 09:58）
  - 「为什么你每次都忘记从对大量顶会顶刊的分析中学习」（12-09 11:17）
  - 「你根本没有遵循既定要求和流程去修改，不符合顶刊写法」（12-09 11:00）
  - 「范例也有，讨论过的逻辑也有，为什么就是写不出来」（12-09 10:07）
- 规则：模仿范例要模仿"句型句式和逻辑"，再把自己的内容填进去，而不是自己造句再贴范例名。
  - 「模仿啊，用他们的句型句式和逻辑，改成自己的逻辑并把自己的内容填进去」（12-09 10:12）
  - 「你学的根本不对，顶刊method这个section开头是这么写的吗？我说的是开头的写法！」（12-09 10:13）
- 规则：范例选取要对口（Method 开头 vs 其他位置）；范例列出不全也被作者指出。
  - 「你列出的顶刊method开头也写得不全」（12-09 10:12）
  - 「范例真的会在method开头这么明显的提到某一篇文献吗」（12-09 10:34）；「你确定这个逻辑和内容准确吗？你清楚这个section需要怎么引出fast-agp吗，几篇范例是怎么做的」（12-09 11:04）
- 规则：每个设计是否需要"解释理由"，要对照 top-researcher skill 与项目范文笔记（如方法阶段底线 B1、B4）判断，而不是自行补充。
  - 「根据top researcher skill的标准，是否需要说明为什么设计为前向样本块？还是说一句话解释或者不解释？」（12-09 09:12）
  - 「method部分需要写理由吗？」（12-08 14:53）
- 规则：修改稿要和 skill/范例对照，而不是凭感觉。
  - 「基本上每一处都达不到顶会顶刊的method写作标准，你要先搞清楚这篇文章的method部分到底要写什么」（12-08 16:58）
  - 「我觉得你还是没搞清楚顶刊的method部分怎么写」（12-08 17:05）
  - 「顶会顶刊写法应该根据我的academic writing skill，但我不确定这个skill是否囊括了method这个部分的写法」（12-08 17:09）
- 规则：作者先给逻辑，再套范例；如逻辑未定，先讨论逻辑而不是改写措辞。
  - 「其实测试一下表达即可，逻辑我会调整的」（12-08 09:19）——此处作者只要求测试表达，逻辑由作者调整。
- 规则：新一轮写作前，要把此前的范例和上一轮经验总结成 skill；区分"skill 流程是否达到顶刊作者水平"与"逐字逐句修订出来的表达经验"两个层面。
  - 「优化skill是否有两个层面……skill本身的目标其实达到顶刊作者水平写response……其次，逐字逐句修订中有很多都是优化了表达，这些可以作为经验纳入skill」（12-08 08:02）
  - 作者回忆：「我好像后来发现根据skill进行写作写的很差，所以最终一句一句改的」（12-08 07:36）；第三轮回复升为第二范例。
- 规则：要先做事实核查再汇报，不能靠名称下结论；多会话协作时核对另一会话/子代理的报告。（12-07 13:06 助手自认；12-08 08:32 子代理核查发现 09 与 03 的不一致，如 IL-SOGP 编号 [10] vs [6]、规则与示例矛盾）
- 规则：每一轮纠正要写回指南/skill，供下次使用；每版稿汇报前先自查，再让独立子代理仅凭范例和指南挑错。（助手方案，12-09 09:12；作者回应「这个可以作为skill的改进方法，后面再优化」）
- 规则：同一类错误反复出现时，作者倾向切新对话。
  - 「为什么你不长记性呢？要不要切一个新对话啊」（12-09 14:21）

---

## 3. 被认可 / 被否定的具体英文句子与句式

### 3.1 被认可（或"基本对/还行"）

1. 11-25 14:08 之前助手给出、作者认为不够简洁但逻辑方向可用的写法（原文逻辑）：作者自己的写法 "Maintaining the time–iteration memory reduces the iterations required by the ILC, but it needs the phase-consistent sample block and the replacement of inducing points, so the per-step computation is higher than …"（作者先给了自己的版本，并追问"有没有更简洁的表达"）。收益—代价—原因放在一句里，主语是"维护时间–迭代记忆"。
2. 12-08 15:00（助手方案，作者接着只追问是否要放命题，未反对该句）：把理由并入已有的目的从句：
   "To preserve the impedance information propagated by the ILC recursion **and offset the phase lag of the window**, the conditioning set is augmented with the previous-iteration samples **at and after** the same time instant:"
   - 句式：目的从句 -> 设计 -> 公式（范文 L03），where 从句只给身份（"the second set is the forward sample block of length ℓ"）。
3. 12-09 10:41（作者「这次还行」，三句，按 P03 三步）：
   "Gaussian process methods have been incorporated into the ILC to share the impedance learned at similar robot states and improve the learning efficiency [5], [6]. However, these methods cannot avoid the accumulation of updates along time due to ignoring the correspondence between time instants and iterations. In this paper, an ILC-informed fast-AGP is developed to predict the impedance from the previous-iteration impedance at the same time instant."
   - 被认可的结构：前人做了什么+引用 -> "However, … cannot … due to ignoring …" -> "In this paper, … is developed to …"。
   - 作者保留意见：仍然啰嗦、有点难懂。
4. 12-09 11:15（作者「逻辑基本上对了」）开头与第 2 句：
   "…share the impedance learned at similar robot states for efficient learning [5], [6]. However, since adjacent time instants have similar states, the updates accumulate along time, which amplifies the impedance updates and may cause oscillation. To avoid this accumulation, an ILC-informed fast-AGP is developed based on [26], …"
   - 作者认可：四功能（优势、问题、后果、解决办法）的逻辑；否定第 3 句的 which 从句和 "adjacent"。
5. 12-09 11:21（作者「除了这句……其余都ok」）：
   "…However, since successive time instants have similar states, each update is inherited by the next instant and accumulates along time, which may cause oscillation. To avoid this accumulation, an ILC-informed fast-AGP is developed based on [26], …"
   - 即前两句通过，用同一个动词（inherit）连接问题与对策被作者否定于最后一个从句 "which inherits the impedance from the previous iteration instead of the preceding time instant"。
6. 12-09 14:04（作者「写的很好」）：条件集段的结构：先给理由（预测是以条件集为条件的后验均值），再写迭代维，再写时间维，再命名并给公式 $\widetilde X_t=X_t\cup\{(\mathcal Z^{j-1}(t+i),y^{j-1}(t+i)):0\le i\le\ell\}$，然后接预测和更新律。注意其后作者提问"能否直接写怎么用"。
7. 12-09 14:17（作者「逻辑基本正确」）三句逻辑：条件集是嵌入 ILC 递推的位置 -> 迭代维 + 时间维合成时间–迭代记忆 -> 以此为条件预测，ILC 从预测出发更新。
8. 12-08 17:09（作者「有小瑕疵，不过还行」）附录标题与首句：
   "*Convergence analysis of the outer loop:* We analyze the outer loop composed of (gp) and (adamw) and derive an ultimate output-error bound proportional to the residual with which fast-AGP reproduces the previous-iteration impedance."
9. 作者认可的范例逻辑来源（助手引用、作者按其句型要求写）：P03 "Various approaches have been proposed for…[13]–[16]. However, these approaches cannot be applied to … due to ignoring …"；Thruster 的 "Inspired by this, we propose …"（但作者否定了"受 [6] 启发"）；P17 "In practice, … To account for …, … is designed to …"；R13 "This issue can be solved by introducing … into …"（逻辑对，但作者认为句子不高级、不如上一版）；C01 "augmenting the state vector"（助手用 augment 作动词，作者认为整体对创新点的理解仍不对）；L03 目的从句 -> 设计 -> 公式。

### 3.2 被否定（原文 + 原因）

| 句子 | 作者原因 | 时间 |
|---|---|---|
| "…the block is taken from the phases at and after $t$" 的理由句（"Since the window contains the samples before $t$, …"） | 「写的很差」；Method 不必写这种理由 | 12-08 14:53 |
| 方案 A/B 的两句/一句理由 | 「好啰嗦，没有直指核心」；应并入目的从句 | 12-08 14:57 |
| 11-25 的双句 "…The extra computation comes from the phase-consistent sample block and the rebuilding of the windowed statistics…" | 「不行，太啰嗦了」 | 11-25 14:06 |
| "Maintaining the sliding window and the phase-consistent sample block reduces the iterations … at the cost of a higher per-step computation than that of the SOGP in [5]." | 「你确定是这样吗？」主语应为"维护时间–迭代记忆"，原因是 "the phase-consistent sample block and the replacement of inducing points"，且嫌啰嗦 | 11-25 14:08 |
| "the previous-iteration impedance at the same time instant" | 「极其扎眼」 | 12-09 10:50 |
| "which preserves the iterative learning of the ILC" | 「很差」 | 12-09 11:00 |
| "over-update" | 「把对方批评的过头了」 | 12-09 11:00 |
| "the ILC updates the impedance at each time instant from its value in the previous iteration" | 「极其扎眼」 | 12-09 11:10 |
| "which predicts the impedance from the previous iteration at the same time instant while sharing it among adjacent time instants" | 「很不高级」 | 12-09 11:15 |
| "adjacent" | 「不够朴素」 | 12-09 11:15 |
| "to learn the impedance along iterations and share it along time" | 「不高级」，且没点出 SOGP 为什么沿时间累积 | 12-09 11:17 |
| "This issue can be solved by introducing the previous-iteration samples … into the GP, as realized by the ILC-informed fast-AGP based on [26]." | 逻辑对，但「不高级，而且不简洁，还不如上一版」 | 12-09 11:19 |
| "which inherits the impedance from the previous iteration instead of the preceding time instant" | 作者：其余都 ok，只否定该从句；「你对本文方法认识不深刻」 | 12-09 11:21 |
| "…retain samples by their novelty in the kernel space regardless of their iterations…" | 开头要用 "Gaussian process methods"；逻辑/内容不准，没有按范例引出 fast-AGP | 12-09 11:04 |
| "Inspired by [6], we propose…" | 「我们不是受[6]启发」 | 12-09 10:34 |
| "GP" 开头（"A GP shares the impedance learned…"） | 应写作 Gaussian process methods | 12-09 10:34 / 11:04 |
| 四句式的 "Thus, the impedance updates accumulate along time within one iteration." 等四句重复 P17/范例的整套句型 | 「什么乱七八糟的……顶刊method这个section开头是这么写的吗？」 | 12-09 10:13 |
| "Since the GP prediction is determined by its conditioning set, the ILC recursion can be embedded by organizing this set along both time and iterations." 等"洞察 + augment"三句 | 作者认为助手不理解创新点，包装、逻辑、表达都不行 | 12-09 14:21 |
| "…the ILC recursion is embedded by constructing the conditioning set…" 四句（理由、迭代维、时间维、命名） | 「不够高级」，先讨论 | 12-09 14:19 |
| "Fast-AGP is employed…" 一段（原稿） | 与新逻辑重复，需并入条件集处 | 12-09 09:39 |

---

## 4. 针对不同 section 的特殊要求

### Abstract
- 对比对象要写实：摘要"相比现有 IL 方法"与实验只和 [18] 比过不一致；要么补实验（泛化测试加入 IL-SOGP），要么改写对比对象（11-25 13:59 助手提醒，作者未否定）。
- 删去无法支撑的主张（"improve robustness"，作者已删，11-25 14:06）。
- 摘要与引言要等 Method 和附录改完再改（12-08 11:25：「应该先更新method和附录，然后更新引言和摘要」）。

### Introduction / Contributions
- 贡献 (i) 要如实写入 [6] 与 [18] 的归属，并说清组合超出 [6] 的价值（12-08 14:27 / 11:25 任务书）。
- 贡献 (ii) 引文与描述要一致（11-25 13:59 提醒，由作者自己处理）。
- 引言里对 [6] 的问题表述（"按新颖性选数据，可能丢弃样本"）要与 Method 开头逻辑一致，改引言时一并改（12-09 09:39 助手提醒）。
- "为什么不用 SOGP""解耦权重衰减"等放到引言处理（12-08 16:58 / 17:05）。
- 引言里的动机只写到"是什么"，Method 开头不再展开（12-09 10:10 助手总结，作者随后要求按范例开头引入）。
- 作者对 Introduction 写法问了"第一点的逻辑是啥？是否是类似于'compared with SOGP in [6]，本文的xx方法由于考虑了xxx所以收敛速度更快，而由于xxx，单步计算成本更高'"（11-25 13:59）：用"优势—代价—原因"的一句式。

### Method
- 要点（作者明确说出）：
  1. 开头首段 50~80 词，三四句；逻辑：GP 的优势 -> 前人（IL-SOGP）因忽略 xxx 而更新沿时间累积 -> 因此提出本文方法。
  2. 不批评过头；开头用 "Gaussian process methods"。
  3. 不写不必要的理由；设计动机最多用一个目的从句并入已有句子；稳定性只一句指向附录。
  4. 不放命题 1(b) 这类"解释设计细节"的命题；只放核心保证（收敛性）。
  5. 算法改进写进 Method，工程优化（镜像下降、限幅等）不写进 Method，写进实验设置或不写。
  6. 范例不要只读一段，要看整个 section 的组织；要参照 skill 中的 B1（每个部件作用可解释）、B4（理论支撑问题最看重的性质）。
  7. 每处修改要在原文基础上做最小改动（助手 12-09 09:12 提到 skill 缺少这条规则，作者认可该方向）。
- 作者对 III-A 的理解（12-09 09:31）：先 GP 建模，再用 GP 预测进行阻抗更新，然后用 S_tot 更新 GP；条件集写在哪里才连贯要有范例依据。
- 助手提出并被作者认可方向的结构（12-09 14:17–14:19）：先说明预测以条件集为条件 -> 条件集由迭代维（上一迭代样本块）+ 时间维（滑动窗口，来自 GP 在相似状态间共享）构成 -> 命名为时间–迭代记忆并给公式 -> 以此预测、ILC 更新。
- 计算代价：写"收益（迭代数减少）+ 代价（单步更高）"，主语和原因要准确（11-25 14:06–14:08）；引文用 [5] 而非 [6]。
- 公式/符号一致：Algorithm 1 的 "block radius"、"phase-consistent sample block" 要与正文改后的 "block length"、"forward sample block"（或 "previous-iteration"）一致；附录中的 2ℓ+1 改为 ℓ+1（12-09 14:04 / 14:19）。
- 附录：标题改为外环收敛性；证明强度条件性、局部性；退化检验（取 a≡1 时回到 GP-ILC）；符号与 root.tex 一致（12-08 16:11–17:09）。

### Experiments / Ablation
- 消融要对照顶会顶刊标准：基线选 [18] 还是 [6]、行数多少、表格各行填什么，作者每次都要求先查标准再回答（12-07 13:06 / 13:39 / 13:46；12-08 14:18）。
- 消融不要太多（「消融实验需要这么多吗」）；已有真机结果可否近似、实验设置可否挪用，作者提出的是"能近似"的想法，助手回答：设置可挪，结果不能算术拼接。
- 要把仿真消融与真机区分清楚（"这是数字孪生仿真得到的近似结果，不是真机实测"，助手 12-08 14:18）。
- 实验设置里写工程项（伺服滞后补偿、力零偏、接触门控、限幅 S/B 等），论文与代码不一致处必须在论文里交代（12-08 07:32）。
- 结论方向：不隐藏不利结果（助手 12-08 07:32）。

### Response letter
- 作者描述的有效流程（12-08 07:32）：先逐条与作者揣摩审稿意见并确认 -> 模仿范例（TIE 为主，第三轮为第二范例）逐段写 -> 逻辑和表达各层面对齐范例，像出自同一个人 -> 作者逐句改。
- 作者发现按 skill 写得很差，最终是一句一句改的；所以 skill 要吸收：①具体表达经验；②流程调整（达到顶刊作者水平）（12-08 08:02）。
- 助手总结的第三轮逐句修改类型（作者认可该还原方向）：对象/实验没说清（如 "the first simulation setting in the manuscript"）、用词不专业或自造说法（exceeding、values、the JAS work、online timing tests）、句子组织（长难句拆开、不重复数值、结论句主语要对、不用 its 等代词、变量写"名称＋符号"）、段落顺序取舍（按审稿人读到时是否疑惑，按 TIE 同类回复结构）。
- 硬性要求（助手总结，源于作者反复纠正）：不用分号，不用指代不清的代词，指标写"名称＋符号"，输出中英对照，作者改一处后按全部要求重查（12-08 07:39）；规则要有度，不要写死（任务书中的作者偏好）。
- 回复信里说过的修改必须真正落在正文里（决定信：下一轮仍有关键问题未解决将直接拒稿）（12-08 11:25 任务书）。
- 先改正文（Method、附录），再引言和摘要，再回头写回复信；回复信在另一个会话逐条确认。
- 作者对跨会话协作的要求：与 Codex 各自完成任务，再交叉审核、修订，再汇报，最终由作者拍板；先用一句话让作者查看对 Codex 反馈的理解，再回应（12-08 14:27）。
- 作者反馈：「其实测试一下表达即可，逻辑我会调整的」（12-08 09:19），即回复信写作时作者主导逻辑，助手测试表达。
- 助手发现问题的类型：回复与稿件不一致（C1 回复引用的 Proposition 1、Lemma 1、Appendix A 在 root.tex 中不存在），要么补进正文，要么改写回复（12-08 07:32）。
