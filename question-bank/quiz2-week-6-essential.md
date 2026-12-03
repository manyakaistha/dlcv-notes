---
title: "Week 6 — Quiz 2 Essential PYQs"
week: 6
status: complete
tags: [dlcv/quiz-2, dlcv/pyq]
---

**Navigation:** [[quiz-2-study-route|Quiz 2 study route]] · [[quiz2-syllabus-weeks-5-8|Week-by-week video topics]]

**Answer provenance:** The source-marked response records the extracted paper. The worked explanation is independently derived and source conflicts are explicitly qualified. Quiz 2 is cumulative through Week 8; related prerequisites can be tested.

# Week 6 Quiz 2 Past Questions — Priority Set

> Scope: the supplied Week 6 screenshot (pre-deep-learning and early CNN detection; two-stage and single-stage detectors; CNN segmentation). This set preserves authentic question stems and answer choices from source papers, prioritizes topic breadth, and retains source-key evidence. Quiz 2 papers are emphasized, with end-term questions used for additional target-scope coverage.

**Curated questions:** 21

## Concept-first recall

- **Detection output:** class label(s) plus localized bounding box(es); classification alone does not specify where an instance occurs.
- **Semantic segmentation:** class per pixel; instance segmentation separates individual object instances. Detection boxes are a coarser spatial representation.
- **IoU:** intersection area divided by union area, $|B_p\cap B_g|/|B_p\cup B_g|$. For equal boxes area $A$ and intersection $I$, union is $2A-I$.
- **Two-stage detector:** proposals first, then per-proposal classification/localization; Faster R-CNN trains a Region Proposal Network (RPN) and detector jointly.
- **Single-stage detector:** predicts class/objectness and box coordinates densely in one detector pass; YOLO/SSD prioritize direct prediction and speed.
- **Training labels:** localization requires ground-truth boxes; proposal mechanisms do not make supervised detectors annotation-free.
- **Faster R-CNN box regression:** only foreground proposals have target boxes, so count foreground proposals across images in the minibatch.
- **NMS:** sort candidate boxes by score, retain the best, suppress highly overlapping lower-score boxes; this removes duplicate detections.

## Source questions and worked answers

### Priority 1. 2025T3_Q2_NA · Q131

