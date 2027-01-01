# 匿名评阅记录

评者均为 GPT-6.2 Sol Medium 的新会话。第一阶段只看各自匿名包，分别复述科学内容再比较。首读意见固定后，第二阶段仍用原标签，只补给共同事实便笺与 Lim、Gordon 两篇真实 T-RO 摘要的出处。以下按读者意见摘记，稿件标号与匿名原样一致。

| 读者 | 配对 | 先只看稿件 | 查便笺后的判断 |
|---|---|---|---|
| [Spruce](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/764ed0a0b49ba803297ab30875970ae09ce51a17/analysis/reading-packets/abstract-pilot-01/spruce.md) | 1 | A 略优，因为 “about three steps after the first return to step-ups” 给出第二次转换的试验结果。B 写明固定导纳的两难和 “common scale”，机制更具体。 | 仍选 A。A 两个结果均有依据。A 的 “requires” 易被读成一般性必需，原材料支持这里的设计动机。B 的 “by the first return” 稍强于近似实测描述。 |
| 同上 | 2 | B 优。训练用相隔一个预测时距的状态对，且写明导纳系数随预测状态和测得状态而变。两稿试验结果相近。 | 仍选 B。A 对每次只替换一个样本更精确，B 的 “replaces samples locally” 可能被理解为一次更换多个。两稿都使普通 RLS 的近似时点听起来更确定。 |
| [Birch](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/764ed0a0b49ba803297ab30875970ae09ce51a17/analysis/reading-packets/abstract-pilot-01/birch.md) | 1 | B 略优，返阶数据更完整，“joint-state space” 指代更清楚。A 写明共用倍数并明确给出选择性记忆 RLS 名称。 | 仍选 B。A 的 “by” 其实比事实便笺更确定，撤销首读中对 B 用 “around” 的保留。 |
| 同上 | 2 | A 优。与另一份相比，状态对和系数所依赖的状态都更可复述。B 更精确地写了一个存储样本。 | 仍选 A。B 还把约三步写成三步，普通 RLS 的时点失去近似限定。A 的单次替换数量仍有歧义。 |

两人都指出四稿的 “assistance settled” 未定义观测量和判据。共同材料也没有这一定义，故步数可作为有条件的报告观察，无法当作收敛保证。四稿都把实物证据限于一人，未引申代谢或肌肉活动收益。Spruce 指出四稿都没说明两个导纳系数与相应 PD 增益成比例，第一对基线的共用倍数最接近这一关系。Birch 指出直接 PD 在较高增益失效、各方案在较低增益可运行，能补充力矩比较的适用条件。取舍仍受摘要核心主张和篇幅约束。

与同对象 T-RO 原文对照，Lim 等直接连起所测关节角、延迟反馈和辅助力矩，分别交代简化模型的稳定性分析与实物实验。Gordon 等将耗时的代谢测量与在线模拟对应，再分开报告七人辅助优化和三人仿真—实测对照。写作差距是四稿中切换步数的观察与实测力矩比较在条件上虽分开，各自如何支撑学习与控制仍可更准确交代。两篇原文给的是写法对照，评者没有据此给封存达标结论。[Lim 等原文](https://www.researchgate.net/publication/333158963_Delayed_Output_Feedback_Control_for_Gait_Assistance_With_a_Robotic_Hip_Exoskeleton) · [Gordon 等原文](https://atiro.turing.ac.uk/esploro/outputs/journalArticle/Human-in-the-Loop-Optimization-of-Exoskeleton-Assistance-Via/9921218409548)

## 解码

- Spruce 第一对 A = lake 候选，B = river 基线。第二对 A = field 基线，B = hill 候选。
- Birch 第一对 A = river 基线，B = lake 候选。第二对 A = hill 候选，B = field 基线。
