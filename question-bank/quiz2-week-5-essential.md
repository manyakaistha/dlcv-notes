---
title: "Week 5 — Quiz 2 Essential PYQs"
week: 5
status: complete
tags: [dlcv/quiz-2, dlcv/pyq]
---

**Navigation:** [[quiz-2-study-route|Quiz 2 study route]] · [[quiz2-syllabus-weeks-5-8|Week-by-week video topics]]

**Answer provenance:** The source-marked response records the extracted paper. The worked explanation is independently derived and source conflicts are explicitly qualified. Quiz 2 is cumulative through Week 8; related prerequisites can be tested.

# Week 5 Quiz 2 — Curated Previous Questions

**Selection:** 25 distinct genuine Quiz 2 questions, chosen for the provided Week 5 scope: Inception/ResNet and modern CNNs, transfer learning/fine-tuning, and CNN visualization. Detection questions are excluded. Original wording/options/keys are transcribed from the extraction bundle; explanations are independently worked study answers. A source key is evidence of what the paper marks, not a guarantee of correctness.

## Priority 1

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-2)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 2 · ID `6406532040089`

### Question 2

**Question ID:** `6406532040089` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 2

Why do very deep plain CNNs (without skip connections) sometimes show higher training error than shallower CNNs?

**Options**

**A.** The increased capacity leads to severe overfitting on the training set before convergence can be reached.<br>
*Option ID:* `6406536642485`

**B.** Optimization becomes harder; skip connections make learning identity mappings easier and improve gradient flow.<br>
*Option ID:* `6406536642486`

**C.** The receptive field becomes excessively large, causing the network to lose fine-grained spatial information.<br>
*Option ID:* `6406536642487`

**D.** Saturated activations cause exploding gradients that cannot be mitigated by standard initialization techniques.<br>
*Option ID:* `6406536642488`

### Concept-first worked solution

**Concept first.** A sufficiently deep plain network can become harder to optimize; this is the degradation phenomenon, distinct from overfitting and from merely vanishing gradients. A residual block learns $H(x)=F(x)+x$, so if extra depth is not useful it can approach the identity by driving $F(x)$ toward zero. **Worked answer (derived):** B, because the issue is optimization/degradation; residual paths let added layers approximate an identity transformation. This route also gives an additive gradient path: $\partial H/\partial x=I+\partial F/\partial x$.

### Source answer evidence

**Answer marked in extracted source:** **B** — Optimization becomes harder; skip connections make learning identity mappings easier and improve gradient flow..<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642486, PDF page 2.

## Priority 2

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-3)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 3 · ID `6406532040090`

### Question 3

**Question ID:** `6406532040090` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 2

In a standard ResNet-50 bottleneck block, the three convolutions are typically:

**Options**

**A.** 3×3, 1×1, 3×3<br>
*Option ID:* `6406536642489`

**B.** 1×1, 3×3, 1×1<br>
*Option ID:* `6406536642490`

**C.** 1×1, 5×5, 1×1<br>
*Option ID:* `6406536642491`

**D.** 3×3, 3×3, 3×3<br>
*Option ID:* `6406536642492`

### Concept-first worked solution

**Concept first.** A ResNet bottleneck reduces channel width cheaply, performs spatial processing at that smaller width, then expands channels to the block output. **Worked answer (derived):** the sequence is $1\times 1$ reduction, $3\times 3$ spatial convolution, $1\times 1$ expansion. A shortcut projection may be added where dimensions differ; it is not one of those three main-path convolutions.

### Source answer evidence

**Answer marked in extracted source:** **B** — 1×1, 3×3, 1×1.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642490, PDF page 2.

## Priority 3

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-4)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 4 · ID `6406532040091`

### Question 4

**Question ID:** `6406532040091` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 2, 3

In Inception/GoogLeNet modules, the main purpose of 1×1 convolutions is to:

**Options**

**A.** Increase the receptive field of subsequent convolutional layers without downsampling.<br>
*Option ID:* `6406536642493`

**B.** Reduce channel dimensionality (bottleneck) and add non-linearity<br>
*Option ID:* `6406536642494`

**C.** Act as a differentiable substitute for max-pooling operations to preserve exact spatial hierarchies.<br>
*Option ID:* `6406536642495`

**D.** Project the feature maps into a higher-dimensional space to separate entangled features.<br>
*Option ID:* `6406536642496`

### Concept-first worked solution

**Concept first.** In an Inception block, parallel filters capture different receptive-field scales. A $1\times 1$ convolution mixes channels and often reduces channel count before expensive spatial convolutions. **Worked answer (derived):** select dimensionality reduction / compute savings (as phrased by the keyed option), not spatial downsampling: stride-1 $1\times 1$ does not shrink height or width.

### Source answer evidence

**Answer marked in extracted source:** **B** — Reduce channel dimensionality (bottleneck) and add non-linearity.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642494, PDF page 3.

## Priority 4

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-5)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 5 · ID `6406532040092`

### Question 5

**Question ID:** `6406532040092` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 3

