---
title: "Week 8 — Quiz 2 Essential PYQs"
week: 8
status: complete
tags: [dlcv/quiz-2, dlcv/pyq]
---

**Navigation:** [[quiz-2-study-route|Quiz 2 study route]] · [[quiz2-syllabus-weeks-5-8|Week-by-week video topics]]

**Answer provenance:** The source-marked response records the extracted paper. The worked explanation is independently derived and source conflicts are explicitly qualified. Quiz 2 is cumulative through Week 8; related prerequisites can be tested.

# Week 8 priority PYQs — Visual attention, image captioning, self-attention, and transformers

> **Scope and count:** Screenshot-defined Week 8; 20 unique paper/question/portal-ID occurrences. Quiz 2 questions are preferred; end-term questions are included only to cover concepts not sufficiently sampled in Quiz 2.

> **Source and answer policy:** Stems, options, diagrams, marked answers, and evidence are copied from the original extraction-derived bank and reconciled by portal ID with the original paper record. Green/check marks are reported as source-key evidence, not treated as proof; any source-key inconsistency or ambiguous answer is called out below. Shared passage/diagram context is retained with every selected dependent subquestion.

## 1. da5006_2024T1_Q2_NA · Question 164

[Open original extracted question](../sources/exam-papers/da5006_2024T1_Q2_NA.md#question-164)
**Citation:** `da5006_2024T1_Q2_NA.md`, Question 164, portal ID `640653766161` · MCQ · 2 marks.

### da5006_2024T1_Q2_NA · Q164 · 2 marks · ID 640653766161

**Question ID:** `640653766161` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 11

Let us suppose that you want to build an encoder-decoder recurrent model with attention. We know that the context vector for the model is given by $c_t = \sum_{j=1}^T \alpha_{tj} h_j$, where $\alpha_{tj}$ refers to the degree of alignment between decoder state $s_{t-1}$ and encoder state $h_j$. Then, $\alpha_{tj}$ is computed as:

![Question 164, source formulation](../sources/exam-papers/assets/da5006_2024T1_Q2_NA/figure_9_q164_encoder_decoder_attention.png)

**Figure 36.** Source formulation for Question 164.

**Options**

**A.** Sigmoid of alignment scores<br>
*Option ID:* `6406532564219`

**B.** Softmax of alignment scores<br>
*Option ID:* `6406532564220`

**C.** ReLU of alignment scores<br>
*Option ID:* `6406532564221`

**D.** None of these<br>
*Option ID:* `6406532564222`

**Source-marked answer:** **B** — Softmax of alignment scores<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 18) for Option ID 6406532564220, PDF page 11.

**Worked explanation:** Softmax gives $\alpha_{ij}=e^{e_{ij}}/\sum_k e^{e_{ik}}$, positive weights that sum to one over source positions.<br>
Independent sigmoid scores lack that normalization; the context is their weighted sum of encoder states.

## 2. da5006_2025T1_Q2_NA · Question 252

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-252)
**Citation:** `da5006_2025T1_Q2_NA.md`, Question 252, portal ID `6406531168226` · MCQ · 2 marks.

### da5006_2025T1_Q2_NA · Q252 · 2 marks · ID 6406531168226

**Question ID:** `6406531168226` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 5

Match the following attention mechanisms to their corresponding alignment score functions:

![Question 252, attention alignment score matching table](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig10.png)

**Figure 41.** Source table for Question 252.

| Column 1 | Column 2 |
| :--- | :--- |
| (1) General Attention | (i) $v_a^T \tanh(W_a [s_t; h_i])$ |
| (2) Content-Based Attention | (ii) $\alpha_{t,j} = \text{softmax}(W_a s_t)$ |
| (3) Dot-Product Attention | (iii) $s_t^T h_i$ |
| (4) Additive Attention | (iv) $\cos(s_t, h_i)$ |
| (5) Location-Based Attention | (v) $s_t^T W_a h_i$ |

**Options**

**A.** 1→iii, 2→ii, 3→v, 4→iv, 5→i<br>
*Option ID:* `6406533939984`

**B.** 1→iii, 2→iv, 3→i, 4→ii, 5→v<br>
*Option ID:* `6406533939985`

**C.** 1→i, 2→iii, 3→iv, 4→ii, 5→v<br>
*Option ID:* `6406533939986`

**D.** 1→v, 2→iv, 3→iii, 4→i, 5→ii<br>
*Option ID:* `6406533939987`

