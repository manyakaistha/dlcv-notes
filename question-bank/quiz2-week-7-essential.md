---
title: "Week 7 — Quiz 2 Essential PYQs"
week: 7
status: complete
tags: [dlcv/quiz-2, dlcv/pyq]
---

**Navigation:** [[quiz-2-study-route|Quiz 2 study route]] · [[quiz2-syllabus-weeks-5-8|Week-by-week video topics]]

**Answer provenance:** The source-marked response records the extracted paper. The worked explanation is independently derived and source conflicts are explicitly qualified. Quiz 2 is cumulative through Week 8; related prerequisites can be tested.

# Week 7 priority PYQs — Recurrent networks, BPTT, LSTM/GRU, and visual-sequence processing

> **Scope and count:** Screenshot-defined Week 7; 25 unique paper/question/portal-ID occurrences. Quiz 2 questions are preferred; end-term questions are included only to cover concepts not sufficiently sampled in Quiz 2.

> **Source and answer policy:** Stems, options, diagrams, marked answers, and evidence are copied from the original extraction-derived bank and reconciled by portal ID with the original paper record. Green/check marks are reported as source-key evidence, not treated as proof; any source-key inconsistency or ambiguous answer is called out below. Shared passage/diagram context is retained with every selected dependent subquestion.

## 1. da5006_2024T3_Q2_NA · Question 148

[Open original extracted question](../sources/exam-papers/da5006_2024T3_Q2_NA.md#question-148)
**Citation:** `da5006_2024T3_Q2_NA.md`, Question 148, portal ID `6406531031085` · MCQ · 2 marks.

### da5006_2024T3_Q2_NA · Q148 · 2 marks · ID 6406531031085

**Question ID:** `6406531031085` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 8

Match the following:

| Architecture | Application |
| :--- | :--- |
| 1) One-to-many RNN architecture | i) Sentiment analysis of Netflix reviews |
| 2) Many-to-one RNN architecture | ii) Convert English sentence to Hindi |
| 3) Many-to-many RNN architecture with equal number of inputs and outputs | iii) Named entity recognition |
| 4) Many-to-many RNN architecture with unequal number of inputs and outputs (Encoder and Decoder model) | iv) Music generation |

![Recurrent neural network architectures matching table for Question 148](../sources/exam-papers/assets/da5006_2024T3_Q2_NA/q148_matching_table.png)

**Figure 7.** Recurrent neural network architectures matching table for Question 148.

**Options**

**A.** 1→ iii, 2→ iv, 3→ ii, 4 → i<br>
*Option ID:* `6406533487261`

**B.** 1→ iv, 2→ i, 3 → iii, 4→ ii<br>
*Option ID:* `6406533487262`

**C.** 1→ i, 2→ ii, 3 → iii, 4→ iv<br>
*Option ID:* `6406533487263`

**D.** 1→ i, 2→ iii, 3 → ii, 4→ iv<br>
*Option ID:* `6406533487264`

**Source-marked answer:** **B** — 1→ iv, 2→ i, 3 → iii, 4→ ii<br>
**Source evidence:** Green check icon and green text on Option ID `6406533487262`, PDF page 8.

**Worked explanation:** One-to-many can generate music, many-to-one predicts sentiment, aligned many-to-many labels each token, and encoder–decoder translation can change length.<br>
Hence B gives iv, i, iii, ii; A incorrectly assigns named-entity recognition to one-to-many.

## 2. da5006_2025T1_Q2_NA · Question 258

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-258)
**Citation:** `da5006_2025T1_Q2_NA.md`, Question 258, portal ID `6406531168228` · MSQ · 2 marks.

### da5006_2025T1_Q2_NA · Q258 · 2 marks · ID 6406531168228

**Question ID:** `6406531168228` · **Type:** MSQ · **Marks:** 2<br>
**PDF pages:** 8

Which of the following statements is True (select all that apply):

**Options**

**A.** The number of learnable parameters in an RNN grows exponentially with input sequence length considered<br>
*Option ID:* `6406533939992`

**B.** Long sentences give rise to the vanishing gradient problem<br>
*Option ID:* `6406533939993`

**C.** Electrocardiogram signal classification is a sequence learning problem<br>
*Option ID:* `6406533939994`

**D.** RNNs can have more than one hidden layer<br>
*Option ID:* `6406533939995`

**Source-marked answer:** **B**, **C**, **D**<br>
**Source evidence:** Options 6406533939993, 6406533939994, and 6406533939995 marked with green checkmark icons and green text (color 0x8000), PDF page 8.

**Worked explanation:** Long recurrent paths can produce vanishing gradients; an ECG is a time series and RNN layers can be stacked.<br>
Thus B, C and D are true; A is false because recurrent weights are shared across time.

## 3. da5006_2024T3_Q2_NA · Question 153

