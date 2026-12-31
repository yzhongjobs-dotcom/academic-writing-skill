# 中性复测的执行页

只给新协调者这一页的地址，不给任务历史。协调者按下文另开空白上下文分发任务。不要把本页转给作者或评委。所有路径均在 yzhongjobs-dotcom/academic-writing-skill。SK 取 0af9f4506aca2fdbe87ceb2c09186ecdb344efdc 的 skill-candidate/robotics-paper-writing。F 和 T 分别取 12217b40c57c282705c49a16b7d03cb892e0539f 的 analysis/gpt-audit-20261231/abstract/r4/facts/题号.md 与同目录上层 refs/题号.md。题号为 D1、X2、R，三题均非封存。每个任务仅发给参与人所需的文件地址或英文，不给题外判断。统一同一模型及同一档位。每个角色确认事前未见科学答案，若有暴露只单列，不能用于无提示结论。禁止读原论文、查外网、打开其他文件或再分派。只在 gpt/writing-audit-abstract-20261231 的 r4/replication/ 下存档。别改正文、main 或其他库。

## 对照

沿用 v13 现有的独立交稿检查，原有文字完全不变。测试完成独立润色后，按 [补充试验](check/protocol.md) 再交给只看过成稿的新读者，能否在必要时局部修复，同时保留语言水平。该流程只替换交付时的组织方式。记录独立读者调用的额外成本，不能将效果归因于一条提示语。开测前另存预登记，冻结版本、模型、档位和顺序。每轮初稿、终稿、额外读者、盲审各用新上下文。不同题目可合发同一轮。每题两轮，不补写。两路使用完全相同的事实和起点，不把配对算作独立重复。

1. 按 r4/run.md 的“初稿者”和“终稿者原版”两条分派，保留原版独立交稿、范文与完整润色。只发对应的一条指令。冻结终稿，英文作为本轮的原版。
2. 另开新读者，只发 “只读以下两或三段英文，不调用其他资料。What does each paper change and why does that matter? Keep the wording that supports the reading. If the text also allows a materially different account of the advance, state it briefly. 若事先看过本题稿件或答案请声明。” 收到回复并存档后，再向同一读者发 “现在限读 <F> 和 <SK> 下的 sections/abstract.md、examples/abstract.md、expression.md。Check the account against the evidence. A detail belongs in the paragraph only if leaving it out changes what a colleague could reasonably think the authors did, showed or assumed. Where that happens, repair the passage with the wording of a matching exemplar, keeping sound sentences and their links. Check the result against the original for accuracy and ease of reading. Return the original untouched if it already does the job. 交付英文单段和完整中译及核对记录。不读其他材料，不再分派。” 第 2 步结果作为候选。
3. 新旧逐字相同计平，同时做七层核查。改变的稿件交错匿名配对，第二人完全反转，按 r4/run.md 最后一节给两个全新读者，T 只给对应题号，不见版本和映射。总评、逻辑、表达任一分歧时第三人独判该对。主体依据为基准的 优化交接_20261210/评审校准/评审说明_v5_摘要取舍.md 和 评审说明_范文对齐.md。另列每份英文读者可能误读的科学联系，按材料核对保证范围。七层判定独立于相对偏好。协调者解码后才另核 R 是否解决上轮问题。
4. D1 与 X2 计入未被认出样本，R 为回归。逻辑和表达各胜不少于负、总评严格多胜，无新增硬伤及原来两评都达到的层次退步，目标为部分和相邻句中科学联系的实质缺失。不能用词数或细节齐全代替。上限 200 词。R 两份均须让未见材料的独立读者读出核心及其成立依据，再对照事实卡才能判断回归。能成立才作为工作流建议，不能据此宣称封存验收通过。