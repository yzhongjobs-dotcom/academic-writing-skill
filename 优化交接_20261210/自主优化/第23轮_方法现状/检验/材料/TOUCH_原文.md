# II. SENSING PRINCIPLE

The sensor employed in this paper follows the principle introduced in [Ref-17]. Three soft silicone layers are poured on top of an RGB fisheye camera (ELP USBFHD06H), surrounded by LEDs. From the bottom: a stiff transparent layer (ELASTOSIL® RT 601 RTV-2, mixing ratio 7:1, shore hardness 45A), which serves as a spacer and for light diffusion; a very soft transparent layer (Ecoflex™ GEL, ratio 1:1, shore hardness 000-35), which embeds a spread of randomly distributed polyethylene particles (microspheres with a diameter of 150 to 180 $\mu$m); a black layer (ELASTOSIL® RT 601 RTV-2, ratio 25:1, shore hardness 10A), which is more resistant to repeated contact than the middle layer and shields the sensor from external light. An exploded view of the sensor layers is depicted in Fig. 2. The volume of the gel containing the particles is 30×30×4.5 mm, while the joint volume of the particle layer and the black layer is 32×32×6 mm.

[Fig. 2: An exploded view of the tactile sensor employed in this paper is shown in the figure above.]

When the soft sensing surface is subject to force, the material deforms and displaces the particles tracked by the camera. This motion generates different patterns in the images, which can be processed to extract information about the contact force distribution causing the deformation.

# III. LEARNING IN SIMULATION

The contact force distribution is modeled here in a discretized fashion, by dividing the square sensing surface in $n\times n$ bins of equal area. Three matrices $F_x^G, F_y^G, F_z^G$ of size $n\times n$ represent the force distribution in the gel coordinate system, where the origin is placed at one of the surface corners, $x^G$ and $y^G$ are aligned with two perpendicular surface edges and $z^G$ is the vertical axis, pointing from the camera towards the surface, as shown in Fig. 4. Each matrix element represents the respective force component applied at the respective bin.

[Fig. 4: The figure depicts the coordinate systems employed, here shown in the two-dimensional case. The displacement vectors are retrieved from the FEM simulations in the gel coordinate system (superscript $G$) and transformed to the pinhole coordinate system (superscript $P$). Finally, the projected pixel displacements are computed as described in (5)-(6).]

The reconstruction of the force distribution can be posed as a supervised learning problem, even if there are no readily available commercial sensors that can measure the ground truth, i.e., the three-dimensional contact force distribution applied to soft materials, without altering the sensing surface. In fact, in [Ref-11] it was shown how highly accurate ground truth force distributions can be obtained by means of FEM simulations, where the corresponding nodal forces are summed within each bin to obtain the force distribution matrices. In [Ref-11], hyperelastic models of the soft materials employed were obtained via state-of-the-art characterization methods and used to simulate thousands of indentation experiments. In order to create a supervised learning dataset (see Fig. 3), the resulting ground truth labels were then matched to optical flow features extracted via an algorithm based on dense inverse search (DIS [Ref-18]). These features were obtained by replicating in reality the same indentation experiments. Conversely, in this paper the optical flow features, which are the input to the learning algorithm, are obtained as well from the simulated indentations and together with the ground truth labels contribute to generating a fully synthetic training dataset, greatly reducing the data collection efforts. The sim-to-real transfer is evaluated on real-world indentations performed at sampled surface locations, as discussed in Section IV.

[Fig. 3: As shown in (a), the strategy proposed in [Ref-11] was based on the collection of real-world images, from which optical flow features were extracted. Ground truth labels were obtained in simulation and assigned to these features to train a supervised learning architecture. The resulting architecture was then evaluated on a portion of this dataset, not used during training. Here the training dataset is fully generated in simulation by extracting synthetic optical flow features from FEM indentations. In this step, a reference pinhole camera model is employed. The sim-to-real transfer is evaluated on a dataset composed of real optical flow features, which are computed after the real-world (distorted) images are remapped to the reference pinhole model. (a) Dataset generation as in [Ref-11]; (b) Dataset generation proposed here]

## A. Generating optical flow features

The DIS optical flow algorithm estimates the displacement of the particles at each pixel between a reference frame (with the gel at rest) and the current frame. In order to replicate this functionality on the simulated indentations, the undeformed gel volume containing the particles is first sampled on a fine uniform grid of points. In the remainder of this paper, the positions of these points with the gel at rest are denoted as *undeformed locations*, while their positions after deformation are denoted as *deformed locations*. For each indentation, the respective displacement vectors are assigned to the undeformed locations, via an inverse distance weighted interpolation [Ref-19] of the displacement field obtained from the FEM simulations. This step ensures that 3D displacement vectors are estimated at uniformly spaced locations, since the FEM mesh is generally refined at sections of interest. Each of these displacement vectors emulates the motion that a particle located at the respective undeformed location at rest would experience during an indentation. Within a specific indentation, this means that a particle with an initial location in the gel coordinate system at