[Open original extracted question](../sources/exam-papers/da5006_2024T3_Q2_NA.md#question-153)
**Citation:** `da5006_2024T3_Q2_NA.md`, Question 153, portal ID `6406531031088` · SA · 2 marks.

### da5006_2024T3_Q2_NA · Q153 · 2 marks · ID 6406531031088

**Question ID:** `6406531031088` · **Type:** Short Answer · **Marks:** 2<br>
**PDF pages:** 10, 11, 12

**Context:** The RNN given below is used for classification:

![Two-layer RNN architecture diagram](../sources/exam-papers/assets/da5006_2024T3_Q2_NA/q153_q157_rnn_architecture.png)

**Figure 8.** Source RNN architecture diagram and layer dimensions shared by Questions 153–157 in the original paper.

The dimensions of the layers of RNN are as follows:
- Input $X \in \mathbb{R}^{132}$
- Hidden Layer 1 $D1 \in \mathbb{R}^{256}$
- Hidden Layer 2 $D2 \in \mathbb{R}^{128}$
- Number of classes: 15
Note: Do not consider the bias term.

Based on the above data, answer the given subquestion.

Number of weights in Weight Matrix U1 is: ______________

**Source-marked answer:** `33792`<br>
**Source evidence:** Green text `33792` under Possible Answers, PDF page 12.

**Worked explanation:** The input to first hidden layer matrix $U_1$ has shape `[256, 132]`.<br>
With biases excluded, its entry count is $256\times 132=33792$; shared copies across time are not counted again.

## 4. da5006_2025T1_Q2_NA · Question 253

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-253)
**Citation:** `da5006_2025T1_Q2_NA.md`, Question 253, portal ID `6406531168227` · MCQ · 2 marks.

### da5006_2025T1_Q2_NA · Q253 · 2 marks · ID 6406531168227

**Question ID:** `6406531168227` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 5, 6

Which of the following techniques help control the exploding or vanishing gradient problem in recurrent neural networks?

1. Gradient clipping
2. Use ReLU activation funtion to control exploding gradient and sigmoid activation to control vanishing gradients
3. Use Long Short-Term Memory (LSTM)
4. Use data augmentation methods (for example, reversing the input sequence)

**Options**

**A.** 1, 2, and 3; but not 4<br>
*Option ID:* `6406533939988`

**B.** 1, 3, and 4; but not 2<br>
*Option ID:* `6406533939989`

**C.** All of these<br>
*Option ID:* `6406533939990`

**D.** Only 1 and 3<br>
*Option ID:* `6406533939991`

**Source-marked answer:** **B** — 1, 3, and 4; but not 2.<br>
**Source evidence:** Option 6406533939989 marked with green checkmark icon and green text (color 0x8000), PDF page 6.

**Worked explanation:** Clipping limits large gradients, and LSTM gates create paths that can preserve information; these support the keyed choices.<br>
Reversing a source sequence can shorten relevant dependencies in some encoder–decoder tasks, but random reversal is not a general gradient remedy. The proposed ReLU/sigmoid roles in B or statement 2 are incorrect.

## 5. da5006_2025T2_Q2_NA · Question 245

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-245)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 245, portal ID `6406531333796` · MCQ · 2 marks.

### da5006_2025T2_Q2_NA · Q245 · 2 marks · ID 6406531333796

**Question ID:** `6406531333796` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 6

Which of the following techniques help mitigate the vanishing gradient problem in recurrent neural networks?
1. Gradient clipping
2. Use of ReLU activation to preserve gradient flow
3. Use of LSTM units
4. Data augmentation (e.g., reversing input sequence)

**Options**

**A.** 1 and 2 only<br>
*Option ID:* `6406534459626`

**B.** 2 and 3 only<br>
*Option ID:* `6406534459627`

**C.** 3 and 4 only<br>
*Option ID:* `6406534459628`

**D.** 1, 2, and 3 only<br>
*Option ID:* `6406534459629`

**Source-marked answer:** **B** — 2 and 3 only<br>
**Source evidence:** Green option ID text 6406534459627 and text '2 and 3 only' with green check icon at [119.02, 363.63, 131.02, 375.63].

**Worked explanation:** ReLU can avoid sigmoid saturation on its active branch, while LSTM gates can maintain information across longer paths.<br>
Thus B is the intended choice: clipping limits large gradients but does not restore vanished ones; neither technique guarantees success.

## 6. da5006_2025T3_Q2_NA · Question 141

