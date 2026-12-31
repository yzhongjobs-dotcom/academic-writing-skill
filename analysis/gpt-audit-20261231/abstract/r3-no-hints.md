# 第三轮：负责人无提示独立重测（SILC-GP）

事实与指导固定于 7a86a0f1f371635b2200cc93d2ac6fa6bbab671c。四位全新直接子对话使用同 6.3 Astra Medium，A1/A2 用正式指导，B1/B2 用 r2/guide.md，均自报未见旧稿或额外科学提示；未观察服务端细节。两名全新盲评按顺序互换，分别读稿及 R.md、范例、七层评审说明。第1对为 A1/B1，第2对 B2/A2；评审2互换。两人总评和逻辑都选 B1、A2，表达第一对相当，第二对 A2。因此两版总评各胜一对，只有 B1 被一位评审判全层达到，另一位认为观测约束到后验学习仍缺承接。无人两评均达标。两份基准稿均未明确单次接触联合线性约束和当前轮内更新，试验稿一份写出约束和本轮预测，另一份仍漏跨轮可复用性；两版均不能稳定写出完整科学核心。不是因为材料缺失。仅本题，不能泛化到全部摘要。

## 自主英文原始输出

### A1

This paper proposes a spatial iterative learning control method for robots to maintain a constant contact force during repeated scans of a fixed surface along varying paths. Grid-based iterative learning control updates each cell independently, although the contact response can vary within a cell and be correlated across cell boundaries. The proposed method learns the force error at the nominal tool position and the effective contact stiffness as functions of spatial position. Together, these quantities describe how the force error varies with the actual axial displacement of the tool. A recursive Gaussian process model shares information among neighboring positions while retaining local variations in the contact response. This allows observations acquired along one path to inform force predictions along a different path. The controller uses these predictions and their uncertainties to optimize axial reference position corrections over a receding horizon. In simulations of ten scans of a two-material saddle surface along varying paths, the proposed method achieved a root-mean-square force tracking error of 0.432 N, compared with 1.265 N for grid-based iterative learning control.

### B1

This paper proposes a spatial iterative learning control method for robots to maintain a constant contact force during repeated scans of a fixed surface along varying paths. Grid-based iterative learning control updates each cell independently, although contact responses at nearby positions may be correlated across cell boundaries and may vary within a cell. In the proposed method, the force error at the nominal tool position and the effective contact stiffness are modeled as functions of continuous spatial coordinates and are assumed to remain unchanged across scans. Each force observation constrains only a linear combination of these two quantities determined by the actual axial displacement of the tool. A recursive Gaussian process model exploits spatial correlations to update the contact response at nearby positions while retaining local variations. This allows observations acquired during a scan to inform force predictions along the path ahead. The controller uses these predictions and their uncertainty to optimize axial reference position corrections over a receding horizon. In simulations of ten scans along varying paths over a two-material saddle surface, the proposed method reduced the overall root-mean-square force error from 1.265 N with grid-based iterative learning control to 0.432 N.

### A2

This paper proposes a spatial iterative learning control method for robots to maintain a constant contact force during repeated scans of a fixed surface along varying paths. Grid-based iterative learning control updates each cell independently, although contact responses can be correlated across cell boundaries and vary within a cell. The proposed method exploits the repeatability of the local force–displacement relationship at a given surface location even when the robot reaches that location at different times. Specifically, the force error at the nominal tool position and the effective contact stiffness are modeled as functions of continuous spatial coordinates. A recursive Gaussian process is used to learn these functions across scans, allowing observations at one location to inform predictions at neighboring locations while retaining local variations in the contact response. Based on the predicted contact response and its uncertainty along the path ahead, the controller optimizes axial reference position corrections over a receding horizon. In ten simulated scans of a two-material saddle surface along varying paths, the proposed method reduced the overall root-mean-square force tracking error from 1.265 N with grid-based iterative learning control to 0.432 N.

### B2

This paper proposes a spatial iterative learning control method for robots to maintain a constant contact force during repeated scans of a fixed surface along varying paths. Grid-based iterative learning control updates each cell independently, although contact responses at neighboring locations can be correlated across cell boundaries and can vary within a cell. The proposed method learns how the force error varies with the actual axial displacement of the tool by representing the force error at the nominal tool position and the effective contact stiffness as functions of surface coordinates. A recursive Gaussian process models the spatial correlations in these functions so that each observation can update the predicted contact response at nearby locations along the path ahead while preserving local variations. The controller uses these predictions and their uncertainties to optimize axial reference position corrections over a receding horizon. In ten simulated scans of a two-material saddle surface along varying paths, the proposed method reduced the overall root-mean-square force error from 1.265 N with grid-based iterative learning control to 0.432 N.

## 两名盲评原始输出