MobileNetV1 reduces computation primarily by using:

**Options**

**A.** Grouped convolutions followed by spatial pyramid pooling<br>
*Option ID:* `6406536642497`

**B.** Depthwise separable convolutions (depthwise + pointwise)<br>
*Option ID:* `6406536642498`

**C.** Asymmetric convolutions (e.g., factorizing a 3×3 into 3×1 followed by 1×3)<br>
*Option ID:* `6406536642499`

**D.** Low-rank matrix factorization of dense classification layers<br>
*Option ID:* `6406536642500`

### Concept-first worked solution

**Concept first.** MobileNet factorizes a dense convolution: a depthwise $K\times K$ operation filters each input channel independently, and a pointwise $1\times1$ convolution then mixes channels. **Worked answer (derived):** choose the depthwise-separable convolution option. Per spatial position the dense layer costs $K^2 C_i C_o$ multiply-accumulates, versus $K^2 C_i+C_i C_o$ for the factorized version (ignoring bias).

### Source answer evidence

**Answer marked in extracted source:** **B** — Depthwise separable convolutions (depthwise + pointwise).<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642498, PDF page 3.

## Priority 5

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-6)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 6 · ID `6406532040093`

### Question 6

**Question ID:** `6406532040093` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 3

EfficientNet’s key scaling idea is:

**Options**

**A.** Scaling the network depth logarithmically while linearly increasing the input resolution<br>
*Option ID:* `6406536642501`

**B.** Utilizing neural architecture search (NAS) to independently optimize depth, width, and resolution for each block<br>
*Option ID:* `6406536642502`

**C.** Compound scaling of depth, width, and resolution using a single coefficient<br>
*Option ID:* `6406536642503`

**D.** Adjusting the channel multiplier dynamically based on the target device's hardware constraints<br>
*Option ID:* `6406536642504`

### Concept-first worked solution

**Concept first.** EfficientNet scales a baseline network along depth, width, and input resolution in a coordinated way rather than changing only one axis. **Worked answer (derived):** select compound scaling with a single coefficient. In the canonical formulation, depth, width, and resolution scale approximately as $\alpha^\phi$, $\beta^\phi$, and $\gamma^\phi$, subject to a compute constraint.

### Source answer evidence

**Answer marked in extracted source:** **C** — Compound scaling of depth, width, and resolution using a single coefficient.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642503, PDF page 3.

## Priority 6

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-7)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 7 · ID `6406532040094`

### Question 7

**Question ID:** `6406532040094` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 3, 4

You have a pretrained CNN backbone and only 500 labeled images for a new task. A strong first baseline is:

**Options**

**A.** Fine-tune the entire network immediately using a very small learning rate to preserve pre-trained features<br>
*Option ID:* `6406536642505`

**B.** Freeze backbone, train a new classifier head; optionally unfreeze later with smaller LR<br>
*Option ID:* `6406536642506`

**C.** Train a completely new architecture from scratch using heavy data augmentation to compensate for the lack of data<br>
*Option ID:* `6406536642507`

**D.** Unfreeze the backbone from the bottom layers upwards, gradually increasing the learning rate<br>
*Option ID:* `6406536642508`

### Concept-first worked solution

**Concept first.** With few labels, a frozen pretrained backbone preserves generic features while a newly initialized task head learns the target labels. This is the low-variance baseline; full fine-tuning can follow if validation supports it. **Worked answer (derived):** freeze the backbone and train a linear/classification head first. Keep the split patient/image independent where near-duplicates could leak.

### Source answer evidence

**Answer marked in extracted source:** **B** — Freeze backbone, train a new classifier head; optionally unfreeze later with smaller LR.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642506, PDF page 4.

## Priority 7

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-8)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 8 · ID `6406532040095`

### Question 8

**Question ID:** `6406532040095` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 4

When fine-tuning a model, what is a common way to prevent the new training from "overwriting" or destroying the useful features already learned during pre-training?

**Options**

**A.** Applying a high dropout rate exclusively to the newly initialized classification head<br>
*Option ID:* `6406536642509`

**B.** Use differential learning rates (small LR for the pre-trained backbone, larger LR for the new head)<br>
*Option ID:* `6406536642510`

**C.** Re-initializing the weights of the last convolutional block before training<br>
*Option ID:* `6406536642511`

**D.** Freezing the classification head and only fine-tuning the backbone features<br>
*Option ID:* `6406536642512`

### Concept-first worked solution

**Concept first.** Catastrophic forgetting occurs when target gradients alter useful pretrained representations too aggressively. Differential learning rates use a smaller rate for the backbone and a larger one for the newly initialized head. **Worked answer (derived):** select the option specifying a lower backbone learning rate (or gradual unfreezing, if so keyed). This preserves, but does not guarantee retention of, pretrained features.

### Source answer evidence

**Answer marked in extracted source:** **B** — Use differential learning rates (small LR for the pre-trained backbone, larger LR for the new head).<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642510, PDF page 4.

## Priority 8

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-9)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 9 · ID `6406532040096`