[Open original extracted question](../sources/exam-papers/da5006_2025T3_Q2_NA.md#question-131)

**Original source:** `2025T3_Q2_NA.md`, question 131.

**Question ID:** `6406531815723` · **Type:** Multiple Choice Question · **Marks:** 2<br>
**PDF pages:** 2

Which of the following architectures introduced the ROI pooling layer for extracting fixed-size feature maps from variable-size region proposals?

**Options**

**A.** R-CNN<br>
*Option ID:* `6406535903086`

**B.** Fast R-CNN<br>
*Option ID:* `6406535903087`

**C.** Faster R-CNN<br>
*Option ID:* `6406535903088`

**D.** YOLO<br>
*Option ID:* `6406535903089`

**Source-marked answer:** **B** — Fast R-CNN.<br>
**Source evidence:** Option B (6406535903087) in green text (0x8000) with check icon, PDF page 2.

---

**Worked explanation:** Fast R-CNN computes a shared convolutional feature map once, then RoI Pooling converts each proposal region to a fixed spatial size so the same fully connected layers can process regions of different dimensions.

### Priority 2. 2025T3_Q2_NA · Q132

[Open original extracted question](../sources/exam-papers/da5006_2025T3_Q2_NA.md#question-132)

**Original source:** `2025T3_Q2_NA.md`, question 132.

**Question ID:** `6406531815724` · **Type:** Multiple Choice Question · **Marks:** 2<br>
**PDF pages:** 3

Which object detection method first integrated a Region Proposal Network (RPN) to generate region proposals within the detection model?

**Options**

**A.** R-CNN<br>
*Option ID:* `6406535903090`

**B.** Fast R-CNN<br>
*Option ID:* `6406535903091`

**C.** Faster R-CNN<br>
*Option ID:* `6406535903092`

**D.** YOLO<br>
*Option ID:* `6406535903093`

**Source-marked answer:** **C** — Faster R-CNN.<br>
**Source evidence:** Option C (6406535903092) in green text (0x8000) with check icon, PDF page 3.

---

**Worked explanation:** Faster R-CNN adds a learned Region Proposal Network to the shared convolutional backbone. Unlike R-CNN and Fast R-CNN, which depend on external Selective Search proposals, it generates proposals inside the detector.

### Priority 3. 2025T3_Q2_NA · Q133

[Open original extracted question](../sources/exam-papers/da5006_2025T3_Q2_NA.md#question-133)

**Original source:** `2025T3_Q2_NA.md`, question 133.

**Question ID:** `6406531815725` · **Type:** Multiple Choice Question · **Marks:** 2<br>
**PDF pages:** 3

Which architecture performs object detection as a single regression problem from image pixels to bounding boxes and class probabilities?

**Options**

**A.** R-CNN<br>
*Option ID:* `6406535903094`

**B.** Fast R-CNN<br>
*Option ID:* `6406535903095`

**C.** Faster R-CNN<br>
*Option ID:* `6406535903096`

**D.** YOLO<br>
*Option ID:* `6406535903097`

**Source-marked answer:** **D** — YOLO.<br>
**Source evidence:** Option D (6406535903097) in green text (0x8000) with check icon, PDF page 3.

---

**Worked explanation:** YOLO is a single-stage detector: it predicts box coordinates and class probabilities from image features in one dense prediction pass, instead of first producing candidate regions and classifying each region.

### Priority 4. 2026T1_Q2_NA · Q10

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-10)

**Original source:** `2026T1_Q2_NA.md`, question 10.

**Question ID:** `6406532040097` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 4

Which detector is a classic two-stage detector with an RPN + ROI feature extraction?

**Options**

**A.** SSD<br>
*Option ID:* `6406536642517`

**B.** YOLO<br>
*Option ID:* `6406536642518`

**C.** Faster R-CNN<br>
*Option ID:* `6406536642519`

**D.** DETR<br>
*Option ID:* `6406536642520`

**Source-marked answer:** **C** — Faster R-CNN.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642519, PDF page 4.

---

**Worked explanation:** Faster R-CNN is two-stage: the RPN proposes candidate regions, and the RoI detector classifies and refines them. SSD and YOLO predict detections directly; DETR is transformer-based.

### Priority 5. 2026T1_Q2_NA · Q11

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-11)

**Original source:** `2026T1_Q2_NA.md`, question 11.

**Question ID:** `6406532040098` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 5

Which statement is most accurate?

**Options**

**A.** Two-stage detectors optimize a single joint loss function for classification and localization, whereas single-stage uses decoupled losses.<br>
*Option ID:* `6406536642521`

**B.** Single-stage detectors rely on selective search for region generation, whereas two-stage detectors use a dedicated sub-network.<br>
*Option ID:* `6406536642522`

**C.** Two-stage detectors typically generate proposals then classify/refine; single-stage predicts boxes/classes densely.<br>
*Option ID:* `6406536642523`

**D.** Two-stage detectors process the entire image in one pass, while single-stage detectors evaluate crops sequentially.<br>
*Option ID:* `6406536642524`

**Source-marked answer:** **C** — Two-stage detectors typically generate proposals then classify/refine; single-stage predicts boxes/classes densely.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642523, PDF page 5.

---

**Worked explanation:** The defining distinction is whether the detector has a proposal stage. Two-stage systems generate candidate regions then classify/refine them; single-stage systems predict classes and boxes densely without a separate proposal-processing phase.

### Priority 6. 2026T1_Q2_NA · Q13

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-13)

**Original source:** `2026T1_Q2_NA.md`, question 13.

**Question ID:** `6406532040100` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 5

A model that predicts a class label for every pixel without separating object instances is:

**Options**

**A.** Panoptic segmentation<br>
*Option ID:* `6406536642529`

**B.** Instance segmentation<br>
*Option ID:* `6406536642530`

**C.** Semantic segmentation<br>
*Option ID:* `6406536642531`

