# 摘要第一轮原文审核

基准 0af9f4506aca2fdbe87ceb2c09186ecdb344efdc。先读根目录要求、作者经验、《摘要写作方法》、四份云端协作说明、节点记录末尾、自主优化闭环，再核 SKILL、摘要指导、A09 与 A06–08、expression、第 14 轮结果和两份评审说明。比较基准为第 28 轮提交中的摘要 v13。

## 一、原文逐句比较

下列三篇在论文分组登记的学习范围内。由基准仓库取 PDF 字节，直接按页提取文本，逐句读完整摘要及引言至主要贡献。页为 PDF 页，括号内为印刷页。S 为摘要句。仅引短语，完整原文见链接。

### P17 · Yang 等 · Robot Learning System Based on Adaptive Neural Control and Dynamic Movement Primitives

IEEE TNNLS 30(3), 2019，DOI 10.1109/TNNLS.2018.2852711。[PDF](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/%E6%96%87%E7%8C%AE%E8%B5%84%E6%96%99/Robot_Learning_System_Based_on_Adaptive_Neural_Control_and_Dynamic_Movement_Primitives.pdf) 第 1 页（777），《原文摘要》31。

| 句 | 内容与承接 | 英文实现 |
|---|---|---|
| 1 | 学习系统同时负责运动生成和跟踪 | This paper proposes 加名词宾语，considering both 引出两项 |
| 2 | 先回答怎样表示示教动作 | During 限定阶段，DMPs are used to model |
| 3 | 回答为何用这种表示，给出趋向目标的稳定性 | Each DMP 回指，consists of 接关系从句 |
| 4 | 针对上一表示补入多示教信息，说明为什么组合 | 两个统计工具共用 are integrated，such that 指明可用信息 |
| 5 | 从模型转到生成的运动及可缩放性 | The motion generated 作主语，can be scaled |
| 6 | 把生成轨迹交给跟踪控制器，兑现首句后半 | controller 作主语，to track 的宾语带来源 |
| 7 | 回到该控制器内，交代网络补偿的对象 | In this controller 缩小范围，to compensate for |
| 8 | Baxter 实验支持系统 | 平台接结果，validity 较笼统 |

第 1 页引言由单示教不足引向多示教，第 2 页（778）图 1 后解释 GMM 建模、GMR 估计和未知负载下的跟踪，再用 former/latter 对应两项职责。摘要省略回归构造与前人对照。可学的是 S5–6 交接同一轨迹，单词 Besides 本身不能说明关联。

### P05 · Jiang 等 · Composite-Learning-Based Adaptive Neural Control for Dual-Arm Robots With Relative Motion

IEEE TNNLS 33(3), 2022，DOI 10.1109/TNNLS.2020.3037795。[PDF](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/%E6%96%87%E7%8C%AE%E8%B5%84%E6%96%99/Composite-Learning-Based_Adaptive_Neural_Control_for_Dual-Arm_Robots_With_Relative_Motion.pdf) 第 1 页（1010），《原文摘要》8。

| 句 | 内容与承接 | 英文实现 |
|---|---|---|
| 1 | 双臂任务、方法和不确定性 | This article presents，to perform 接任务，under 接条件 |
| 2 | 把区别落实为臂与物体间相对运动 | Different from 引出传统对象，with 限定本文场景 |
| 3 | 相对运动对应两臂职责 | 系统作主语，is first divided into |
| 4 | 两种控制目标落到所用技术 | is developed for 后并列轨迹与接触力控制 |
| 5 | 回扣首句未知动力学，网络引出新权值律 | to deal with 交代需要，with 引入学习律 |
| 6 | 历史回归数据使估计误差信息可用于改善收敛 | 重提 The composite learning，is mainly based on 接信息来源，such that 接用途 |
| 7 | 给估计收敛加部分持续激励条件 | condition 作主语，to ensure 指定估计对象 |
| 8 | 分开报告稳定性分析 | analysis 作主语，by using 引出工具 |
| 9 | 数值验证控制和学习算法 | Numerical simulation results 作主语，demonstrate 接对象 |

第 1 页引言说明滑动任务，第 2 页（1011）三项贡献区分控制框架、误差信息、激励条件。第 6 页（1015）式（48）、定理 1 和第 7 页 Remark 6 解释估计误差参与更新，跟踪与部分权值误差到小邻域，接触力误差有界。学 S5–6 的信息与作用，不能将 S7–9 读成全部误差趋零。

### G03 · Li 等 · Force, Impedance, and Trajectory Learning for Contact Tooling and Haptic Identification