$$
s_j^G:=(x_j^G,y_j^G,z_j^G) \tag{1}
$$

is expected to move to a deformed location $s_j^G+\Delta s_j^G$, where

$$
\Delta s_j^G:=(\Delta x_j^S,\Delta y_j^S,\Delta z_j^S) \tag{2}
$$

represents the corresponding displacement vector, for $j=0,\ldots,N_{\mathrm{s}}-1$, with $N_{\mathrm{s}}$ the number of sampled locations. In order to simulate an optical flow estimation, the displacement vectors are projected to the image plane. This involves a coordinate transformation, from the gel coordinate system (aligned with the simulation coordinate system) to the image, employing an ideal pinhole camera model [Ref-20, p. 49], as depicted in Fig. 4. To this purpose, a displacement vector and its corresponding undeformed location are first transformed to the 3D pinhole camera coordinate system as

$$
\Delta s_j^P=R^{GP}\Delta s_j^G, \tag{3}
$$

$$
s_j^P=R^{GP}s_j^G+t^{GP}, \tag{4}
$$

where $R^{GP}$ and $t^{GP}:=(t_x^{GP},t_y^{GP},t_z^{GP})$ are the corresponding rotation matrix and a translation vector, respectively, comprising the reference camera's extrinsic parameters. The choice of these parameters is further discussed in Section IV. The resulting pixel displacement and the projection of the corresponding undeformed location on the image, i.e., $\Delta p_j:=(\Delta u_j,\Delta v_j)$ and $p_j:=(u_j,v_j)$, respectively, are then computed as

$$
\Delta p_j=K_{\mathrm{a},j}(s_j^P+\Delta s_j^P)-K_{\mathrm{b},j}s_j^P, \tag{5}
$$

$$
p_j=K_{\mathrm{b},j}s_j^P, \tag{6}
$$

with

$$
K_{\mathrm{a},j}=\frac{1}{z_j^P+\Delta z_j^P}\begin{bmatrix}f&0&u_{\mathrm{c}}\\0&f&v_{\mathrm{c}}\end{bmatrix}, \tag{7}
$$

$$
K_{\mathrm{b},j}=\frac{1}{z_j^P}\begin{bmatrix}f&0&u_{\mathrm{c}}\\0&f&v_{\mathrm{c}}\end{bmatrix}, \tag{8}
$$

where $|f|$ is the focal length and the camera center coordinates $u_{\mathrm{c}},v_{\mathrm{c}}$ are set at the image center. Since the particle layer has a square horizontal section of 30×30 mm, the image region of interest is set as a square of (arbitrary) dimension 440×440 pixels and the focal length is equally chosen for both the image coordinates as

$$
f:=\frac{440}{30}t_z^{GP}, \tag{9}
$$

to exactly fill the image with the particle layer. Note that $f$ is negative, due to the definition of the pinhole camera coordinate system.

In order to create a compact set of features, the image is divided into $m\times m$ regions of equal area. The pixel displacements are assigned to the image regions, based on the coordinates of the corresponding $p_j$. Then, the average of these displacements within each image region $(i,l)$, for $i=0,\ldots,m-1$ and $l=0,\ldots,m-1$, is computed for both components as

$$
\overline{\Delta u_{il}}=\frac{1}{\|w_{il}\|}\sum_{j\in\mathcal{J}_{il}}w_j\Delta u_j, \tag{10}
$$

$$
\overline{\Delta v_{il}}=\frac{1}{\|w_{il}\|}\sum_{j\in\mathcal{J}_{il}}w_j\Delta v_j, \tag{11}
$$

where $\mathcal{J}_{il}\subseteq\{0,\ldots,N_{\mathrm{s}}-1\}$ is the set of the displacement indices assigned to the region $(i,l)$, $w_j$ are averaging weights and $\|w_{il}\|:=\sum_{j\in\mathcal{J}_{il}}w_j$.

The weights are introduced to account for occlusions occurring in real-world images. In fact, since the synthetic optical flow emulates the displacement of the particles in reality, one must consider the fact that on real images some of the particles might be occluded by the particles closer to the camera. For this reason, each projected displacement is weighted in (10)-(11) with the probability of both its deformed and undeformed locations being visible in the image, that is,