**D.** Image matting<br>
*Option ID:* `6406536642532`

**Source-marked answer:** **C** — Semantic segmentation.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642531, PDF page 5.

---

**Worked explanation:** Classification assigns an image-level label; detection localizes distinct objects. Semantic segmentation assigns a class per pixel, while instance segmentation also separates objects of the same class.

### Priority 7. 2026T2_ET_FN · Q15

[Open original extracted question](../sources/exam-papers/da5006_2026T2_ET_FN.md#question-15)

**Original source:** `2026T2_ET_FN.md`, question 15.

**Question ID:** `6406532270054` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 6

Which processing pattern is characteristic of a two-stage object detector?

**Options**

**A.** Dense prediction of final detections in one stage with no proposal-processing step<br>
*Option ID:* `6406537379055`

**B.** Generation of candidate regions followed by prediction on those candidate regions<br>
*Option ID:* `6406537379056`

**C.** Pixel-wise class prediction without object localization<br>
*Option ID:* `6406537379057`

**D.** Sequence-level prediction using recurrent hidden states<br>
*Option ID:* `6406537379058`

**Source-marked answer:** **B** — Generation of candidate regions followed by prediction on those candidate regions.<br>
**Source evidence:** Option ID 6406537379056 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 6.

---

**Worked explanation:** A two-stage detector first generates candidate regions, then predicts labels and refined boxes for those candidates. This proposal-then-refine sequence distinguishes it from direct dense prediction.

### Priority 8. 2026T2_ET_FN · Q16

[Open original extracted question](../sources/exam-papers/da5006_2026T2_ET_FN.md#question-16)

**Original source:** `2026T2_ET_FN.md`, question 16.

**Question ID:** `6406532270055` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 6

For semantic image segmentation with $C$ classes, the model output before the final class decision is naturally organized as:

**Options**

**A.** One $C$-dimensional vector for the entire image only<br>
*Option ID:* `6406537379059`

**B.** A spatial grid with $C$ class scores at each output location<br>
*Option ID:* `6406537379060`

**C.** One bounding box for each of the $C$ classes<br>
*Option ID:* `6406537379061`

**D.** A sequence with one recurrent state per class and no spatial layout<br>
*Option ID:* `6406537379062`

**Source-marked answer:** **B** — A spatial grid with $C$ class scores at each output location.<br>
**Source evidence:** Option ID 6406537379060 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 6.

---

**Worked explanation:** Semantic segmentation preserves spatial layout: each output location carries $C$ class scores (often as a $C\times H\times W$ tensor, possibly at a downsampled resolution). A single image-level vector cannot identify which class belongs to each pixel.

### Priority 9. 2026T2_ET_FN · Q25

[Open original extracted question](../sources/exam-papers/da5006_2026T2_ET_FN.md#question-25)

**Original source:** `2026T2_ET_FN.md`, question 25.

**Question ID:** `6406532270064` · **Type:** MSQ · **Marks:** 3<br>
**PDF pages:** 9

Select all correct statements.

**Options**

**A.** Two-stage detectors separate candidate-region generation from later prediction on candidates.<br>
*Option ID:* `6406537379095`

**B.** Single-stage detectors can produce final detection predictions without a separate proposal-processing stage.<br>
*Option ID:* `6406537379096`

**C.** Segmentation is a dense prediction task with spatially resolved outputs.<br>
*Option ID:* `6406537379097`

**D.** Object detection and segmentation necessarily produce identical output representations.<br>
*Option ID:* `6406537379098`

**Source-marked answer:** **A**, **B**, **C** — Two-stage detectors separate candidate-region generation from later prediction on candidates.; Single-stage detectors can produce final detection predictions without a separate proposal-processing stage.; Segmentation is a dense prediction task with spatially resolved outputs..<br>
**Source evidence:** Option ID 6406537379095 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 9.; Option ID 6406537379096 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 9.; Option ID 6406537379097 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 9.

---

**Worked explanation:** A and B distinguish proposal-based two-stage detection from direct single-stage prediction; C correctly identifies segmentation as dense spatial prediction. D is false because boxes and per-pixel maps encode different outputs.

### Priority 10. 2025T2_ET_AN · Q94

[Open original extracted question](../sources/exam-papers/da5006_2025T2_ET_AN.md#question-94)

**Original source:** `2025T2_ET_AN.md`, question 94.

**Question ID:** `6406531431354` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 6

Match the following:

![Question 94, source matching table](../sources/exam-papers/assets/da5006_2025T2_ET_AN/q94_stem_matching.png)

**Figure 7.** Source matching table for Question 94.

| List 1 | List 2 |
| :--- | :--- |
| 1) YOLO | i) Focal Loss |
| 2) SSD | ii) Encoder-Decoder Architecture |
| 3) RetinaNet | iii) Selective Search |
| 4) Segnet | iv) OverFeat |
| | v) Intermediate Classifiers |