IEEE T-RO 34(5), 2018，DOI 10.1109/TRO.2018.2830405。[PDF](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/%E6%96%87%E7%8C%AE%E8%B5%84%E6%96%99/Force_Impedance_and_Trajectory_Learning_for_Contact_Tooling_and_Haptic_Identification.pdf) 第 1 页（1170），《原文摘要》15。

| 句 | 内容与承接 | 英文实现 |
|---|---|---|
| 1 | 人如何使用工具，引出三种适应量 | Humans can 加动作，by adapting 交代方式 |
| 2 | 由人转到未知环境中的控制器 | Motivated by，controller 后接 that concurrently adapts |
| 3 | 分清参考轨迹调力、前馈力与阻抗补偿交互 | 轨迹作主语，is adapted to 接目的，while 并列另一职责 |
| 4 | 分析耦合后的收敛条件 | analysis 作主语，yields the conditions 限定强度 |
| 5 | 仿真回扣人的适应特性 | Simulations exhibit 加性质 |
| 6 | 实现结果落到具体工具任务和对照 | implementation 作主语，shows that 后接 can outperform |

第 1 页引言末段交代旧控制器遇障碍可能导致力增大，第 2 页（1171）首段解释轨迹随接触改变，后文说明两类更新量互相依赖。S3 压缩的是分工，不能推成独立算法。S5–6 支撑不同命题，不能借后句给本稿增加实机证据。