[Open original extracted question](../sources/exam-papers/da5006_2025T3_Q2_NA.md#question-141)
**Citation:** `da5006_2025T3_Q2_NA.md`, Question 141, portal ID `6406531815733` · MCQ · 2 marks.

### da5006_2025T3_Q2_NA · Q141 · 2 marks · ID 6406531815733

**Question ID:** `6406531815733` · **Type:** Multiple Choice Question · **Marks:** 2<br>
**PDF pages:** 6

Which of the following techniques help mitigate the vanishing gradient problem in recurrent neural networks?

1. Gradient clipping
2. Use of ReLU activation to preserve gradient flow
3. Use of LSTM units
4. Data augmentation (e.g., reversing input sequence)

**Options**

**A.** 1 and 2 only<br>
*Option ID:* `6406535903127`

**B.** 2 and 3 only<br>
*Option ID:* `6406535903128`

**C.** 3 and 4 only<br>
*Option ID:* `6406535903129`

**D.** 1, 2, and 3 only<br>
*Option ID:* `6406535903130`

**Source-marked answer:** **B** — 2 and 3 only.<br>
**Source evidence:** Option B (6406535903128) in green text (0x8000) with check icon, PDF page 6.

**Worked explanation:** ReLU can avoid sigmoid saturation on its active branch, while LSTM gates can maintain information across longer paths.<br>
Thus B is the intended choice: clipping limits large gradients but does not restore vanished ones; neither technique guarantees success.

## 7. da5006_2025T3_Q2_NA · Question 147

[Open original extracted question](../sources/exam-papers/da5006_2025T3_Q2_NA.md#question-147)
**Citation:** `da5006_2025T3_Q2_NA.md`, Question 147, portal ID `6406531815738` · MSQ · 3 marks.

### da5006_2025T3_Q2_NA · Q147 · 3 marks · ID 6406531815738

**Question ID:** `6406531815738` · **Type:** Multiple Select Question · **Marks:** 3<br>
**PDF pages:** 8

Which techniques help mitigate exploding/vanishing gradients in RNNs? (Select all that apply.)

**Options**

**A.** Gradient clipping<br>
*Option ID:* `6406535903147`

**B.** Orthogonal or identity initialization of recurrent weights<br>
*Option ID:* `6406535903148`

**C.** Using LSTM/GRU cells<br>
*Option ID:* `6406535903149`

**D.** Randomly reversing input sequences as augmentation<br>
*Option ID:* `6406535903150`

**Source-marked answer:** **A**, **B**, **C** — Gradient clipping; Orthogonal or identity initialization of recurrent weights; Using LSTM/GRU cells.<br>
**Source evidence:** Option A (6406535903147) in green text (0x8000) with check icon, PDF page 8.

**Worked explanation:** Clipping limits explosions, orthogonal initialization can preserve norms initially, and gates provide a longer-lived state path.<br>
Random sequence reversal is not a general solution and may change the task; hence D is excluded.

## 8. da5006_2026T1_Q2_NA · Question 14

[Open original extracted question](../sources/exam-papers/da5006_2026T1_Q2_NA.md#question-14)
**Citation:** `da5006_2026T1_Q2_NA.md`, Question 14, portal ID `6406532040101` · MCQ · 1 marks.

### da5006_2026T1_Q2_NA · Q14 · 1 marks · ID 6406532040101

**Question ID:** `6406532040101` · **Type:** MCQ · **Marks:** 1<br>
**PDF pages:** 5, 6

Vanishing gradients in vanilla RNNs are largely caused by:

**Options**

**A.** The continuous addition of bias terms at each timestep which suppresses the gradient signal<br>
*Option ID:* `6406536642533`

**B.** Repeated multiplication by Jacobians whose spectral norm is often < 1<br>
*Option ID:* `6406536642534`

**C.** The use of unbounded activation functions like ReLU that cause activations to decay over time<br>
*Option ID:* `6406536642535`

**D.** The inability of the standard cross-entropy loss function to distinguish between short-term and long-term dependencies<br>
*Option ID:* `6406536642536`

**Source-marked answer:** **B** — Repeated multiplication by Jacobians whose spectral norm is often < 1.<br>
**Source evidence:** Green option text (0x8000) and check icon (xref 1768) for Option ID 6406536642534, PDF page 6.

**Worked explanation:** Backpropagation multiplies the Jacobians of successive recurrent transitions; repeated contraction can shrink the gradient exponentially.<br>
B identifies this mechanism; the distracting alternatives do not explain the recurrent product.

## 9. da5006_2025T3_Q2_NA · Question 151

[Open original extracted question](../sources/exam-papers/da5006_2025T3_Q2_NA.md#question-151)
**Citation:** `da5006_2025T3_Q2_NA.md`, Question 151, portal ID `6406531815744` · SA · 0.5 marks.

### da5006_2025T3_Q2_NA · Q151 · 0.5 marks · ID 6406531815744

**Question ID:** `6406531815744` · **Type:** Short Answer · **Marks:** 0.5<br>
**PDF pages:** 10

Refer to the specifications and GRU architecture diagram in Question 148.

![GRU architecture for Questions 148–153](../sources/exam-papers/assets/da5006_2025T3_Q2_NA/q148_q153_context.png)

Based on the above data, answer the given subquestion:

Update gate $z_t = \text{___}$

![Subquestion stem for Question 151.](../sources/exam-papers/assets/da5006_2025T3_Q2_NA/q151_stem.png)

**Figure 31.** Subquestion stem for Question 151.

**Source-marked answer:** `1`<br>
**Source evidence:** Green text (0x8000) under Possible Answers : 1, PDF page 10.

**Worked explanation:** Label 1 is the sigmoid gate feeding the mixture and its complementary branch.<br>
In this diagram it is the update gate $z_t$.

## 10. da5006_2025T3_Q2_NA · Question 152

[Open original extracted question](../sources/exam-papers/da5006_2025T3_Q2_NA.md#question-152)
**Citation:** `da5006_2025T3_Q2_NA.md`, Question 152, portal ID `6406531815745` · SA · 1 marks.

### da5006_2025T3_Q2_NA · Q152 · 1 marks · ID 6406531815745

**Question ID:** `6406531815745` · **Type:** Short Answer · **Marks:** 1<br>
**PDF pages:** 10

Refer to the specifications and GRU architecture diagram in Question 148.

![GRU architecture for Questions 148–153](../sources/exam-papers/assets/da5006_2025T3_Q2_NA/q148_q153_context.png)

Based on the above data, answer the given subquestion:

Reset gate $r_t = \text{___}$

![Subquestion stem for Question 152.](../sources/exam-papers/assets/da5006_2025T3_Q2_NA/q152_stem.png)

**Figure 32.** Subquestion stem for Question 152.

**Source-marked answer:** `2`<br>
**Source evidence:** Green text (0x8000) under Possible Answers : 2, PDF page 10.

**Worked explanation:** Label 2 is the sigmoid gate multiplying the incoming hidden-state path before the candidate computation.<br>
That gate is the reset gate $r_t$.

## 11. da5006_2025T2_Q2_NA · Question 256

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-256)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 256, portal ID `6406531333809` · SA · 0.67 marks.

### da5006_2025T2_Q2_NA · Q256 · 0.67 marks · ID 6406531333809

**Question ID:** `6406531333809` · **Type:** SA · **Marks:** 0.67<br>
**PDF pages:** 10, 11

**Comprehension:**

Consider a Gated Recurrent Unit (GRU) cell at time step '$t$'. *(Refer to Figure 31 in Question 253).*

![GRU cell diagram](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig31.png)

For each of the entities in the given subquestions, enter the appropriate number from the figure that corresponds to it:

Update gate zt_______________

**Source-marked answer:** `1`<br>
**Source evidence:** Source-marked answer '1' in Possible Answers field on PDF page 11 with green text.

**Worked explanation:** Label 1 is the sigmoid gate feeding the mixture and its complementary branch.<br>
In this diagram it is the update gate $z_t$.

## 12. da5006_2025T1_Q2_NA · Question 265

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-265)
**Citation:** `da5006_2025T1_Q2_NA.md`, Question 265, portal ID `6406531168240` · SA · 1 marks.

### da5006_2025T1_Q2_NA · Q265 · 1 marks · ID 6406531168240

**Question ID:** `6406531168240` · **Type:** SA · **Marks:** 1<br>
**PDF pages:** 11

Update gate $z_t$ —

![Question 265, update gate label](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig20.png)

**Figure 23.** Entity label for Question 265.

**Source-marked answer:** `1`<br>
**Source evidence:** Source-marked answer '1' in Possible Answers field with green text (color 0x8000), PDF page 11.

**Worked explanation:** Label 1 is the sigmoid gate feeding the mixture and its complementary branch.<br>
In this diagram it is the update gate $z_t$.

## 13. da5006_2025T1_Q2_NA · Question 267

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-267)
**Citation:** `da5006_2025T1_Q2_NA.md`, Question 267, portal ID `6406531168242` · SA · 1 marks.

### da5006_2025T1_Q2_NA · Q267 · 1 marks · ID 6406531168242

**Question ID:** `6406531168242` · **Type:** SA · **Marks:** 1<br>
**PDF pages:** 11, 12

New hidden state content $\tilde{h}_t$ —

![Question 267, candidate hidden state label](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig22.png)

**Figure 25.** Entity label for Question 267.

**Source-marked answer:** `5`<br>
**Source evidence:** Source-marked answer '5' in Possible Answers field with green text (color 0x8000), PDF page 12.

**Worked explanation:** Label 5 is the tanh output supplying candidate content to the final mixture.<br>
It is $\tilde h_t$, not the already mixed state $h_t$.

## 14. da5006_2025T2_Q2_NA · Question 265

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-265)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 265, portal ID `6406531333821` · SA · 0.8 marks.

### da5006_2025T2_Q2_NA · Q265 · 0.8 marks · ID 6406531333821

**Question ID:** `6406531333821` · **Type:** SA · **Marks:** 0.8<br>
**PDF pages:** 14, 15

**Comprehension:**

The RNN given below is used for classification:

![Passage 5, 2-layer RNN classification architecture](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig32.png)

**Figure 16.** 2-layer RNN classification architecture for Passage 5 (Questions 265–269).

The dimensions of the layers of RNN are as follows:
- Input $X \in \mathbb{R}^{10}$
- Hidden Layer 1 $D_1 \in \mathbb{R}^5$
- Hidden Layer 2 $D_2 \in \mathbb{R}^{20}$
- Number of classes: 40

Note: Do not consider the bias term.

Based on the above data, answer the given subquestions.

Number of weights in Weight Matrix U1 is:_______________

**Source-marked answer:** `50`<br>
**Source evidence:** Source-marked answer '50' in Possible Answers field on PDF page 15 with green text.

**Worked explanation:** The input to first hidden layer matrix $U_1$ has shape `[5, 10]`.<br>
With biases excluded, its entry count is $5\times 10=50$; shared copies across time are not counted again.

## 15. da5006_2025T2_Q2_NA · Question 269

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-269)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 269, portal ID `6406531333825` · SA · 0.8 marks.