**Source-marked answer:** **D** — 1→v, 2→iv, 3→iii, 4→i, 5→ii.<br>
**Source evidence:** Option 6406533939987 marked with green checkmark icon and green text (color 0x8000), PDF page 5.

**Worked explanation:** The given general, cosine, dot, additive and location formulas correspond to v, iv, iii, i and ii respectively.<br>
D matches them; A incorrectly identifies the general bilinear score as the plain dot product. These are examples of content/location scoring, not exhaustive definitions.

## 3. da5006_2025T2_Q2_NA · Question 241

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-241)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 241, portal ID `6406531333792` · MCQ · 2 marks.

### da5006_2025T2_Q2_NA · Q241 · 2 marks · ID 6406531333792

**Question ID:** `6406531333792` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 4

Which one of the following statements is True?

**Options**

**A.** Attention mechanisms can be applied to the bidirectional RNN model<br>
*Option ID:* `6406534459610`

**B.** An image captioning network cannot be trained end-to-end even though we are using 2 different modalities to train the network<br>
*Option ID:* `6406534459611`

**C.** One of the key components in the vanilla transformer are the recurrent connections that help them to deal with variable input length.<br>
*Option ID:* `6406534459612`

**D.** All of these.<br>
*Option ID:* `6406534459613`

**Source-marked answer:** **A** — Attention mechanisms can be applied to the bidirectional RNN model<br>
**Source evidence:** Green option ID text 6406534459610 and text 'Attention mechanisms can be applied to the bidirectional RNN model' with green check icon at [119.02, 405.26, 131.02, 417.26].

**Worked explanation:** A bidirectional encoder produces hidden states that attention can score and combine, so A is true.<br>
B is false: a differentiable captioning model can be trained end-to-end across modalities.

## 4. da5006_2025T2_Q2_NA · Question 247

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-247)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 247, portal ID `6406531333798` · MCQ · 2 marks.

### da5006_2025T2_Q2_NA · Q247 · 2 marks · ID 6406531333798

**Question ID:** `6406531333798` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 6, 7

Which one of the following statements is false? (Pick the most appropriate one.)

**Options**

**A.** Attention mechanisms cannot be applied to the bidirectional RNN model<br>
*Option ID:* `6406534459634`

**B.** An image captioning network cannot be trained end-to-end even though we are using 2 different modalities to train the network<br>
*Option ID:* `6406534459635`

**C.** One of the key components in the vanilla transformer is the recurrent connection that help them to deal with variable input length.<br>
*Option ID:* `6406534459636`

**D.** All of these<br>
*Option ID:* `6406534459637`

**Source-marked answer:** **D** — All of these<br>
**Source evidence:** Green option ID text 6406534459637 and text 'All of these' with green check icon at [119.02, 132.74, 131.02, 144.74].

**Worked explanation:** Attention can use bidirectional RNN states, captioning can be trained end-to-end, and standard Transformers have no recurrent connections.<br>
Thus A, B and C are all false, making D the keyed choice.

## 5. da5006_2025T2_Q2_NA · Question 270

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-270)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 270, portal ID `6406531333827` · SA · 0.5 marks.

### da5006_2025T2_Q2_NA · Q270 · 0.5 marks · ID 6406531333827

**Question ID:** `6406531333827` · **Type:** SA · **Marks:** 0.5<br>
**PDF pages:** 16, 17

**Comprehension:**

You are given the encoder hidden states $h_1, h_2, h_3 \in \mathbb{R}^2$ and the decoder hidden state $s_2 \in \mathbb{R}^2$ at time step $t = 2$.

Use **dot-product attention**, where the attention score is computed as:

$$e_{tj} = s_t^T h_j \quad \text{and} \quad \alpha_{tj} = \frac{\exp(e_{tj})}{\sum_{k=1}^3 \exp(e_{tk})}$$

The context vector is then computed as:

$$c_t = \sum_{j=1}^3 \alpha_{tj} h_j$$

Use the following values:

$$s_2 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad h_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}, \quad h_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad h_3 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$$

Note: Use approximate values of exponential $\exp(1) \approx 2.72$, $\exp(2) \approx 7.39$, etc.

Answer the given subquestions:

![Passage 6, dot-product attention formulation and values](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig33.png)

**Figure 48.** Dot-product attention formulation and values for Passage 6 (Questions 270–277).

e21: _________________

**Source-marked answer:** `1`<br>
**Source evidence:** Official accepted answer/range '1' in Possible Answers field on PDF page 17 with green text.

