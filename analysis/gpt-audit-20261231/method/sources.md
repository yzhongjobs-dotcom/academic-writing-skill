# 方法原文复核

按指定基准 0af9f450 的 Git blob 读取 PDF 二进制，在内存中用 PyMuPDF 逐页提取并连读下列段落及相邻推导。页码同时给 PDF 页和期刊页。下列编号按原文句序列出功能，短引仅用于定位。只迁移写法。首三篇位于文献资料/学习组，后二篇为文献资料根目录的既有主范文或补充范文。未调用封存稿、保密稿或外网下载。这里的对照针对接触控制、递推和参考生成，未找到三篇同样使用 PIC 和半响应预测的机器人顶刊论文，概率计算的依据另见代码及数值检查。

## 1. Lin Yang 等，Spatial Iterative Learning Control for Robotic Path Learning

IEEE Transactions on Cybernetics 52(7), 2022。PDF 2–4，5790–5792，blob 9d6ccf181580faf7e5275b501d6bdcbd74b58c74。主看 II-B 与 III-B。

- II 开头整段先给机器人与未知环境，再列力的直接测量及由关节量换算两条途径。II-A (1)–(3) 把可测量量放进动力学，局部接触关系留下未知刚度和静止位置，随后才引入空间周期。II-B 由 (2) 的零力特例转到期望力 (4)，假设产生该力的轨迹存在 (5)，相减得误差 (6)，目标化为 (7)。据此决定 SILC 先给表面、名义几何和实测位移，再给 (2)–(4)，无需在模型前列出所有模块。
- III-B (17)–(21) 的完整论证按句展开。① 用可知目标轨迹这一特例解释误差式。② “However, xd is unknown” 回到 (2) 点明是哪两个未知量。③ “Nevertheless, we know” 转向仍可利用的空间周期性 (20)。④ 由该性质引出需要设计的估计量及目标。⑤ 给出 (21) 并定义增益。⑥ “With … updated in (21)” 回到 (18) 的参考。⑦ “Then, the controller” 回到 (8)。⑧ 区别迭代更新与连续计算。⑨ 以图示收束，随后 III-C 才分析稳定性。
- 借用条件句、由剩余可知关系转回设计、更新后返回使用式的次序。本文替换为 (3) 已知系数的理想解、(4) 的单行约束、(35) 之后的实际下一组采样。原文的单向正速度、周期性和渐近结论均不迁移。

## 2. Yanan Li 和 Shuzhi Sam Ge，Impedance Learning for Robots Interacting With Unknown Environments

IEEE Transactions on Control Systems Technology 22(4), 2014。PDF 2–4，1423–1425，blob c5d44593f66770ea37deef8aa27620d9876ada64。主看 II-B 及 III-B。

- II-A (4) 后明确未知环境仅供分析。II-B 写目标、结构图和目标阻抗 (5)。紧接 (5) 的段落按句为 ① 点出学习与位置控制两部分。② 学习应交付哪些参数及所依赖的环境信息。③ 说明环境模型难以准确获得。④ 用重复交互作为替代。⑤ 把虚拟期望轨迹交给内环，得到 (6)。⑥ 指明被外环修订的究竟是哪个量。⑦ 预告两节。关键主语从控制结构转到参数和外环实际修订量，文中 “only the virtual desired trajectory” 把边界落到变量上。
- III-A (7)–(9) 先给借用引理。III-B (10)–(12) 先写希望计算的梯度式，(11) 给出能算的因子并定义误差。紧随的三句依次为 ① “Because the environment dynamics are unknown” 指出剩余梯度不可得。② 引入前述引理补此缺口。③ “To employ the betterment scheme” 指明须先改写状态空间。后接 (12)–(15) 的具体转换，(16)–(18) 比较两种写法，最终代回 (10) 得 (19)。Remark 3 追到位置、速度、可能的力误差。
- 借用从抽象量返回实际更新式的论证。本文从 (18) 抽出关于锚点的仿射项，再用 (19)–(20) 明确协方差来源。该文的双环性能、趋近条件与梯度近似均不移入本文。

