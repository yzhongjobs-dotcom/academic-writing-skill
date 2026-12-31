# SILC-GP 贡献列表审阅候选

接在 d4460b19c4bf333003236094d922a0f3911eca40 的 manuscript/introduction.md 目标句后。保留前文关于 [Xia23]、[Widanage25] 的更新依据及 [Snelson07] 的 PIC 归属。前文重排时须复核。

## English

The main contributions of this paper are as follows.

1) We formulate spatial iterative learning as the reconstruction of a response field that relates axial displacement to force error. Each contact observation constrains a linear combination of the force error at the nominal position and the effective contact stiffness. The shared model transfers information between nearby locations, while local conditional residuals capture variations in the response.

2) We develop a rolling-horizon method for generating reference corrections from the response field. As new contact observations update the field, the controller reevaluates force-error risk along the nominal path using an adjusted quadratic criterion derived from posterior moments. It can thus revise the uncommitted reference corrections within the same pass.

## 中文对照

本文的主要贡献如下。

1) 我们将空间迭代学习表述为重构一个描述轴向位移与力误差关系的响应场。每次接触观测约束名义位置处力误差与有效接触刚度的一个线性组合。共享模型在相近位置间传递信息，局部条件残差则刻画响应的局部变化。

2) 我们提出一种根据响应场滚动生成参考修正量的方法。随着新的接触观测更新响应场，控制器采用由后验矩导出并经调整的二次准则，沿名义路径重新评估力误差风险。由此，控制器可以在同一轮扫描中修改尚未锁定的参考修正量。