**Worked explanation:** The decoder vector $[1,0]$ selects the first coordinate of the corresponding encoder state.<br>
The dot product is $1$; the three scores are $[1,0,2]$.

## 6. da5006_2025T2_Q2_NA · Question 277

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-277)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 277, portal ID `6406531333834` · SA · 0.5 marks.

### da5006_2025T2_Q2_NA · Q277 · 0.5 marks · ID 6406531333834

**Question ID:** `6406531333834` · **Type:** SA · **Marks:** 0.5<br>
**PDF pages:** 19

**Comprehension:**

You are given the encoder hidden states $h_1, h_2, h_3 \in \mathbb{R}^2$ and the decoder hidden state $s_2 \in \mathbb{R}^2$ at time step $t = 2$.

Use **dot-product attention**, where the attention score is computed as:

$$e_{tj} = s_t^T h_j \quad \text{and} \quad \alpha_{tj} = \frac{\exp(e_{tj})}{\sum_{k=1}^3 \exp(e_{tk})}$$

The context vector is then computed as:

$$c_t = \sum_{j=1}^3 \alpha_{tj} h_j$$

Use the following values:

$$s_2 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad h_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}, \quad h_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad h_3 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$$

Note: Use approximate values of exponential $\exp(1) \approx 2.72$, $\exp(2) \approx 7.39$, etc.

Answer the given subquestions:

![Passage 6, dot-product attention formulation and values](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig33.png)

**Figure 48.** Dot-product attention formulation and values for Passage 6 (Questions 270–277).

c22: _________________

**Source-marked answer:** `2.5 to 2.6`<br>
**Source evidence:** Official accepted answer/range '2.5 to 2.6' in Possible Answers field on PDF page 19 with green text.

**Worked explanation:** $c_{2,2}=0.24473(2)+0.09003(1)+0.66524(3)\approx2.57521$.<br>
Use the corresponding coordinate of each encoder vector in the weighted sum.

## 7. da5006_2024T1_Q2_NA · Question 152

[Open original extracted question](../sources/exam-papers/da5006_2024T1_Q2_NA.md#question-152)
**Citation:** `da5006_2024T1_Q2_NA.md`, Question 152, portal ID `640653766159` · MSQ · 2 marks.

### da5006_2024T1_Q2_NA · Q152 · 2 marks · ID 640653766159

**Question ID:** `640653766159` · **Type:** MSQ · **Marks:** 2<br>
**PDF pages:** 4

Which of the following is true regarding Hard Attention and Soft Attention?

**Options**

**A.** Soft Attention is smooth and differentiable<br>
*Option ID:* `6406532564211`

**B.** Variance reduction techniques are used to train Hard Attention models<br>
*Option ID:* `6406532564212`

**C.** Soft Attention is computationally cheaper than Hard Attention when the source input is large<br>
*Option ID:* `6406532564213`

**D.** The inference (test time) overhead is low in Hard Attention when compared to Soft Attention models<br>
*Option ID:* `6406532564214`

**Source-marked answer:** **A**, **B**, **D** — Soft Attention is smooth and differentiable; Variance reduction techniques are used to train Hard Attention models; The inference (test time) overhead is low in Hard Attention when compared to Soft Attention models<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 18) for Option ID 6406532564211, PDF page 4; Green option text (0x8000) and check icon (xref 18) for Option ID 6406532564212, PDF page 4; Green option text (0x8000) and check icon (xref 18) for Option ID 6406532564214, PDF page 4.

**Worked explanation:** Soft attention forms a differentiable weighted sum; stochastic hard attention can use score-function estimators and variance reduction.<br>
A, B and D reflect the usual sparse-inference comparison; C is not generally true because dense soft attention aggregates all locations.

## 8. da5006_2024T2_Q2_NA · Question 131

