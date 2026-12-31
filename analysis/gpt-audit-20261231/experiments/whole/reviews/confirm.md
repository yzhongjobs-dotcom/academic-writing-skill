# SILC-GP 仿真章节独立终校

按指定范围核对 academic-writing-skill@0b483ce71dc3e26faba21f9c1caa2fdfcf22f7db 的 simulation.md、simulation.zh.md、whole/M.md 与 whole/S.md，以及 silc-gp@d4460b19c4bf333003236094d922a0f3911eca40 的 validation/{audited_run_summary.json,per_pass_metrics.csv,rolling.py}。仅核读与复算，未改稿或重跑仿真。

## 需修正

1. 中文第 49 行漏译主试验的关键假设。补“第 III-B、III-C 节的跟踪结果均假定所有参考修正按时生效。”否则易把 Entry 的 351 次超时理解为已反馈到表 I、II 的跟踪仿真。
2. 英文第 136 行 “The two controllers” 紧接上段 MILC，实际慢响应试验只有 Entry 和所提方法。建议改为 “We compared only Entry and the proposed controller in this test. They shared the same exogenous inputs, which differed from those in the nominal runs.” 中文同步点明比较双方。保留无法分离时间常数效应和未测模型失配的限定。
3. 英文第 67 行 “the first group of observations” 与 (A1) 的观测单位不一致。八个原始样本只聚合成一条观测。可改为 “The first nonzero correction above this threshold preceded the first field update, which used one observation averaged over samples 0–7.” 更简洁的局部替换为 “before all eight samples for the first observation (samples 0–7) had been collected”。中文改为“此时构成首条观测的样本 0–7 还未收齐”。第 67 行末可用 “After each group of eight samples, the controller updated the field and replanned any remaining uncommitted corrections.” 避免暗示轮末还有待规划的指令。

## 已核

- 事实包中 60 条逐轮记录均与验证 CSV 对应行相符。英中三表数值一致。每轮等长，合并值按各轮 RMSE 的平方平均后开根。所提方法和 MILC 十轮分别为 0.432085 与 1.264707 N，排首轮为 0.417344 与 1.088800 N，降幅分别为 65.84%、61.67%，第十轮为 44.05%。Entry 十轮 0.926859 N。两区各十轮所提方法均优于 MILC。第 9 至 10 轮近界面 0.2998→0.5778 N，远处 0.4311→0.4302 N。MILC 累计限幅取末行 800/5699，所提法逐轮相加为 0/882。
- 延迟更新与访问内更新相比，A 次轮近界面 0.2536→0.2363 N，远处 0.8841→0.4380 N。B 次轮近处 0.3999→0.4985 N，远处 0.3877→0.4339 N，方向均反转。窗口平均在标准四项均略优。±2 mm 下所提法 0.6770/0.5551 N，窗口平均 0.6490/0.5621 N，限幅数 1789+2134=3923、2101+2236=4337 均属所提法。MILC 幅值限幅为零且两轮 RMSE 不变。收紧限制时输入哈希与 A 相同，慢响应时同组双方匹配但两轮均异于标准 A。慢响应两法四个 RMSE 正确。
- 式 (5)、(24)、(25)、(A8)、(A10) 给出初始均值为零、投影未激活、b=P_ak=0.3034855287 N²/mm。首次修正可来自先验，首轮总体差异不能据此分摊。式 (22) 保证固定查询点和位移下未调整模型的后验方差不增，不能推导逐轮路径跟踪误差递减。稿中限定成立。
- rolling.py 按前一记录更新加本次查询和求解计时，首条为零更新，比较当前两个实际采样间隔总时长，仅统计有效请求。表 III 各分位及最大值与 JSON 一致，Entry 351/400，配对 4/19510，单独 3/19510。S 中逐轮计时与回放表支持第 7 轮最大 55.70 ms、第 10 轮最大 27.73 ms、3902 次按时、扰动后 5+4 次超时与 40+32 个回退样本、另一次停于 8842 个样本。主试验与回放分开表述正确。

## 未独立核验

MILC 第 3–10 轮数据与十轮流哈希、先验训练数据生成过程、首次过阈值的样本 2 和 28、具体慢响应配置改动、分轮耗时和完整离散回放轨迹依赖事实包或方法说明。允许读取的验证文件无相应原始记录。输入哈希差异不足以定位具体变化的输入列。未查图像、未验证实机表现。