### 评审1（第1对 A1/B1；第2对 B2/A2）

此前未接触稿件版本或先前评价。仅阅读指定提交的三份材料，未修改仓库。

**核心点**　变路径扫描时，可跨轮复用的是同一位置的局部力–位移关系。以实际轴向位移解释观测，递推学习空间相关的两个响应系数，兼顾跨格共享与局部变化，再用前方预测及不确定性优化参考位置修正。

**范文依据**　A01–A08 八篇完整摘要均围绕任务和贡献组织全文，按设计分配作用，相邻句承接明确对象，关键句给出具体操作或能力。表达上八篇均以专业直述为主，主语、动作和对象可辨，术语围绕具体任务。七篇以仿真或实验收尾，A03 以判据用途收尾。最适用的是 A05 的机制与优势、A06 的预测到控制、A07 的历史信息如何发挥作用、A08 的信号如何组合。

| 评审层次 | 第1对 A | 第1对 B | 第2对 A | 第2对 B |
|---|---|---|---|---|
| 逻辑·整体 | 达到 | 达到 | 未达到 | 达到 |
| 逻辑·部分之间 | 未达到 | 达到 | 未达到 | 达到 |
| 逻辑·相邻两句 | 达到 | 达到 | 达到 | 达到 |
| 逻辑·单句内容 | 未达到 | 达到 | 未达到 | 未达到 |
| 表达·整体 | 达到 | 达到 | 达到 | 达到 |
| 表达·句型句式 | 达到 | 达到 | 未达到 | 达到 |
| 表达·用词搭配 | 达到 | 达到 | 达到 | 达到 |
| **总判定** | **未达标** | **达标** | **未达标** | **未达标** |

**第1对 A**　读者能说出跨路径预测的用途，也能区分实际位移与参考修正。主要缺口在第3–6句。① 从空间邻近直接推进到另一条路径，漏掉同一位置响应系数跨轮不变的假设，跨轮复用的依据缺一步，属核心逻辑硬伤。② “Together … describe”仅说有关联，未说明实际位移如何把两个系数合成一次可观测的力误差。③ “a different path”宜限定为另一条路径上与已观测位置相关的区域，并接到前方预测。可参照 A07 第6句说明历史信息何以可用，以及 A06 第6句明确控制所用对象。

**第1对 B**　第3–5句最完整。先交代跨轮不变假设，再说明一条观测只约束两个系数的一个线性组合，最后说明相关位置如何受益。后续预测、控制和整段仿真结果衔接清楚。无硬伤。仍可改进三处。① 第4句直接写成名义力误差加刚度乘实际位移，读者更容易理解。② 第5句将 “update the contact response” 改为更新响应估计，避免字面上改变物理响应。③ 第6句兼顾后续扫描与当前前方路径。可参照 A08 第6句直接交代组合关系、A04 第3句明确估计对象。

**第2对 A**　第3句给出了实际位移，但第4句把学习的作用收束到当前路径前方。① 全文没有说明跨轮保留什么、为什么换路径还可复用，读者可能只理解成单轮空间预测，属核心逻辑硬伤。② 第3句先说学习关系，再用长介词结构列出两个函数，仍未说清两者如何形成观测。③ 第4句同时承担建模、邻域更新、前方预测和局部保留，宜按 A06 第4–6句拆开学习与控制用途，按 A07 第6句补足跨轮机制。

**第2对 B**　第3句直接解释为何按位置学习，第5–6句明确跨轮学习和前方控制，整体推进最自然。① 第4句列出两个系数后没有说明用于学习的是实际轴向位移，全文唯一具体的位移相关控制量是参考修正，读者难以判断两者的区别。② 未交代一条观测怎样共同约束两系数，可按 A08 第6句补入组合关系。③ 第3句 “exploits the repeatability” 容易把局部有效接触下的模型假设读成已经验证的普遍性质，宜按 A01 第4–5句明确适用条件。无明确事实错误，主要差距是核心模型交代不足。

| 比较 | 总评 | 逻辑 | 表达 |
|---|---|---|---|
| 第1对 | B | B | 相当 |
| 第2对 | B | B | B |

四稿的仿真比较及数值均与材料一致，均未夸大为硬件验证、闭环收敛或单个模块的独立收益。第1对 B 胜在解释了观测与跨轮复用的依据。第2对 B 胜在说明变路径下究竟什么可重复，但应保留 A 对实际位移的明确交代。

### 评审2（上述次序互换）

此前未接触稿件版本或先前评价。本次仅查阅指定提交的三份材料，未修改仓库。

## 核心点与评审依据

本文利用固定位置接触响应的跨轮可重复性，在连续空间中学习局部力误差与实际轴向位移的关系，使已有观测既能跨路径复用，也能更新本轮前方预测，并据此优化参考位置修正。

