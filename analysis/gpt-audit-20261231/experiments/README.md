# 实验审计和仿真审阅候选

本目录只在实验专属分支维护。写作基准 0af9f4506aca2fdbe87ceb2c09186ecdb344efdc，SILC-GP 稿件 d4460b19c4bf333003236094d922a0f3911eca40，冻结验证 61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca。未改论文分支、共享规则或主分支。

## 给负责人

整节重写未显示稳定提升，已撤回。两个正式实验文件仅保留 E17 引用来源纠正。

- [英文审阅候选](simulation.md) 和 [完整中文对照](simulation.zh.md)。式号延续前文，图 1–3 链接到稿件快照。未改 Xia 参数。只有仿真，实机由作者后续验证。
- [第二轮整节对比和判定](whole/results.md)，附[试前登记](whole/register.md)、[初稿](whole/writes)、[匿名包](whole/blind)与[独立评审](whole/reviews)。[英文指导冻结版](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/5575c2f7985af4208966e4740c8e2ddd17b491f4/skill-candidate/robotics-paper-writing/sections/experiments.md) 供复查。未作封存验收或安装。
- [先验拟合、E17 出处更正及独立核查处置](whole/sources.md)。此记录更新第一轮对 E17 的判断。E17 是 JAS 2025 的数值验证，目录中的 IL-SOGP.pdf 是另一篇 CAI 2024 会议论文。两者不能共用一个来源标识。
- 编辑稿经过[独立事实与英文审核](whole/reviews/candidate.md)和[独立终校](whole/reviews/confirm.md)，已同步处理两份意见。首条修正可先于第一组在线观测，误差改善量不能分配给先验。慢响应组内配平但与标准运行输入不同。时限回放中的停止仅指仿真停止。

## 第一轮原始记录

[五篇原文逐段核查](readings.md) → [原稿七层对照和中文提纲](audit.md) → [科学证据](evidence.md)。[核算程序](verify.py) 与 [实算输出](verify.txt)。未重新仿真，外部 nonuniform_plan.json 缺失，几何标定未能独立重建。

[两份调试材料局部对照](pilot/results.md) 的四对总评、逻辑和裁决后表达均选试验版。那一轮的实验范围、输入和指导副本与第二轮不同。请以整节试写判定为准。