[Open original extracted question](../sources/exam-papers/da5006_2024T2_Q2_NA.md#question-131)
**Citation:** `da5006_2024T2_Q2_NA.md`, Question 131, portal ID `640653856607` · MCQ · 2 marks.

### da5006_2024T2_Q2_NA · Q131 · 2 marks · ID 640653856607

**Question ID:** `640653856607` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 7, 8

Consider an attention model for the image captioning task. At a particular time step $t$, the context vector $z$ is obtained from the feature map of the final layer of the CNN and attention weights obtained from RNN. If RNN’s attention output is $\begin{pmatrix} 0.75 & 0.0 \\ 0.0 & 0.25 \end{pmatrix}$ and feature map from CNN is $\begin{pmatrix} v_1 & v_2 \\ v_3 & v_4 \end{pmatrix}$, where $v_1, v_2, v_3, v_4$ are $d$-dimensional vectors, what is the value of the context vector $z$ under soft and hard attention mechanisms respectively?

![Question 131, attention context diagram](../sources/exam-papers/assets/da5006_2024T2_Q2_NA/q131_stem_diagram.png)

**Figure 77.** Source problem specification for Question 131.

**Options**

**A.** ![Question 131, Option A](../sources/exam-papers/assets/da5006_2024T2_Q2_NA/q131_opt_a.png)

**Figure 78.** Option A formula for Question 131.

$$\frac{v_1 + 3v_4}{4}, v_4$$<br>
*Option ID:* `6406532878537`

**B.** ![Question 131, Option B](../sources/exam-papers/assets/da5006_2024T2_Q2_NA/q131_opt_b.png)

**Figure 79.** Option B formula for Question 131.

$$\frac{2v_1 + v_2 + 2v_3}{4}, \frac{2v_1 + v_2 + 2v_3}{4}$$<br>
*Option ID:* `6406532878538`

**C.** ![Question 131, Option C](../sources/exam-papers/assets/da5006_2024T2_Q2_NA/q131_opt_c.png)

**Figure 80.** Option C formula for Question 131.

$$\frac{v_1 + v_2 + v_3 + v_4}{4}, \frac{2v_2 + v_3}{4}$$<br>
*Option ID:* `6406532878539`

**D.** ![Question 131, Option D](../sources/exam-papers/assets/da5006_2024T2_Q2_NA/q131_opt_d.png)

**Figure 81.** Option D formula for Question 131.

$$\frac{3v_1 + v_4}{4}, v_1$$<br>
*Option ID:* `6406532878540`

**Source-marked answer:** **D** — \frac{3v_1 + v_4}{4}, v_1.<br>
**Source evidence:** Green check icon beside option ID 6406532878540 on page 8.

**Worked explanation:** The weighted sum is $0.75v_1+0.25v_4$, and the maximum-weight location is $v_1$.<br>
D matches an argmax hard-attention rule; A reverses the coefficients. Sampling instead of argmax can select $v_4$.

## 9. da5006_2024T3_Q2_NA · Question 151

[Open original extracted question](../sources/exam-papers/da5006_2024T3_Q2_NA.md#question-151)
**Citation:** `da5006_2024T3_Q2_NA.md`, Question 151, portal ID `6406531031084` · MSQ · 2 marks.

### da5006_2024T3_Q2_NA · Q151 · 2 marks · ID 6406531031084

**Question ID:** `6406531031084` · **Type:** MSQ · **Marks:** 2<br>
**PDF pages:** 9, 10

Which of the following is true regarding Hard Attention and Soft Attention?

**Options**

**A.** Soft Attention is smooth and differentiable<br>
*Option ID:* `6406533487257`

**B.** Variance reduction techniques are used to train Soft Attention models<br>
*Option ID:* `6406533487258`

**C.** Soft Attention is computationally cheaper than Hard Attention when the source input is large<br>
*Option ID:* `6406533487259`

**D.** The inference (test time) overhead is low in Hard Attention when compared to Soft Attention models<br>
*Option ID:* `6406533487260`

**Source-marked answer:** **A**, **D**<br>
**Source evidence:** Green check icons and green text on Option IDs `6406533487257` and `6406533487260`, PDF page 10.

**Worked explanation:** Soft attention is differentiable, and selecting a sparse location can reduce downstream inference computation.<br>
Thus A and D fit the usual comparison; C is not generally true because dense attention aggregates all locations, and actual cost depends on scoring and implementation.

## 10. da5006_2025T2_Q2_NA · Question 248

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-248)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 248, portal ID `6406531333799` · MSQ · 3 marks.

### da5006_2025T2_Q2_NA · Q248 · 3 marks · ID 6406531333799

**Question ID:** `6406531333799` · **Type:** MSQ · **Marks:** 3<br>
**PDF pages:** 7

Which of the following is true regarding Hard Attention and Soft Attention?

**Options**

**A.** Soft Attention is smooth and differentiable<br>
*Option ID:* `6406534459638`

**B.** Variance reduction techniques are used to train Soft Attention models<br>
*Option ID:* `6406534459639`

**C.** Soft Attention is computationally cheaper than Hard Attention when the source input is large<br>
*Option ID:* `6406534459640`

**D.** The inference (test time) overhead is low in Hard Attention when compared to Soft Attention models<br>
*Option ID:* `6406534459641`

**Source-marked answer:** **A, C, D** — Soft Attention is smooth and differentiable; Soft Attention is computationally cheaper than Hard Attention when the source input is large; The inference (test time) overhead is low in Hard Attention when compared to Soft Attention models.<br>
**Source evidence:** Green option ID text 6406534459638 and text 'Soft Attention is smooth and differentiable' with green check icon at [119.02, 331.94, 131.02, 343.94].; Green option ID text 6406534459640 and text 'Soft Attention is computationally cheaper than Hard Attention when the source input is large' with green check icon at [119.02, 373.58, 131.02, 385.58].; Green option ID text 6406534459641 and text 'The inference (test time) overhead is low in Hard Attention when compared to Soft Attention models' with green check icon at [119.02, 410.72, 131.02, 422.72].

> [!WARNING] The key includes C, but soft attention is not generally cheaper than sparse hard attention on large inputs; cost depends on the implementation. The otherwise identical papers also key A and D.

**Worked explanation:** Soft attention is differentiable, supporting A; a sparse hard selection can reduce inference aggregation, supporting D under that implementation.<br>
C is not a general property: dense soft attention commonly examines all locations, so its cost cannot be assumed lower; the keyed selection conflicts with this comparison.

## 11. da5006_2026T2_Q2_NA · Question 17

[Open original extracted question](../sources/exam-papers/da5006_2026T2_Q2_NA.md#question-17)
**Citation:** `da5006_2026T2_Q2_NA.md`, Question 17, portal ID `6406532194397` · MSQ · 3 marks.

### da5006_2026T2_Q2_NA · Q17 · 3 marks · ID 6406532194397

**Question ID:** `6406532194397` · **Type:** MSQ · **Marks:** 3<br>
**PDF pages:** 6

Which statements are true?

**Options**

**A.** Soft attention is differentiable and can be trained with backpropagation.<br>
*Option ID:* `6406537126082`

**B.** Hard attention often needs sampling + REINFORCE (or similar) due to non-differentiability.<br>
*Option ID:* `6406537126083`

**C.** Hard attention always has higher test-time compute than soft attention.<br>
*Option ID:* `6406537126084`

**D.** Cross-attention can align decoder queries to encoder keys/values (e.g., words attending to image regions).<br>
*Option ID:* `6406537126085`

**Source-marked answer:** **A, B, D** — Soft attention is differentiable and can be trained with backpropagation. / Hard attention often needs sampling + REINFORCE (or similar) due to non-differentiability. / Cross-attention can align decoder queries to encoder keys/values (e.g., words attending to image regions)..<br>
**Source evidence:** Option A (6406537126082) is rendered in green font (#008000) with a checkmark icon (xref 1714).; Option B (6406537126083) is rendered in green font (#008000) with a checkmark icon (xref 1714).; Option D (6406537126085) is rendered in green font (#008000) with a checkmark icon (xref 1714).

**Worked explanation:** Soft attention supports backpropagation; discrete hard selection may use a score-function estimator; cross-attention connects queries to another sequence.<br>
A, B and D hold; the absolute computation claim in C is not generally valid.

## 12. da5006_2025T1_Q2_NA · Question 257

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-257)
**Citation:** `da5006_2025T1_Q2_NA.md`, Question 257, portal ID `6406531168232` · MCQ · 2 marks.

### da5006_2025T1_Q2_NA · Q257 · 2 marks · ID 6406531168232

**Question ID:** `6406531168232` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 7

Which one of the following statements is false? (Pick the most appropriate one.)

**Options**

**A.** Attention mechanisms cannot be applied to the bidirectional RNN model<br>
*Option ID:* `6406533940006`

**B.** An image captioning network cannot be trained end-to-end even though we are using 2 different modalities to train the network<br>
*Option ID:* `6406533940007`

**C.** One of the key components in the vanilla transformer is the recurrent connection that help them to deal with variable input length.<br>
*Option ID:* `6406533940008`

**D.** All of these<br>
*Option ID:* `6406533940009`

**Source-marked answer:** **D** — All of these.<br>
**Source evidence:** Option 6406533940009 marked with green checkmark icon and green text (color 0x8000), PDF page 7.

**Worked explanation:** Attention can use bidirectional states, captioning can be trained end-to-end, and a standard Transformer does not require recurrent connections.<br>
All of A, B and C are false, so D is correct for this wording.

## 13. da5006_2024T1_ET_AN · Question 160

[Open original extracted question](../sources/exam-papers/da5006_2024T1_ET_AN.md#question-160)
**Citation:** `da5006_2024T1_ET_AN.md`, Question 160, portal ID `640653821582` · MCQ · 2 marks.

### da5006_2024T1_ET_AN · Q160 · 2 marks · ID 640653821582

Given word embeddings for two words and weight matrix to generate queries, keys and values as below (in practice, these would be more complex or learned; for simplicity, we provide them here):

$Word_1 = [1\ 0\ 0]$, $Word_2 = [0\ 1\ 0]$

$$W_Q = \begin{bmatrix} 2 & 0 & 2 \\ 2 & 0 & 0 \\ 2 & 1 & 2 \end{bmatrix}, \quad W_K = \begin{bmatrix} 2 & 2 & 2 \\ 0 & 2 & 1 \\ 0 & 1 & 1 \end{bmatrix}, \quad W_V = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{bmatrix}$$

Calculate the query, key and value vectors for each word?

![Question 160, source diagram](../sources/exam-papers/assets/da5006_2024T1_ET_AN/q160-stem-01-p003.png)

**Figure 1.** Source diagram for Question 160.

**Options**

**A.** $Q_1 = [2\ 0\ 2], K_1 = [2\ 2\ 2], V_1 = [1\ 1\ 0]$; $Q_2 = [2\ 0\ 0], K_2 = [0\ 2\ 1], V_2 = [0\ 1\ 1]$<br>
*Option ID:* `6406532757285`

![Question 160, Option A diagram](../sources/exam-papers/assets/da5006_2024T1_ET_AN/q160-option-a-01-p003.png)

**Figure 2.** Source option graphic for Question 160, Option A.

**B.** $Q_1 = [2\ 0\ 0], K_1 = [2\ 1\ 2], V_1 = [1\ 1\ 0]$; $Q_2 = [2\ 0\ 0], K_2 = [0\ 2\ 1], V_2 = [0\ 1\ 1]$<br>
*Option ID:* `6406532757286`

![Question 160, Option B diagram](../sources/exam-papers/assets/da5006_2024T1_ET_AN/q160-option-b-01-p003.png)

**Figure 3.** Source option graphic for Question 160, Option B.

**C.** $Q_1 = [2\ 0\ 2], K_1 = [2\ 2\ 2], V_1 = [1\ 1\ 0]$; $Q_2 = [2\ 0\ 1], K_2 = [1\ 0\ 1], V_2 = [0\ 1\ 1]$<br>
*Option ID:* `6406532757287`

![Question 160, Option C diagram](../sources/exam-papers/assets/da5006_2024T1_ET_AN/q160-option-c-01-p003.png)

**Figure 4.** Source option graphic for Question 160, Option C.

**D.** None of these<br>
*Option ID:* `6406532757288`

![Question 160, Option D diagram](../sources/exam-papers/assets/da5006_2024T1_ET_AN/q160-option-d-01-p003.png)

**Figure 5.** Source option graphic for Question 160, Option D.

**Source-marked answer:** **A** — $Q_1 = [2\ 0\ 2], K_1 = [2\ 2\ 2], V_1 = [1\ 1\ 0]$; $Q_2 = [2\ 0\ 0], K_2 = [0\ 2\ 1], V_2 = [0\ 1\ 1]$.

**Worked explanation:** The embeddings select the first and second rows of each projection matrix. Hence the listed Q, K and V are the rows in option A.

## 14. da5006_2026T2_ET_FN · Question 18

[Open original extracted question](../sources/exam-papers/da5006_2026T2_ET_FN.md#question-18)
**Citation:** `da5006_2026T2_ET_FN.md`, Question 18, portal ID `6406532270057` · MCQ · 2 marks.

### da5006_2026T2_ET_FN · Q18 · 2 marks · ID 6406532270057

In self-attention, changing the query vector for one token while keeping keys and values fixed directly changes:

**Options**

**A.** The number of tokens in the sequence<br>
*Option ID:* `6406537379067`

**B.** The attention weights used to combine the value vectors for that token<br>
*Option ID:* `6406537379068`

**C.** The dimensionality of every value vector<br>
*Option ID:* `6406537379069`

**D.** The number of transformer layers<br>
*Option ID:* `6406537379070`

**Source-marked answer:** **B** — The attention weights used to combine the value vectors for that token.

**Worked explanation:** The query changes its dot products with the fixed keys and therefore its softmax attention weights. The weighted sum of fixed value vectors can consequently change without changing tensor dimensions.

## 15. da5006_2026T2_ET_FN · Question 27

[Open original extracted question](../sources/exam-papers/da5006_2026T2_ET_FN.md#question-27)
**Citation:** `da5006_2026T2_ET_FN.md`, Question 27, portal ID `6406532270066` · MSQ · 3 marks.

### da5006_2026T2_ET_FN · Q27 · 3 marks · ID 6406532270066

Select all correct statements.

**Options**

**A.** Soft attention can form a weighted combination of visual features.<br>
*Option ID:* `6406537379103`

**B.** Self-attention allows token representations to depend directly on other tokens.<br>
*Option ID:* `6406537379104`

**C.** Vision Transformers adapt transformer-style token processing to visual inputs.<br>
*Option ID:* `6406537379105`

**D.** Transformer-based segmentation is restricted to producing one class label for an entire image.<br>
*Option ID:* `6406537379106`

**Source-marked answer:** **A**, **B**, **C** — Soft attention can form a weighted combination of visual features.; Self-attention allows token representations to depend directly on other tokens.; Vision Transformers adapt transformer-style token processing to visual inputs..

**Worked explanation:** Soft attention takes a weighted sum, and self-attention makes each token depend on other tokens. ViTs use visual tokens; segmentation can produce a label at each pixel.

## 16. da5006_2025T2_ET_AN · Question 90

[Open original extracted question](../sources/exam-papers/da5006_2025T2_ET_AN.md#question-90)
**Citation:** `da5006_2025T2_ET_AN.md`, Question 90, portal ID `6406531431350` · MCQ · 2 marks.

### da5006_2025T2_ET_AN · Q90 · 2 marks · ID 6406531431350

Which one of the following statements is false? (Pick the most appropriate one.)

**Options**

**A.** Attention mechanisms can be applied to the bidirectional RNN model<br>
*Option ID:* `6406534780273`

**B.** An image captioning network can be trained end-to-end even though we are using 2 different modalities to train the network<br>
*Option ID:* `6406534780274`

**C.** One of the key components in the vanilla transformer is the recurrent connection that help them to deal with variable input length.<br>
*Option ID:* `6406534780275`

**D.** All of these.<br>
*Option ID:* `6406534780276`

**Source-marked answer:** **C** — One of the key components in the vanilla transformer is the recurrent connection that help them to deal with variable input length..

**Worked explanation:** A vanilla Transformer uses attention and position-wise feed-forward layers, not recurrent connections. Attention can also be combined with a bidirectional RNN, and multimodal networks can be trained end-to-end.

## 17. da5006_2024T1_ET_AN · Question 190

[Open original extracted question](../sources/exam-papers/da5006_2024T1_ET_AN.md#question-190)
**Citation:** `da5006_2024T1_ET_AN.md`, Question 190, portal ID `640653821623` · SA · 2 marks.

### da5006_2024T1_ET_AN · Q190 · 2 marks · ID 640653821623

Transformer encoder requires a sequence of __________ as input.

**Source-marked answer:** **vectors**

**Worked explanation:** An encoder consumes an ordered sequence of vector representations, usually with a common model width. A raw word or image patch must first be embedded.

## 18. da5006_2026T1_ET_FN · Question 18

[Open original extracted question](../sources/exam-papers/da5006_2026T1_ET_FN.md#question-18)
**Citation:** `da5006_2026T1_ET_FN.md`, Question 18, portal ID `6406532136833` · MSQ · 3 marks.

### da5006_2026T1_ET_FN · Q18 · 3 marks · ID 6406532136833

Select all correct statements:

**Options**

**A.** Self-attention computes pairwise interactions between tokens within a sequence.<br>
*Option ID:* `6406536959541`

**B.** Positional encodings are needed because self-attention alone is permutation-invariant.<br>
*Option ID:* `6406536959542`

**C.** Transformers must use recurrence to handle sequences.<br>
*Option ID:* `6406536959543`

**D.** Multi-head attention allows the model to attend to different subspaces/relations.<br>
*Option ID:* `6406536959544`

**Source-marked answer:** **A**, **B**, **D** — Self-attention computes pairwise interactions between tokens within a sequence.; Positional encodings are needed because self-attention alone is permutation-invariant.; Multi-head attention allows the model to attend to different subspaces/relations..

**Worked explanation:** Self-attention forms token-pair scores and multiple heads can learn distinct projections; recurrence is not required. Strictly, tokenwise self-attention is permutation-equivariant rather than invariant; an invariant pooling operation is a separate step.

> [!WARNING] The source key is retained, but the wording is technically imprecise; see the explanation and discrepancy log.

## 19. da5006_2025T2_Q2_NA · Question 273

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-273)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 273, portal ID `6406531333830`.

**Shared source passage:**

**Comprehension:**

You are given the encoder hidden states $h_1, h_2, h_3 \in \mathbb{R}^2$ and the decoder hidden state $s_2 \in \mathbb{R}^2$ at time step $t = 2$.

Use **dot-product attention**, where the attention score is computed as:

$$e_{tj} = s_t^T h_j \quad \text{and} \quad \alpha_{tj} = \frac{\exp(e_{tj})}{\sum_{k=1}^3 \exp(e_{tk})}$$

The context vector is then computed as:

$$c_t = \sum_{j=1}^3 \alpha_{tj} h_j$$

Use the following values:

$$s_2 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad h_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}, \quad h_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad h_3 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$$

Note: Use approximate values of exponential $\exp(1) \approx 2.72$, $\exp(2) \approx 7.39$, etc.

Answer the given subquestions:

![Passage 6, dot-product attention formulation and values](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig33.png)

**Figure 33.** Dot-product attention formulation and values for Passage 6 (Questions 270–277).

**Question ID:** `6406531333830` · **Type:** SA · **Marks:** 0.5<br>
**PDF pages:** 17, 18

**Comprehension:**

You are given the encoder hidden states $h_1, h_2, h_3 \in \mathbb{R}^2$ and the decoder hidden state $s_2 \in \mathbb{R}^2$ at time step $t = 2$.
Use **dot-product attention**, where $e_{tj} = s_t^T h_j$ and context vector $c_t = \sum_{j=1}^3 \alpha_{tj} h_j$.
*(Refer to Figure 33 in Question 270 for values and formulation).*

Answer the given subquestions:

α21: _________________

**Source-marked answer:** `0.24 to 0.25`<br>
**Source evidence:** Official accepted answer/range '0.24 to 0.25' in Possible Answers field on PDF page 18 with green text.

---

**Worked explanation:** For the supplied vectors, the dot-product scores are $[1,0,2]$. Therefore $\alpha_{21}=e/(e+1+e^2)\approx0.24473$, within the source-marked range.

## 20. da5006_2025T2_Q2_NA · Question 276

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-276)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 276, portal ID `6406531333833`.

**Shared source passage:**

**Comprehension:**

You are given the encoder hidden states $h_1, h_2, h_3 \in \mathbb{R}^2$ and the decoder hidden state $s_2 \in \mathbb{R}^2$ at time step $t = 2$.

Use **dot-product attention**, where the attention score is computed as:

$$e_{tj} = s_t^T h_j \quad \text{and} \quad \alpha_{tj} = \frac{\exp(e_{tj})}{\sum_{k=1}^3 \exp(e_{tk})}$$

The context vector is then computed as:

$$c_t = \sum_{j=1}^3 \alpha_{tj} h_j$$

Use the following values:

$$s_2 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad h_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}, \quad h_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad h_3 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$$

Note: Use approximate values of exponential $\exp(1) \approx 2.72$, $\exp(2) \approx 7.39$, etc.

Answer the given subquestions:

![Passage 6, dot-product attention formulation and values](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig33.png)

**Figure 33.** Dot-product attention formulation and values for Passage 6 (Questions 270–277).

**Question ID:** `6406531333833` · **Type:** SA · **Marks:** 0.5<br>
**PDF pages:** 18, 19

**Comprehension:**

You are given the encoder hidden states $h_1, h_2, h_3 \in \mathbb{R}^2$ and the decoder hidden state $s_2 \in \mathbb{R}^2$ at time step $t = 2$.
Use **dot-product attention**, where $e_{tj} = s_t^T h_j$ and context vector $c_t = \sum_{j=1}^3 \alpha_{tj} h_j$.
*(Refer to Figure 33 in Question 270 for values and formulation).*

Answer the given subquestions:

c21: _________________

**Source-marked answer:** `1.5 to 1.6`<br>
**Source evidence:** Official accepted answer/range '1.5 to 1.6' in Possible Answers field on PDF page 19 with green text.

---

**Worked explanation:** The weights are approximately $[0.24473,0.09003,0.66524]$. The first coordinate of the context is $0.24473(1)+0.09003(0)+0.66524(2)\approx1.57521$, within the source-marked range.