### Question 9

**Question ID:** `6406532040096` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 4

Which method produces a heatmap by weighting convolutional feature maps using gradients of a target class score?

**Options**

**A.** Guided Backpropagation<br>
*Option ID:* `6406536642513`

**B.** Grad-CAM<br>
*Option ID:* `6406536642514`

**C.** SmoothGrad<br>
*Option ID:* `6406536642515`

**D.** Integrated Gradients<br>
*Option ID:* `6406536642516`

### Concept-first worked solution

**Concept first.** Grad-CAM differentiates a target class score with respect to convolutional feature maps, averages gradients spatially to obtain channel weights, then forms a ReLU-clipped weighted sum. **Worked answer (derived):** Grad-CAM; the gradients weight maps, not individual input pixels.

### Source answer evidence

**Answer marked in extracted source:** **B** — Grad-CAM.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642514, PDF page 4.

## Priority 9

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-16)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 16 · ID `6406532040103`

### Question 16

**Question ID:** `6406532040103` · **Type:** MSQ · **Marks:** 1<br>
**PDF pages:** 6

Which statements can be true in practice when fine-tuning with small batch sizes?

**Options**

**A.** Freezing BatchNorm running statistics can improve stability.<br>
*Option ID:* `6406536642541`

**B.** If the new dataset distribution differs, re-estimating BN stats may help.<br>
*Option ID:* `6406536642542`

**C.** Setting BatchNorm to training mode with a batch size of 1 provides an unbiased estimate of the population variance.<br>
*Option ID:* `6406536642543`

**D.** Calling .eval() on a BatchNorm layer disables the application of the learned affine parameters (γ, β).<br>
*Option ID:* `6406536642544`

### Concept-first worked solution

**Concept first.** Batch normalization uses minibatch estimates during training and running estimates at inference. Small batches make the estimates noisy; fine-tuning often freezes BN statistics while still choosing deliberately whether affine parameters train. **Worked answer (derived):** A and B. Freezing pretrained running statistics reduces noise from tiny batches; if the target distribution differs, recalibrating running statistics on representative target data can improve inference. These are conditional strategies, not universal rules.

### Source answer evidence

**Answer marked in extracted source:** **A**, **B** — Freezing BatchNorm running statistics can improve stability; If the new dataset distribution differs, re-estimating BN stats may help..<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642541, PDF page 6; Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642542, PDF page 6.

## Priority 10

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-21)

**Source:** `da5006_2026T1_Q2_NA.md` · Quiz 2, 2026T1 · Question 21 · ID `6406532040108`

### Question 21

**Question ID:** `6406532040108` · **Type:** SA · **Marks:** 1<br>
**PDF pages:** 8

A ResNet bottleneck block takes 256 channels in and uses:<br>
1×1 conv to 256 channels → 3×3 conv at 256 → 1×1 conv to 1024 channels. Ignore bias.<br>
Compute total parameters in these three convolutions (exclude projection shortcut).

### Concept-first worked solution

**Concept first.** In a ResNet bottleneck with inner width $C$, the three convolutions are $1\times 1$ to reduce width, $3\times 3$ at width $C$, and $1\times 1$ to expand to output width. **Worked answer (derived):** select reduce–spatial–expand in that order.

### Source answer evidence

**Answer marked in extracted source:** 917504<br>
**Source evidence:** Green text in 'Possible Answers : 917504', PDF page 8.

## Priority 11

