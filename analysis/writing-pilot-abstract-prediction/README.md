# 摘要试验登记｜从预测量到控制决策

## 已核对的文本差距

采用现行 `0af9f4506aca2fdbe87ceb2c09186ecdb344efdc`。SILC 英中整稿固定于 `9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a`。本试验在 Academic Writing Skill 的独立分支运行。

- [历史无提示稿](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/b1d41e3be689cba1d47d8702542f3c55310f6171/analysis/gpt-audit-20261231/abstract/r3-no-hints.md#L7-L21) 的四份摘要在临近处接续预测、预测不确定性与优化参考修正，但都未说明修正如何提供力模型所需的位移。[后续独立复述](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/b1d41e3be689cba1d47d8702542f3c55310f6171/analysis/gpt-audit-20261231/abstract/r4/replication/README.md)曾遗漏从新接触到可修订参考的部分联系。复述缺项只作线索。它没有证实读者把请求和位移视为等同。
- [冻结英文摘要](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/abstract.md#L3) 已明确候选位移、同轮、尚未提交的修正量和不确定性，保留了历史稿缺失的科学信息。[中文摘要](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/abstract.zh.md#L3) 保持同样清晰的边界，但两稿的承接仍只写“预测某些位移下的力”和“利用预测修订参考”。在摘要内，读者可以合理地补成控制器直接把选中的位移当作修正量。[冻结引言](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/introduction.md#L17) 与 [Method D 式 (26) 后](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/method.md#L365-L369)、[式 (29)–(32)](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/method.md#L393-L466) 明确实际决策变量是参考修正，候选位移由执行近似给出，随后才评价力风险。只需在摘要保留这层科学关系，计算细节仍放方法节。无需改冻结稿。
- [现行摘要指导 L113–121](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/skill-candidate/robotics-paper-writing/sections/abstract.md#L113-L121) 已要求按使用前一步结果的顺序介绍设计，并建议重提被交接对象。 [通用表达 L70–78](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/skill-candidate/robotics-paper-writing/expression.md#L70-L78) 已核对实测、学习、指令等对象的角色。局部假设是，重提结果解决直接传递时的指代，但在不同工程量之间，还需要交代它们怎样对应。只改摘要现有段末两句，不添加额外流程。其余对篇幅、事实、逻辑和文风的要求保持一致。

## 语篇与范文原文

Mann 与 Thompson 的 [RST 原文 §2.1、§7](https://www.cs-135.org/wp-content/uploads/2019/11/Mann_Thompson_1988.pdf) 区分关系表达的语言标记和读者能从文本得到的关系命题，作者也限定文本分析只能作合理性判断。本处可直接检查同一语篇形式是否支持两个有不同工程后果的解释，避免把代词回指当作工程解释。

- [Yang 等，TNNLS，摘要原文第 777 页](https://ieeexplore.ieee.org/ielx7/5962385/8645834/08421037.pdf#page=1) 区分学习生成的轨迹与控制器对该轨迹的跟踪。两步对接时，点明同一个轨迹的下一步用途就够。
- [Jin 等，T-RO，原文摘要](https://repository.essex.ac.uk/36406/) 区分学到的神经能量函数与随后构建的动态系统。函数作为稳定性证书先建立用途，后文简述构建，不展开细节。
- [Chen、Yi 与 Song，T-RO，原文摘要](https://www.researchwithrutgers.org/en/publications/gaussian-process-based-control-of-underactuated-balance-robots-wi/) 将模型预测控制所得的目标内部轨迹作为逆动力学控制的跟踪目标，并另交代由 GP 取得的建模不确定性用于鲁棒性。输出角色和使用方式均有明确指向。

这些段落支持按实际量的关系选择交接方式；它们不能证明对 SILC 摘要加一层映射一定更好。

## 最小试验与识别

负责人确认周额度 100%，同一轮只先写一对。新会话均显式指定 GPT-6.2 Sol Medium。共用任务与无序事实材料保持一致，仅版本提交不同。写作者可知道研究身份，不给目标原稿、目标句、另一版或预期结果。若见过具体材料，记录所见；仅认出来源不作废。附录 C 前轮按此标准修正记录。

匿名包只放完整摘要和中性指令，交给负责人在单独会话评阅；提交前不公开解码。评阅先自由复述再比较清晰性、逻辑和表达，完成首读记录后才揭示事实与范文。执行者另核物理量含义、条件及结果数字，记录篇幅作为诊断。若候选没有使核心关系更容易理解或牺牲专业度、简洁度，不扩展。此一对仅用于决定是否值得复测，不能确立保留门槛或期刊验收。
