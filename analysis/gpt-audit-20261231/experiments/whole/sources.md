# 原始依据与信息差异

## 先验拟合与评价数据

分别在 [61ad2e4 冻结代码](https://github.com/yzhongjobs-dotcom/silc-gp/tree/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc) 和 [d4460b1 稿件版本](https://github.com/yzhongjobs-dotcom/silc-gp/tree/d4460b19c4bf333003236094d922a0f3911eca40/independent-field-ilc) 读取以下九项，文件文本一致。链条由实际使用位置反查。

1. sweep218.py 的 Sweep.__init__ 以 whitening() 乘其转置得到 P。stream11.py 通过 exact11.py 从 inverse10.py 引入 whitening。该函数取 results/axis.json 的 a2、ab、b2 做 Cholesky 分解。
2. 结果分别为 0.9479228791016492、0.30348552868118195、0.1719820094446117，与 (A10) 显示精度相符。axis10.py 的 fit_axis() 读 train7.py 的 train_a，即 0–5 与 15–20 共 12 批。每批整理为 48 组，截取前 108 个位置，力误差的两次探测距离为 0.8 mm，按 (A9) 修正二阶矩中的测量噪声。没有在本轮另行重训。
3. targets.py 的 readings() 对前 6 批调用 collect.py 中的 simulated()，另 6 批调用 regions()。两路均由合成场及材料变化产生 q、k，取 0 和 0.8 mm 处模拟接触读数。工件种子基数分别为 1240000 和 2022000。该函数使用旧模拟观测包的位置和索引；未见它从鞍面仿真读取 FZU 或调用其接触积分。评价面则由 nonuniform_static.py 的 asymmetric_saddle 分支和 DistributedContact 生成，经配对路径执行。可说“先验来自另行生成的模拟响应场，不用本次扫描读数拟合”。没有证据说明两种生成分布统计独立、整个设计过程从未参考测试表现或等同真实外推。没有逐项重建旧 obs 档案。
4. 估计 P 在测试期间固定，更新的是观测条件下的响应场。XiaMILC 初始刚度、方差、β 及截断范围见原脚本。它未获上述先验，双方共享的是几何和外源输入，接触历史随闭环动作不同。非零初始 b 是判定第一条修正如何产生的依据。先验带来了多少误差改善未经单独检验。
5. 0.2 N 与 0 N 是 rolling.metrics 对仿真力执行的阈值。真机判据、实际 z 轴辨识、整轨迹执行、硬时限均未建立。

## 更正 E17 的出处判断

第 1 轮正确发现仓库文件与期刊卡不是同一篇，但“尚不能核验原句”现可缩小。固定写作基准中，文献资料/学习组/IL-SOGP.pdf 共 4 页，首页为 Pan 等的 *Gaussian Process-Enhanced Impedance Iterative Learning for Robot Interaction Control*，IEEE CAI 2024，627–630，DOI 10.1109/CAI59869.2024.00121。它不是 E17。

[历史清单](../../../../analysis/experiments_20261215/papers.json) E17 指向名为 Robot_Impedance_Iterative_Learning_with_Sparse_Online_Gaussian_Process.pdf 的期刊参考文献。[原文提取稿](../../../../analysis/experiments_20261215/text/E17.txt) 页眉为 IEEE/CAA Journal of Automatica Sinica 12(11), November 2025，印刷页 2222–2225，短题名及作者标识与旧卡一致。第 5–8 页为 §IV Numerical Verification，内容为仿真。第 6 页 Tables I–II 附近关于 3 次和 10 次的连续句在原提取稿中可逐字核实。第 5 页有变量错行，第 6 页小结含丢失符号，第 7 页句尾被表格打断。候选只保留连续且可核实的句子，移除另外三条。新归纳不依赖缺失的期刊 PDF，不把会议文献冒充期刊版。

建议负责人在资料索引区分两篇，并给期刊版补对应文件标识。暂不修改分组、公共说明或旧记录。

## 稿件独立核查后的处置

[独立意见](reviews/candidate.md) 的对象为 3fa6e5e。英文、中文一并改写。首条非零修正明确为零基样本 2，实际位移为样本 28，取绝对值超过 $10^{-7}$ mm。式 (25) 的一次项为 $2bz$，初值 $b=P_{ak}\ne0$。式 (37) 以 $\ell$ 表示原始样本，以免与方法中的分组观测相混。时间统计移至执行假设之后，迟到沿用缓存直到新计划生效或缓存耗尽。十轮表、变体表与计时表均未改动数据。

复查 validation/audited_run_summary.json、rolling.py 的 inputs 和 trial。pair_a_tau120 使用与标准 A 相同的种子，Entry 与 half 在本项内两轮输入流哈希前缀均为 0f9dc57a、dddcb5ac，标准 A 前两轮为 c6f5f36a、4f88426b。输入哈希包括实际平面位置等多项，两个轴模型均读 cfg。仅凭合并哈希不能确认哪些列改变。因而 III-C.2 不声称只有轴向滞后单独变化。冻结的 S.md 未提供跨设置哈希差异，只给同设置配对和同时改变传播与代理的事实。全部盲稿沿用同一包，未事后替换；该新增核查用于候选定稿，不按未提供的信息扣写稿者的分。

## 读者能从哪些曲线复核解释

两组盲稿提供了各自的长处。另按 S 的原始 CSV 核对 seed_a_10pass 的 half 第 9、10 行，正文采用 Fig. 3 的界面附近与远区对比作为非单调的实例。第 4–5 轮的反例仍在图与原始记录中。补上 (22) 的固定查询条件。再查 pair_a_2pass、pair_b_2pass 中 half 与 half_frozen 的次轮区域数据及 pair_a_pos2_stress 中 half 与 half_flat 两轮，对比 A 的区域差异、B 两区反向和收紧限幅时平均变体次轮反向。保留数值，不猜未测的机理。编辑稿在 00f7f91 基础上补充这些经核实的判断，盲稿未接受任何修改。

[独立终校](reviews/confirm.md) 复算了新增分区、压力测试和主表。按终校意见，中文补齐 III-B、III-C 假定按时生效，双语明确每 8 个样本为一条观测，慢响应只比较 Entry 与所提控制器。

根据第 3 组双方评审对延迟变体的意见，再对照 rolling.py 第 135–164 行及式 (29)。half_frozen 仍把最近的 Z[t−1] 传给控制器，格末才调用 G.details。III-C.1 英中同步明说延后入场时仍传播最新可用位移。此句由执笔者复核，无新增数值。