[Open original extracted question](../sources/exam-papers/da5006_2026T2_Q2_NA.md#question-6)

**Source:** `da5006_2026T2_Q2_NA.md` · Quiz 2, 2026T2 · Question 6 · ID `6406532194388`

### Question 6

**Question ID:** `6406532194388` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 3

Which method produces a heatmap by weighting convolutional feature maps using gradients of a target class score?

**Options**

**A.** PCA<br>
*Option ID:* `6406537126046`

**B.** Grad-CAM<br>
*Option ID:* `6406537126047`

**C.** Histogram equalization<br>
*Option ID:* `6406537126048`

**D.** t-SNE<br>
*Option ID:* `6406537126049`

### Concept-first worked solution

**Concept first.** Grad-CAM localizes class evidence by using gradients of the class score to weight late convolutional feature maps. **Worked answer (derived):** Grad-CAM. The output is coarse because feature maps are spatially downsampled; upsampling makes a heatmap but does not create pixel-accurate segmentation.

### Source answer evidence

**Answer marked in extracted source:** **B** — Grad-CAM.<br>
**Source evidence:** Option B (6406537126047) is rendered in green font (#008000) with a checkmark icon (xref 1714).

## Priority 12

[Open original extracted question](../sources/exam-papers/da5006_2026T2_Q2_NA.md#question-12)

**Source:** `da5006_2026T2_Q2_NA.md` · Quiz 2, 2026T2 · Question 12 · ID `6406532194384`

### Question 12

**Question ID:** `6406532194384` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 5

In Inception/GoogLeNet modules, the main purpose of 1×1 convolutions is to:

**Options**

**A.** Increase spatial resolution<br>
*Option ID:* `6406537126030`

**B.** Reduce channel dimensionality (bottleneck) and add non-linearity<br>
*Option ID:* `6406537126031`

**C.** Replace pooling<br>
*Option ID:* `6406537126032`

**D.** Implement residual learning<br>
*Option ID:* `6406537126033`

### Concept-first worked solution

**Concept first.** Inception’s $1\times1$ bottleneck reduces channel width before costly multi-scale branches; it also adds cross-channel nonlinear mixing. **Worked answer (derived):** select the option describing bottleneck dimensionality reduction and computational savings.

### Source answer evidence

**Answer marked in extracted source:** **B** — Reduce channel dimensionality (bottleneck) and add non-linearity.<br>
**Source evidence:** Option B (6406537126031) is rendered in green font (#008000) with a checkmark icon (xref 1714).

## Priority 13

[Open original extracted question](../sources/exam-papers/da5006_2026T2_Q2_NA.md#question-20)

**Source:** `da5006_2026T2_Q2_NA.md` · Quiz 2, 2026T2 · Question 20 · ID `6406532194400`

### Question 20

**Question ID:** `6406532194400` · **Type:** SA · **Marks:** 4<br>
**PDF pages:** 7

A ResNet bottleneck block takes 256 channels in and uses:

1×1 conv to 256 channels → 3×3 conv at 256 → 1×1 conv to 1024 channels. Ignore bias.

Compute total parameters in these three convolutions (exclude projection shortcut).

**Response type:** Numeric<br>
**Evaluation required:** Yes<br>
**Answers type:** Equal

### Concept-first worked solution

**Concept first.** For a bottleneck block without biases, parameters equal the sum of kernel area × input channels × output channels for each convolution. **Worked answer (derived):** $1·1·256·256 + 3·3·256·256 + 1·1·256·1024 = 65,536+589,824+262,144=917,504$.

### Source answer evidence

**Answer marked in extracted source:** 917504<br>
**Source evidence:** Source key specifies Possible Answers : 917504 (Answers Type : Equal, green font #008000).

## Priority 14

[Open original extracted question](../sources/exam-papers/da5006_2024T1_Q2_NA.md#question-150)

**Source:** `da5006_2024T1_Q2_NA.md` · Quiz 2, 2024T1 · Question 150 · ID `640653766152`

### Question 150

**Question ID:** `640653766152` · **Type:** MSQ · **Marks:** 2<br>
**PDF pages:** 3

Which of the below properties are not exhibited by the gradient-based explanation generation method, Grad-CAM? (Select all that apply)

**Options**

**A.** Grad-CAM saliency map only computes gradients for important pixels while calculating weights, so pixels that contribute more to a specific class are considered<br>
*Option ID:* `6406532564183`

**B.** Grad-CAM can’t generate explanation directly from the given CNN and needs additional retraining<br>
*Option ID:* `6406532564184`

**C.** Grad-CAM is very reliable at identifying multiple instances of objects with occlusions<br>
*Option ID:* `6406532564185`

**D.** Grad-CAM can help localize objects without positional supervision<br>
*Option ID:* `6406532564186`

### Concept-first worked solution

**Concept first.** Grad-CAM uses gradients of the class score with respect to feature maps; it is not a pixel-gradient selection procedure. It needs no retraining of the CNN and can provide weak localization, though occlusion and multiple-instance limitations remain. **Worked answer (derived):** the keyed option A is the statement not exhibited; it falsely describes pixel-selective gradients.

### Source answer evidence

**Answer marked in extracted source:** **A** — Grad-CAM saliency map only computes gradients for important pixels while calculating weights, so pixels that contribute more to a specific class are considered<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 18) for Option ID 6406532564183. Options B, C, D marked with red text and cross icons., PDF page 3.

## Priority 15

[Open original extracted question](../sources/exam-papers/da5006_2024T1_Q2_NA.md#question-151)

**Source:** `da5006_2024T1_Q2_NA.md` · Quiz 2, 2024T1 · Question 151 · ID `640653766153`

### Question 151

**Question ID:** `640653766153` · **Type:** MSQ · **Marks:** 2<br>
**PDF pages:** 3, 4

Which of the following statements accurately describes the visualization techniques used in Convolutional Neural Networks (CNNs)? (Select all that apply)

**Options**

**A.** Activation maximization methods identify input image region that maximally activates specific neurons in the network.<br>
*Option ID:* `6406532564187`

**B.** Filter visualization techniques display the learned weights of convolutional filters in the network.<br>
*Option ID:* `6406532564188`

**C.** Kernel visualization involves directly observing the values of convolutional filters during network training.<br>
*Option ID:* `6406532564189`

**D.** Principal Component Analysis (PCA) is commonly employed to reduce the dimensionality of feature maps for visualization purposes.<br>
*Option ID:* `6406532564190`

### Concept-first worked solution

**Concept first.** Filter visualization displays learned kernel weights; activation maximization optimizes an input to activate a unit; feature-map dimensionality reduction can use PCA. **Worked answer (derived):** A and B only per the source key. PCA is a valid visualization tool in general, but this paper’s marked key excludes D; retain the source key and flag that statement’s broad wording as potentially defensible depending on the intended feature-map representation.

### Source answer evidence

**Answer marked in extracted source:** **A**, **B** — Activation maximization methods identify input image region that maximally activates specific neurons in the network.; Filter visualization techniques display the learned weights of convolutional filters in the network.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 18) for Option ID 6406532564187, PDF page 4; Green option text (0x8000) and check icon (xref 18) for Option ID 6406532564188, PDF page 4.

## Priority 16

[Open original extracted question](../sources/exam-papers/da5006_2024T1_Q2_NA.md#question-158)

**Source:** `da5006_2024T1_Q2_NA.md` · Quiz 2, 2024T1 · Question 158 · ID `640653766154`

### Question 158

**Question ID:** `640653766154` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 7, 8

Which method is commonly used to explain Convolutional Neural Networks (CNNs) through visualization?

**Options**

**A.** Feature Concatenation<br>
*Option ID:* `6406532564191`

**B.** Dimension Reduction<br>
*Option ID:* `6406532564192`

**C.** Gradient-weighted Class Activation Mapping (Grad-CAM)<br>
*Option ID:* `6406532564193`

**D.** Random Initialization<br>
*Option ID:* `6406532564194`

### Concept-first worked solution

**Concept first.** Grad-CAM (gradient-weighted class activation mapping) combines class-score gradients and convolutional maps to produce a class-specific localization map. **Worked answer (derived):** option C, directly matching the method name.

### Source answer evidence

**Answer marked in extracted source:** **C** — Gradient-weighted Class Activation Mapping (Grad-CAM)<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 18) for Option ID 6406532564193, PDF page 8.

## Priority 17

[Open original extracted question](../sources/exam-papers/da5006_2024T2_Q2_NA.md#question-118)

**Source:** `da5006_2024T2_Q2_NA.md` · Quiz 2, 2024T2 · Question 118 · ID `640653856579`

### Question 118

**Question ID:** `640653856579` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 3

Which one of the following statements is false?

**Options**

**A.** In a max pooling layer, the unit that gets selected (maximum entry) in forward propagation gets all the gradient during backpropagation.<br>
*Option ID:* `6406532878462`

**B.** Residual blocks are used in ResNets to avoid the vanishing gradient problem.<br>
*Option ID:* `6406532878463`

**C.** Feature maps of initial layers of a CNN capture more abstract concepts than the feature maps of final layers.<br>
*Option ID:* `6406532878464`

**D.** Dilated convolution increases the receptive field size when compared to the standard convolution operator.<br>
*Option ID:* `6406532878465`

### Concept-first worked solution

**Concept first.** Early CNN layers generally encode edges and textures; deeper layers combine them into more abstract, class-specific patterns. **Worked answer (derived):** option C is false because it reverses this hierarchy. Residual blocks add an identity shortcut, max-pool sends gradient through selected maxima, and dilation enlarges receptive field without adding kernel weights.

### Source answer evidence

**Answer marked in extracted source:** **C** — Feature maps of initial layers of a CNN capture more abstract concepts than the feature maps of final layers..<br>
**Source evidence:** Green check icon beside option ID 6406532878464 on page 3.

## Priority 18

[Open original extracted question](../sources/exam-papers/da5006_2024T2_Q2_NA.md#question-119)

**Source:** `da5006_2024T2_Q2_NA.md` · Quiz 2, 2024T2 · Question 119 · ID `640653856580`

### Question 119

**Question ID:** `640653856580` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 3

Match the following:

![Question 119, matching table](../sources/exam-papers/assets/da5006_2024T2_Q2_NA/q119_match_table.png)

**Figure 2.** Source matching table for Question 119.

| Column 1 | Column 2 |
| :--- | :--- |
| 1) Backpropagation-to-image | i) Weighting gradients based on footprints of objects |
| 2) CAM | ii) Regularization on image pixels |
| 3) Grad-CAM++ | iii) Class-discriminative |
| 4) Guided Grad-CAM | iv) Fine-grained and class-discriminative |
| | v) Strictly negative gradients are considered |