### da5006_2025T2_Q2_NA · Q269 · 0.8 marks · ID 6406531333825

**Question ID:** `6406531333825` · **Type:** SA · **Marks:** 0.8<br>
**PDF pages:** 16

**Comprehension:**

The RNN given below is used for classification:
The dimensions of the layers of RNN are as follows:
- Input $X \in \mathbb{R}^{10}$
- Hidden Layer 1 $D_1 \in \mathbb{R}^5$
- Hidden Layer 2 $D_2 \in \mathbb{R}^{20}$
- Number of classes: 40
Note: Do not consider the bias term. *(Refer to Figure 32 in Question 265).*

![Two-layer RNN architecture](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig32.png)

Based on the above data, answer the given subquestions.

Number of weights in Weight Matrix W is:_______________

**Source-marked answer:** `800`<br>
**Source evidence:** Source-marked answer '800' in Possible Answers field on PDF page 16 with green text.

**Worked explanation:** The second hidden state to class scores matrix $W$ has shape `[40, 20]`.<br>
With biases excluded, its entry count is $40\times 20=800$; shared copies across time are not counted again.

## 16. da5006_2025T1_Q2_NA · Question 274

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-274)
**Citation:** `da5006_2025T1_Q2_NA.md`, Question 274, portal ID `6406531168252` · SA · 1.2 marks.

