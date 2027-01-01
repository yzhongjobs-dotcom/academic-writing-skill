# 摘要表达试验｜科学关系由哪一层句法承担

## 证据与范文

固定 [旧盲包](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/b1d41e3be689cba1d47d8702542f3c55310f6171/analysis/gpt-audit-20261231/abstract/r4/replication/texts/u.md) 中三处局部差别。该组摘要只改少数句子，且交换顺序的两位读者都指出逻辑加强何处增加了阅读负担，适合区别信息取舍与句法实现。

| 材料 | 原文中的变化 | 同功能范文的推进 |
|---|---|---|
| D1，u L5 对 L9，第五、六句 | 第五句保留 “the robot first learns” 为主干，把预先给定的运动类型附在 “parameters of a model of … whose …” 后；第六句再交代逐轴系数。零力仍是前置情境，关键变化发生在动词的宾语和宾语限定。 | [Yang 等，TNNLS，摘要](https://pubmed.ncbi.nlm.nih.gov/30047914/)让运动模型直接担任建模对象，句后再转到由模型生成的轨迹。 [Li 等，T-RO，摘要](https://scispace.com/pdf/force-impedance-and-trajectory-learning-for-contact-tooling-3t52bv8vut.pdf#page=1)让参考轨迹调整与力、阻抗补偿分别由可识别的分句承担。 |
| X2，u L19 对 L15，第三句 | “proportional … coefficient of proportionality” 说明了模型结构，但主句的比例关系随后由同根名词重复。尾部附加语承担本该在关系首次出现时交代的刚度角色。没有发现在本学科不准用该词的证据。 | [Xing 等，T-RO，§III](https://uwe-repository.worktribe.com/OutputFile/10888943#page=4)先用物理关系交代扰动依赖哪些信号，再转向这些信号的用途；此处只比较句法与关系分工。 [Ajoudani 等，IJRR，摘要](https://journals.sagepub.com/doi/10.1177/0278364912464668#abstract)让接口的动作承担估计对象的区分，已命名的复合参考则用短语承接。 |
| SILC-GP，u L25 对 L29，第六句 | 保留 “the model predicts” 后，用 “by adding the product … to …” 把两个物理系数的作用放入介词结构。预测处在主干，基准和变化率却要读者靠恢复乘加关系辨认。 | [Li 等，T-RO，摘要](https://scispace.com/pdf/force-impedance-and-trajectory-learning-for-contact-tooling-3t52bv8vut.pdf#page=1)分开写参考轨迹和阻抗的职责，再衔接验证。 [Jin 等，T-RO，摘要](https://repository.essex.ac.uk/36406/)的目的句较长，却把唯一极小值与证书用途放进明确谓语，随后重新使用已学能量函数转到下一个设计。 |

按空白分词，不拆连字符，比对句长度：D1 两句 29/22 对 19/14，X2 第三句 32 对 23，SILC 第六句 38 对 17。这三个短语样本不足以估计期刊分布。数字仅帮助定位修改集中处。真正的差距是读者需要从宾语层级、词根回环或口述运算中还原关键科学作用。范文也用长句、名词短语和被动语态。已有物理对象可以继续压缩成短语，关系首次出现且改变理解时才值得改写主干。

[Biber 与 Gray 2010 原文](https://jan.ucc.nau.edu/biber/Biber/Biber_Gray_2010.pdf)发现专业学术语体普遍使用短语压缩，术语间关系常由读者推断。这解释为什么不能按名词化率、从句数或字数给论文判质。[Hyland 2008 原文](https://www.sciencedirect.com/science/article/pii/S0889490607000233)显示词块在学科和用途间有分布差异。本样本只用上下文判断 “coefficient of proportionality” 在这里是否重复，未估计词块频率。现有 [expression.md L35–49](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/skill-candidate/robotics-paper-writing/expression.md#L35-L49)已有明示谓语与科学主语；[摘要指导 L214–231](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/skill-candidate/robotics-paper-writing/sections/abstract.md#L214-L231)已规定独立润色、比较范文和保持有效结构。假设只针对执行：在润色时具体检查哪个语法结构承担核心关系，再决定是否重组整句。试验不添加生产规则或全稿审校环节。

## 本轮配对

两个写作者分别用 GPT-6.2 Sol Medium、同一现行 Skill 和[冻结输入](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/bc9faf066e5e47815e2f191589612f91f7425aba/analysis/writing-pilot-information-packaging/revision-input.md)，编辑 D1 和 SILC 的完整历史摘要中的限定句段。两组保留所有支持的科学信息、相邻证据和比较，正文其余部分固定。候选仅增加上述润色操作。两名新读者先用匿名全文分别判断科学含义和关系能否一读获取，再比较表达。 修订段与词数只用于事实复核。若两组均能消除相同问题则不改 Skill。若增加的操作只在一个例子有效、删减必要信息或换成另一种拥挤表达，同样不保留。只有观察到一致收益，才考虑在独立起稿中的润色阶段复测。

选择语言形式试验优先于证据选择试验，因为同一历史盲包为三个稿件提供了明确的表达反例，而前几轮内容逻辑已找出与语言形式不同的失败位置。两种假设不在同一试验中混合。
