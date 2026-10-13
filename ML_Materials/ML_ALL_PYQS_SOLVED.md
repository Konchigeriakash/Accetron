# 📘 Machine Learning (24IS51) — Complete Solved PYQ Bank

> **Department of Information Science & Engineering · Semester V**  
> **CIE-1 & Semester-End Examination Preparation Kit**  
> Includes all **20 in-scope exam questions** categorized across Unit 1, Unit 2, and Unit 3 with verified step-by-step model answers, mathematical derivations, worked numerical traces, and textbook citations.

---

## 📑 Question Navigation Index

| Q# | Unit | Marks | Priority | Exam Occurrences | Question Summary |
|---|:---:|:---:|:---:|---|---|
| [1](#ml-q01) | Unit 1 | 6M | **High** | Ramaiah CIE-1 2026 Q1.a (6M), SEE June/July 2026 Q2.a (7M), SEE May 2023 Q1 (6M) | Explain the difference between Supervised and Unsupervised Learni... |
| [2](#ml-q02) | Unit 1 | 6M | **High** | SEE June/July 2026 Q1.a (6M), SEE July 2024 Q1 (6M) | Describe the complete 7-step Machine Learning process pipeline wi... |
| [3](#ml-q03) | Unit 1 | 8M | **High** | Ramaiah CIE-1 2026 Q2.a (6M), SEE June/July 2026 Q1.b (8M) | A binary classifier produces the following confusion matrix: TP =... |
| [4](#ml-q04) | Unit 1 | 6M | **High** | Shruti mam Docx Problem 1 & 3, Unit-1 QB (6M) | Define Covariance and Pearson's Correlation Coefficient. The foll... |
| [5](#ml-q05) | Unit 2 | 6M | **High** | Ramaiah CIE-1 2026 Q1.b (6M), SEE June/July 2026 Q3.a (6M) | Explain how dissimilarity is computed for Ordinal attributes. Giv... |
| [6](#ml-q06) | Unit 2 | 6M | **High** | Ramaiah CIE-2 2026 Q2.c (6M), SEE June/July 2026 Q9.a (7M) | Using the covariance matrix $C = \begin{bmatrix} 4 & 2 \\ 2 & 4 \... |
| [7](#ml-q07) | Unit 2 | 10M | **High** | Unit-1 QB Q2.a & Q2.b (10M), SEE May 2023 Q2 (10M) | Describe the five-step methodology for designing a learning syste... |
| [8](#ml-q08) | Unit 2 | 6M | **High** | Ramaiah CIE-1 2026 Q2.b (6M), SEE June/July 2026 Q4.b (6M) | Explain Concept Learning and the Find-S Algorithm. Consider a 4-a... |
| [9](#ml-q09) | Unit 2 | 8M | **High** | Ramaiah CIE-1 2026 Q3.b (6M), SEE June/July 2026 Q3.b (8M) | Explain the Candidate Elimination Algorithm in Concept Learning. ... |
| [10](#ml-q10) | Unit 2 | 7M | **High** | SEE June/July 2026 Q1.c (6M), SEE June/July 2026 Q2.b (7M), Ramaiah CIE-1 2026 Q3.a (6M) | Explain how Bias and Variance change with model complexity. A mod... |
| [11](#ml-q11) | Unit 3 | 8M | **High** | Ramaiah CIE-1 2026 Q1.c (3M), Faculty docx Problem 1, SEE May 2023 Q1 (8M) | The following data represents hours studied (X) and marks obtaine... |
| [12](#ml-q12) | Unit 3 | 8M | **High** | SEE May 2023 Q1 (10M), Faculty PPT Chapter 5.1 | Derive the closed-form formulas for slope (b1) and intercept (b0)... |
| [13](#ml-q13) | Unit 3 | 8M | **High** | SEE June/July 2026 Q5.a (8M), Faculty docx Problem 1 | Formulate the Multiple Linear Regression model in matrix notation... |
| [14](#ml-q14) | Unit 3 | 8M | **High** | Faculty docx Linear & ridge regression.docx, Faculty PPT Ch. 5.4, NPTEL Week 2 | Explain the need for Regularization in regression. Differentiate ... |
| [15](#ml-q15) | Unit 3 | 6M | **High** | Ramaiah CIE-1 2026 Q2.c (3M), Faculty docx Logistic Regression.docx, SEE May 2023 Q1 (6M) | Differentiate Logistic Regression and Linear Regression in machin... |
| [16](#ml-q16) | Unit 3 | 6M | **Medium** | Faculty docx Logistic Regression.docx, NPTEL Regression Week 3 Assignment | Explain the Sigmoid function, Odds Ratio, and Logit (Log-Odds) fo... |
| [17](#ml-q17) | Unit 3 | 6M | **Medium** | Faculty PPT Chapter 5.3, SEE July 2024 Q3 | What is Polynomial Regression? How is it implemented using linear... |
| [18](#ml-q18) | Unit 3 | 7M | **Medium** | Faculty PPT Chapter 5.2, NPTEL Week 1 | Explain Gradient Descent optimization for Linear Regression. Comp... |
| [19](#ml-q19) | Unit 3 | 7M | **Medium** | SEE May 2023 Q1 (7M), Faculty PPT Chapter 5.4 | Define and compare the following regression evaluation metrics: M... |
| [20](#ml-q20) | Unit 1 | 6M | **Medium** | Sridhar & Vijayalakshmi Ch. 2.4, Unit-1 QB (6M) | Explain the Five-Number Summary and Outlier Detection using the 1... |

---


# 🏛️ Unit 1: Introduction to Machine Learning & Understanding Data (Pipelines, Metrics & Stats)

---

### <a id="ml-q01"></a>Question 1 [ML-Q01]: Explain the difference between Supervised and Unsupervised Learning with suitable examples. Compare them with Reinforcement Learning.

- **Unit:** Unit 1 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** Ramaiah CIE-1 2026 Q1.a (6M), SEE June/July 2026 Q2.a (7M), SEE May 2023 Q1 (6M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 1 (pp. 12-18); Mitchell Ch. 1*

#### 💡 Model Answer & Technical Analysis:

#### Definitions:

**Supervised:** **Supervised Learning:** The algorithm is provided with a labeled dataset $\mathcal{D} = \{(\mathbf{x}_i, y_i)\}_{i=1}^N$, where each input vector $\mathbf{x}_i$ is paired with a known ground-truth target label $y_i$. The goal is to learn a mapping function $f: \mathcal{X} 	o \mathcal{Y}$ that generalizes accurately to unseen test instances.

**Unsupervised:** **Unsupervised Learning:** The algorithm is provided with unlabeled data $\mathcal{D} = \{\mathbf{x}_i\}_{i=1}^N$ without target annotations. The objective is to discover underlying patterns, intrinsic structures, clusters, or probability distributions.

**Reinforcement:** **Reinforcement Learning:** An autonomous agent interacts with an environment through trial-and-error actions $a_t$, observing state transitions $s_{t+1}$ and scalar reward signals $r_t$. The goal is to learn an optimal policy $\pi^*(s)$ that maximizes cumulative expected long-term discounted reward.

#### Comparison Table:

##### Headers:

- Attribute
- Supervised Learning
- Unsupervised Learning
- Reinforcement Learning

##### Rows:

- ['Training Data', 'Input data paired with explicit ground-truth labels $(\\mathbf{x}, y)$.', 'Input data only $\\mathbf{x}$; no labels or supervision.', 'No fixed dataset; dynamic state-action-reward interactions.']
- ['Core Tasks', 'Classification (discrete labels) & Regression (continuous values).', 'Clustering, Dimensionality Reduction, Density Estimation.', 'Sequential decision-making, Game playing, Robotics control.']
- ['Feedback Mechanism', 'Direct error signal $(y - \\hat{y})$ per training sample.', 'No external feedback; relies on internal similarity/variance.', 'Delayed scalar numerical rewards/penalties after action sequences.']
- ['Examples', 'Spam filtering, House price prediction, Medical diagnosis.', 'Customer segmentation (K-Means), PCA visualization.', 'Self-driving navigation, Chess/Go (AlphaGo), Drone control.']

              
                **Source:** Sridhar & Vijayalakshmi Ch. 1 (pp. 12-18); Mitchell Ch. 1

---

### <a id="ml-q02"></a>Question 2 [ML-Q02]: Describe the complete 7-step Machine Learning process pipeline with a neat diagram.

- **Unit:** Unit 1 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** SEE June/July 2026 Q1.a (6M), SEE July 2024 Q1 (6M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 1 (pp. 20-25)*

#### 💡 Model Answer & Technical Analysis:

The machine learning process is a disciplined engineering workflow transforming raw domain data into a reliable, deployed predictive model.

> 📊 **[Visual Architecture Diagram: Architecture Diagram]**  
> ** (Rendered in SVG format in `ML_EXAM_REVISION_KIT.html`)

#### Seven Steps:

- **1. Data Collection:** Gather raw data from diverse sources (databases, APIs, IoT sensors, web scraping).
- **2. Data Preparation & Cleaning:** Handle missing values, remove noise/outliers, normalize features, split data into Train (70%), Validation (15%), and Test (15%) subsets.
- **3. Model Selection:** Choose suitable candidate model families (e.g., Linear Regression, Logistic Regression, Random Forest) based on data size, type, and complexity.
- **4. Model Training:** Optimize model parameters $\mathbf{w}$ using training data by minimizing an objective loss function via Gradient Descent or closed-form OLS.
- **5. Model Evaluation:** Benchmark the model against unseen validation data using objective metrics (MSE, $R^2$, Accuracy, F1-Score, ROC-AUC).
- **6. Hyperparameter Tuning:** Optimize non-trainable hyperparameters (learning rate $\alpha$, regularization strength $\lambda$) using grid search or cross-validation.
- **7. Deployment & Monitoring:** Deploy model as a REST API or microservice; continuously monitor data drift, latency, and predictive performance in production.

              
                **Source:** Sridhar & Vijayalakshmi Ch. 1 (pp. 20-25)

---

### <a id="ml-q03"></a>Question 3 [ML-Q03]: A binary classifier produces the following confusion matrix: TP = 70, TN = 50, FP = 20, FN = 10. Compute Accuracy, Precision, Recall, F1-Score, Sensitivity, and Specificity. Discuss suitability for medical diagnosis.

- **Unit:** Unit 1 | **Marks:** 8 Marks | **Priority:** `High`
- **Exam Appearances:** Ramaiah CIE-1 2026 Q2.a (6M), SEE June/July 2026 Q1.b (8M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 1 (pp. 25-28)*

#### 💡 Model Answer & Technical Analysis:

#### Given:

TP = 70, TN = 50, FP = 20, FN = 10. Total instances $N = 70 + 50 + 20 + 10 = 150$.

#### Computations:

- **1. Accuracy:** Proportion of total correct predictions.
$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN} = \frac{70 + 50}{150} = \frac{120}{150} = \mathbf{0.8000 \; (80.00\%)}$$
- **2. Precision:** Proportion of predicted positives that are actually positive.
$$\text{Precision} = \frac{TP}{TP + FP} = \frac{70}{70 + 20} = \frac{70}{90} = \mathbf{0.7778 \; (77.78\%)}$$
- **3. Recall / Sensitivity:** Proportion of actual positives identified.
$$\text{Recall} = \frac{TP}{TP + FN} = \frac{70}{70 + 10} = \frac{70}{80} = \mathbf{0.8750 \; (87.50\%)}$$
- **4. Specificity (True Negative Rate):** Proportion of actual negatives correctly identified.
$$\text{Specificity} = \frac{TN}{TN + FP} = \frac{50}{50 + 20} = \frac{50}{70} = \mathbf{0.7143 \; (71.43\%)}$$
- **5. F1-Score:** Harmonic mean of Precision and Recall.
$$F_1 = \frac{2 \times \text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2 \times 0.7778 \times 0.8750}{0.7778 + 0.8750} = \frac{1.36115}{1.6528} = \mathbf{0.8235 \; (82.35\%)}$$

#### Medical Suitability Commentary:

**Critical Application Analysis:** In life-threatening medical diagnosis (e.g., malignant tumor detection), **False Negatives (FN = 10)** are disastrous because sick patients are sent home untreated. While Recall is respectable at 87.5%, an FN rate of 12.5% is unacceptable for clinical screening. The decision threshold must be adjusted to prioritize **near-100% Recall (Sensitivity)**, even at the cost of lower precision (more false alarms sent for follow-up biopsy).

              
                **Source:** Sridhar & Vijayalakshmi Ch. 1 (pp. 25-28)

---

### <a id="ml-q04"></a>Question 4 [ML-Q04]: Define Covariance and Pearson's Correlation Coefficient. The following data show hours studied (X) and marks obtained (Y) by four students: X = [2, 4, 6, 8], Y = [50, 60, 70, 80]. Calculate Covariance and Pearson's r with step-by-step verification.

- **Unit:** Unit 1 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** Shruti mam Docx Problem 1 & 3, Unit-1 QB (6M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 2.5 (pp. 58-64); 6_Correlation_and_Covariance_Problems_with_Solutions.docx*

#### 💡 Model Answer & Technical Analysis:

> 📊 **[Visual Architecture Diagram: Bivariate Correlation Patterns]**  
> *Three scatter plots showing positive correlation (r approx +1), negative correlation (r approx -1), and zero correlation (r approx 0).* (Rendered in SVG format in `ML_EXAM_REVISION_KIT.html`)

#### Definitions:

- **Sample Covariance:** Measures the directional joint variability of two random variables:
$$\operatorname{Cov}(X, Y) = \frac{\sum_{i=1}^n (X_i - \bar{X})(Y_i - \bar{Y})}{n - 1}$$
- **Pearson's Correlation Coefficient (r):** Scale-invariant measure of linear association normalized between $[-1, +1]$:
$$r = \frac{\operatorname{Cov}(X, Y)}{s_X s_Y} = \frac{\sum (X_i - \bar{X})(Y_i - \bar{Y})}{\sqrt{\sum (X_i - \bar{X})^2 \sum (Y_i - \bar{Y})^2}}$$

#### Given Data:

$n = 4$. $X = [2, 4, 6, 8]$, $Y = [50, 60, 70, 80]$.

#### Step By Step:

- 1. **Compute Means:**
$$\bar{X} = \frac{2+4+6+8}{4} = 5.0, \quad \bar{Y} = \frac{50+60+70+80}{4} = 65.0$$
- 2. **Deviations & Products:**
- $i=1$: $(2-5)=-3$, $(50-65)=-15$, product $= 45$, $(-3)^2 = 9$, $(-15)^2 = 225$
- $i=2$: $(4-5)=-1$, $(60-65)=-5$, product $= 5$, $(-1)^2 = 1$, $(-5)^2 = 25$
- $i=3$: $(6-5)=+1$, $(70-65)=+5$, product $= 5$, $(+1)^2 = 1$, $(+5)^2 = 25$
- $i=4$: $(8-5)=+3$, $(80-65)=+15$, product $= 45$, $(+3)^2 = 9$, $(+15)^2 = 225$
- 3. **Summations:**
$$\sum (X_i - \bar{X})(Y_i - \bar{Y}) = 45 + 5 + 5 + 45 = 100$$
$$\sum (X_i - \bar{X})^2 = 9 + 1 + 1 + 9 = 20, \quad \sum (Y_i - \bar{Y})^2 = 225 + 25 + 25 + 225 = 500$$
- 4. **Sample Covariance ($n-1 = 3$):**
$$\operatorname{Cov}(X, Y) = \frac{100}{3} = \mathbf{33.3333}$$
- 5. **Pearson's Correlation Coefficient:**
$$r = \frac{100}{\sqrt{20 \times 500}} = \frac{100}{\sqrt{10000}} = \frac{100}{100} = \mathbf{+1.0000}$$

#### Interpretation:

A perfect positive linear correlation ($r = +1.0$) exists: for every 1-hour increase in study time, marks increase by exactly 5.0 points.

              
                **Source:** Sridhar & Vijayalakshmi Ch. 2.5 (pp. 58-64); 6_Correlation_and_Covariance_Problems_with_Solutions.docx

---


# 🏛️ Unit 2: Similarity-Based Learning, Mitchell's Learning Framework, Concept Learning & Bias-Variance

---

### <a id="ml-q05"></a>Question 5 [ML-Q05]: Explain how dissimilarity is computed for Ordinal attributes. Given four objects with test results: Object 1 = Excellent, Object 2 = Fair, Object 3 = Good, Object 4 = Excellent. Rank order: Fair < Good < Excellent. Compute the normalized values and the pairwise dissimilarity matrix using step-by-step formulas.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** Ramaiah CIE-1 2026 Q1.b (6M), SEE June/July 2026 Q3.a (6M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 2.3 (pp. 45-48)*

#### 💡 Model Answer & Technical Analysis:

#### Formula Explanation:

- **Step 1: Replace with Rank:** For an ordinal attribute $f$ with $M_f$ ordered states, assign each state an integer rank $r_{if} \in \{1, 2, \dots, M_f\}$.
- **Step 2: Map to Normalized Interval $[0, 1]$:** Apply the formula:
$$z_{if} = \frac{r_{if} - 1}{M_f - 1}$$
- **Step 3: Compute Pairwise Dissimilarity:** For single attribute, dissimilarity is the absolute difference:
$$d(i, j) = |z_{if} - z_{jf}|$$

#### Step By Step Calculation:

- States: $M = 3$ (Fair = 1, Good = 2, Excellent = 3). Range $M - 1 = 2$.
- Normalized Scores $z_i$:
- Object 1 (Excellent): $r_1 = 3 \implies z_1 = (3-1)/2 = \mathbf{1.0}$
- Object 2 (Fair): $r_2 = 1 \implies z_2 = (1-1)/2 = \mathbf{0.0}$
- Object 3 (Good): $r_3 = 2 \implies z_3 = (2-1)/2 = \mathbf{0.5}$
- Object 4 (Excellent): $r_4 = 3 \implies z_4 = (3-1)/2 = \mathbf{1.0}$
- Pairwise Dissimilarities $d(i, j) = |z_i - z_j|$:
- $d(1, 1) = 0.0$
- $d(2, 1) = |0.0 - 1.0| = 1.0$
- $d(3, 1) = |0.5 - 1.0| = 0.5, \quad d(3, 2) = |0.5 - 0.0| = 0.5$
- $d(4, 1) = |1.0 - 1.0| = 0.0, \quad d(4, 2) = |1.0 - 0.0| = 1.0, \quad d(4, 3) = |1.0 - 0.5| = 0.5$

#### Dissimilarity Matrix:

Pairwise Dissimilarity Matrix $\mathbf{D}$:
$$\mathbf{D} = \begin{bmatrix} 0 & & & \\ 1.0 & 0 & & \\ 0.5 & 0.5 & 0 & \\ 0.0 & 1.0 & 0.5 & 0 \end{bmatrix}$$

              
                **Source:** Sridhar & Vijayalakshmi Ch. 2.3 (pp. 45-48)

---

### <a id="ml-q06"></a>Question 6 [ML-Q06]: Using the covariance matrix $C = \begin{bmatrix} 4 & 2 \\ 2 & 4 \end{bmatrix}$, apply Principal Component Analysis (PCA): 1. Find the Eigenvalues, 2. Find the normalized Eigenvectors, 3. Identify the First Principal Component (PC1) and calculate the proportion of total variance it explains.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** Ramaiah CIE-2 2026 Q2.c (6M), SEE June/July 2026 Q9.a (7M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 2.8 (pp. 72-78)*

#### 💡 Model Answer & Technical Analysis:

#### Given:

Covariance matrix $\mathbf{C} = \begin{bmatrix} 4 & 2 \\ 2 & 4 \end{bmatrix}$.

#### Step 1 Eigenvalues:

- Solve characteristic equation $\det(\mathbf{C} - \lambda \mathbf{I}) = 0$:
- $$\det\begin{pmatrix} 4-\lambda & 2 \\ 2 & 4-\lambda \end{pmatrix} = (4 - \lambda)^2 - (2)(2) = 0$$
- $$\lambda^2 - 8\lambda + 16 - 4 = 0 \implies \lambda^2 - 8\lambda + 12 = 0$$
- $$(\lambda - 6)(\lambda - 2) = 0 \implies \mathbf{\lambda_1 = 6, \quad \lambda_2 = 2}$$

#### Step 2 Eigenvectors:

- **For $\lambda_1 = 6$:** $(\mathbf{C} - 6\mathbf{I})\mathbf{v}_1 = \mathbf{0}$:
$$\begin{bmatrix} -2 & 2 \\ 2 & -2 \end{bmatrix} \begin{bmatrix} v_{11} \\ v_{12} \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies -2v_{11} + 2v_{12} = 0 \implies v_{11} = v_{12}$$
Unnormalized: $\mathbf{v}_1 = [1, 1]^T$. Length $= \sqrt{1^2 + 1^2} = \sqrt{2}$.
Normalized: $\mathbf{u}_1 = \begin{bmatrix} 1/\sqrt{2} \\ 1/\sqrt{2} \end{bmatrix} \approx \begin{bmatrix} 0.7071 \\ 0.7071 \end{bmatrix}$.
- **For $\lambda_2 = 2$:** $(\mathbf{C} - 2\mathbf{I})\mathbf{v}_2 = \mathbf{0}$:
$$\begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} \begin{bmatrix} v_{21} \\ v_{22} \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies 2v_{21} + 2v_{22} = 0 \implies v_{21} = -v_{22}$$
Normalized: $\mathbf{u}_2 = \begin{bmatrix} -1/\sqrt{2} \\ 1/\sqrt{2} \end{bmatrix} \approx \begin{bmatrix} -0.7071 \\ 0.7071 \end{bmatrix}$.

#### Step 3 Pc1 And Variance:

- The largest eigenvalue is $\lambda_1 = 6$, so the **First Principal Component (PC1)** corresponds to eigenvector $\mathbf{u}_1 = [0.7071, 0.7071]^T$.
- Total Variance $= \lambda_1 + \lambda_2 = 6 + 2 = 8$.
- Proportion of Variance Explained by PC1:
$$\text{Explained Ratio} = \frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{6}{8} = \mathbf{0.7500 \; (75.00\%)}$$

              
                **Source:** Sridhar & Vijayalakshmi Ch. 2.8 (pp. 72-78)

---

### <a id="ml-q07"></a>Question 7 [ML-Q07]: Describe the five-step methodology for designing a learning system from Tom Mitchell. Illustrate each step using the Checkers Learning Problem.

- **Unit:** Unit 2 | **Marks:** 10 Marks | **Priority:** `High`
- **Exam Appearances:** Unit-1 QB Q2.a & Q2.b (10M), SEE May 2023 Q2 (10M)
- **Textbook Citation:** *Tom Mitchell, Machine Learning Ch. 1.2 (pp. 2-12)*

#### 💡 Model Answer & Technical Analysis:

> 📊 **[Visual Architecture Diagram: Mitchell's Learning System Architecture]**  
> *Checkers learning system feedback loop: Experiment Generator, Performance System, Critic, and Generalizer.* (Rendered in SVG format in `ML_EXAM_REVISION_KIT.html`)

#### Mitchell Definition:

A computer program is said to learn from **Experience E** with respect to some class of **Tasks T** and **Performance measure P**, if its performance at tasks in T, as measured by P, improves with experience E.

#### Five Steps:

- **1. Choosing the Training Experience:** Select source and feedback type (Direct vs Indirect; Teacher-guided vs Self-play games). In Checkers: Self-play games provide indirect feedback (win/loss signal only at game end).
- **2. Choosing the Target Function:** Formalize what knowledge to learn. In Checkers: Function $V: B \to \mathbb{R}$ mapping any board state $b \in B$ to a real evaluation score (+100 for win, -100 for loss, intermediate values for board advantage).
- **3. Choosing a Representation for Target Function:** Select mathematical hypothesis representation. In Checkers: Linear combination of board features: $\hat{V}(b) = w_0 + w_1 x_1 + w_2 x_2 + w_3 x_3 + w_4 x_4 + w_5 x_5 + w_6 x_6$, where $x_1$ = black pieces, $x_2$ = red pieces, $x_3$ = black kings, etc.
- **4. Choosing a Function Approximation Algorithm:** Select learning rule to adjust weights $w_i$. In Checkers: LMS (Least Mean Squares) weight update rule: $w_i \leftarrow w_i + \eta (V_{\text{train}}(b) - \hat{V}(b)) x_i$.
- **5. Final System Architecture:** Compose four core operational modules: Complete System = Performance System (plays game) + Critic (generates training pairs) + Generalizer (computes LMS updates) + Experiment Generator (proposes novel exploratory moves).

              
                **Source:** Tom Mitchell, Machine Learning Ch. 1.2 (pp. 2-12)

---

### <a id="ml-q08"></a>Question 8 [ML-Q08]: Explain Concept Learning and the Find-S Algorithm. Consider a 4-attribute dataset for Buys_Computer (Age, Income, Student, Credit_Rating). Initialize the most specific hypothesis and trace Find-S step by step across positive examples to derive the final hypothesis.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** Ramaiah CIE-1 2026 Q2.b (6M), SEE June/July 2026 Q4.b (6M)
- **Textbook Citation:** *Tom Mitchell Ch. 2.3 & 2.4 (pp. 22-29)*

#### 💡 Model Answer & Technical Analysis:

#### Concept Learning Def:

**Concept Learning** is acquiring the definition of a general category given a sample of positive and negative training examples of the category. It is equivalent to searching through a predefined hypothesis space $H$ for a hypothesis consistent with training examples.

#### Find S Rules:

- 1. Initialize hypothesis $h$ to the most specific hypothesis in $H$: $h = \langle \emptyset, \emptyset, \dots, \emptyset \rangle$.
- 2. For each positive training instance $x$:
-     For each attribute constraint $a_i$ in $h$:
-         If $a_i$ is satisfied by $x$, do nothing.
-         Else, replace $a_i$ in $h$ by the next more general constraint that is satisfied by $x$ (e.g. replace specific value with '?' wildcard).
- 3. Negative training instances are completely ignored by Find-S.
- 4. Output final hypothesis $h$.

#### Step By Step Trace:

- **Initialization:** $h_0 = \langle \emptyset, \emptyset, \emptyset, \emptyset \rangle$
- **Instance 1:** $\langle \text{Youth, High, No, Fair} \rangle \to \text{No}$ (Negative $\implies$ IGNORE):
$h_1 = \langle \emptyset, \emptyset, \emptyset, \emptyset \rangle$
- **Instance 2:** $\langle \text{Senior, Low, Yes, Fair} \rangle \to \text{Yes}$ (Positive! First update):
$h_2 = \langle \text{Senior, Low, Yes, Fair} \rangle$
- **Instance 3:** $\langle \text{Middle, Low, Yes, Excellent} \rangle \to \text{Yes}$ (Positive!):
- Age: Senior vs Middle $\to$ generalized to '?'
- Income: Low vs Low $\to$ remains 'Low'
- Student: Yes vs Yes $\to$ remains 'Yes'
- Credit: Fair vs Excellent $\to$ generalized to '?'
$h_3 = \langle ?, \text{Low, Yes}, ? \rangle$
- **Instance 4:** $\langle \text{Senior, Medium, Yes, Fair} \rangle \to \text{Yes}$ (Positive!):
- Income: Low vs Medium $\to$ generalized to '?'
$h_4 = \langle ?, ?, \text{Yes}, ? \rangle$

#### Final Hypothesis:

**Final Learned Hypothesis:** $h = \langle ?, ?, \mathbf{Yes}, ? \rangle$.
**Interpretation:** The learned concept is: 'If Student = Yes, then Buys_Computer = Yes, regardless of Age, Income, or Credit Rating'.

              
                **Source:** Tom Mitchell Ch. 2.3 & 2.4 (pp. 22-29)

---

### <a id="ml-q09"></a>Question 9 [ML-Q09]: Explain the Candidate Elimination Algorithm in Concept Learning. Describe how the Specific boundary (S) and General boundary (G) are updated for positive and negative examples.

- **Unit:** Unit 2 | **Marks:** 8 Marks | **Priority:** `High`
- **Exam Appearances:** Ramaiah CIE-1 2026 Q3.b (6M), SEE June/July 2026 Q3.b (8M)
- **Textbook Citation:** *Tom Mitchell Ch. 2.5 (pp. 29-37)*

#### 💡 Model Answer & Technical Analysis:

The **Candidate-Elimination Algorithm** computes the entire Version Space (set of all hypotheses consistent with training examples) by maintaining two compact boundary sets: the **Specific boundary ($S$)** and the **General boundary ($G$)**.

#### Boundary Definitions:

- **Specific Boundary $S$:** Set of minimally general (most specific) hypotheses consistent with all observed instances. Initialized to $S_0 = \{\langle \emptyset, \emptyset, \dots \rangle\}$.
- **General Boundary $G$:** Set of maximally general hypotheses consistent with all observed instances. Initialized to $G_0 = \{\langle ?, ?, \dots \rangle\}$.

#### Update Rules:

- **For a POSITIVE training example $d = (x, +)$:**
1. Remove any hypothesis from $G$ that is not consistent with $d$.
2. For each hypothesis $s \in S$ not consistent with $d$: remove $s$ and add all minimal generalizations $h$ of $s$ such that $h$ is consistent with $d$ and some member of $G$ is more general than $h$.
3. Remove from $S$ any hypothesis that is more general than another hypothesis in $S$.
- **For a NEGATIVE training example $d = (x, -)$:**
1. Remove any hypothesis from $S$ that is consistent with $d$.
2. For each hypothesis $g \in G$ that is consistent with $d$: remove $g$ and add all minimal specializations $h$ of $g$ such that $h$ is not consistent with $d$ and some member of $S$ is more specific than $h$.
3. Remove from $G$ any hypothesis that is more specific than another hypothesis in $G$.

#### Stopping Condition:

When the algorithm converges ($S = G = \{c\}$), the target concept $c$ is uniquely learned. If $S$ and $G$ become empty, the training data is noisy or inconsistent with hypothesis space $H$.

              
                **Source:** Tom Mitchell Ch. 2.5 (pp. 29-37)

---

### <a id="ml-q10"></a>Question 10 [ML-Q10]: Explain how Bias and Variance change with model complexity. A model achieves Training Accuracy = 98% and Validation Accuracy = 72%. Diagnose whether this is overfitting or underfitting, suggest two methods to improve it, and explain the roles of train, val, and test datasets.

- **Unit:** Unit 2 | **Marks:** 7 Marks | **Priority:** `High`
- **Exam Appearances:** SEE June/July 2026 Q1.c (6M), SEE June/July 2026 Q2.b (7M), Ramaiah CIE-1 2026 Q3.a (6M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 3.5; Mitchell Ch. 2*

#### 💡 Model Answer & Technical Analysis:

> 📊 **[Visual Architecture Diagram: Bias-Variance Tradeoff and Model Complexity]**  
> *Plot of Error vs Model Complexity illustrating High Bias (Underfitting), Optimal Capacity, and High Variance (Overfitting).* (Rendered in SVG format in `ML_EXAM_REVISION_KIT.html`)

**Diagnosis: OVERFITTING (High Variance).**
A large performance discrepancy between near-perfect Training Accuracy (98%) and degraded Validation Accuracy (72%) is the classic hallmark of overfitting. The model has memorized idiosyncrasies and random noise in the training set instead of learning true underlying relationships.
#### Two Remedies:

- **1. Regularization (L2 Ridge / L1 Lasso / Dropout):** Penalize large parameter weights $\lambda \sum w_j^2$, shrinking model complexity and smoothing decision boundaries.

- **2. Early Stopping & Pruning / Feature Reduction:** Stop training before over-optimization, use PCA/Lasso to prune redundant input features, or gather additional diverse training samples.

#### Dataset Roles:

- **Training Set (70%):** Used by the optimization algorithm to update model weights/coefficients directly.

- **Validation Set (15%):** Used during development to tune hyperparameters (learning rate, polynomial degree, regularization strength $\lambda$) and detect overfitting.

- **Test Set (15%):** Completely held-out pristine set used once at the very end to obtain an unbiased estimate of real-world generalization performance.

#### Bias Variance Definitions:

- **Bias (Underfitting Error):** Error introduced by approximating a complex real-world problem with an overly simplistic model (e.g. fitting linear line to quadratic data). High bias models fail to learn underlying structure.
- **Variance (Overfitting Error):** Sensitivity of model predictions to fluctuations/noise in training set. High variance models memorize training data and fail to generalize to unseen test instances.
- **Total Error:** $\text{Expected Error} = \text{Bias}^2 + \text{Variance} + \sigma^2_{\text{irreducible}}$.

              
                **Source:** Sridhar & Vijayalakshmi Ch. 3.5; Mitchell Ch. 2

---


# 🏛️ Unit 3: Regression Analysis (Simple, Multiple, Polynomial, Ridge, Lasso, Logistic & Metrics)

---

### <a id="ml-q11"></a>Question 11 [ML-Q11]: The following data represents hours studied (X) and marks obtained (Y) by five students: X = [2, 4, 6, 8, 10], Y = [50, 60, 65, 80, 85]. i. Compute slope (b) and intercept (a) using Ordinary Least Squares (OLS). ii. Write the regression equation. iii. Predict marks for X = 7 hours. iv. Compute the Coefficient of Determination (R^2).

- **Unit:** Unit 3 | **Marks:** 8 Marks | **Priority:** `High`
- **Exam Appearances:** Ramaiah CIE-1 2026 Q1.c (3M), Faculty docx Problem 1, SEE May 2023 Q1 (8M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.1 & 5.2 (pp. 142-148); Linear_Regression and multiple linear regression_problems.docx*

#### 💡 Model Answer & Technical Analysis:

#### Given Data:

Five data points ($n=5$):
$X = [2, 4, 6, 8, 10]$, $Y = [50, 60, 65, 80, 85]$.

#### Step 1 Summations:

- $\sum X = 2 + 4 + 6 + 8 + 10 = 30 \implies \bar{X} = 30 / 5 = 6.0$
- $\sum Y = 50 + 60 + 65 + 80 + 85 = 340 \implies \bar{Y} = 340 / 5 = 68.0$
- $\sum X^2 = 2^2 + 4^2 + 6^2 + 8^2 + 10^2 = 4 + 16 + 36 + 64 + 100 = 220$
- $\sum XY = (2)(50) + (4)(60) + (6)(65) + (8)(80) + (10)(85) = 100 + 240 + 390 + 640 + 850 = 2220$

#### Step 2 Slope And Intercept:

- **Slope ($b_1$ or $b$):**
$$b = \frac{n \sum XY - (\sum X)(\sum Y)}{n \sum X^2 - (\sum X)^2} = \frac{5(2220) - (30)(340)}{5(220) - (30)^2} = \frac{11100 - 10200}{1100 - 900} = \frac{900}{200} = \mathbf{4.5000}$$
- **Intercept ($b_0$ or $a$):**
$$a = \bar{Y} - b\bar{X} = 68.0 - (4.5000)(6.0) = 68.0 - 27.0 = \mathbf{41.0000}$$

#### Step 3 Equation And Prediction:

- **Regression Equation:**
$$\hat{Y} = 41.0 + 4.5 X$$
- **Prediction for $X = 7$ hours:**
$$\hat{Y}(7) = 41.0 + 4.5(7) = 41.0 + 31.5 = \mathbf{72.50 \text{ marks}}$$

#### Step 4 R2 Score:

- Fitted values $\hat{Y}$: $[50.0, 59.0, 68.0, 77.0, 86.0]$
- Residuals $Y - \hat{Y}$: $[0.0, +1.0, -3.0, +3.0, -1.0]$
- $SSE = 0^2 + 1^2 + (-3)^2 + 3^2 + (-1)^2 = 0 + 1 + 9 + 9 + 1 = 20.0$
- $SST = \sum (Y_i - \bar{Y})^2 = (50-68)^2 + (60-68)^2 + (65-68)^2 + (80-68)^2 + (85-68)^2 = 324 + 64 + 9 + 144 + 289 = 830.0$
- $$R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{20}{830} = 1 - 0.0241 = \mathbf{0.9759 \; (97.59\%)}$$

#### Interpretation:

97.59% of total variance in exam marks is directly explained by study hours under this linear model.

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.1 & 5.2 (pp. 142-148); Linear_Regression and multiple linear regression_problems.docx

---

### <a id="ml-q12"></a>Question 12 [ML-Q12]: Derive the closed-form formulas for slope (b1) and intercept (b0) in Simple Linear Regression using Ordinary Least Squares (OLS) calculus minimization.

- **Unit:** Unit 3 | **Marks:** 8 Marks | **Priority:** `High`
- **Exam Appearances:** SEE May 2023 Q1 (10M), Faculty PPT Chapter 5.1
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.2 (pp. 144-147)*

#### 💡 Model Answer & Technical Analysis:

> 📊 **[Visual Architecture Diagram: Architecture Diagram]**  
> ** (Rendered in SVG format in `ML_EXAM_REVISION_KIT.html`)

#### Model Equation:

Simple linear regression model: $y_i = \beta_0 + \beta_1 x_i + \epsilon_i$. Fitted value $\hat{y}_i = \beta_0 + \beta_1 x_i$.

#### Objective:

Minimize the Sum of Squared Residuals (Residual Sum of Squares, RSS / SSE):
$$S(\beta_0, \beta_1) = \sum_{i=1}^n (y_i - \hat{y}_i)^2 = \sum_{i=1}^n (y_i - \beta_0 - \beta_1 x_i)^2$$

#### Derivation Beta0:

- Differentiate $S$ partially with respect to $\beta_0$ and set to zero:
$$\frac{\partial S}{\partial \beta_0} = -2 \sum_{i=1}^n (y_i - \beta_0 - \beta_1 x_i) = 0$$
- $$\sum y_i - n \beta_0 - \beta_1 \sum x_i = 0 \implies n \beta_0 = \sum y_i - \beta_1 \sum x_i$$
- Divide by $n$:
$$\mathbf{\beta_0 = \bar{y} - \beta_1 \bar{x}}$$

#### Derivation Beta1:

- Differentiate $S$ partially with respect to $\beta_1$ and set to zero:
$$\frac{\partial S}{\partial \beta_1} = -2 \sum_{i=1}^n x_i (y_i - \beta_0 - \beta_1 x_i) = 0$$
- $$\sum x_i y_i - \beta_0 \sum x_i - \beta_1 \sum x_i^2 = 0$$
- Substitute $\beta_0 = \bar{y} - \beta_1 \bar{x}$:
$$\sum x_i y_i - (\bar{y} - \beta_1 \bar{x}) \sum x_i - \beta_1 \sum x_i^2 = 0$$
- $$\sum x_i y_i - \bar{y} \sum x_i = \beta_1 \left( \sum x_i^2 - \bar{x} \sum x_i \right)$$
- Since $\sum x_i = n\bar{x}$ and $\sum x_i y_i - n\bar{x}\bar{y} = \sum (x_i - \bar{x})(y_i - \bar{y})$ and $\sum x_i^2 - n\bar{x}^2 = \sum (x_i - \bar{x})^2$:
$$\mathbf{\beta_1 = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^n (x_i - \bar{x})^2} = \frac{n \sum x_i y_i - (\sum x_i)(\sum y_i)}{n \sum x_i^2 - (\sum x_i)^2}}$$

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.2 (pp. 144-147)

---

### <a id="ml-q13"></a>Question 13 [ML-Q13]: Formulate the Multiple Linear Regression model in matrix notation. State the closed-form Normal Equations solution. How are partial regression coefficients interpreted?

- **Unit:** Unit 3 | **Marks:** 8 Marks | **Priority:** `High`
- **Exam Appearances:** SEE June/July 2026 Q5.a (8M), Faculty docx Problem 1
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.3 (pp. 149-153)*

#### 💡 Model Answer & Technical Analysis:

#### Matrix Formulation:

- For $n$ observations and $p$ predictor variables:
$$y_i = \beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \dots + \beta_p x_{ip} + \epsilon_i$$
- In compact matrix notation:
$$\mathbf{Y} = \mathbf{X} \boldsymbol{\beta} + \boldsymbol{\epsilon}$$
- where $\mathbf{Y} \in \mathbb{R}^{n \times 1}$, $\mathbf{X} \in \mathbb{R}^{n \times (p+1)}$ (with leading column of ones for intercept), $\boldsymbol{\beta} \in \mathbb{R}^{(p+1) \times 1}$, and error $\boldsymbol{\epsilon} \in \mathbb{R}^{n \times 1}$.

#### Normal Equations:

- To minimize residual sum of squares $S(\boldsymbol{\beta}) = (\mathbf{Y} - \mathbf{X}\boldsymbol{\beta})^T (\mathbf{Y} - \mathbf{X}\boldsymbol{\beta})$:
- $$\nabla_{\boldsymbol{\beta}} S = -2 \mathbf{X}^T (\mathbf{Y} - \mathbf{X}\boldsymbol{\beta}) = \mathbf{0} \implies \mathbf{X}^T \mathbf{X} \boldsymbol{\beta} = \mathbf{X}^T \mathbf{Y}$$
- Provided $(\mathbf{X}^T \mathbf{X})$ is non-singular (no exact multicollinearity):
$$\mathbf{\boldsymbol{\beta} = (\mathbf{X}^T \mathbf{X})^{-1} \mathbf{X}^T \mathbf{Y}}$$

#### Partial Slope Interpretation:

Each coefficient $\beta_j$ represents the expected change in response variable $Y$ for a one-unit increase in predictor $X_j$, **holding all other predictor variables constant** ('ceteris paribus').

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.3 (pp. 149-153)

---

### <a id="ml-q14"></a>Question 14 [ML-Q14]: Explain the need for Regularization in regression. Differentiate between Ridge Regression (L2) and Lasso Regression (L1) with their loss functions, mathematical solutions, and feature selection properties.

- **Unit:** Unit 3 | **Marks:** 8 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty docx Linear & ridge regression.docx, Faculty PPT Ch. 5.4, NPTEL Week 2
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.4; Linear & ridge regression....docx*

#### 💡 Model Answer & Technical Analysis:

#### Need For Regularization:

When predictors are highly correlated (multicollinearity) or the number of features $p$ is large relative to sample size $n$, OLS regression coefficients exhibit explosive variance, leading to extreme overfitting. Regularization introduces an explicit penalty on coefficient magnitude to shrink weights and enforce generalization.

#### Ridge Regression:

- **Loss Function (L2 Penalty):**
$$J_{\text{Ridge}}(\boldsymbol{\beta}) = \frac{1}{2n} \|\mathbf{Y} - \mathbf{X}\boldsymbol{\beta}\|^2_2 + \lambda \sum_{j=1}^p \beta_j^2$$
- **Closed-Form Solution:**
$$\mathbf{\boldsymbol{\beta}_{\text{Ridge}} = (\mathbf{X}^T \mathbf{X} + \lambda \mathbf{I})^{-1} \mathbf{X}^T \mathbf{Y}}$$
- Adds $\lambda > 0$ along the diagonal, guaranteeing invertibility even when $\mathbf{X}^T\mathbf{X}$ is ill-conditioned.
- **Coefficient Behavior:** As $\lambda \to \infty$, coefficients shrink smoothly toward zero, but *never reach exactly zero*. Does not perform feature selection.

#### Lasso Regression:

- **Loss Function (L1 Penalty):**
$$J_{\text{Lasso}}(\boldsymbol{\beta}) = \frac{1}{2n} \|\mathbf{Y} - \mathbf{X}\boldsymbol{\beta}\|^2_2 + \lambda \sum_{j=1}^p |\beta_j|$$
- **Sparsity Property:** The sharp corners of the L1 diamond constraint boundary cause contours of the MSE loss ellipse to hit axes directly, forcing irrelevant feature coefficients to become **identically zero** ($w_j = 0$).
- **Feature Selection:** Automatically performs embedded subset selection, producing compact, interpretable models.

#### Elastic Net:

Combines both penalties: $\lambda_1 \|\boldsymbol{\beta}\|_1 + \lambda_2 \|\boldsymbol{\beta}\|_2^2$, handling correlated feature groups while maintaining sparsity.

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.4; Linear & ridge regression....docx

---

### <a id="ml-q15"></a>Question 15 [ML-Q15]: Differentiate Logistic Regression and Linear Regression in machine learning. Why is Linear Regression unsuitable for classification problems?

- **Unit:** Unit 3 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** Ramaiah CIE-1 2026 Q2.c (3M), Faculty docx Logistic Regression.docx, SEE May 2023 Q1 (6M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.5 (pp. 160-165); Logistic Regression and multinomial logistic regression.docx*

#### 💡 Model Answer & Technical Analysis:

#### Why Linear Fails Classification:

- **1. Unbounded Output:** Linear regression produces predictions in $(-\infty, +\infty)$, violating the mathematical constraint that probabilities must lie strictly in $[0, 1]$.
- **2. Sensitivity to Extreme Outliers:** An extreme positive point far to the right pulls the OLS regression slope down, inadvertently shifting the decision boundary and causing false negatives.
- **3. Non-Normal, Heteroscedastic Errors:** Binary classification residuals violate Gauss-Markov assumptions (residuals can only be $1 - \hat{y}$ or $-\hat{y}$, having variance that depends on $\hat{y}$).

#### Comparison Table:

##### Headers:

- Feature
- Linear Regression
- Logistic Regression

##### Rows:

- ['Target Variable Type', 'Continuous numerical variable $y \\in \\mathbb{R}$.', 'Discrete categorical variable $y \\in \\{0, 1\\}$.']
- ['Hypothesis Function', 'Linear: $\\hat{y} = \\mathbf{w}^T \\mathbf{x} + b$', 'Sigmoid activation: $P(y=1|\\mathbf{x}) = \\frac{1}{1 + e^{-(\\mathbf{w}^T\\mathbf{x}+b)}}$']
- ['Output Range', 'Real line $(-\\infty, +\\infty)$', 'Probability strictly in $(0, 1)$']
- ['Cost Function', 'Mean Squared Error (convex for linear): $\\frac{1}{2n}\\sum(y-\\hat{y})^2$', 'Binary Cross-Entropy / Log-Loss: $-\\frac{1}{n}\\sum[y\\ln\\hat{y} + (1-y)\\ln(1-\\hat{y})]$']
- ['Decision Boundary', 'N/A (regression line/plane)', 'Hyperplane at $P(y=1|\\mathbf{x}) = 0.5 \\iff \\mathbf{w}^T\\mathbf{x}+b = 0$']

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.5 (pp. 160-165); Logistic Regression and multinomial logistic regression.docx

---

### <a id="ml-q16"></a>Question 16 [ML-Q16]: Explain the Sigmoid function, Odds Ratio, and Logit (Log-Odds) formulation in Logistic Regression. A logistic model produces linear score z = 1.386 for an input. Calculate: i. The odds, ii. The predicted probability P(Y=1), iii. Final classification with threshold 0.5.

- **Unit:** Unit 3 | **Marks:** 6 Marks | **Priority:** `Medium`
- **Exam Appearances:** Faculty docx Logistic Regression.docx, NPTEL Regression Week 3 Assignment
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.5; Logistic Regression and multinomial logistic regression.docx*

#### 💡 Model Answer & Technical Analysis:

> 📊 **[Visual Architecture Diagram: Sigmoid Function]**  
> *S-shaped curve squashing inputs from minus infinity to plus infinity into the range zero to one, with threshold 0.5.* (Rendered in SVG format in `ML_EXAM_REVISION_KIT.html`)

#### Steps:

- **i. Calculate Odds:**
$$\text{Odds} = e^{1.386} \approx 3.9988 \approx \mathbf{4.0}$$

- **ii. Calculate Predicted Probability $P(Y=1)$:**
$$P(Y=1) = \frac{1}{1 + e^{-1.386}} = \frac{1}{1 + 0.25007} = \frac{1}{1.25007} = \mathbf{0.79995 \approx 0.80 \; (80.0\%)}$$

- **iii. Classification Decision:**
Since $P(Y=1) = 0.80 > 0.50$ (decision threshold), the instance is classified into **Class 1**.

#### Mathematical Foundations:

- **Sigmoid Activation Function:**
$$\sigma(z) = \frac{1}{1 + e^{-z}} = \frac{e^z}{1 + e^z}$$
Maps any input $z \in (-\infty, +\infty)$ to probability $p \in (0, 1)$. Derivative: $\sigma'(z) = \sigma(z)(1 - \sigma(z))$.
- **Odds Ratio:** Ratio of probability of success to probability of failure:
$$\text{Odds} = \frac{p}{1 - p} = \frac{\sigma(z)}{1 - \sigma(z)} = e^z$$
- **Logit (Log-Odds) Function:** Natural logarithm of odds:
$$\text{Logit}(p) = \ln\left(\frac{p}{1 - p}\right) = \ln(e^z) = z = \mathbf{w}^T \mathbf{x} + b$$
Demonstrates that Logistic Regression is a generalized linear model where the *log-odds* are linearly related to predictors.

#### Given Calculation:

Given linear score $z = 1.386$ (note: $\ln 4 \approx 1.38629$):

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.5; Logistic Regression and multinomial logistic regression.docx

---

### <a id="ml-q17"></a>Question 17 [ML-Q17]: What is Polynomial Regression? How is it implemented using linear regression techniques? Discuss the risks associated with selecting very high polynomial degrees.

- **Unit:** Unit 3 | **Marks:** 6 Marks | **Priority:** `Medium`
- **Exam Appearances:** Faculty PPT Chapter 5.3, SEE July 2024 Q3
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.3 (pp. 154-158)*

#### 💡 Model Answer & Technical Analysis:

**Polynomial Regression** is a form of regression analysis in which the relationship between the independent variable $x$ and dependent variable $y$ is modeled as an $d$-th degree polynomial:
$$y = \beta_0 + \beta_1 x + \beta_2 x^2 + \beta_3 x^3 + \dots + \beta_d x^d + \epsilon$$

#### Implementation As Linear Model:

- Although the relationship between $y$ and $x$ is non-linear, the model is strictly **linear in its parameters $\boldsymbol{\beta}$**.
- It is solved directly by defining transformed feature vectors: $z_1 = x, z_2 = x^2, \dots, z_d = x^d$.
- The transformed design matrix $\mathbf{X}_{\text{poly}}$ is fed directly into the standard OLS Normal Equation: $\boldsymbol{\beta} = (\mathbf{X}_{\text{poly}}^T \mathbf{X}_{\text{poly}})^{-1} \mathbf{X}_{\text{poly}}^T \mathbf{Y}$.

#### High Degree Risks:

- **1. Severe Overfitting (Runge's Phenomenon):** High-degree polynomials oscillate wildly near the boundaries of the data interval, achieving near-zero training error but catastrophic test error.
- **2. Extreme Multicollinearity:** As powers $x^k$ increase, columns of $\mathbf{X}_{\text{poly}}$ become nearly collinear, causing $(\mathbf{X}^T\mathbf{X})$ to become ill-conditioned and numerical solutions to become unstable.
- **Remedy:** Use Cross-Validation to select degree $d$ (typically $d \le 3$) and apply Ridge regularization.

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.3 (pp. 154-158)

---

### <a id="ml-q18"></a>Question 18 [ML-Q18]: Explain Gradient Descent optimization for Linear Regression. Compare Batch Gradient Descent, Stochastic Gradient Descent (SGD), and Mini-Batch Gradient Descent.

- **Unit:** Unit 3 | **Marks:** 7 Marks | **Priority:** `Medium`
- **Exam Appearances:** Faculty PPT Chapter 5.2, NPTEL Week 1
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.2 (pp. 147-151)*

#### 💡 Model Answer & Technical Analysis:

#### Gradient Descent Overview:

Gradient Descent is a first-order iterative optimization algorithm to find the parameter vector $\mathbf{w}$ that minimizes cost function $J(\mathbf{w})$. Parameters are updated opposite to the gradient:
$$\mathbf{w} \leftarrow \mathbf{w} - \alpha \nabla_{\mathbf{w}} J(\mathbf{w})$$
where $\alpha$ is the learning rate hyperparameter.

#### Mse Gradient Computation:

For MSE cost $J(\mathbf{w}) = \frac{1}{2n}\sum_{i=1}^n (\mathbf{w}^T \mathbf{x}_i - y_i)^2$, the partial derivative is:
$$\frac{\partial J}{\partial w_j} = \frac{1}{n} \sum_{i=1}^n (\mathbf{w}^T \mathbf{x}_i - y_i) x_{ij}$$

#### Comparison Table:

##### Headers:

- Algorithm
- Samples Per Update
- Convergence Behavior
- Computational Efficiency

##### Rows:

- ['Batch Gradient Descent', 'Entire training set ($n$ samples).', 'Smooth, monotonic descent to global minimum.', 'Very slow on large datasets ($O(n \\cdot d)$ per step).']
- ['Stochastic GD (SGD)', '1 single random sample.', 'Noisy, erratic path; can jump out of shallow local minima.', 'Fastest per step ($O(d)$); poor vectorization efficiency.']
- ['Mini-Batch GD', 'Small batch $B$ (e.g. 32, 64, 128).', 'Balanced stability and stochastic exploration.', 'Optimal: leverages GPU hardware vectorization; gold standard in modern ML.']

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.2 (pp. 147-151)

---

### <a id="ml-q19"></a>Question 19 [ML-Q19]: Define and compare the following regression evaluation metrics: Mean Squared Error (MSE), Root Mean Squared Error (RMSE), Mean Absolute Error (MAE), and Coefficient of Determination (R^2). Why is Adjusted R^2 preferred in multiple regression?

- **Unit:** Unit 3 | **Marks:** 7 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE May 2023 Q1 (7M), Faculty PPT Chapter 5.4
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 5.4 (pp. 158-160)*

#### 💡 Model Answer & Technical Analysis:

#### Definitions:

- **Mean Squared Error (MSE):** Average squared difference between actual and predicted values:
$$\text{MSE} = \frac{1}{n} \sum_{i=1}^n (y_i - \hat{y}_i)^2$$
Penalizes large errors heavily due to squaring; units are squared.
- **Root Mean Squared Error (RMSE):** Square root of MSE:
$$\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^n (y_i - \hat{y}_i)^2}$$
In same measurement units as target $y$; highly sensitive to outliers.
- **Mean Absolute Error (MAE):** Average absolute difference:
$$\text{MAE} = \frac{1}{n} \sum_{i=1}^n |y_i - \hat{y}_i|$$
Linear penalty, robust to extreme outliers.
- **Coefficient of Determination ($R^2$ Score):** Proportion of variance explained by model:
$$R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{\sum(y_i - \hat{y}_i)^2}{\sum(y_i - \bar{y})^2}$$

#### Why Adjusted R2:

In Multiple Regression, adding any new predictor variable—even complete random noise—always mechanically increases or holds constant the standard $R^2$ because $SS_{\text{res}}$ cannot increase. This misleads model selection into adding useless features.

**Adjusted $R^2$** introduces a degrees-of-freedom penalty for every additional feature added:
$$R^2_{\text{adj}} = 1 - \left[ \frac{(1 - R^2)(n - 1)}{n - p - 1} \right]$$
$R^2_{\text{adj}}$ increases *only if the new variable enhances model explanatory power more than would be expected by random chance*.

              
                **Source:** Sridhar & Vijayalakshmi Ch. 5.4 (pp. 158-160)

---


# 🏛️ Unit 1: Introduction to Machine Learning & Understanding Data (Pipelines, Metrics & Stats)

---

### <a id="ml-q20"></a>Question 20 [ML-Q20]: Explain the Five-Number Summary and Outlier Detection using the 1.5 * IQR rule with Box Plots.

- **Unit:** Unit 1 | **Marks:** 6 Marks | **Priority:** `Medium`
- **Exam Appearances:** Sridhar & Vijayalakshmi Ch. 2.4, Unit-1 QB (6M)
- **Textbook Citation:** *Sridhar & Vijayalakshmi Ch. 2.4 (pp. 52-56)*

#### 💡 Model Answer & Technical Analysis:

#### Five Number Summary:

- **1. Minimum:** Lowest data value excluding outliers ($Q_1 - 1.5 \times \text{IQR}$).
- **2. First Quartile ($Q_1$ / 25th Percentile):** Median of the lower half of sorted data.
- **3. Median ($Q_2$ / 50th Percentile):** Middle value dividing data into two equal halves.
- **4. Third Quartile ($Q_3$ / 75th Percentile):** Median of the upper half of sorted data.
- **5. Maximum:** Highest data value excluding outliers ($Q_3 + 1.5 \times \text{IQR}$).

#### Iqr Outlier Rule:

- **Interquartile Range:** $\text{IQR} = Q_3 - Q_1$, representing the spread of the middle 50% of observations.
- **Inner Fences for Outliers:**
- Lower Fence $= Q_1 - 1.5 \times \text{IQR}$
- Upper Fence $= Q_3 + 1.5 \times \text{IQR}$
- Any data point $x < \text{Lower Fence}$ or $x > \text{Upper Fence}$ is flagged as a statistical outlier and plotted as an individual point beyond the whiskers in a Box Plot.

              
                **Source:** Sridhar & Vijayalakshmi Ch. 2.4 (pp. 52-56)

---


## 🚫 Out-of-Scope Questions Log (Preserved for SEE / Full Syllabus Reference)

| Q# | Paper | Question Number | Marks | Question Summary | Exclusion Reason |
|---|---|:---:|:---:|---|---|
| `3.c` | Ramaiah CIE-1 2026 (Portions L1-L13) | 3.c | 3M | Consider dataset of 10 samples for predicting whether to Pla... | Decision Tree Learning (ID3, Entropy, Information Gain) is out of CIE-1 scope. ML Unit 3 scope is strictly limited to Regression. |
| `1.a` | Ramaiah CIE-2 2026 (Portions L15-L28) | 1.a | 3M | Explain the working of the CART algorithm.... | CART Decision Tree Induction is out of CIE-1 scope. |
| `1.b` | Ramaiah CIE-2 2026 (Portions L15-L28) | 1.b | 6M | Apply AGNES Algorithm for distance matrix clustering.... | Hierarchical Clustering belongs to Unit 4, outside CIE-1 scope. |
| `2.a` | Ramaiah CIE-2 2026 (Portions L15-L28) | 2.a | 3M | Apply Naive Bayes classification algorithm for Outlook/Play ... | Bayesian Learning belongs to Unit 4, outside CIE-1 scope. |
| `2.b` | Ramaiah CIE-2 2026 (Portions L15-L28) | 2.b | 6M | Explain the Elbow Method used for selecting the optimal valu... | K-Means Clustering belongs to Unit 4, outside CIE-1 scope. |
| `3.a` | Ramaiah CIE-2 2026 (Portions L15-L28) | 3.a | 3M | Age and Loan predictors in dataset. Apply K-NN Regression to... | Similarity-based learning (K-NN regression) is excluded from CIE-1 scope. |
| `3.b` | Ramaiah CIE-2 2026 (Portions L15-L28) | 3.b | 6M | Illustrate with an example DBSCAN clustering algorithm: core... | Density-based clustering belongs to Unit 4, outside CIE-1 scope. |
| `3.c` | Ramaiah CIE-2 2026 (Portions L15-L28) | 3.c | 6M | Explain the working of Random Forest and AdaBoost algorithms... | Ensemble Learning belongs to Unit 5, outside CIE-1 scope. |
| `5.b` | SEE June/July 2026 | 5.b | 12M | For the Play-Tennis dataset, build the complete ID3 Decision... | Decision Tree ID3 is out of CIE-1 scope. |
| `6.a, 6.b` | SEE June/July 2026 | 6.a, 6.b | 20M | Naive Bayes classifier for Flu prediction; Linear SVM bounda... | Bayesian Learning and Support Vector Machines belong to Units 4 & 5. |
| `7.a, 7.b, 7.c` | SEE June/July 2026 | 7.a, 7.b, 7.c | 20M | K-Means clustering algorithm, DBSCAN core/border/noise, Elbo... | Clustering belongs to Unit 4. |
| `8.a, 8.b, 8.c` | SEE June/July 2026 | 8.a, 8.b, 8.c | 20M | DIANA hierarchical clustering, Single-linkage clustering, Ex... | Clustering & EM belong to Unit 4. |
| `9.b, 9.c, 10.a, 10.b, 10.c` | SEE June/July 2026 | 9.b, 9.c, 10.a, 10.b, 10.c | 33M | Bagging vs Boosting, Feature subset selection, Model selecti... | Ensemble learning belongs to Unit 5. |
| `Q4, Q5, Q6` | SEE July 2024 | Q4, Q5, Q6 | 30M | ID3 Decision Tree with Gain Ratio; Naive Bayes with Laplacia... | Decision trees and Bayes classifiers are out of CIE-1 scope. |
| `Q7, Q8, Q9, Q10` | SEE July 2024 | Q7, Q8, Q9, Q10 | 40M | K-Means, Agglomerative Hierarchical, Perceptron, Backpropaga... | Clustering and Neural Networks belong to Units 4 & 5. |
| `Q3, Q4` | SEE May 2023 | Q3, Q4 | 20M | Decision Tree C4.5 split info; KNN classification with dista... | Similarity-based learning and Decision trees are excluded from CIE-1 scope. |
| `Q5, Q6, Q7, Q8` | SEE May 2023 | Q5, Q6, Q7, Q8 | 40M | Naive Bayes document classification, SVM dual formulation, K... | Bayesian, SVM, and Neural Networks belong to Units 4 & 5. |
| `Various` | MAKEUP 2024 & SUPPLE 2025 | Various | 50M | Ensemble AdaBoost, Random Forests, K-Means, Perceptron algor... | Ensembles, Neural Networks, and Clustering belong to Units 4 & 5. |