**Options**

**A.** 1→ v, 2→ iv, 3→ ii, 4 → i<br>
*Option ID:* `6406532878466`

**B.** 1→ i, 2→ iv, 3 → iii, 4→ ii<br>
*Option ID:* `6406532878467`

**C.** 1→ i, 2→ v, 3 → iii, 4→ iv<br>
*Option ID:* `6406532878468`

**D.** 1→ ii, 2→ iii, 3 → i, 4 →iv<br>
*Option ID:* `6406532878469`

### Concept-first worked solution

**Concept first.** Backpropagation-to-image optimizes input pixels with regularization; CAM projects class weights onto feature maps; Grad-CAM++ refines gradient weighting for object locations; Guided Grad-CAM combines class-discriminative localization with fine detail. **Worked answer (derived):** 1→ii, 2→iii, 3→i, 4→iv (option D). The source matching image is included.

### Source answer evidence

**Answer marked in extracted source:** **D** — 1→ ii, 2→ iii, 3 → i, 4 →iv.<br>
**Source evidence:** Green check icon beside option ID 6406532878469 on page 3.

## Priority 19

[Open original extracted question](../sources/exam-papers/da5006_2024T3_Q2_NA.md#question-141)

**Source:** `da5006_2024T3_Q2_NA.md` · Quiz 2, 2024T3 · Question 141 · ID `6406531031075`

### Question 141

**Question ID:** `6406531031075` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 6

Match the following:

| Network | Feature / Layer |
| :--- | :--- |
| 1) VGGNet | i) $1 \times 1$ convolution |
| 2) EfficientNet | ii) identity mapping |
| 3) GoogleNet | iii) $3 \times 3$ convolution |
| 4) ResNet | iv) $7 \times 7$ convolution |
| | v) depth-wise separable convolutions |