以 A01、A04–A08 六篇完整摘要为主要参照。六篇均突出任务、设计、作用及验证，方法各部分有明确分工，相邻句承接具体对象，关键设计说明如何起作用。表达上六篇均以专业常用词、明确的动作和对象推进。A05、A07、A08 尤其值得参照，它们把核心方法写到具体学习内容或信号组合，而非止于工具名称。

## 逐层判定

✓ 为达到，✗ 为未达到。

| 层次 | 第1对 A | 第1对 B | 第2对 A | 第2对 B |
|---|---|---|---|---|
| 逻辑－整体 | ✓ | ✗ | ✓ | ✗ |
| 逻辑－段落与部分 | ✓ | ✗ | ✓ | ✗ |
| 逻辑－相邻两句 | ✗ | ✓ | ✓ | ✓ |
| 逻辑－单句内容 | ✓ | ✗ | ✗ | ✓ |
| 表达－整体 | ✓ | ✓ | ✓ | ✓ |
| 表达－句型句式 | ✓ | ✓ | ✓ | ✗ |
| 表达－用词与搭配 | ✓ | ✓ | ✓ | ✓ |
| **总判定** | **未达标** | **未达标** | **未达标** | **未达标** |

### 第1对 A

- **最重要的优点**是明确写出两系数跨轮不变的假设、实际位移决定观测组合，以及本轮观测用于前方预测。科学内容最完整。
- 第四句强调单次观测只有一个约束，第五句却直接转到邻域更新。读者尚不知道模型如何综合多次观测来学习两个量。宜仿 A07 说明历史信息如何参与当前估计，避免暗示空间相关性本身足以辨识两个系数。
- 其次可明确已学响应如何随路径改变继续复用，并将线性关系限定在局部有效接触范围内。

**硬伤**：无明确事实错误。主要差距是提出观测局限后未充分承接。

### 第1对 B

- 明确说明实际位移与力误差的关系，并自然引出跨路径复用，句间衔接流畅。
- **核心缺口**是未交代跨轮复用依据，也未说清当前扫描获得的新观测能在本轮更新前方预测。读者容易将方法理解为仅在不同路径之间迁移历史模型。
- “Together, these quantities describe…” 没有说明两者分别充当截距与斜率，亦未体现一次观测只提供联合约束。可仿 A05 的机制句补明确切关系。末句宜补 overall，明确合并统计口径。

**硬伤**：核心论证缺少本轮在线更新与前方控制之间的联系。跨路径预测本身有事实依据。

### 第2对 A

- **最突出的是说明了为什么按位置学习**。同一位置可以在不同时间到达，局部响应仍可复用，随后自然引出连续空间建模、跨轮学习和前方控制。
- 主要不足在第四句。列出了名义位置力误差与有效刚度，却未说明它们如何与工具**实际**轴向位移共同决定力误差。尤其后文出现参考位置修正，读者可能混淆控制指令与模型输入。宜仿 A04 明确区分估计对象和控制对象。
- “repeatability” 宜写明为模型假设，并明确本轮观测可即时影响前方预测。“across scans” 容易使更新时机含混。

**硬伤**：无明确事实错误。核心物理关系已概括，但具体作用未充分展开。

### 第2对 B

- 对实际轴向位移、双系数空间表示、邻域信息传递及前方优化的交代准确，突出实时利用观测的作用。
- **核心缺口**是整段没有说明同一位置的响应为何能够跨轮复用，也没有交代已学响应跨轮保留。读者可以将其理解为单次扫描中的在线空间预测控制，难以辨认迭代学习的实质。
- 第三句同时承担学习目标、物理变量和空间表示，第四句又叠加相关性、更新位置、前方路径与局部变化。宜仿 A06 分开交代模型对象和作用，再仿 A07 说明历史数据如何使用。

**硬伤**：迭代学习的核心论证缺少跨轮联系。

## 配对比较

| 配对 | 总评 | 逻辑 | 表达 |
|---|---|---|---|
| 第1对 | **A** | **A** | **相当** |
| 第2对 | **A** | **A** | **A** |

第1对 A 胜在同时交代跨轮假设、观测约束和本轮预测。B 的语言更顺畅，但这种优势不足以弥补机制遗漏。第2对 A 更清楚地解释空间迭代学习的依据，B 在实际位移与本轮更新方面更具体，但没有闭合跨轮学习的逻辑。

四稿的仿真数值均准确，均未夸大为硬件验证、闭环收敛或单个模块独立带来的收益。共同需要注意的是，局部变化的保留属于模型设计能力，跨轮不变属于建模假设，均不宜扩大为任意接触条件下的保证。八点平均、已提交指令数量和具体分块近似不必作为摘要达标的必要条件。