### da5006_2025T1_Q2_NA · Q274 · 1.2 marks · ID 6406531168252

**Question ID:** `6406531168252` · **Type:** SA · **Marks:** 1.2<br>
**PDF pages:** 15, 16

**Comprehension Context (Questions 274–278):**

> The RNN given below is used for classification:
>
> ![Comprehension Context 4, multi-layer RNN architecture diagram](../sources/exam-papers/assets/da5006_2025T1_Q2_NA/da5006_2025T1_Q2_NA_fig25.png)
>
> **Figure 10.** Multi-layer RNN architecture diagram for Comprehension Context 4 (Questions 274–278).
>
> The dimensions of the layers of RNN are as follows:
>
> - Input $x \in \mathbb{R}^{100}$
> - Hidden Layer 1 $D_1 \in \mathbb{R}^{50}$
> - Hidden Layer 2 $D_2 \in \mathbb{R}^{200}$
> - Number of classes: 1000
>
> Note: Do not consider the bias term
>
> Based on the above data, answer the given subquestions.

Number of weights in Weight Matrix U1 is: ______________

**Source-marked answer:** `5000`<br>
**Source evidence:** Source-marked answer '5000' in Possible Answers field with green text (color 0x8000), PDF page 16.

**Worked explanation:** The input to first hidden layer matrix $U_1$ has shape `[50, 100]`.<br>
With biases excluded, its entry count is $50\times 100=5000$; shared copies across time are not counted again.

## 17. da5006_2025T1_Q2_NA · Question 278

[Open original extracted question](../sources/exam-papers/da5006_2025T1_Q2_NA.md#question-278)
**Citation:** `da5006_2025T1_Q2_NA.md`, Question 278, portal ID `6406531168256` · SA · 1.2 marks.

### da5006_2025T1_Q2_NA · Q278 · 1.2 marks · ID 6406531168256

**Question ID:** `6406531168256` · **Type:** SA · **Marks:** 1.2<br>
**PDF pages:** 16, 17

Number of weights in Weight Matrix W is: ________________

**Source-marked answer:** `200000`<br>
**Source evidence:** Source-marked answer '200000' in Possible Answers field with green text (color 0x8000), PDF page 17.


**Worked explanation:** The second hidden state to class scores matrix $W$ has shape `[1000, 200]`.<br>
With biases excluded, its entry count is $1000\times 200=200000$; shared copies across time are not counted again.

## 18. da5006_2025T2_Q2_NA · Question 243

[Open original extracted question](../sources/exam-papers/da5006_2025T2_Q2_NA.md#question-243)
**Citation:** `da5006_2025T2_Q2_NA.md`, Question 243, portal ID `6406531333794` · MCQ · 2 marks.

### da5006_2025T2_Q2_NA · Q243 · 2 marks · ID 6406531333794

**Question ID:** `6406531333794` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 5

Match the following:

| Architectures | Applications |
| :--- | :--- |
| 1) One-to-many RNN architecture | i) Sentiment analysis |
| 2) Many-to-one RNN architecture | ii) Machine translation |
| 3) Many-to-many RNN architecture with equal number of inputs and outputs | iii) Named entity recognition |
| 4) Many-to-many RNN architecture with unequal number of inputs and outputs (Encoder and Decoder model) | iv) Music generation / Image captioning |