![Architecture matching items for Question 141](../sources/exam-papers/assets/da5006_2024T3_Q2_NA/q141_matching_table.png)

**Figure 14.** Architecture matching items for Question 141.

**Options**

**A.** 1→iv, 2→ii, 3→v, 4→i<br>
*Option ID:* `6406533487224`

**B.** 1→iv, 2→iii, 3→v, 4→ii<br>
*Option ID:* `6406533487225`

**C.** 1→iv, 2→v, 3→ii, 4→iii<br>
*Option ID:* `6406533487226`

**D.** 1→iii, 2→v, 3→i, 4→ii<br>
*Option ID:* `6406533487227`

### Concept-first worked solution

**Concept first.** VGG is characterized by stacks of $3\times 3$ convolutions; EfficientNet uses MBConv blocks with depthwise spatial filtering; GoogLeNet/Inception uses $1\times 1$ bottlenecks; ResNet uses identity shortcuts. **Worked answer (derived):** D: 1→iii, 2→v, 3→i, 4→ii. Each match follows the signature mechanism listed in the stem.

### Source answer evidence

**Answer marked in extracted source:** **D** — 1→iii, 2→v, 3→i, 4→ii<br>
**Source evidence:** Green check icon and green text on Option ID `6406533487227`, PDF page 6.

## Priority 20

[Open original extracted question](../sources/exam-papers/da5006_2024T3_Q2_NA.md#question-150)

**Source:** `da5006_2024T3_Q2_NA.md` · Quiz 2, 2024T3 · Question 150 · ID `6406531031080`

### Question 150

**Question ID:** `6406531031080` · **Type:** MSQ · **Marks:** 2<br>
**PDF pages:** 9

Which of the following are true:

**Options**

**A.** For generating an image of a required class, Deep Inside Convolutional Networks uses gradient descent with the following optimization : $\text{argmin}_I (S_c(I) - \lambda \|I\|_2^2)$ where $S_c$ is the scores vector for class $c$ before applying softmax.<br>
*Option ID:* `6406533487241`<br>
![Option A statement](../sources/exam-papers/assets/da5006_2024T3_Q2_NA/q150_opt_a.png)<br>
**Figure 16.** Option A statement on class image generation optimization.

**B.** Visualizing the maximum of the data gradient across the channels provides insights into the image regions that have the most significant impact on generating high probability scores for a specific class.<br>
*Option ID:* `6406533487242`<br>
![Option B statement](../sources/exam-papers/assets/da5006_2024T3_Q2_NA/q150_opt_b.png)<br>
**Figure 17.** Option B statement on data gradient visualization.

**C.** Global average Pooling refers to the average of all the pixels at a particular spatial location across all the channels.<br>
*Option ID:* `6406533487243`<br>
![Option C statement](../sources/exam-papers/assets/da5006_2024T3_Q2_NA/q150_opt_c.png)<br>
**Figure 18.** Option C statement on global average pooling definition.

**D.** Class Activation Map (CAM) does not require a backward pass through the entire model.<br>
*Option ID:* `6406533487244`<br>
![Option D statement](../sources/exam-papers/assets/da5006_2024T3_Q2_NA/q150_opt_d.png)<br>
**Figure 19.** Option D statement on Class Activation Map backward pass.

### Concept-first worked solution

**Concept first.** Input saliency differentiates class score with respect to input pixels; global-maximum channel aggregation highlights sensitive regions. CAM projects learned classifier weights onto final feature maps after global average pooling, requiring no backward pass at inference. **Worked answer (derived):** B and D; option C misdefines GAP, which averages each channel across spatial positions, not across channels at each position.

### Source answer evidence

**Answer marked in extracted source:** **B**, **D**<br>
**Source evidence:** Green check icons and green text on Option IDs `6406533487242` and `6406533487244`, PDF page 9.

## Priority 21

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-244)

**Source:** `da5006_2025T1_Q2_NA.md` · Quiz 2, 2025T1 · Question 244 · ID `6406531168218`

