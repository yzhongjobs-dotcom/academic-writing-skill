# 测试简报 B（第 4 轮）：本论文两处

论文：机器人与未知环境交互的迭代学习阻抗控制（IEEE TCYB）。稿件上下文见同文件夹的 paper_B.tex（已删去两处测试位置的原文，位置用 TEST POSITION 注释标出）。只能读 paper_B.tex、本简报和 skill。

## B1 贡献 (i)（作者 12/08 确认的逻辑）
- [5]、[6] 的 SOGP（与 ILC 结合）按核空间中的新颖度保留数据。
- 本文：ILC-informed fast-AGP 从时间–迭代记忆中预测阻抗参数，供 [18] 的 ILC 使用。
- 效果（实验支持的强度）：ILC 用更少的迭代达到期望性能。

## B2 III-A：从条件集到阻抗学习律（作者 12-09 确认的三步逻辑）
位置：paper_B.tex 中 TEST POSITION B2 处，即 GP 建模式及其 where 从句之后、S_tot 段之前。
1. fast-AGP 的预测是以条件集为条件的后验均值，所以把 ILC 递推嵌入 GP 预测，就是构造这个条件集。
2. ILC 沿迭代学习，所以上一轮迭代的样本块构成迭代维；fast-AGP 的滑动窗口保留本轮最新的样本，构成时间维，阻抗通过它在相似状态之间共享。两者合起来就是时间–迭代记忆。
3. 以时间–迭代记忆为条件的后验均值给出阻抗预测，ILC 从这个预测出发更新阻抗（学习律）。

可用的事实与符号（原稿已有，须保留）：
- 滑动窗口长度为 T，窗口内较近的数据用遗忘因子 λ 加权（后面 S_tot 段要用到 T 和 λ）。
- 上一轮的样本块取同一时刻及之后的样本：{(Z^{j−1}(t+i), y^{j−1}(t+i)) : 0 ≤ i ≤ ℓ}，共 ℓ+1 个样本，称为前向样本块（forward sample block）；y ∈ {B_d, S_d}。
- 要用的三个式子（式子本身不改，可调整其前后文字）：
  (a) 条件集：\widetilde X_t = X_t \cup \{(\mathcal Z^{j-1}(t+i), y^{j-1}(t+i)) : 0 \le i \le \ell\}，标签 eq:cond_set；X_t 是滑动窗口中的样本。
  (b) 预测：\hat{\mathcal B}_d(t) = \mathcal F_{\mathcal B_d}(\mathcal Z(t))，\hat{\mathcal S}_d(t) = \mathcal F_{\mathcal S_d}(\mathcal Z(t))。
  (c) 学习律（标签 eq:gp）：\mathcal B_d^j(t) = \hat{\mathcal B}_d(t) - \gamma_{\mathcal B}\dot e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T，\mathcal S_d^j(t) = \hat{\mathcal S}_d(t) - \gamma_{\mathcal S} e^j(t)(\dot\nu^j(t)-\dot\nu_d(t))^T，接在 "Following (eq:tradion_ilc)" 之后。
- 作者要求：直接写 fast-AGP 在本文中怎么用，不写"它原本怎样、我们怎样扩展"；写出创新性。