另读 Guo 等 ICIT 2024 同题近邻 [PDF](https://github.com/yzhongjobs-dotcom/academic-writing-skill/blob/0af9f4506aca2fdbe87ceb2c09186ecdb344efdc/%E6%96%87%E7%8C%AE%E8%B5%84%E6%96%99/%E5%AD%A6%E4%B9%A0%E7%BB%84/Spatial_Iterative_Learning_Control_for_Robots_in_Contact_with_Unknown_Environments.pdf) 第 1 页全摘要与第 2 页式（3）–（5）。S2–3 将参考生成交给跟踪，第 2 页有空间周期假设。它是会议对照，不计入三篇期刊，不移用其周期与收敛主张。

**共性与风格。** 三篇都及早界定任务，都用具体对象承接设计并给出作用，都把证据归给相应对象。两篇方法起笔，一篇由人的能力引入。只有 P05 单列传统做法，只有 G03 将两类验证分写。三篇支持的是写清设计如何合用，不能据此统一规定必须显式批评前人、列出每个模块或采用固定句数。

## 二、与原稿逐句对照

[原稿及作者附注](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/manuscript/abstract.md) 英文 173 词。以下中文重新按英文逐句对译，以免原附注的压缩译法掩盖差别。

This paper proposes a spatial iterative learning control method for robots to maintain a constant contact force on surfaces with unknown local geometric deviations and stiffness. Learning a separate correction for each grid cell limits the use of contact data from neighboring cells. The proposed method reconstructs a continuous-coordinate spatial response field relating force error to the axial displacement of the tool from a given nominal surface trajectory. Through a common contact equation, each measured displacement–force pair constrains the local response at the actual contact location. A recursive Gaussian process update propagates these constraints to nearby locations through spatial correlations and uses local conditional residuals to refine the response on revisits. With each field update during a pass, the controller revises the uncommitted reference corrections over a rolling horizon using a force-error risk criterion derived from posterior moments along the nominal path. In a ten-pass simulation on one surface with a common coarse geometric reference, the proposed method reduced the overall root-mean-square force error from 1.265 N with grid-based learning to 0.432 N.

本文提出一种空间迭代学习控制方法，使机器人在局部几何偏差和刚度未知的表面上维持恒定接触力。每格单独学习修正量限制了相邻格接触数据的利用。所提方法重建连续坐标上的空间响应场，将力误差与工具相对于给定名义表面轨迹的轴向位移联系起来。通过统一的接触方程，每对实测位移与力约束实际接触位置的局部响应。递推高斯过程更新通过空间相关性将这些约束传播到邻近位置，并在复访时利用局部条件残差细化响应。每轮中每次场更新后，控制器用沿名义路径的后验矩导出的力误差风险准则，在滚动时域上修订尚未提交的参考修正量。在一个表面、共用粗略几何参考的十轮仿真中，所提方法将网格学习的全程力均方根误差从 1.265 N 降至 0.432 N。

**提纲和修改依据。** 下表 C 对应 [英文与完整译文](candidate.md) 的句序。原稿有确切依据的比较和数值保留。

| 原稿 | 读者尚缺什么，候选如何解决 | 科学依据与写法 |
|---|---|---|
| S1 | 保留方法起笔。**路径变、表面固定**决定重复对象，原稿未点明。C1–2 将变化的路径置于任务，粗几何与未知局部量并列 | 引言第 1–2 段，II-A，III-A.1。P05 S1–2 |
| S2 | 独立更新限制邻格利用准确，C3 保留。S2 到 S3 尚可用插值作答，未解释为何学响应。C4 先交代**同一位置可复用的物理关系** | 引言第 5–6 段，II-A 式（2）。P05 S5–6，P17 S2–4 |
| S3–4 | common contact equation 仅命名方程。C5 先说单次测量可提供联合约束，保留不能分辨两系数的边界。C6 再命名场及空间坐标，避免把一次接触说成辨识 | 式（2）–（4）、II-C.3。P05 S6–7 |
| S5 | 原稿已有传播和复访。C7 将条件残差改写为**共享之外的局部变化**，解释与共享的分工。局部残差不以复访为定义条件 | 式（8）、（16）、（20）。G03 S3 |
| S6 | 原稿把更新、时域、风险、矩压在一句中。C8 先让读者看到可比较前方不同位移的力误差，C9 再由控制器据预测与不确定性同轮修订。明确是轴向参考修正 | II-D 式（23）–（25）、（32）、（35）。P17 S5–6 |
| S7 | 保留同一表面十轮的比较。C10 区分代理执行，C11 直接并列合并误差，消除从首轮到末轮下降的潜在误读 | III-A.2、式（37）、表 I。P05 S9，G03 S5–6 |

## 三、原稿七层自审

| 层次 | 原稿判断 | 判据 |
|---|---|---|
| 逻辑整体 | 未达到 | 三篇均及早交代任务特征，S1–3 未说明路径变化及跨轮复用依据 |
| 部分 | 未达到 | 三篇都把重点设计同任务相连。网格限制只能直接引出共享，尚不能独自引出响应场与同轮滚动设计 |
| 相邻句 | 未达到 | 三篇通过对象或职责接续。S5 到 S6 缺更新后能对候选位移作何预测 |
| 单句内容 | 达到 | S1–7 各有依据，S6 过密属表达问题。S7 证据与三篇一样有明确来源，仍可补代理范围 |
| 表达整体 | 达到 | 方法起笔与两篇一致，术语稳定，没有夸张首创 |
| 句型 | 未达到 | S6 集中四项限定，三篇均有直接的用途句可迁移，P17 S5–6 尤合适 |
| 用词搭配 | 未达到 | S5–6 的 local conditional residuals、posterior moments 数学上合适，未像三篇一样将重点落在对任务有什么用 |

未见明确数值或因果硬伤，核心动机可由原稿推想，尚需读者补足。候选保留原开篇和可核比较，新增篇幅用于路径、约束与预测，删去计算术语。控制代价、均值调整、延迟和冻结窗口留 II-D，复访细节留 II-C，第二组消融反例留 III-C，不能把 A 组总结果说成共享、残差或风险的独立收益。候选为定向改稿，未据此判 Skill 达标。

## 四、证据与复核

- 论文 d4460b19c4bf333003236094d922a0f3911eca40。核对 manuscript 下 abstract、introduction、method、simulation、conclusion、review 与 figures/plot.py。冻结 [rolling.py](https://github.com/yzhongjobs-dotcom/silc-gp/blob/61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca/independent-field-ilc/realtime-precision/validation/rolling.py) 的 coefficients、trial、execute 区分修正与实际位移，前两条已承诺指令保留，按组更新。均值调整后不宜笼统称精确后验期望。坐标可任取不等于跨块连续。一次观测实际为同一时段的平均量。
- 从论文提交 manuscript/figures/inputs 读 paired_ten_pass.json，双方十轮 streams 相等。直接读取 xia.npz 与 proposed.npz，SHA-256 与绘图脚本分别一致（前缀 7bb8782a、53d61ba7）。两个 FZU 形状均为 (10,3,15608)。对第一通道逐点减 5 N，合并平方取均值再开方，分别复得 1.2647073948332686、0.4320847715552126 N。未重跑仿真或验证硬件。没有对真实 Z 轴、完整轨迹或闭环收敛作推断。
- 根因区分。材料足，v13 已要求方法由问题推出，原稿未将这个要求执行到底。另有一个可检验的结构问题，Parts 表与提纲第 3 步按设计分配句子，What links the sentences 重点写先后交接，对共同完成一项能力时怎样取舍较弱。第 14 轮已发现理由少一步，旧版提升集中在单篇。故只在 trial/abstract.md 将这三处改成按科学关系分配篇幅，保留核心三问、A06/A07 和独立润色。不把测试论文写进 Skill。是否有效由实际比较决定。
