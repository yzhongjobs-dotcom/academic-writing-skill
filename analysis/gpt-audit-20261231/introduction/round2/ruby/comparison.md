# 第 1 对｜Ruby

先锁定 [ru 单稿记录](first.md)（d5a8957），再锁定 [qi 单稿记录](second.md)（dc7babd）。按第 21 轮《中性说明_引言》从头复读两稿。两稿在单稿评审中均达到七层标准，以下是相对偏好。读者顺序为 ru 后 qi，单份比较不能排除顺序效应。

## 总评

**qi 更好，把握高。** 我读完能具体解释为什么模型要预测力对不同位移的响应，以及预测之后为何还要向前看一段。第 6 段把未知量明确为 “a local intercept and stiffness”，第 8 段又交代 “the tool follows the reference with a delay”。实际位移受执行过程影响，而且不同位移处的力预测不确定度也会不同，这两点使风险准则与滚动选取参考各有理由。

ru 的强处在第 5 段，先问 “how much information a contact provides about the response at other locations”，由访问次数转向信息可用范围尤其自然。它也明确指出了 Xia 估计刚度与更新参考分别依赖什么。

## 逻辑

**qi 更好，把握高。** 第 2 段问 “which part of the interaction is repeatable”，固定表面的力位关系就是答案。第 3 段把时间对齐与位置索引放在同一速度问题下，“the same displacement in one direction can correspond to different surface locations” 沿着 Yang 实际使用的坐标推到网格。第 4 段交代区域中点和加权记录，第 5 段再谈区内差异就有了具体对象。第 7 段把完整协方差随观测增长作为采用 PIC 的额外理由，第 8 段解释了怎样从候选指令近似得到可评估的位移。

ru 的第 4 段单独写全访到缺访，清晰可读。第 6 段用 “cannot be determined separately from a single observation” 收住辨识边界，更少引出对全局必要条件的误读。

## 表达

**qi 更好，把握中。** 首段 “At the same elapsed time in two successive passes” 直接比较两次接触的位置，读者不必解释旧误差如何对应到下遍。第 2 段以扰动、阻抗和工件变化组织句子，几个研究组之间的关系容易读出。第 5 段 “Two nearby points on successive paths may lie on opposite sides of a subregion boundary” 用一句话把边界问题讲具体，贡献 1 也能逐句读出模型、约束和共享作用。

ru 的 “During a pass, however, a new contact observation can change the predicted force response at locations ahead of the tool” 既回接旧信息的时间点，又顺势指向前方，过渡比 qi 第 8 段的连续短句更流畅。

## 贡献接续与待核事项

| 位置 | qi | ru |
|---|---|---|
| 贡献 1 的上文 | 第 6–7 段给出仿射系数及共享机制。应将分别辨识的必要条件限定为仅靠该处测量，并说明每次更新使用同窗均值。贡献 1 中的线性组合不等于单独辨识两个量。 | 第 5–6 段说明共享需求与单次约束，尚可点明截距、斜率及观测单位。首条贡献长句同时交待近邻、共享、残差和方程，主干稍重。 |
| 贡献 2 的上文 | 第 8 段已经解释时延、待发指令、位移和后验风险。“adjusted” 到贡献处才出现，若保留此词，可在第 8 段简提参考生成使用调整后的矩，避免让人把实际准则直接等同于原始后验期望。 | 第 7 段对同遍仅改未提交部分交代得当，但从位移预测到参考决策略快。补上时延和可达位移的近似，再压缩与贡献 2 开头重复的 Xia 更新依据。 |

两稿的第一条都回答怎样学，第二条回答何时、怎样用，未见两条互相顶替。若据本次偏好整理，我会保留 qi 的论证和两条贡献的分工，吸收 ru 对单观测能力的克制表述。Chin 的批过程限定仍需核原文或删去，两稿均宜按材料明确 Sun 为 iterative learning。以上差别不足以单独归因于指导规则。