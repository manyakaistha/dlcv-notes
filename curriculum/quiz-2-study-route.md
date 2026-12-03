---
title: "Quiz 2 — Week 5–8 PYQ Study Route"
status: complete
tags: [dlcv/quiz-2, dlcv/pyq]
---

# Quiz 2 — Week 5–8 PYQ Study Route

These practice sets contain previous-year questions selected around the weekly video topics supplied by the student. Each set preserves its source paper and question, including shared context and figures where needed. Worked explanations are study aids; a source-marked answer is evidence from the extraction, not independent proof that the answer is correct.

| Week | Set | Video topics |
| :--- | :--- | :--- |
| 5 | [[quiz2-week-5-essential\|25 Week 5 PYQs]] | Inception, ResNet, recent CNN architectures, fine-tuning and visualization. |
| 6 | [[quiz2-week-6-essential\|21 Week 6 PYQs]] | Early detection, two-stage and single-stage models, CNN segmentation. |
| 7 | [[quiz2-week-7-essential\|25 Week 7 PYQs]] | RNNs, backpropagation through time, LSTMs, GRUs and video understanding. |
| 8 | [[quiz2-week-8-essential\|20 Week 8 PYQs]] | Visual attention, soft and hard attention, image captioning, self-attention and Transformers. |

**Recommended approach:** for each question, first decide what concept it tests and attempt the problem. Then study the explanation and explain why competing options fail. Work through numerical questions with their units and stated assumptions. Revisit any source ambiguity flagged alongside its answer.

**Cumulative scope:** Quiz 2 includes material from Weeks 1–8. These sets concentrate on Weeks 5–8; revisit the Week 1–4 CNN and vision foundations using the existing study resources. No collection of 20–25 historical questions can guarantee complete future exam coverage or a particular score.

**Coverage gap:** VQA and visual dialog are listed in the Week 8 video topics. The screened questions did not yield a suitable VQA/dialog PYQ for this selected set, so study those concepts from the course videos rather than assuming the set examines them. The screening ledger records unresolved candidates.

## Four concept checkpoints

**Week 5: representations and adaptation.** Inception processes multiple receptive-field scales in parallel, often using $1\times1$ bottlenecks to reduce channel cost. ResNet adds a shortcut, $y=x+F(x)$, provided dimensions match. Fine-tuning updates some or all pretrained weights; a frozen backbone still produces features for a trainable task head. Visualization methods identify different things: saliency uses input gradients, while Grad-CAM uses gradients to weight internal feature maps.

**Week 6: localization and masks.** Classification predicts a category; detection also localizes object instances with bounding boxes; semantic segmentation assigns a class to each pixel. Two-stage detectors generate proposals and then classify/refine them, whereas single-stage detectors predict dense candidates directly. Intersection over union is $|A\cap B|/|A\cup B|$; non-maximum suppression can remove redundant high-overlap boxes.

**Week 7: sequence memory.** A recurrent network applies the same transition at successive time steps, for example $h_t=f(W_xx_t+W_hh_{t-1}+b)$. Backpropagation through time accumulates gradient contributions through repeated transitions; products of Jacobians can shrink or grow. LSTM gates regulate a cell state, while a GRU uses update and reset gates. A video model can extract frame features with a CNN and aggregate their temporal sequence using an RNN.

**Week 8: selecting and combining visual information.** Soft attention forms a weighted sum of visual features; hard attention makes discrete selections and requires a suitable gradient estimator or training method. A captioning decoder can condition each generated word on attended image features and its previous words. In self-attention, $\operatorname{softmax}(QK^\top/\sqrt{d_k})V$ weights values using query–key compatibility; it does not by itself provide token order. Visual question answering conditions an answer on both the image and a question.

The [video-topic scope](quiz2-syllabus-weeks-5-8.md) explains why the screenshot-scoped sets differ from the website's earlier provisional topic map. The [complete screening and review ledger](quiz2-classification-review.md) accounts for the 728 indexed questions and distinguishes selected questions from unverified matches.
