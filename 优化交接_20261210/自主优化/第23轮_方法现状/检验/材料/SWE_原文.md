# II. MATERIALS AND METHODS

## A. Wave Motion in Elastic Soft Materials

The wave equation that will be encoded into the deep neural network is simply described here. The equation of motion that governs elastic wave propagation is

$$\frac{\partial\sigma_{ij}}{\partial x_j}=\rho\frac{\partial^2u_i}{\partial t^2}, \tag{1}$$

where $\sigma_{ij}$ is the Cauchy stress tensor, $\rho$ is the mass density, $u_i$ is the displacement, $x_i$ ($i=1,2,3$) and $t$ are spatial coordinates and time, $j$ is a dummy index following Einstein summation convention, respectively. Here, we consider isotropic incompressible materials for which the constitutive relation is given by

$$\sigma_{ij}=\mu(\frac{\partial u_i}{\partial x_j}+\frac{\partial u_j}{\partial x_i})-p_0\delta_{ij}, \tag{2}$$

where $\mu$ is the shear modulus; in general, it varies with spatial coordinates $\mu=\mu(x_i)$. $\delta_{ij}$ denotes Kronecker delta. $p_0$ is a Lagrange multiplier associated with the incompressible constraint, i.e.,

$$\frac{\partial u_k}{\partial x_k}=0. \tag{3}$$

Inserting Eq. (2) into Eq. (1) yields

$$\rho\frac{\partial^2u_i}{\partial t^2}=\mu\frac{\partial^2u_i}{\partial x_j\partial x_j}+\frac{\partial\mu}{\partial x_j}(\frac{\partial u_i}{\partial x_j}+\frac{\partial u_j}{\partial x_i})-\frac{\partial p_0}{\partial x_i}. \tag{4}$$

Equation (4) denotes the wave equation expressed in terms of displacements. For SWE, the particle velocity $v_i=\frac{\partial u_i}{\partial t}$ is frequently used. We can take the time derivative of Eq. (4) and get the wave equation expressed in terms of $v_i$. For wave motions in $(x_1,x_2)$, the wave equations can be written as

$$\begin{cases}
\mu(\dfrac{\partial^2v_1}{\partial {x_1}^2}+\dfrac{\partial^2v_1}{\partial {x_2}^2})+2\dfrac{\partial\mu}{\partial x_1}\dfrac{\partial v_1}{\partial x_1}+\dfrac{\partial\mu}{\partial x_2}(\dfrac{\partial v_1}{\partial x_2}+\dfrac{\partial v_2}{\partial x_1})\\
\quad-p_{,1}-\rho\dfrac{\partial^2v_1}{\partial t^2}=0\\
\mu(\dfrac{\partial^2v_2}{\partial {x_1}^2}+\dfrac{\partial^2v_2}{\partial {x_2}^2})+2\dfrac{\partial\mu}{\partial x_2}\dfrac{\partial v_2}{\partial x_2}+\dfrac{\partial\mu}{\partial x_1}(\dfrac{\partial v_1}{\partial x_2}+\dfrac{\partial v_2}{\partial x_1})\\
\quad-p_{,2}-\rho\dfrac{\partial^2v_2}{\partial t^2}=0,
\end{cases} \tag{5}$$

where $p=\frac{\partial p_0}{\partial t}$, $p_{,i}=\frac{\partial p}{\partial x_i}$. And the updated incompressibility constraint reads

$$v_{1,1}+v_{2,2}=0. \tag{6}$$

Here we introduce a stream function $\psi=\psi(x_1,x_2,t)$ that satisfies

$$v_1=\frac{\partial\psi}{\partial x_2},\ v_2=-\frac{\partial\psi}{\partial x_1}, \tag{7}$$

which makes Eq. (6) automatically satisfied.

The wave motions are completely described by $\psi$ and $p$; both are functions of spatial coordinates and time. In contrast, the shear modulus $\mu$ varies with coordinates but is time-independent. We therefore will use separate neural networks for $\psi$ and $p$, and $\mu$.

## B. SWENet: A Physics-Informed Deep Neural Network for Shear Wave Elastography

