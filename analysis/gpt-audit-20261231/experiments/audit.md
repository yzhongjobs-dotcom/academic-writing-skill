# 实验审计二｜SILC-GP 对照与提纲

给定共同粗几何参考，路径变化时整套控制器能否比按网格更新更好地跟踪 5 N？其中有多少证据指向一次访问内的数据更新？在什么时间假设下修正才能生效？

按第25轮说明自审，原文七层均无足以导致主线误读的硬伤。以下为可改进处。原文见 [simulation.md](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/simulation.md)。

|层次|原文位置和读后问题|借鉴与候选|根因|
|---|---|---|---|
|逻辑整体|开头三个问题，结尾只说中断|Yang 2011 III-D、Pan IV 末。用一句话收回首轮和时限|§2.2 已有收束，落实不足|
|段落之间|A.3 报 Entry 旧实现，C 表后才说怎样更新。B 第十轮先报百分比，后面才解释排除首轮|Pan IV 设置段、Xing V-C。先定义 Entry，B 从首轮转入首次可用历史修正，再给合并和第十轮|§2.1、2.4 已有条件先行|
|段内句间|B 首段 “as contact measurements became available” 只说何时修订。另一方法何以在获得首批观测前已有修正？|Yang 2022 IV-A Fig. 4、Pan Figs. 7–8。把 (25)、(A10) 与 Fig. 2 的 u、z 对上，C 用延迟更新另查时机|原稿没用完证据。§2.3 归因句容易泛化到同时改多处的对照，body 已有更准的说法|
|单句内容|A.1 “80 mm grid” 末边短格略写，B 复访按格不按足迹，D “preceding observation” 没区分计入上一次更新还是当前求解|Liu IV-B 时间窗、Yang 2011 III-C 重置。补末端格、访问定义、计时公式与实测回放上限|部分实现未落实，未逐点统计属材料范围|
|表达整体|A.3 “inducing locations” 与 Method “anchors” 指同一组点，D 表 paired run 容易误连 MILC|Pan 固定 CL-CIC，Xing 固定条件。统一 anchors，写明配对对象|名称统一已有指导|
|句型句式|首句 “how promptly incorporating … affects” 需回读，C “This modification … The effect …” 需翻表找方向|Xing V-C Fig. 6 按条件对举，主语用动作、对象用首轮 RMSE，紧接 B 组逆转|表达落实不足|
|用词与搭配|“existing implementation parameters” 没明说有无特调，“available computation time” 不具体|Yang 2022 IV-C、Liu IV-B。明确 without retuning，定义 release deadline|能核冻结实现，不能反推 Xia 论文所有设定|

## 中文逻辑提纲

|段落|对象与递进|证据|参照|
|---|---|---|---|
|开头、A.1|力目标及路径变化 → 给什么、未知什么 → 跨界探头|Fig. 1、(36)、nonuniform_static|Yang 2022 IV 开头及 IV-A|
|A.2|压力输入是实际偏移，加入测量、执行、重置范围|rolling.inputs/execute，timed_adapter|Yang 2011 III-B/C|
|A.3|共享量、怎样学、何时能用、哪个比较后来扩展 → 合并及分区指标|XiaMILC、Entry、(25)、(32)、(A10)、frozen-config、(37)|Pan 设置段、Xing (29)–(31)|
|B|初值 → 首轮修正 → 排除首轮 → 第十轮 → 两区及非单调 → B 核对范围|Fig. 2、Table I、Fig. 3、Table II、数组|Yang 2022 Fig. 4、Xing Figs. 5–6|
|C|整体比较不能分配增益 → 保持滚动只推迟并入 → 两组首轮与次轮反例 → 平均系数、预测、Entry → 敏感性|Table II、servo_study.project、per_pass_metrics|Yang 2011 III-C、Pan IV、Xing V-C|
|D|时限 → 逾期 → 第十轮回放与额外注入 → 缓存耗尽 → 收束|Table III、rolling.trial、timing_results|Liu IV、Yang 2011 分阶段写法。计时指标来自本项目|

分支、校验脚本、调试史留在本目录。无法由两条种子推断跨表面效果，不能给出局部残差、共享项、后验方差的独立效果，也不能推断实际 Z 轴、通信、安全或硬实时。摘要与结论的总数无需改动。合稿须保持图号、(36)–(37)、[Xia23]、Method 和 Appendix A 一致。
