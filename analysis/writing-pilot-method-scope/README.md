# Method 局部写作试验｜公式前后的更新作用域

## 版本与处置

| 项目 | 版本 |
|---|---|
| 现行写作基线 | `0af9f4506aca2fdbe87ceb2c09186ecdb344efdc` |
| 试验版（仅 Method 指导一处） | `9f40c16332fa6ef1745bdeb49d124cfc86940344` |
| 撤回试验改动 | `2003cce38df0753b9dae2e5a59ed5b8a2e7f5e26` |
| SILC-GP 双语正式试题来源 | `9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a` |
| SILC-GP 审核记录所在分支头 | `7773415c6e77add07b3729bdf575e6e4051419cf` |

候选指导撤回。冻结 SILC-GP 仅用于核证，论文仓库未写入。未使用封存材料。

## 原文与根因

- [冻结英文附录 C](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/appendix.md#L294-L311) 与[中文附录 C](https://github.com/yzhongjobs-dotcom/silc-gp/blob/9a0b3c37cf18fa87f3f0cfc29c73cd73f8d5929a/manuscript/appendix.zh.md#L294-L311) 的公式前导集中交代前一次访问、位移差条件、两个常数、单位和计算项。英文正文 L1008 由[两份终校](https://github.com/yzhongjobs-dotcom/silc-gp/blob/7773415c6e77add07b3729bdf575e6e4051419cf/manuscript/audit-20261231/independent-final-reviews.md)分别指出阅读负担（L98、L234）。两种语言均在公式后明确每次访问都更新参考，因此局限是读者要读到后文才能确定作用域。终校未报告实际科学误读。
- 现行 `sections/method.md` L190–208 已规定公式前后对动作与符号的解释，入口步骤 2 也要求检查后文是否回答读者的自然问题。试验将公式说明的一条改成把前提紧贴其限定的动作，适用范围不同的后续动作另起。未加新读者步骤或专门术语。
- [Gopen 与 Swan](https://warwick.ac.uk/fac/cross_fac/complexity/study/msc_and_phd/co902/2012_13/GopenSwan_AmSci_ScientificWriting.pdf#page=9)原文将句首衔接和信息强调作为读者预期，明确反对机械地按新旧信息分位。[Xing 等原文](https://uwe-repository.worktribe.com/OutputFile/10888943#page=4) §III 式 (10) 引入时将可测性直接附于理想控制动作，再转到实际不可测时的设计。[Chen 等原文](https://fileserver-az.core.ac.uk/download/629894668.pdf#page=15) PDF 第 15 页第六组推力实验在分段公式前分别交代稳定与其他状态的动作；与 SILC 共同之处是让读者在进入公式前确定动作的条件。[Widanage 等 T-RO](https://github.com/yzhongjobs-dotcom/silc-gp/blob/d4460b19c4bf333003236094d922a0f3911eca40/papers/Widanage_TRO2025_Nonrepetitive-Path_ILC.pdf) p.4929 式 (17)–(20) 提供更近的按访问保留信息对照，本轮沿用[前轮原文核对](https://github.com/yzhongjobs-dotcom/silc-gp/blob/7773415c6e77add07b3729bdf575e6e4051419cf/manuscript/audit-20261231/independent-whole-reviews.md#L112)。

## 试验条件与结果

计划为两次成对的新会话写作，两名独立读者按互换顺序盲审，先读稿复述和评价，再用原文与事实核证。科技内容、提示和可访问 Skill 文件范围固定，版本以提交标识替换。作者侧核实本轮开始时额度为 100%。执行器明确请求 `gpt-6.2-sol` 和 `medium`，以及 `fork_turns=none`。各写稿者报告加载了 `SKILL.md`、`sections/method.md`、`sections/body.md`、`expression.md`、`examples/method.md`（M03、M15）及 `examples/body.md`（B04、B07）。三个会话均报告上层或周围任务上下文提示了 SILC-GP 的身份，一位明确说未认出具体段落。三稿均按自报告只使用冻结事实便笺作为论文内容。

- 基线和第一份试验稿都把刚度条件放在 C1 之前，把每次访问（包括首次）的参考动作另起，并且用显式等式指出条件未达时的刚度和方差保持。试验稿不存在可由本对检测到的作用域收益。
- 第二份试验稿也分开了动作，但公式前导只说更新刚度，C1 同时更新方差；位移差的定义在公式后；末段由更新后的符号回到 `u_c`，需要读者自行衔接。第一份试验稿和基线对此更明确。这些是执行者文本核对，未经独立盲评，不能排除单次波动。
- 通用规则的根因未证实。冻结稿问题可能来自统稿时把实现细节压在一段，而基线在同一材料的首次生成已经避开问题。展开篇幅也不同，不能由稿件显式程度推断终稿整体质量。
- 获 1 份基线和 2 份试验稿。执行者当时把认出研究身份视为隔离问题，因此取消第四次写作和两场盲审。负责人复核后澄清，认出 SILC-GP 不是作废条件。三个报告均没有具体披露见过目标段落、预期答案或另一版。保留三稿作为同条件写作调试证据；因没有完成独立盲评，验收仍未完成。基线已解决所试问题，因此维持撤回决定。

## 共用事实便笺

- The baseline is mesh iterative learning control (MILC) as implemented for the simulated scans. Nominal paths determine visits (see Section III-A). The recorded force is F^m_l, target F*, measured axial displacement z_l, current visit sample count n.
- The value stored in u_c determines the requested correction on the next visit. Common magnitude and rate limits apply during execution.
- Parameters: beta=10, sigma_F=0.07 N. Stiffness in N/mm. Per-cell initial u_c=0, k_hat=2 N/mm, J=0.4^2 (N/mm)^2.
- Closing a visit always stores the tuple (zbar, ebar, n), even on the first visit. Reference update u_c^+ = u_c - ebar/k_hat^+, using the resulting stiffness estimate.
- Formula group C1: V=(beta^2*sigma_F^2)/(Delta zbar)^2*(1/n_-+1/n); G=J*beta/(beta^2*J+V); k_hat^+=clip(k_hat+G*beta*((ebar-ebar_-)/Delta zbar-k_hat),1.2,2.8); J^+=(1-beta*G)^2*J+G^2*V. V is scaled difference-quotient noise variance and G is the gain.
- Visit means: zbar=sum(z_l)/n; ebar=sum(F^m_l-F*)/n, with equal sample weights. A minus subscript denotes the last visit to the same cell. Delta zbar=zbar-zbar_-. Apply C1 only with a previous visit and |Delta zbar|>10^-10 mm. Otherwise keep k_hat and J.

[三份实际试写](drafts.md)