![Question 243, matching table](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig16.png)

**Figure 11.** Matching table for Question 243.

**Options**

**A.** 1 -> iii, 2 -> iv, 3 -> ii, 4 -> i

![Question 243, Option A](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig17.png)

**Figure 12.** Option A for Question 243.<br>
*Option ID:* `6406534459618`

**B.** 1 -> iv, 2 -> i, 3 -> iii, 4 -> ii

![Question 243, Option B](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig18.png)

**Figure 13.** Option B for Question 243.<br>
*Option ID:* `6406534459619`

**C.** 1 -> i, 2 -> ii, 3 -> iii, 4 -> iv

![Question 243, Option C](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig19.png)

**Figure 14.** Option C for Question 243.<br>
*Option ID:* `6406534459620`

**D.** 1 -> ii, 2 -> iv, 3 -> i, 4 -> iii

![Question 243, Option D](../sources/exam-papers/assets/da5006_2025T2_Q2_NA/da5006_2025T2_Q2_NA_fig20.png)

**Figure 15.** Option D for Question 243.<br>
*Option ID:* `6406534459621`

**Source-marked answer:** **B** — 1 -> iv, 2 -> i, 3 -> iii, 4 -> ii<br>
**Source evidence:** Green option ID text 6406534459619 on PDF page 5 with green check icon at [119.02, 432.71, 131.02, 444.71].

**Worked explanation:** One-to-many can generate music, many-to-one predicts sentiment, aligned many-to-many labels each token, and encoder–decoder translation can change length.<br>
Hence B gives iv, i, iii, ii; A incorrectly assigns named-entity recognition to one-to-many.

## 19. da5006_2024T3_ET_AN · Question 203