**Options**

**A.** 1→ iv, 2→ v, 3→ i, 4 → ii<br>
*Option ID:* `6406534780289`

**B.** 1→ iii, 2→ i, 3 → v, 4→ ii<br>
*Option ID:* `6406534780290`

**C.** 1→ iv, 2→ iii, 3→ ii, 4 → i<br>
*Option ID:* `6406534780291`

**D.** 1→ iii, 2→ i, 3 → ii, 4→ v<br>
*Option ID:* `6406534780292`

**Source-marked answer:** **A** — 1→ iv, 2→ v, 3→ i, 4 → ii.<br>
**Source evidence:** Option A (6406534780289) rendered in green font (#008000) indicating the officially accepted answer in the source key. (PDF page 6).

---

**Worked explanation:** RetinaNet is associated with focal loss and SegNet with an encoder–decoder. SSD predicts on multiple feature maps, and YOLO is a single-stage detector; the paper’s remaining matching labels are exam-specific.

### Priority 11. 2025T1_Q2_NA · Q247

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-247)

**Original source:** `2025T1_Q2_NA.md`, question 247.

**Question ID:** `6406531168221` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 3

In object detection using CNNs, which loss function is typically used to optimize the confidence scores assigned to predicted bounding boxes, aiming to ensure high confidence for correct detections and penalize false positives?

**Options**

**A.** Focal Loss<br>
*Option ID:* `6406533939964`

**B.** Smooth Ll Loss<br>
*Option ID:* `6406533939965`

**C.** Binary Cross-Entropy Loss<br>
*Option ID:* `6406533939966`

**D.** Mean Squared Error (MSE)<br>
*Option ID:* `6406533939967`

**Source-marked answer:** **C** — Binary Cross-Entropy Loss.<br>
**Source evidence:** Option 6406533939966 marked with green checkmark icon and green text (color 0x8000), PDF page 3.

---

**Worked explanation:** Binary cross-entropy penalizes mismatches between objectness probability and its binary target. Focal loss is a modified cross-entropy that additionally downweights easy examples.

### Priority 12. 2024T2_ET_AN · Q279

[Open original extracted question](../sources/exam-papers/da5006_2024T2_ET_AN.md#question-279)

**Original source:** `2024T2_ET_AN.md`, question 279.

**Question ID:** `640653904331` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 15, 16

Match the following computer vision tasks to situations:

![Question 279, source matching table](../sources/exam-papers/assets/da5006_2024T2_ET_AN/q279_stem_match_table.png)

**Figure 30.** Source matching table for Question 279.

| Computer Vision Task | Situation |
| :--- | :--- |
| 1) Instance Segmentation | i) There are cars in these pixels |
| 2) Classification | ii) There are 4 cars in the image |
| 3) Semantic Segmentation | iii) There is car in the image |
| 4) Object Detection | iv) There are 4 cars in the image, and here are the pixels with the shape of each of their occurrence |

**Options**

**A.** 1→ iv, 2→ iii, 3→ ii, 4 → i<br>
*Option ID:* `6406533045086`

**B.** 1→ ii, 2→ iii, 3 → i, 4 →iv<br>
*Option ID:* `6406533045087`

**C.** 1→ iv, 2→ iii, 3→ i, 4 → ii<br>
*Option ID:* `6406533045088`