$$
w_j:=\rho_j\sigma_j, \tag{12}
$$

where $\rho_j$ is the probability that a particle located (in the gel coordinate system) at $s_j^G$ is visible in the image frame taken with the gel at rest, and $\sigma_j$ is the probability that a particle located at $s_j^G+\Delta s_j^G$ is visible in the image frame taken after deformation, that is, at the time the optical flow is being computed. Note that here the two visibility events in the respective frames have been considered to be independent, which might not be a valid assumption for some special cases (e.g., for particles placed on the camera optical axis during centered vertical indentations). However, this simplifies the derivation and has proved to be a reasonable assumption in practice. The two probability values for each weight can be computed via Monte Carlo simulations, assuming that the density of the particles does not considerably change during an indentation. This is done by randomly drawing 100 different particle configurations and projecting them to the image plane using (4) and (6). Assuming that a spherical particle is projected to a circle in the image, the radius $r$ of the projected circle is computed as shown in the Appendix, and a particle is considered as occluded if its center in the image is covered by any other circle generated by a particle closer to the camera. Note that in the calculation of the weights, the particle configurations are sampled using the known particle-to-silicone ratio. The resulting particles are generally less than $N_{\mathrm{s}}$, which is chosen to be large enough to enhance robustness to numerical noise in the FEM results.

The probability of a visible particle is approximated in discrete 3D bins, to which particles are assigned depending on their position within the gel, dividing the number of visible particles in the bin by the total number of particles assigned to the respective bin. This is done for each particle layer configuration and the resulting probabilities are averaged over the 100 configurations. Both the values $\rho_j$ and $\sigma_j$ are retrieved from this probability discretization, depending on the locations $s_j^G$ and $s_j^G+\Delta s_j^G$ for the $j$-th displacement vector. Note that this is a valid procedure for computing $\sigma_j$ only if the density of the particles is constant over an indentation. This assumption is justified by the large number of particles spread within the gel at varying depths. However, this approximation becomes more severe for large deformations, when the particles tend not to spread homogeneously.

## B. Learning architecture

The learning task is addressed here as an image-to-image translation, also known as pixel-wise regression. In fact, the quantities obtained from (10)-(11) are rearranged to form an image-like tensor with two channels each with $m\times m$ elements. Similarly, the three matrices $F_x^G, F_y^G, F_z^G$ representing the force distribution are grouped in three channels each with $n\times n$ elements. In the following, the case subject of evaluation, i.e., $m=40$, $n=20$, will be considered.

In this paper, the neural network architecture is largely inspired by u-net [Ref-21], a well-known architecture widely employed for image segmentation tasks. The original version in [Ref-21] exhibited a fully convolutional structure, with a contracting path to extract context from the image patches and a symmetric expanding path (via upsampling) to assign a label to each pixel. Additionally, high resolution information was fed to the upsampled layers to perform pixel-wise regression. Here, the blocks inspired by u-net are placed after a spatial transformer network (STN [Ref-22]), which learns an affine transformation of the input features conditioned to the input itself, with the purpose of aligning the optical flow with the contact force distribution. The architecture is depicted in Fig. 5. Note that the STN block only transforms the input image using the learned affine transformation, retaining the initial input size.

[Fig. 5: The learning architecture is built upon an STN part and a slimmer version of u-net. For ease of visualization, some abbreviations have been introduced above. For instance, the label "3×3 conv, 4" indicates a convolutional layer with four output channels and a 3×3 kernel, while "1/2 max pooling" refers to a maximum pooling layer, which subsamples the input to half of its original size. Finally, "3×3 upconv, 4" represents an upconvolutional layer, which doubles the input size, and "FC 32" denotes a fully connected layer with 32 units. In (a), the dashed arrow indicates the concatenation of the high resolution content with the upsampled information. For all 3×3 convolutional layers, unitary zero-padding and a stride of 1 were used to retain the input size, as opposed to the last layer, where no padding and a stride of 2 halve the input to obtain 20×20 force distribution matrices. In (b), the *localization network* of the STN is shown, which learns a 6D affine transformation. No padding and a stride of 1 were used for the convolutional layers. In both (a) and (b), batch normalization and rectified linear unit activations were used at all convolutional and fully connected layers, with the exception of the respective output layers (in green). (a) Learning architecture and u-net blocks; (b) The STN localization network]

In order to close the sim-to-real gap, the synthetic optical flow features are perturbed during training via elastic deformation noise (see Fig. 6), which has been proven to be especially suitable for pixel-wise regression tasks [Ref-23].