Here we propose SWENet, which consists primarily of two deep neural networks, as shown in Fig. 1. In brief, neural network 1 (NN1) takes the spatial coordinates $(x_1,x_2)$ and time $t$ as inputs. Whereas neural network 2 (NN2) takes $(x_1,x_2)$ as input. The outputs of the neural networks are enforced to match the data and satisfy the physical constraints (i.e., the wave equations) after training. Therefore, the output of NN1 will closely approximate $\psi$ and $p$. And more importantly, the NN2 will infer the shear modulus in the region-of-interest (ROI) $\mu_{\mathrm{ROI}}$, the ultimate goal of SWE.

[Fig. 1: Architecture of the SWENet. Neural network 1 (NN1) takes the spatial coordinates and time as inputs and outputs the wave stream function $\psi$ and the Lagrange multiplier $p$ for the full field. Neural network 2 (NN2) takes the spatial coordinates as inputs and outputs the shear modulus within the region of interest (ROI). The loss function primarily consists of the physics-informed and data-driven parts. The networks are trained to minimize the loss function. $N_0=8\times10^4$ and $\varepsilon=10^{-4}$.]

As shown in Fig. 1, the ROI is a subdomain of the full field with an arbitrary shape; any points within ROI must have been illuminated by the traveling shear waves in order to infer $\mu_{\mathrm{ROI}}$. For simplicity, we took square ROIs for all the studies. We took fully connected feed-forward architectures for NN1 and NN2, as suggested in previous studies on PINN [Ref-28], [Ref-29]. Denote $L$ ($L>2$) the number of layers (an input layer, an output layer, and $L-2$ hidden layers) and $N_l$ the number of neurons for the $l$-th layer ($l=1,2,\ldots,L$). Taking the NN1 as an example (see Table I), $L=10$ and the numbers of neurons for the hidden layers are identical $N_l=40$ ($l=2,\ldots,9$). A fully connected feed-forward neural network is a transformation from the input $\boldsymbol{x}$ to the output $\boldsymbol{y}$

TABLE I: ARCHITECTURES OF THE FULLY CONNECTED FEED-FORWARD NEURAL NETWORKS USED IN SWENET

| NN | Input variables | Output variables | Hidden layers | Neurons of hidden layers (simulation dataset) | Neurons of hidden layers (experiment dataset) |
|---|---|---|---|---|---|
| NN1 | 3 | 2 | 8 | 40 | 40 |
| NN2 | 2 | 1 | 4 | 10 | 20 |

$$\begin{cases}
\hat{\boldsymbol{x}}^{(1)}=\boldsymbol{x}\\
\hat{\boldsymbol{x}}^{(l)}=\tanh(\boldsymbol{W}^l\hat{\boldsymbol{x}}^{(l-1)}+\boldsymbol{b}^l),\quad 1<l<L\\
\boldsymbol{y}=\boldsymbol{W}^L\hat{\boldsymbol{x}}^{(L-1)}+\boldsymbol{b}^L,
\end{cases} \tag{8}$$

where $\boldsymbol{W}^l$ ($\in\mathbb{R}^{N_l\times N_{l-1}}$) and $\boldsymbol{b}^l$ ($\in\mathbb{R}^{N_l}$) denote the weights and biases for the $l$-th layer (no weights and biases for the input layer), respectively. In this study $\tanh(x)=(e^x-e^{-x})/(e^x+e^{-x})$ is utilized as the activation function. It can be proved that the transformation can approximate any measurable functions [Ref-30]. The weights and biases will be identified through a training process based on the back-propagation algorithm [Ref-31], which aims to minimize a loss function $\mathcal{L}$.

In SWENet, $\mathcal{L}$ primarily consists of two parts, i.e., the data-driven part and the physic-informed part that encodes the wave equations. As $\psi$ is the output of NN1, $v_1$ and $v_2$ can be derived according to Eq. (7) by automatic differentiation of $\psi$ (see Fig. 1). The data-driven part $\mathcal{L}_{Data}$ is defined as

$$\mathcal{L}_{Data}=|v_2-v_2^*|_2, \tag{9}$$

where $v_2^*$ denotes experimental data. '$|\ |_2$' denotes the L2 norm. The physics informed part is $\mathcal{L}_{PDE}=\mathcal{L}_{PDE1}+\mathcal{L}_{PDE2}$, where