**D.** 1→ ii, 2→ iv, 3 → iii, 4→ i<br>
*Option ID:* `6406533045089`

**Source-marked answer:** **C** — 1→ iv, 2→ iii, 3→ i, 4 → ii<br>
**Source evidence:** Option 6406533045088 is rendered in green text (#008000) with a checkmark icon. (PDF page 16).

---

**Worked explanation:** Match each task by its output: instance segmentation gives per-instance masks (iv); classification answers whether a car is present at image level (iii); semantic segmentation labels car pixels without separating instances (i); detection gives object locations/counts (ii). This yields option C.

### Priority 13. 2026T1_ET_FN · Q14

[Open original extracted question](../sources/exam-papers/da5006_2026T1_ET_FN.md#question-14)

**Original source:** `2026T1_ET_FN.md`, question 14.

**Question ID:** `6406532136829` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 5

Which statement is correct ?

**Options**

**A.** Semantic segmentation separates individual object instances.<br>
*Option ID:* `6406536959525`

**B.** Instance segmentation distinguishes different object instances of the same class.<br>
*Option ID:* `6406536959526`

**C.** Both are identical tasks.<br>
*Option ID:* `6406536959527`

**D.** Neither predicts labels per pixel.<br>
*Option ID:* `6406536959528`

**Source-marked answer:** **B** — Instance segmentation distinguishes different object instances of the same class..<br>
**Source evidence:** Option ID 6406536959526 rendered in green text (#008000) with checkmark icon (xref 1692) on PDF page 5.

---

**Worked explanation:** Classification assigns an image-level label; detection localizes distinct objects. Semantic segmentation assigns a class per pixel, while instance segmentation also separates objects of the same class.

### Priority 14. 2025T1_Q2_NA · Q249

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-249)

**Original source:** `2025T1_Q2_NA.md`, question 249.

**Question ID:** `6406531168223` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 4

In object detection using CNNs, what is the challenge addressed by the non-maximum suppression (NMS) technique?

**Options**

**A.** Handling variations in object scale and aspect ratio<br>
*Option ID:* `6406533939972`

**B.** Improving the localization accuracy of detected objects<br>
*Option ID:* `6406533939973`

**C.** Reducing the computational complexity of the detection process<br>
*Option ID:* `6406533939974`

**D.** Removing redundant bounding box predictions for the same object<br>
*Option ID:* `6406533939975`

**Source-marked answer:** **D** — Removing redundant bounding box predictions for the same object.<br>
**Source evidence:** Option 6406533939975 marked with green checkmark icon and green text (color 0x8000), PDF page 4.

---

**Worked explanation:** A detector may produce several overlapping boxes for one object. NMS keeps the highest-scoring candidate and suppresses lower-scoring boxes whose IoU exceeds a threshold; it removes duplicates rather than improving box regression.

### Priority 15. 2024T1_ET_AN · Q174

[Open original extracted question](../sources/exam-papers/da5006_2024T1_ET_AN.md#question-174)

**Original source:** `2024T1_ET_AN.md`, question 174.

**Question ID:** `640653821600` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 11

What is a potential limitation of non-maximum suppression (NMS) algorithms in object detection?

**Options**

**A.** They are computationally expensive and can significantly increase inference time.<br>
*Option ID:* `6406532757344`

**B.** They may fail to suppress redundant bounding boxes in cluttered scenes with multiple overlapping objects.<br>
*Option ID:* `6406532757345`

**C.** They require extensive hyperparameter tuning to achieve optimal performance across different datasets.<br>
*Option ID:* `6406532757346`

**D.** They are highly sensitive to variations in lighting conditions and viewpoints in the input images.<br>
*Option ID:* `6406532757347`

**Source-marked answer:** **B** — They may fail to suppress redundant bounding boxes in cluttered scenes with multiple overlapping objects..<br>
**Source evidence:** Option ID 6406532757345 rendered in green text (#008000) and accompanied by checkmark icon (xref 19) at PDF page 11.

---

**Worked explanation:** In crowded scenes, boxes for two distinct nearby objects may overlap strongly. A hard IoU threshold can then suppress a true detection; raising the threshold preserves crowded instances but also leaves more duplicate boxes.

### Priority 16. 2024T3_Q2_NA · Q140

[Open original extracted question](../sources/exam-papers/da5006_2024T3_Q2_NA.md#question-140)

**Original source:** `2024T3_Q2_NA.md`, question 140.

**Question ID:** `6406531031074` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 5, 6

Consider an object detection system evaluated on a dataset consisting of 1000 images. The system makes 1500 predictions across these images, and for each image, there are annotated ground truth bounding boxes.

The system’s precision-recall curve is calculated, and the precision at different recall levels for one of the classes is as follows:

| Recall | Precision |
| :--- | :--- |
| 0.1 | 0.90 |
| 0.2 | 0.85 |
| 0.3 | 0.80 |
| 0.4 | 0.75 |
| 0.5 | 0.70 |
| 0.6 | 0.65 |
| 0.7 | 0.60 |
| 0.8 | 0.55 |
| 0.9 | 0.50 |
| 1.0 | 0.45 |

![Precision-recall values for Question 140](../sources/exam-papers/assets/da5006_2024T3_Q2_NA/q140_precision_recall_table.png)

**Figure 8.** Precision-recall values for Question 140.

Calculate the Average Precision (AP) for this class using the 11-point interpolation method, which averages the precision values at recall levels {0.0, 0.1, 0.2, ..., 1.0}. The precision at recall 0.0 can be assumed to be 1.0.

Additionally, the system’s AP values for the other two classes are as follows:
- AP for class 2: 0.78
- AP for class 3: 0.72

Based on these AP values, what is the mean Average Precision (mAP) across all three classes?

**Options**

**A.** 0.70<br>
*Option ID:* `6406533487220`

**B.** 0.69<br>
*Option ID:* `6406533487221`

**C.** 0.73<br>
*Option ID:* `6406533487222`

**D.** 0.76<br>
*Option ID:* `6406533487223`

**Source-marked answer:** **C** — 0.73<br>
**Source evidence:** Green check icon and green text on Option ID `6406533487222`, PDF page 6.

---

**Worked explanation:** Use the supplied 11-point interpolated precisions, including $p(0)=1.00$: their sum is $7.75$, so class AP is $7.75/11=0.7045$. Then average the three class APs: $(0.7045+0.78+0.72)/3=0.7348$, which rounds to $0.73$ (Option C).

### Priority 17. 2024T2_ET_AN · Q259

[Open original extracted question](../sources/exam-papers/da5006_2024T2_ET_AN.md#question-259)

**Original source:** `2024T2_ET_AN.md`, question 259.

**Question ID:** `640653904330` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 7

Consider two $10 \times 10$ bounding boxes (one on the upper left and one on the lower right) in an image with an overlapping region of $4 \times 4$. The Intersection over Union (IoU) between the two boxes is (choose the closest value):

![Question 259, source problem statement](../sources/exam-papers/assets/da5006_2024T2_ET_AN/q259_stem_equation.png)

**Figure 17.** Source problem statement for Question 259.

**Options**

**A.** 21.3%<br>
*Option ID:* `6406533045082`

**B.** 12.8%<br>
*Option ID:* `6406533045083`

**C.** 11.5%<br>
*Option ID:* `6406533045084`

**D.** 8.7%<br>
*Option ID:* `6406533045085`

**Source-marked answer:** **D** — 8.7%<br>
**Source evidence:** Option 6406533045085 is rendered in green text (#008000) with a checkmark icon. (PDF page 7).

---

**Worked explanation:** The intersection area is $16$ and each box has area $100$. Thus $\mathrm{IoU}=16/(100+100-16)=0.08696$; use the requested rounding or closest option.

### Priority 18. 2026T1_ET_FN · Q19

[Open original extracted question](../sources/exam-papers/da5006_2026T1_ET_FN.md#question-19)

**Original source:** `2026T1_ET_FN.md`, question 19.

**Question ID:** `6406532136834` · **Type:** SA · **Marks:** 4<br>
**PDF pages:** 7

Box A: top-left (0,0), bottom-right (8,8).
Box B: top-left (4,4), bottom-right (12,12).
Compute IoU as a decimal.

**Source-marked answer:** `0.142 to 0.144`<br>
**Source evidence:** Official text specification: 'Possible Answers : 0.142 to 0.144' rendered in green text (#008000) on PDF page 7.

---

**Worked explanation:** The intersection area is $16$ and each box has area $64$. Thus $\mathrm{IoU}=16/(64+64-16)=0.14286$; use the requested rounding or closest option.

### Priority 19. 2024T3_ET_AN · Q205

[Open original extracted question](../sources/exam-papers/da5006_2024T3_ET_AN.md#question-205)

**Original source:** `2024T3_ET_AN.md`, question 205.

**Question ID:** `6406531046063` · **Type:** Multiple Choice Question (MCQ) · **Marks:** 2<br>
**PDF pages:** 5

State whether the given statement is True or False: While training an object detection algorithm, you need a training set that contains many pictures of the objects you want to detect. However, bounding boxes are not typically provided in the training set, since architectures like Faster-RCNN and YOLO can learn to detect the object by themselves.

![Question 205, source statement on object detection training](../sources/exam-papers/assets/da5006_2024T3_ET_AN/q205_stem.png)
**Figure 7.** Source statement for Question 205.

**Options**

**A.** True<br>
*Option ID:* `6406533531372`

**B.** False<br>
*Option ID:* `6406533531373`

**Source-marked answer:** **B** — False.<br>
**Source evidence:** Option ID 6406533531373 is rendered in green (color #008000) with a checkmark icon.

---

**Worked explanation:** Ordinary supervised Faster R-CNN and YOLO training uses box annotations as localization targets. Proposal generation does not remove the need for such supervision.

### Priority 20. 2024T2_Q2_NA · Q133

[Open original extracted question](../sources/exam-papers/da5006_2024T2_Q2_NA.md#question-133)

**Original source:** `2024T2_Q2_NA.md`, question 133.

**Question ID:** `640653856581` · **Type:** SA · **Marks:** 2<br>
**PDF pages:** 8, 9

Consider a Faster R-CNN object detection framework, which is being trained with a mini-batch size of 2. The RPN produces 512 proposals, out of which 12 and 14 of them are foreground proposals,corresponding to each image in the mini-batch. For a single mini-batch update, the bounding box regression loss will be computed_____________________ times.

**Source-marked answer:** `26`.<br>
**Source evidence:** Possible Answers: 26 on page 9.

---

**Worked explanation:** Only foreground proposals have a matched object for box regression. The count is $12+14=26$; the total proposal count is not the regression count.

### Priority 21. 2026T1_Q2_NA · Q17

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-17)

**Original source:** `2026T1_Q2_NA.md`, question 17.

**Question ID:** `6406532040104` · **Type:** MSQ · **Marks:** 1<br>
**PDF pages:** 6, 7

Which statements are true?

**Options**

**A.** Smooth L1 (Huber) is often used for box regression due to robustness to outliers.<br>
*Option ID:* `6406536642545`

**B.** Focal loss primarily addresses foreground/background (class) imbalance.<br>
*Option ID:* `6406536642546`

**C.** Standard Cross-Entropy loss scales the loss of easy examples to zero more aggressively than Focal Loss.<br>
*Option ID:* `6406536642547`

**D.** In two-stage detectors, the RPN has its own objectness + box regression losses.<br>
*Option ID:* `6406536642548`

**Source-marked answer:** **A**, **B**, **D** — Smooth L1 (Huber) is often used for box regression due to robustness to outliers; Focal loss primarily addresses foreground/background (class) imbalance; In two-stage detectors, the RPN has its own objectness + box regression losses..<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642545, PDF page 7; Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642546, PDF page 7; Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642548, PDF page 7.

---

**Worked explanation:** Smooth L1 is quadratic near zero and linear for large residuals; focal loss downweights easy examples. The RPN learns objectness and box offsets, and IoU-based regression losses are possible.