[Fig. 6: In this figure, an example of the synthetic optical flow (OF) features before (a) and after (b) elastic deformation is shown. The color represents direction, while darker regions represent smaller displacements. (a) Original OF features; (b) Deformed OF features]

# IV. REAL DATA ADJUSTMENT

In real-world applications, the pinhole camera model does not capture the full camera projection, which exhibits lens distortion and various non-idealities. Camera calibration techniques aim to find the actual camera model from real images taken with the camera of interest. In this section, a procedure is proposed that enables the deployment of the neural network trained in simulation as described in Section III (assuming a pinhole projection) to a real-world sensor with a generic camera model. First, the employed camera calibration technique is presented. Then, an algorithm to remap the real world images to the pinhole reference model introduced in Section III is described.

## A. Camera calibration

Given the large field of view of the fisheye lens employed, a calibration technique that accounts for the lens distortion is required to accurately match the camera projection. The strategy presented in [Ref-24] was employed in this paper, since it is tailored to omnidirectional and fisheye cameras and enables straightforward calibration via a MATLAB toolbox. However, given the fact that in the application discussed here the camera is surrounded by silicone, the different refraction index with respect to air causes the light rays to deviate. Although the calibration method presented in [Ref-24] does not account for these refraction effects, shooting the calibration images directly through the same silicone medium (the stiffer rubber described in Section II) yielded accurate results. One of the calibration images is shown in Fig. 7. As a result of the calibration, the toolbox provides a function denoted as `world2cam`, which accounts for the intrinsic parameters and projects a 3D point in the coordinate system of the real-world camera to the corresponding pixel in the image. By feeding an image in which the origin of the calibration pattern is aligned with the FEM coordinate system, the toolbox also outputs the extrinsic parameters of interest, $R^{GC}$ and $t^{GC}$. These parameters represent a transformation from the FEM (or gel) coordinate system to the coordinate system of the real-world camera (see Fig. 8).

[Fig. 7: Six calibration images were used to obtain the real-world camera model. The images were taken before casting the two upper silicone layers, by placing a grid pattern at different positions, with only a transparent silicone medium of different shapes between the camera and the pattern. The calibration using the toolbox described in [Ref-24] obtained a subpixel reprojection error. (a) Calibration procedure; (b) Calibration image]

## B. Images remapping

The camera model obtained via calibration is employed to remap the images as if they were shot with the reference pinhole camera described in Section III. In this way, the neural network trained on the simulation data obtained via the pinhole model can be deployed to real tactile sensors with different intrinsic and extrinsic parameters, provided that they share the same gel geometry and mechanical properties.

The procedure is based on reprojecting the pixels in the distorted image onto the pinhole image via the corresponding 3D world points. Since the images provide 2D information, only the direction of the corresponding 3D points can be retrieved. To overcome this limitation, the vertical coordinate of the 3D points is considered to be fixed and known. Since the majority of the particles visible in the image are the ones closer to the camera, this vertical coordinate is set to the lowest point $z^P:=t_z^{GP}$ of the silicone layer containing the particles. Fig. 8 depicts the remapping procedure.

[Fig. 8: The remapping procedure is shown in this figure. A new pinhole camera image is generated by filling each pixel with the corresponding real image pixel, found by reflecting the appropriate image ray on the bottom of the particle layer. Note that this approximation is exact when the origins of the pinhole (superscript $P$) and real (superscript $C$) camera coordinate systems coincide.]

For each pixel $p:=(u,v)$ in the pinhole image, the respective 3D world approximation $s^P:=(x^P,y^P,t_z^{GP})$ is retrieved inverting the pinhole projection (see (6)) as

$$
x^P=\frac{t_z^{GP}}{f}(u-u_{\mathrm{c}}),\qquad y^P=\frac{t_z^{GP}}{f}(v-v_{\mathrm{c}}). \tag{13}
$$

The 3D point is then transformed to the coordinate system of the real-world camera via the appropriate rotation and translation,

$$
s^C=R^{GC}\left(R^{GP}\right)^{-1}\left(s^P-t^{GP}\right)+t^{GC}. \tag{14}
$$

Note that the reference pinhole extrinsic parameters $R^{GP}$ and $t^{GP}$, which can be arbitrarily chosen, are set in the vicinity of the expected $R^{GC}$ and $t^{GC}$, respectively, to limit the impact of the approximation introduced above. These parameters depend on the design and assembly of the real-world tactile sensors. Finally, the corresponding pixel in the real-world image is retrieved via the `world2cam` function. An example of a remapped image is shown in Fig. 9.

[Fig. 9: As shown in this figure, the remapping procedure removes most of the image distortion (see (a)), with the particle layer captured as a square in (b). (a) Original image; (b) Remapped image]