$$\begin{aligned}\mathcal{L}_{PDE1}=&\;|\mu(\frac{\partial^2v_1}{\partial x_1^2}+\frac{\partial^2v_1}{\partial x_2^2})+2\frac{\partial\mu}{\partial x_1}\frac{\partial v_1}{\partial x_1}\\ &+\frac{\partial\mu}{\partial x_2}(\frac{\partial v_1}{\partial x_2}+\frac{\partial v_2}{\partial x_1})-\frac{\partial p}{\partial x_1}-\rho\frac{\partial^2v_1}{\partial t^2}|_2,\end{aligned} \tag{10}$$

and

$$\begin{aligned}\mathcal{L}_{PDE2}=&\;|\mu(\frac{\partial^2v_2}{\partial x_1^2}+\frac{\partial^2v_2}{\partial x_2^2})+2\frac{\partial\mu}{\partial x_2}\frac{\partial v_2}{\partial x_2}\\ &+\frac{\partial\mu}{\partial x_1}(\frac{\partial v_1}{\partial x_2}+\frac{\partial v_2}{\partial x_1})-\frac{\partial p}{\partial x_2}-\rho\frac{\partial^2v_2}{\partial t^2}|_2.\end{aligned} \tag{11}$$

It is worth noting that $v_1$ has not been introduced into $\mathcal{L}_{Data}$ because currently only $v_2^*$ is available in experiments. It will be straightforward to incorporate $v_1$ into $\mathcal{L}_{Data}$ if $v_1^*$ is measurable, and we expect an improved performance of SWENet from introducing additional experimental data $v_1^*$ (see Sec.III-A). To balance the contributions of data and physics, we define

$$\mathcal{L}=\frac{1}{M}\lambda_{PDE}\mathcal{L}_{PDE}+\frac{1}{M}\lambda_{Data}\mathcal{L}_{Data} \tag{12}$$

where $\lambda_{PDE}$ and $\lambda_{Data}$ are hyperparameters that should be optimized, especially when noisy data are involved. $M$ denotes the number of the datapoints used for training, i.e., batch size. $M=M_i+M_o$, where $M_i$ and $M_o$ denote the numbers of datapoints taken from inside and outside of the ROI, respectively. The datapoints in the batch are randomly chosen from the spatiotemporal space ($x_1\times x_2\times t$) and will be updated every 1,000 epochs.

To terminate the training when the loss function reaches convergence, we define $N_0=8\times10^4$ and $\varepsilon=10^{-4}$, as shown in Fig. 1. The number of epochs needed for convergence primarily depends on the size of the network, batch size, learning rate (default value, 0.001), etc. For the network used in this study, we find the loss function gradually approaches to the convergence value when the epoch number is larger than $8\times10^4$. The loss function shows strong oscillations when approaching the convergence value. A big $\varepsilon$ such as $10^{-3}$ for the stopping criteria may be triggered by the oscillations before reaching the convergence. Here we choose $\varepsilon=10^{-4}$, which is usually triggered when the epoch number is larger than $N_0$ if the default learning rate is used, but can also be triggered earlier if a larger learning rate (e.g., 0.005) is used. For the latter case, the loss function has already reached convergence and thus the trigger for stopping works properly.

## C. Transfer Learning to Speed Up the Training of SWENet

Different from the data-driven deep learning approaches, SWENet is re-trained and infers the material parameters simultaneously when a new dataset is obtained from an experiment. Retraining on every dataset largely reduces the quantity of training data needed to avoid overfitting but makes the prediction process less efficient. We thus consider transfer learning to speed the training [Ref-32], [Ref-33]. In general, the weights and biases of NN1 and NN2 in the SWENet are initialized randomly, making the training of SWENet a time-consuming process. To speed up the training, we can perform transfer learning by utilizing the weights and biases of a well-trained SWENet. Please note it is unnecessary for the new dataset to have the same size as the well-trained one. In fact, when performing SWE measurements, the size and location of the ROI should be determined according to the size and location of a real tumor. Fewer iterations are needed to train SWENet for a new dataset if it is more similar to the well-trained one. In this study, SWENet is built on the deep learning framework Keras, which is based on Tensorflow 2.10.0 (cuda 11.2, cuDNN 8.1). The computer is equipped with 4 NVIDIA GeForce RTX 2080 Ti GPUs. For each case, every 100 epochs takes ∼60 s using one GPU.