### Question 244

**Question ID:** `6406531168218` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 2

Match the following:

![Question 244, network architecture matching table](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig06.png)

**Figure 28.** Source table for Question 244.

| Column 1 | Column 2 |
| :--- | :--- |
| 1) VGGNet | i) $1 \times 1$ convolution |
| 2) EfficientNet | ii) identity mapping |
| 3) GoogleNet | iii) $3 \times 3$ convolution |
| 4) ResNet | iv) $7 \times 7$ convolution |
| | v) depth-wise separable convolutions |

**Options**

**A.** 1→iv, 2→ii, 3→v, 4→i<br>
*Option ID:* `6406533939952`

**B.** 1→iv, 2→iii, 3→v, 4→ii<br>
*Option ID:* `6406533939953`

**C.** 1→iv, 2→v, 3→ii, 4→iii<br>
*Option ID:* `6406533939954`

**D.** 1→iii, 2→v, 3→i, 4→ii<br>
*Option ID:* `6406533939955`

### Concept-first worked solution

**Concept first.** VGG uses repeated $3\times 3$ convolutions, EfficientNet’s MBConv blocks use depthwise-separable operations, GoogLeNet uses Inception bottlenecks, and ResNet uses identity mappings. **Worked answer (derived):** D: 1→iii, 2→v, 3→i, 4→ii. The source figure and all answer choices are included.

### Source answer evidence

**Answer marked in extracted source:** **D** — 1→iii, 2→v, 3→i, 4→ii.<br>
**Source evidence:** Option 6406533939955 marked with green checkmark icon and green text (color 0x8000), PDF page 2.

## Priority 22

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-255)

**Source:** `da5006_2025T1_Q2_NA.md` · Quiz 2, 2025T1 · Question 255 · ID `6406531168230`

### Question 255

**Question ID:** `6406531168230` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 6

How are saliency maps generated in the context of Convolutional Neural Networks (CNNs)?

**Options**

**A.** By applying a convolutional filter to the input image<br>
*Option ID:* `6406533939998`

**B.** By computing the gradient of the model’s output with respect to the input image<br>
*Option ID:* `6406533939999`

**C.** By randomly sampling regions of the image and assessing their importance<br>
*Option ID:* `6406533940000`

**D.** By measuring the similarity between the input image and pre-trained feature maps<br>
*Option ID:* `6406533940001`

### Concept-first worked solution

**Concept first.** A vanilla saliency map computes the derivative of a chosen class score with respect to input pixels, often taking absolute value or channel aggregation for display. It is a local sensitivity map, not a causal guarantee. **Worked answer (derived):** select the option that describes this data-gradient attribution.

### Source answer evidence

**Answer marked in extracted source:** **B** — By computing the gradient of the model’s output with respect to the input image.<br>
**Source evidence:** Option 6406533939999 marked with green checkmark icon and green text (color 0x8000), PDF page 6.

## Priority 23

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-260)

**Source:** `da5006_2025T1_Q2_NA.md` · Quiz 2, 2025T1 · Question 260 · ID `6406531168234`

### Question 260

**Question ID:** `6406531168234` · **Type:** MSQ · **Marks:** 2<br>
**PDF pages:** 8, 9

Which of the following are true?

**Options**

**A.** For generating an image of a required class, Deep Inside Convolutional Networks uses gradient descent with the following optimization: $\arg\min_I (S_c(I) - \lambda \|I\|_2^2)$ where $S_c$ is the scores vector for class $c$ before applying softmax.

![Question 260, Option A formula](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig12.png)

**Figure 31.** Option A statement for Question 260.<br>
*Option ID:* `6406533940014`

**B.** Visualizing the maximum of the data gradient across the channels provides insights into the image regions that have the most significant impact on generating high probability scores for a specific class.

![Question 260, Option B statement](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig13.png)

**Figure 32.** Option B statement for Question 260.<br>
*Option ID:* `6406533940015`

**C.** Global average Pooling refers to the average of all the pixels at a particular spatial location across all the channels.

![Question 260, Option C statement](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig14.png)

**Figure 33.** Option C statement for Question 260.<br>
*Option ID:* `6406533940016`

**D.** Class Activation Map (CAM) does not require a backward pass through the entire model.

![Question 260, Option D statement](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig15.png)

**Figure 34.** Option D statement for Question 260.<br>
*Option ID:* `6406533940017`

### Concept-first worked solution

**Concept first.** Input data gradients reveal which pixels locally affect the class score. GAP averages each feature channel over height and width; a linear classifier’s weights can then be projected onto feature maps to form CAM without backpropagation. **Worked answer (derived):** B and D; C is false because it averages across spatial locations within each channel, not across channels at a fixed location.

### Source answer evidence

**Answer marked in extracted source:** **B**, **D**<br>
**Source evidence:** Option 6406533940015 marked with green checkmark icon and green text (color 0x8000), PDF page 8.

## Priority 24

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-249)