## 3. Ruiqing Zhang 等，Human–Robot Interactive Skill Learning and Correction for Polishing Based on Dynamic Time Warping Iterative Learning Control

IEEE Transactions on Control Systems Technology 32(6), 2024。PDF 5–7，2314–2316，blob b70e5efb1bf3cf756235f6c59497c916d3a5609f。主看 III-C.2 至 III-C.3。

- III-B (28)–(29) 从实际路径偏差引出可信度加权，输出已学路径。III-C 开始解释力跟踪仍受参考和阻抗参数影响，(30) 区分路径和下发指令。
- “Stiffness Estimation” 全段。① 给定迭代，接触模型 (31) 引入力、末端位置、刚度和静止位置。② “Ideally, considering two adjacent iterations” 用理想同位数据写差商 (32)。③ 说明抖动和速度改变了配准关系，引入对齐。④ “After the alignment” 用对齐值重写差商 (33)。⑤ 说明低通滤波的目的，得到带不同记号的 (34)。相邻小节 ① 在 (35) 中使用滤后刚度，列出初值、方向、力和滤波算子。② 指出路径和方向的已有来源。③ 由此限定只更新轴向。④ 将收敛条件指向前文。
- 迁移实际用量和前后两式的对应关系。SILC 中依次是未调整矩、调整后的均值、进入风险与窗口的量，以及缓冲值和执行值。本方法没有采用该文的对齐差商和刚度辨识。其末句略写收敛条件也不适合本文。

## 4. Xueyan Xing 等，Impedance Learning for Human-Guided Robots in Contact With Unknown Environments

IEEE Transactions on Robotics 39(5), 2023。作者主范例 P11，PDF 4–5，3708–3709，blob 4dfd467f4db870ab967c759adfa30c7ca658d9d4。原 PDF 对应既有 M01 和 M14。

- II-B (7)–(10) 先列无扰结果，再写扰动项与后果，给测得扰动时的理想抵消。接着 ① 说明人的负担如何变化。② 说明实际估计困难。③ 预告无需该未知量的设计。III (11)–(13) 之后由学习律回到控制器，再用单个欧拉步解释从初值如何计算。由 (14)–(18) 到定理的顺序使结果的对象明确。
- IV (19)–(21) 转为重复任务。式后按句为 ① 传统方法的固定周期前提。② 人的动作时长会变。③ “piecewise functions” 点明设计形式。④ 指出速度项。⑤ 由速度增大解释学习速度变化。⑥ “stops updating” 指明有效时段之外为何保留旧量。后段讨论周期选得太长的代价。迁移有效窗口与保留量，不照搬该文的增益、稳定性或复杂长句。

## 5. Yanan Li 等，Force, Impedance, and Trajectory Learning for Contact Tooling and Haptic Identification

IEEE Transactions on Robotics 34(5), 2018。补充范例 G03，PDF 4，1173，blob 583309b14c2abad503dfb219a75b498b61b8514b。

- 定理 1 (22) 给误差界与特例。III-A (23)–(25) 解释力和轨迹，紧随段落按句为 ① “does not show” 指出不能推出各参数收敛。② 回指 (10)，和为零不能推出各项消失。③ 给出进一步辨识所需的激励条件。④ 指向实验。下一段分别总结跟踪与参数，III-B 再谈特例。本文仅移用以一行观测说明不能分离参数的写法。本文的不同位移条件是局部设计矩阵的秩问题，不能由此套用该文的持续激励定理。

## 横向判断

Yang、Li 和 Ge、Zhang 均先从模型找出尚不能直接计算或使用的量，再把可用量放入实际控制或学习式。Yang 的 (18)→(21)→(18)、Li 和 Ge 的 (10)→(18)→(19)、Zhang 的 (32)→(34)→(35) 都有回到使用式的动作。Xing 补充何时停止更新，Li 等补充如何在式子附近限制结论。可复用的是这段计算与因果关系。各篇是否单设预备知识、使用 Remark、列欧拉步或写路线预告，仅是实现选择。本稿把接触模型放在 A、GP/PIC 放在 B，均在首次使用前引入，无需另起通用 GP 教程。