[Open original extracted question](../sources/exam-papers/da5006_2024T3_ET_AN.md#question-203)
**Citation:** `da5006_2024T3_ET_AN.md`, Question 203, portal ID `6406531046060` · MCQ · 2 marks.

### da5006_2024T3_ET_AN · Q203 · 2 marks · ID 6406531046060

**Question ID:** `6406531046060` · **Type:** Multiple Choice Question (MCQ) · **Marks:** 2<br>
**PDF pages:** 4

Consider the following unrolled RNN:

![Question 203, unrolled recurrent neural network diagram](../sources/exam-papers/assets/da5006_2024T3_ET_AN/q203_stem.png)
**Figure 1.** Unrolled recurrent neural network architecture for Question 203.

The initial values of the hidden state, inputs at 3 time steps, as well as weights $U, V, W$ are shown in the above figure (all are scalars in this example). The hidden layer uses sigmoid activation function $\sigma$, and the output layer uses linear activation function. When we pass the three inputs through the network, what are the values of $O_2$ and $O_3$? Ignore the bias term while performing the calculation.

**Options**

**A.** $8 \times \sigma(6), 2\sigma(4 \times \sigma(6) - 9)$<br>
*Option ID:* `6406533531359`

![Question 203 Option A diagram](../sources/exam-papers/assets/da5006_2024T3_ET_AN/q203_opt_a.png)
**Figure 2.** Question 203 Option A diagram.

**B.** $2\sigma(4 \times \sigma(6)), 2 \times \sigma(4 \times \sigma(4 \times \sigma(6)) - 9)$<br>
*Option ID:* `6406533531360`

![Question 203 Option B diagram](../sources/exam-papers/assets/da5006_2024T3_ET_AN/q203_opt_b.png)
**Figure 3.** Question 203 Option B diagram.

**C.** $2 \times \sigma(6), 2 \times \sigma(4 \times \sigma(6) - 9)$<br>
*Option ID:* `6406533531361`

![Question 203 Option C diagram](../sources/exam-papers/assets/da5006_2024T3_ET_AN/q203_opt_c.png)
**Figure 4.** Question 203 Option C diagram.

**D.** $8 \times \sigma(6), \sigma(4 \times \sigma(6) - 9)$<br>
*Option ID:* `6406533531362`

![Question 203 Option D diagram](../sources/exam-papers/assets/da5006_2024T3_ET_AN/q203_opt_d.png)
**Figure 5.** Question 203 Option D diagram.

**Source-marked answer:** **B** — $2\sigma(4 \times \sigma(6)), 2 \times \sigma(4 \times \sigma(4 \times \sigma(6)) - 9)$.<br>
**Source evidence:** Option ID 6406533531360 is highlighted in green with a checkmark icon.

**Worked explanation:** The recurrence is $h_t=\sigma(3x_t+4h_{t-1})$ and $O_t=2h_t$, so $h_1=\sigma(6)$ and $h_2=\sigma(4\sigma(6))$.<br>
The third input gives $h_3=\sigma(4h_2-9)$, yielding B; C omits a recurrent step.

## 20. da5006_2026T2_ET_FN · Question 26

[Open original extracted question](../sources/exam-papers/da5006_2026T2_ET_FN.md#question-26)
**Citation:** `da5006_2026T2_ET_FN.md`, Question 26, portal ID `6406532270065` · MSQ · 3 marks.

### da5006_2026T2_ET_FN · Q26 · 3 marks · ID 6406532270065

**Question ID:** `6406532270065` · **Type:** MSQ · **Marks:** 3<br>
**PDF pages:** 9

Select all correct statements .

**Options**

**A.** Recurrent models can process ordered sequences of visual features.<br>
*Option ID:* `6406537379099`

**B.** Backpropagation through a recurrent model propagates gradient information across unrolled timesteps.<br>
*Option ID:* `6406537379100`

**C.** LSTMs and GRUs use gating mechanisms.<br>
*Option ID:* `6406537379101`

**D.** Randomly permuting all video frames leaves every temporal model output unchanged by definition.<br>
*Option ID:* `6406537379102`

**Source-marked answer:** **A**, **B**, **C** — Recurrent models can process ordered sequences of visual features.; Backpropagation through a recurrent model propagates gradient information across unrolled timesteps.; LSTMs and GRUs use gating mechanisms..<br>
**Source evidence:** Option ID 6406537379099 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 9.; Option ID 6406537379100 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 9.; Option ID 6406537379101 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 9.

**Worked explanation:** Visual features may be processed in temporal order, BPTT traverses the unrolled graph, and LSTM/GRU gates regulate state.<br>
A, B and C hold; D fails because a temporal model can depend on frame order.

## 21. da5006_2026T2_ET_FN · Question 17

[Open original extracted question](../sources/exam-papers/da5006_2026T2_ET_FN.md#question-17)
**Citation:** `da5006_2026T2_ET_FN.md`, Question 17, portal ID `6406532270056` · MCQ · 2 marks.

### da5006_2026T2_ET_FN · Q17 · 2 marks · ID 6406532270056

**Question ID:** `6406532270056` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 6

Compared with a basic recurrent update, the gating mechanisms in LSTMs and GRUs are primarily intended to:

**Options**

**A.** Remove nonlinearities from the recurrent computation<br>
*Option ID:* `6406537379063`

**B.** Regulate information retention and update across timesteps<br>
*Option ID:* `6406537379064`

**C.** Make the model invariant to permutation of the sequence<br>
*Option ID:* `6406537379065`

**D.** Replace recurrent state with a fixed convolution kernel<br>
*Option ID:* `6406537379066`

**Source-marked answer:** **B** — Regulate information retention and update across timesteps.<br>
**Source evidence:** Option ID 6406537379064 rendered in green text (#008000) with checkmark icon (xref 2581) on PDF page 6.

**Worked explanation:** Gates control how much information is retained and how much is replaced by new content across timesteps.<br>
B captures this function; C is false because gated recurrence generally depends on sequence order.

## 22. da5006_2026T1_ET_FN · Question 15

[Open original extracted question](../sources/exam-papers/da5006_2026T1_ET_FN.md#question-15)
**Citation:** `da5006_2026T1_ET_FN.md`, Question 15, portal ID `6406532136830` · MCQ · 2 marks.

### da5006_2026T1_ET_FN · Q15 · 2 marks · ID 6406532136830

**Question ID:** `6406532136830` · **Type:** MCQ · **Marks:** 2<br>
**PDF pages:** 5, 6

Vanishing gradients in vanilla RNNs occur mainly due to:

**Options**

**A.** High deapth of the RNN layers<br>
*Option ID:* `6406536959529`

**B.** Repeated multiplication by Jacobians across timesteps<br>
*Option ID:* `6406536959530`

**C.** Too many convolution layers before RNN<br>
*Option ID:* `6406536959531`

**D.** Use of softmax<br>
*Option ID:* `6406536959532`

**Source-marked answer:** **B** — Repeated multiplication by Jacobians across timesteps.<br>
**Source evidence:** Option ID 6406536959530 rendered in green text (#008000) with checkmark icon (xref 1692) on PDF page 5.

**Worked explanation:** Backpropagation multiplies the Jacobians of successive recurrent transitions; repeated contraction can shrink the gradient exponentially.<br>
B identifies this mechanism; the distracting alternatives do not explain the recurrent product.

## 23. da5006_2025T3_ET_FN · Question 19

[Open original extracted question](../sources/exam-papers/da5006_2025T3_ET_FN.md#question-19)
**Citation:** `da5006_2025T3_ET_FN.md`, Question 19, portal ID `6406531862833` · MSQ · 1 marks.

### da5006_2025T3_ET_FN · Q19 · 1 marks · ID 6406531862833

**Question ID:** `6406531862833` · **Type:** MSQ · **Marks:** 1<br>
**PDF pages:** 8

Which techniques help mitigate exploding/vanishing gradients in RNNs? (Select all that apply.)

**Options**

**A.** Gradient clipping<br>
*Option ID:* `6406536034973`

**B.** Orthogonal or identity initialization of recurrent weights<br>
*Option ID:* `6406536034974`

**C.** Using LSTM/GRU cells<br>
*Option ID:* `6406536034975`

**D.** Randomly reversing input sequences as augmentation<br>
*Option ID:* `6406536034976`

**Source-marked answer:** **A**, **B**, **C** — Gradient clipping ; Orthogonal or identity initialization of recurrent weights ; Using LSTM/GRU cells.<br>
**Source evidence:** Option A (6406536034973) rendered in green font (color 0x008000) with green checkmark icon (xref 1374 at y=618.07..630.07) in source PDF; Option B (6406536034974) rendered in green font (color 0x008000) with green checkmark icon (xref 1374 at y=638.89..650.89) in source PDF; Option C (6406536034975) rendered in green font (color 0x008000) with green checkmark icon (xref 1374 at y=659.71..671.71) in source PDF.

**Worked explanation:** Clipping limits explosions, orthogonal initialization can preserve norms initially, and gates provide a longer-lived state path.<br>
Random sequence reversal is not a general solution and may change the task; hence D is excluded.

## 24. da5006_2025T2_ET_FN · Question 178

[Open original extracted question](../sources/exam-papers/da5006_2025T2_ET_FN.md#question-178)
**Citation:** `da5006_2025T2_ET_FN.md`, Question 178, portal ID `6406531422557` · MSQ · 2 marks.

### da5006_2025T2_ET_FN · Q178 · 2 marks · ID 6406531422557

**Question ID:** `6406531422557` · **Type:** MSQ · **Marks:** 2<br>
**PDF pages:** 12

Which of the following techniques help control the exploding or vanishing gradient problem in recurrent neural networks?

**Options**

**A.** Gradient clipping<br>
*Option ID:* `6406534756448`

**B.** Use ReLU activation funtion to control exploding gradient and sigmoid activation to control vanishing gradients<br>
*Option ID:* `6406534756449`

**C.** Use Long Short-Term Memory (LSTM)<br>
*Option ID:* `6406534756450`

**D.** Use data augmentation methods (for example, reversing the input sequence)<br>
*Option ID:* `6406534756451`

**Source-marked answer:** **A**, **C**, **D** — Gradient clipping; Use Long Short-Term Memory (LSTM); Use data augmentation methods (for example, reversing the input sequence).<br>
**Source evidence:** Option 6406534756448 is rendered in green text (#008000) with a checkmark icon. Option 6406534756450 is rendered in green text (#008000) with a checkmark icon. Option 6406534756451 is rendered in green text (#008000) with a checkmark icon. (PDF page 12).

**Worked explanation:** Clipping limits large gradients, and LSTM gates create paths that can preserve information; these support the keyed choices.<br>
Reversing a source sequence can shorten relevant dependencies in some encoder–decoder tasks, but random reversal is not a general gradient remedy. The proposed ReLU/sigmoid roles in B or statement 2 are incorrect.

## 25. da5006_2026T2_ET_FN · Question 35

[Open original extracted question](../sources/exam-papers/da5006_2026T2_ET_FN.md#question-35)
**Citation:** `da5006_2026T2_ET_FN.md`, Question 35, portal ID `6406532270074` · SA · 4 marks.

### da5006_2026T2_ET_FN · Q35 · 4 marks · ID 6406532270074

**Question ID:** `6406532270074` · **Type:** SA · **Marks:** 4<br>
**PDF pages:** 12

![Question 35, source recurrent layer formulation](../sources/exam-papers/assets/da5006_2026T2_ET_FN/q35-stem-01-p012.png)

**Figure 6.** Source recurrent layer formulation for Question 35.

A basic recurrent layer has input dimension 10 and hidden-state dimension 8:
$$h_t = \sigma(W_{xh} x_t + W_{hh} h_{t-1} + b_h).$$
Compute the total number of parameters in $W_{xh}$, $W_{hh}$, $b_h$.

**Source-marked answer:** `152`<br>
**Source evidence:** Official text specification: 'Possible Answers : 152' on PDF page 12.

**Worked explanation:** $W_{xh}$ has $8\times10=80$ entries, $W_{hh}$ has $8\times8=64$, and $b_h$ has 8.<br>
The total is $80+64+8=152$; shared weights are counted once.