**Source:** `da5006_2025T2_Q2_NA.md` · Quiz 2, 2025T2 · Question 249 · ID `6406531333800`

### Question 249

**Question ID:** `6406531333800` · **Type:** MSQ · **Marks:** 3<br>
**PDF pages:** 7

Which of the following are true:

**Options**

**A.** For generating an image of a required class, Deep Inside Convolutional Networks uses gradient descent with the following optimization : $\text{argmin}_I (S_c(I) - \lambda \|I\|_2^2)$ where $S_c$ is the scores vector for class $c$ before applying softmax.

![Question 249, Option A](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig26.png)

**Figure 51.** Option A for Question 249.<br>
*Option ID:* `6406534459642`

**B.** Visualizing the maximum of the data gradient across the channels provides insights into the image regions that have the most significant impact on generating high probability scores for a specific class.

![Question 249, Option B](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig27.png)

**Figure 52.** Option B for Question 249.<br>
*Option ID:* `6406534459643`

**C.** Global average Pooling refers to the average of all the pixels at a particular spatial location across all the channels.

![Question 249, Option C](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig28.png)

**Figure 53.** Option C for Question 249.<br>
*Option ID:* `6406534459644`

**D.** Class Activation Map (CAM) does not require a backward pass through the entire model.

![Question 249, Option D](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig29.png)

**Figure 54.** Option D for Question 249.<br>
*Option ID:* `6406534459645`

### Concept-first worked solution

**Concept first.** In Deep Inside CNNs, the maximum input-gradient magnitude across channels gives a saliency view of sensitive image regions. CAM requires a GAP-plus-linear head and uses its class weights directly on feature maps, so it needs no backward pass at inference. **Worked answer (derived):** B and D. The GAP claim in C averages across spatial dimensions per channel; it does not average channels at each pixel.

### Source answer evidence

**Answer marked in extracted source:** **B, D** — Visualizing the maximum of the data gradient across the channels provides insights into the image regions that have the most significant impact on generating high probability scores for a specific class; Class Activation Map (CAM) does not require a backward pass through the entire model.<br>
**Source evidence:** Green option ID text 6406534459643 with green check icon at [119.02, 690.03, 131.02, 702.03].; Green option ID text 6406534459645 with green check icon at [119.02, 803.93, 131.02, 815.93].

## Priority 25

[Open original extracted question](../sources/exam-papers/da5006_2025T3_Q2_NA.md#question-134)

**Source:** `da5006_2025T3_Q2_NA.md` · Quiz 2, 2025T3 · Question 134 · ID `6406531815726`

### Question 134

**Question ID:** `6406531815726` · **Type:** Multiple Choice Question · **Marks:** 2<br>
**PDF pages:** 3

Match architectures to their characteristic ideas:

| Architecture | Characteristic idea |
| :--- | :--- |
| 1) AlexNet | i) Dense connections |
| 2) MobileNet | ii) Depthwise separable conv |
| 3) DenseNet | iii) Skip connection |
| 4) ResNet | iv) ReLU + Dropout + LRN |

![Architecture matching table for Question 134.](../sources/exam-papers/assets/da5006_2025T3_Q2_NA/q134_stem.png)

**Figure 61.** Architecture matching table for Question 134.

**Options**

**A.** 1→iv, 2→ii, 3→i, 4→iii<br>
*Option ID:* `6406535903098`

**B.** 1→ii, 2→iv, 3→i, 4→iii<br>
*Option ID:* `6406535903099`

**C.** 1→iv, 2→i, 3→ii, 4→iii<br>
*Option ID:* `6406535903100`

**D.** 1→iii, 2→ii, 3→iv, 4→i<br>
*Option ID:* `6406535903101`

### Concept-first worked solution

**Concept first.** DenseNet concatenates each layer’s feature maps into later layers; ResNet adds same-shaped tensors through shortcuts; MobileNet factorizes convolution; AlexNet popularized ReLU and dropout at scale. **Worked answer (derived):** map each architecture to the stated hallmark, preserving the exact options and key below.

### Source answer evidence

**Answer marked in extracted source:** **A** — 1→iv, 2→ii, 3→i, 4→iii.<br>
**Source evidence:** Option A (6406535903098) in green text (0x8000) with check icon, PDF page 3.

## Source audit notes

- The extraction report covers 23 PDFs, 728 academic questions, and reports zero unresolved extraction errors. It documents three source-level answer/stem truncations and one declared but absent question; none is among these 25 selected items.
- Several original Week 5 classification outputs assign detection questions to Week 5; those are out of scope here under the supplied Quiz 2 boundary. The original Week 5 report also includes an object-detection module, so its scope is broader than the user-provided Quiz 2 topic list.
- Question 151 (2024T1) has a source-key nuance: option D says PCA is commonly used to reduce feature-map dimensionality, a generally valid statement, while the source-marked key marks only A and B. The preserved key is source-faithful; D warrants review against intended course-specific phrasing.
- The source extraction contains source-marked answer evidence and occasional inconsistencies; answers below distinguish reproduced keys from worked explanations.
