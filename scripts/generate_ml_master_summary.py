#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_ml_master_summary.py
Generates the comprehensive, exam-grade master revision guide:
ML_Materials/ML_EXAM_MASTER_SUMMARY.md
"""

import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TARGET_PATH = os.path.join(ROOT, "ML_Materials", "ML_EXAM_MASTER_SUMMARY.md")

SUMMARY_CONTENT = r"""# 📖 Machine Learning (24IS51) — Exam Master Revision Guide & Cheatsheet

> **Department of Information Science & Engineering · Semester V**  
> **Course Code:** `24IS51` | **Credits:** `3:0:0`  
> **Target Examinations:** CIE-1 Midterms & Semester End Examination (SEE)  
> **Authoritative Scope:** Unit 1 (Full), Unit 2 (Full), Unit 3 (Up to Regression & Validation; KNN/Decision Trees out of CIE-1)

---

## 📑 Table of Contents

1. [Exam Scope, Pattern & Mark Weightage](#1-exam-scope-pattern--mark-weightage)
2. [Master Formula Sheet & Rapid Calculation Reference](#2-master-formula-sheet--rapid-calculation-reference)
3. [Unit 1: Machine Learning Foundations & Understanding Data](#3-unit-1-machine-learning-foundations--understanding-data)
   - [1.1 Learning Paradigms (Supervised, Unsupervised, Semi-supervised, RL)](#11-learning-paradigms)
   - [1.2 The Complete 7-Step Machine Learning Process Pipeline](#12-the-complete-7-step-machine-learning-process-pipeline)
   - [1.3 Attribute Measurement Scales (Nominal, Ordinal, Interval, Ratio)](#13-attribute-measurement-scales)
   - [1.4 Statistical Data Summaries & The Five-Number Summary (1.5 × IQR Outlier Detection)](#14-statistical-data-summaries--the-five-number-summary)
   - [1.5 Bivariate Data Analysis: Covariance & Pearson's Correlation Coefficient](#15-bivariate-data-analysis-covariance--pearsons-correlation-coefficient)
   - [1.6 Classification Evaluation Metrics (Confusion Matrix & Calculations)](#16-classification-evaluation-metrics)
4. [Unit 2: Similarity-Based Learning, Mitchell's Framework & Bias-Variance](#4-unit-2-similarity-based-learning-mitchells-framework--bias-variance)
   - [2.1 Distance Metrics (Euclidean, Manhattan, Minkowski, Mahalanobis, Jaccard, Ordinal)](#21-distance-metrics)
   - [2.2 Designing a Learning System: Mitchell's Checkers Framework (5 Steps)](#22-designing-a-learning-system-mitchells-checkers-framework)
   - [2.3 Concept Learning: Find-S Algorithm Step-by-Step](#23-concept-learning-find-s-algorithm-step-by-step)
   - [2.4 Candidate Elimination Algorithm & Version Spaces](#24-candidate-elimination-algorithm--version-spaces)
   - [2.5 Inductive Bias & The Bias-Variance Tradeoff](#25-inductive-bias--the-bias-variance-tradeoff)
5. [Unit 3: Regression Analysis (Simple, Multiple, Regularized & Logistic)](#5-unit-3-regression-analysis)
   - [3.1 Simple Linear Regression & Full Calculus Derivation of OLS Normal Equations](#31-simple-linear-regression--full-calculus-derivation-of-ols-normal-equations)
   - [3.2 Worked Numerical Trace: Hours Studied vs Marks Obtained](#32-worked-numerical-trace-hours-studied-vs-marks-obtained)
   - [3.3 Multiple Linear Regression (Matrix Normal Equations & Multicollinearity / VIF)](#33-multiple-linear-regression)
   - [3.4 Polynomial Regression & Degree Selection](#34-polynomial-regression--degree-selection)
   - [3.5 Regularization Techniques: Ridge ($L_2$) vs Lasso ($L_1$) vs Elastic Net](#35-regularization-techniques-ridge-l2-vs-lasso-l1-vs-elastic-net)
   - [3.6 Logistic Regression (Sigmoid, Odds Ratio, Logit & Binary Cross-Entropy Loss)](#36-logistic-regression)
   - [3.7 Optimization: Batch, Stochastic (SGD) & Mini-Batch Gradient Descent](#37-optimization-batch-stochastic-sgd--mini-batch-gradient-descent)
   - [3.8 Regression Evaluation Metrics (MAE, MSE, RMSE, $R^2$ vs Adjusted $R^2$)](#38-regression-evaluation-metrics)
6. [Top High-Yield Exam Traps & Examiner Tips](#6-top-high-yield-exam-traps--examiner-tips)

---

# 1. Exam Scope, Pattern & Mark Weightage

### 🎯 Syllabus Boundary (CIE-1 Strict Limits)
- **Included**:
  - **Unit 1**: Full (Learning paradigms, 7-step ML pipeline, Attribute types, Central tendency, Five-number summary, IQR outlier detection, Covariance, Pearson's $r$, Confusion matrix metrics).
  - **Unit 2**: Full (Distance & dissimilarity metrics, Mahalanobis distance, Ordinal dissimilarity, Mitchell's 5-step learning system design, Find-S algorithm, Candidate Elimination algorithm, Version spaces, Inductive bias, Bias-Variance tradeoff).
  - **Unit 3**: Truncated strictly to **Regression Analysis** (Simple linear regression derivation & numericals, Multiple linear regression matrix form, Multicollinearity/VIF, Polynomial regression, Ridge vs Lasso regularization, Logistic regression sigmoid & logit, Gradient descent variants, Evaluation metrics: MAE/MSE/RMSE/$R^2$/Adjusted $R^2$).
- **Excluded (Out of Scope for CIE-1)**:
  - Unit 3 non-regression topics: Decision Tree learning (ID3, Entropy, Information Gain, Pruning), $k$-Nearest Neighbors (KNN), Weighted KNN, Curse of dimensionality.

### 📊 Marks Breakdown by Topic Type
- **Mathematical Derivations & Calculus (25–30% Marks)**:
  - OLS Normal Equations closed-form derivation for slope $\beta_1$ and intercept $\beta_0$.
  - Matrix formulation and derivation of $\hat{\beta} = (X^T X)^{-1} X^T Y$.
  - Expected test error decomposition into $\text{Bias}^2 + \text{Variance} + \sigma^2$.
  - Logit link function derivation: $\ln\left(\frac{p}{1-p}\right) = \theta^T x$.
- **Step-by-Step Numerical Calculations (35–40% Marks)**:
  - Binary classifier confusion matrix evaluation (Accuracy, Precision, Recall, Specificity, $F_1$-score).
  - Covariance and Pearson's correlation coefficient calculation.
  - Mahalanobis distance calculation with $2 \times 2$ covariance matrix.
  - Find-S hypothesis generalization trace.
  - Simple Linear Regression prediction: $\hat{y} = \beta_0 + \beta_1 x$.
  - Five-number summary, IQR, and outlier detection with $1.5 \times \text{IQR}$ fences.
- **Architectural Frameworks & Conceptual Comparisons (30–35% Marks)**:
  - Mitchell's Checkers learning system 5-step design and executive loop.
  - Supervised vs Unsupervised learning comparison matrix.
  - Linear Regression vs Logistic Regression comparison.
  - Ridge ($L_2$) vs Lasso ($L_1$) regularization objective functions and geometric contours.
  - Batch vs Stochastic vs Mini-Batch Gradient Descent.

---

# 2. Master Formula Sheet & Rapid Calculation Reference

| Concept | Mathematical Formula | Key Variables & Notation | Exam Application / Pitfall |
|---|---|---|---|
| **Sample Mean** | $\bar{x} = \frac{1}{n} \sum_{i=1}^n x_i$ | $n =$ sample size | Affected heavily by extreme outliers |
| **Interquartile Range (IQR)** | $\text{IQR} = Q_3 - Q_1$ | $Q_1 = 25\text{th}$, $Q_3 = 75\text{th}$ percentile | Measure of statistical dispersion |
| **Outlier Detection Fences** | $[\text{Lower}, \text{Upper}] = [Q_1 - 1.5 \cdot \text{IQR},\ Q_3 + 1.5 \cdot \text{IQR}]$ | Values outside are classified as outliers | **Trap:** Points on the boundary are NOT outliers! |
| **Sample Covariance** | $\text{Cov}(X,Y) = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{n - 1}$ | $n - 1 =$ Bessel's correction | Units are product of $X$ and $Y$ units; scale dependent |
| **Pearson's Correlation ($r$)** | $r = \frac{\text{Cov}(X,Y)}{s_x s_y} = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2 \sum (y_i - \bar{y})^2}}$ | $-1 \le r \le +1$ | Dimensionless; measures **linear** relationship strength only |
| **Classification Accuracy** | $\text{Acc} = \frac{\text{TP} + \text{TN}}{\text{TP} + \text{TN} + \text{FP} + \text{FN}}$ | Total correct / Total predictions | Misleading under severe class imbalance |
| **Precision** | $\text{Prec} = \frac{\text{TP}}{\text{TP} + \text{FP}}$ | True positives / Total predicted positive | High cost of False Positives (e.g., spam filter) |
| **Recall / Sensitivity** | $\text{Rec} = \frac{\text{TP}}{\text{TP} + \text{FN}}$ | True positives / Actual real positives | High cost of False Negatives (e.g., cancer diagnosis) |
| **Specificity** | $\text{Spec} = \frac{\text{TN}}{\text{TN} + \text{FP}}$ | True negatives / Actual real negatives | True Negative Rate ($1 - \text{FPR}$) |
| **$F_1$-Score** | $F_1 = 2 \times \frac{\text{Prec} \times \text{Rec}}{\text{Prec} + \text{Rec}} = \frac{2\text{TP}}{2\text{TP} + \text{FP} + \text{FN}}$ | Harmonic mean of Precision and Recall | Punishes extreme disparity between Prec and Rec |
| **Mahalanobis Distance** | $D_M(x, y) = \sqrt{(x - y)^T \Sigma^{-1} (x - y)}$ | $\Sigma =$ feature covariance matrix | Scale-invariant; accounts for correlated features |
| **Ordinal Normalization** | $z_{if} = \frac{r_{if} - 1}{M_f - 1}$ | $r_{if} \in \{1,\dots,M_f\}$ rank, $M_f =$ max rank | Maps ordinal categories to $[0, 1]$ interval |
| **Mitchell LMS Weight Update** | $w_i \leftarrow w_i + \eta (V_{\text{train}}(b) - \hat{V}(b)) x_i$ | $\eta =$ learning rate, $x_i =$ feature value | Gradient descent on squared error in checkers |
| **OLS Slope ($\beta_1$)** | $\hat{\beta}_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \frac{\text{Cov}(X,Y)}{\text{Var}(X)}$ | Closed-form Ordinary Least Squares | Numerator is $\text{Cov}(X,Y)$, denominator is $\text{Var}(X)$ |
| **OLS Intercept ($\beta_0$)** | $\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}$ | Regression line **must pass through** $(\bar{x}, \bar{y})$ | Must compute $\hat{\beta}_1$ first before $\hat{\beta}_0$! |
| **Matrix Normal Equations** | $\hat{\beta} = (X^T X)^{-1} X^T Y$ | $X \in \mathbb{R}^{n \times (p+1)}$, $Y \in \mathbb{R}^{n \times 1}$ | Requires $X^T X$ to be non-singular (invertible) |
| **Ridge Regression ($L_2$)** | $\min_\beta \|Y - X\beta\|_2^2 + \lambda \|\beta\|_2^2$ | Solution: $\hat{\beta} = (X^T X + \lambda I)^{-1} X^T Y$ | Shrinks coefficients; always invertible for $\lambda > 0$ |
| **Lasso Regression ($L_1$)** | $\min_\beta \|Y - X\beta\|_2^2 + \lambda \|\beta\|_1$ | Penalty: $\lambda \sum_{j=1}^p |\beta_j|$ | Sets coefficients **strictly to 0** (feature selection) |
| **Sigmoid Function** | $\sigma(z) = \frac{1}{1 + e^{-z}} = \frac{e^z}{1 + e^z}$ | Range: $(0, 1)$, $\sigma(0) = 0.5$ | Derivative: $\sigma'(z) = \sigma(z)(1 - \sigma(z))$ |
| **Logit (Log-Odds) Link** | $\text{Logit}(p) = \ln\left(\frac{p}{1 - p}\right) = \theta^T x$ | $\frac{p}{1-p} =$ Odds Ratio | Maps probability in $(0, 1)$ to $(-\infty, +\infty)$ |
| **Binary Cross-Entropy Loss** | $J(\theta) = -\frac{1}{m}\sum [y \ln \hat{y} + (1-y)\ln(1-\hat{y})]$ | Convex loss function for Logistic Regression | Avoids non-convexity of MSE with sigmoid |
| **Coefficient of Determination ($R^2$)** | $R^2 = 1 - \frac{\text{SS}_{\text{res}}}{\text{SS}_{\text{tot}}} = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ | Fraction of variance explained by model | Always non-decreasing when adding features |
| **Adjusted $R^2$** | $\text{Adj } R^2 = 1 - \left[ \frac{(1 - R^2)(n - 1)}{n - p - 1} \right]$ | $n =$ samples, $p =$ predictors | Penalizes redundant predictors; can decrease |

---

# 3. Unit 1: Machine Learning Foundations & Understanding Data

## 1.1 Learning Paradigms

```text
                           MACHINE LEARNING PARADIGMS
              /                  |                 |                  \
      Supervised           Unsupervised     Semi-Supervised      Reinforcement
      (Labeled Data)     (Unlabeled Data)   (Small Labeled +      (Reward / Penalty
      - Classification     - Clustering      Large Unlabeled)      Environment)
      - Regression         - Dim. Reduction
```

### Comprehensive Comparison Matrix:

| Paradigm | Training Data Available | Core Objective Function | Common Algorithms | Practical Industry Use-Case |
|---|---|---|---|---|
| **Supervised Learning** | Input features $X$ paired with ground-truth target labels $Y$: $\{(x_i, y_i)\}_{i=1}^n$ | Learn a mapping function $\hat{f}: X \to Y$ that minimizes prediction error $\mathcal{L}(y, \hat{f}(x))$ | Linear/Logistic Regression, Decision Trees, Random Forests, SVM, Neural Nets | Spam classification, medical diagnosis, housing price prediction |
| **Unsupervised Learning** | Input features $X$ with **no target labels**: $\{x_i\}_{i=1}^n$ | Discover underlying hidden structure, patterns, probability density, or groupings in data | $K$-Means Clustering, Hierarchical Clustering, PCA, Isolation Forests, Apriori | Customer market segmentation, anomaly fraud detection, image compression |
| **Semi-Supervised Learning** | A small fraction of labeled data $\{(x_l, y_l)\}$ plus large pool of unlabeled data $\{x_u\}$ | Leverage unlabeled data distribution to improve supervised boundary estimation | Label Propagation, Self-Training, Semi-Supervised VAEs | Medical imaging diagnosis (where expert annotation is expensive) |
| **Reinforcement Learning** | No static dataset; active interaction with environment via state $s$, action $a$, reward $r$ | Maximize expected cumulative discounted reward: $\mathbb{E}[\sum_{t=0}^\infty \gamma^t r_t]$ | Q-Learning, Deep Q-Networks (DQN), Policy Gradients, PPO, Actor-Critic | Autonomous vehicle navigation, robotics, chess/Go game engines |

---

## 1.2 The Complete 7-Step Machine Learning Process Pipeline

```text
+-----------------------+     +-----------------------+     +-----------------------+
|  1. Problem Framing   | --> |  2. Data Collection   | --> | 3. Data Preprocessing |
| (Define T, P, E & obj)|     | (Databases, APIs, web)|     | (Clean, impute, scale)|
+-----------------------+     +-----------------------+     +-----------------------+
                                                                        |
                                                                        v
+-----------------------+     +-----------------------+     +-----------------------+
| 6. Model Evaluation   | <-- |   5. Model Training   | <-- | 4. Feature Engineering|
| (Metrics, validation) |     | (Fit params, tune hp) |     | (Select, extract, OHE)|
+-----------------------+     +-----------------------+     +-----------------------+
            |
            v
+-----------------------+     +-----------------------+
| 7. Model Deployment   | --> | Continuous Monitoring |
| (Serving REST API)    |     | (Data drift, retrain) |
+-----------------------+     +-----------------------+
```

1. **Problem Framing & Objective Formulation**: Translate a real-world business or engineering need into a well-defined machine learning task (Supervised vs Unsupervised, Regression vs Classification). Define performance benchmarks ($P$).
2. **Data Collection & Aggregation**: Ingest data from relational databases, IoT sensors, logs, or external APIs. Ensure dataset representativeness.
3. **Data Preprocessing & Exploratory Data Analysis (EDA)**: Handle missing values (mean/median imputation or removal), remove duplicate records, detect and address statistical outliers ($1.5 \times \text{IQR}$), and normalize/scale features (Min-Max scaling or Z-score Standardization).
4. **Feature Engineering & Selection**: Transform raw attributes into informative feature representations (One-Hot Encoding for nominal variables, polynomial feature expansion, dimensionality reduction via PCA, removing zero-variance predictors).
5. **Model Selection & Training**: Choose candidate hypothesis classes (e.g., Linear Regression, Ridge, Logistic Regression). Fit parameters by minimizing loss functions via closed-form solutions or iterative gradient descent.
6. **Model Evaluation & Diagnostic Validation**: Evaluate generalization error using unseen test data and $K$-Fold cross-validation. Compute task-specific metrics (Accuracy, Precision, Recall, $F_1$, MSE, $R^2$). Check for underfitting (high bias) vs overfitting (high variance).
7. **Model Deployment & Monitoring**: Deploy model into production infrastructure via REST APIs or embedded runtimes. Continuously monitor for data drift, concept drift, and latency degradation; trigger automated retraining cycles.

---

## 1.3 Attribute Measurement Scales

```text
                         DATA ATTRIBUTE TYPES
                      /                        \
              Categorical (Qualitative)        Numeric (Quantitative)
              /                 \              /                \
          Nominal             Ordinal       Interval            Ratio
          (Unordered)        (Ranked)     (No true zero)    (True absolute zero)
          e.g. Color         e.g. Size    e.g. Temp (°C)     e.g. Weight (kg)
```

| Scale | Definition & Character | Mathematical Operations Permitted | Central Tendency Metric | Examples |
|---|---|---|---|---|
| **Nominal** | Categorical labels with **no natural ordering or ranking**. | Equality testing only ($=, \ne$) | **Mode** | Gender, Hair Color, Blood Group, Marital Status |
| **Ordinal** | Categorical values with a **meaningful ranking/order**, but intervals between ranks are unequal or unknown. | Ordering ($<, >$) and equality ($=, \ne$) | **Median**, Mode | Education level (BSc, MSc, PhD), Customer rating (Poor, Fair, Good, Excellent) |
| **Interval** | Numerical measurements where differences are meaningful, but there is **no absolute / true zero point**. Zero is arbitrary. | Addition and Subtraction ($+, -$) | **Mean**, Median, Mode | Temperature in Celsius or Fahrenheit ($0^\circ\text{C}$ does not mean absence of heat), Calendar dates |
| **Ratio** | Numerical measurements with a **true, physical absolute zero point** (zero implies total absence of the quantity). | All arithmetic operations ($+, -, \times, \div$) | **Mean**, Median, Mode, Geometric Mean | Length, Weight, Salary, Age, Reaction Time ($0\text{ kg}$ means no mass; $10\text{ kg}$ is twice $5\text{ kg}$) |

---

## 1.4 Statistical Data Summaries & The Five-Number Summary

### A. Central Tendency & Skewness
- **Mean ($\bar{x}$)**: Arithmetic average $\frac{1}{n} \sum x_i$. Sensitive to outliers.
- **Median ($M$)**: Positional middle value of sorted observations. Robust to extreme outliers.
- **Mode**: Value with the highest empirical frequency.

```text
    Left-Skewed (Negative)           Symmetric (Normal)          Right-Skewed (Positive)
          Peak                             Peak                            Peak
         /    \                           /    \                          /    \
        /      \                         /      \                        /      \
    ---+--------+--------          -----+--------+-----             ----+--------+--------
    Mean < Median < Mode           Mean = Median = Mode             Mode < Median < Mean
    (Long tail on left)                                             (Long tail on right)
```

### B. Five-Number Summary & Boxplot Outlier Detection
The five-number summary provides a complete nonparametric summary of a univariate distribution:
$$\mathbf{\{ \text{Minimum}, \ Q_1, \ \text{Median } (Q_2), \ Q_3, \ \text{Maximum} \}}$$

```text
                 Lower Fence                            Upper Fence
                 Q1 - 1.5*IQR                          Q3 + 1.5*IQR
                      |                                      |
       Outlier        |      +-------------+-------------+   |        Outlier
          *     ------|------|             |             |---|------     *
                      |      |             |             |   |
                             +-------------+-------------+
                            Q1           Median          Q3
                             <-------- IQR -------------->
```

1. **First Quartile ($Q_1$)**: 25th percentile (splits bottom 25% of data).
2. **Median ($Q_2$)**: 50th percentile.
3. **Third Quartile ($Q_3$)**: 75th percentile (splits top 25% of data).
4. **Interquartile Range**:
   $$\mathbf{\text{IQR} = Q_3 - Q_1}$$
5. **John Tukey's $1.5 \times \text{IQR}$ Outlier Detection Rule**:
   - **Lower Inner Fence**: $\text{LIF} = Q_1 - 1.5 \times \text{IQR}$
   - **Upper Inner Fence**: $\text{UIF} = Q_3 + 1.5 \times \text{IQR}$
   - Any observation $x$ satisfying $x < \text{LIF}$ or $x > \text{UIF}$ is declared a **mild outlier**.
   - Values outside outer fences $[Q_1 - 3 \times \text{IQR}, Q_3 + 3 \times \text{IQR}]$ are declared **extreme outliers**.

---

## 1.5 Bivariate Data Analysis: Covariance & Pearson's Correlation Coefficient

### A. Sample Covariance ($\text{Cov}(X, Y)$)
Measures the joint linear variability of two quantitative variables:
$$\mathbf{\text{Cov}(X, Y) = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{n - 1}}$$

- If $\text{Cov}(X, Y) > 0$: Both variables tend to increase together (positive relationship).
- If $\text{Cov}(X, Y) < 0$: One variable increases while the other decreases (inverse relationship).
- If $\text{Cov}(X, Y) = 0$: No linear relationship.
- **Major Limitation**: The magnitude depends on the units of measurement of $X$ and $Y$; changing units scales the covariance arbitrarily.

### B. Pearson's Correlation Coefficient ($r$)
Normalized sample covariance divided by the product of individual standard deviations:
$$\mathbf{r = \frac{\text{Cov}(X, Y)}{s_x s_y} = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^n (x_i - \bar{x})^2 \sum_{i=1}^n (y_i - \bar{y})^2}}}$$

- **Properties**:
  1. Strictly bounded: $\mathbf{-1 \le r \le +1}$.
  2. $r = +1$: Perfect positive linear correlation.
  3. $r = -1$: Perfect negative linear correlation.
  4. $r = 0$: Zero linear relationship (nonlinear relationships may still exist).
  5. **Scale Invariant**: Invariant to scaling and translation of variables ($r(aX + b, cY + d) = r(X, Y)$ for $a, c > 0$).

---

## 1.6 Classification Evaluation Metrics

```text
                             ACTUAL CONDITION
                         Positive (1)        Negative (0)
 PREDICTED   Positive (1)   True Positive (TP)   False Positive (FP)  --> Precision = TP / (TP+FP)
 CONDITION   Negative (0)   False Negative (FN)  True Negative (TN)   --> Specificity = TN / (TN+FP)
                                  |
                                  v
                       Recall = TP / (TP+FN)
```

### Complete Classification Metric Formulas:
1. **Accuracy**:
   $$\text{Accuracy} = \frac{\text{TP} + \text{TN}}{\text{TP} + \text{TN} + \text{FP} + \text{FN}}$$
2. **Precision (Positive Predictive Value)**:
   $$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}$$
3. **Recall / Sensitivity / True Positive Rate (TPR)**:
   $$\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$$
4. **Specificity / True Negative Rate (TNR)**:
   $$\text{Specificity} = \frac{\text{TN}}{\text{TN} + \text{FP}}$$
5. **False Positive Rate (FPR)**:
   $$\text{FPR} = 1 - \text{Specificity} = \frac{\text{FP}}{\text{TN} + \text{FP}}$$
6. **$F_1$-Score (Harmonic Mean)**:
   $$\mathbf{F_1 = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2 \text{TP}}{2 \text{TP} + \text{FP} + \text{FN}}}$$

### Worked Exam Problem:
**Given Confusion Matrix**: $\text{TP} = 70$, $\text{FP} = 10$, $\text{FN} = 20$, $\text{TN} = 100$. (Total $= 200$)
- $\text{Accuracy} = \frac{70 + 100}{200} = \frac{170}{200} = \mathbf{0.85\ (85.0\%)}$
- $\text{Precision} = \frac{70}{70 + 10} = \frac{70}{80} = \mathbf{0.875\ (87.5\%)}$
- $\text{Recall} = \frac{70}{70 + 20} = \frac{70}{90} = \mathbf{0.7778\ (77.78\%)}$
- $\text{Specificity} = \frac{100}{100 + 10} = \frac{100}{110} = \mathbf{0.9091\ (90.91\%)}$
- $F_1\text{-Score} = 2 \times \frac{0.875 \times 0.7778}{0.875 + 0.7778} = \frac{2 \times 70}{140 + 10 + 20} = \frac{140}{170} = \mathbf{0.8235\ (82.35\%)}$

---

# 4. Unit 2: Similarity-Based Learning, Mitchell's Framework & Bias-Variance

## 2.1 Distance Metrics

### A. Distance Metrics for Numeric Attributes
For vectors $x = [x_1, \dots, x_p]^T$ and $y = [y_1, \dots, y_p]^T$:
1. **Euclidean Distance ($L_2$ norm)**:
   $$D_{\text{Euclidean}}(x, y) = \sqrt{\sum_{i=1}^p (x_i - y_i)^2}$$
2. **Manhattan Distance ($L_1$ norm / City Block)**:
   $$D_{\text{Manhattan}}(x, y) = \sum_{i=1}^p |x_i - y_i|$$
3. **Minkowski Distance ($L_p$ norm)**:
   $$D_{\text{Minkowski}}(x, y) = \left( \sum_{i=1}^p |x_i - y_i|^p \right)^{1/p}$$
4. **Chebyshev Distance ($L_\infty$ norm)**:
   $$D_{\text{Chebyshev}}(x, y) = \lim_{p \to \infty} \left( \sum_{i=1}^p |x_i - y_i|^p \right)^{1/p} = \max_{i=1}^p |x_i - y_i|$$

### B. Mahalanobis Distance
Measures distance between two points relative to the centroid and covariance of the data distribution:
$$\mathbf{D_M(x, y) = \sqrt{(x - y)^T \Sigma^{-1} (x - y)}}$$
where $\Sigma$ is the $p \times p$ sample covariance matrix.
- **Why Mahalanobis is Superior to Euclidean**:
  1. It is scale-invariant (normalizes for variance along each coordinate axis).
  2. It accounts for cross-correlations between attributes (rotates coordinates along principal axes).

### Worked Exam Problem:
Given covariance matrix $C = \begin{bmatrix} 4 & 2 \\ 2 & 4 \end{bmatrix}$, find Mahalanobis distance between $x = [2, 1]^T$ and $y = [1, 2]^T$:
1. Difference vector: $\Delta = x - y = \begin{bmatrix} 2 - 1 \\ 1 - 2 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.
2. Invert covariance matrix $C$:
   $$\det(C) = (4 \times 4) - (2 \times 2) = 16 - 4 = 12$$
   $$C^{-1} = \frac{1}{12} \begin{bmatrix} 4 & -2 \\ -2 & 4 \end{bmatrix}$$
3. Compute quadratic form:
   $$C^{-1} \Delta = \frac{1}{12} \begin{bmatrix} 4 & -2 \\ -2 & 4 \end{bmatrix} \begin{bmatrix} 1 \\ -1 \end{bmatrix} = \frac{1}{12} \begin{bmatrix} 4(1) - 2(-1) \\ -2(1) + 4(-1) \end{bmatrix} = \frac{1}{12} \begin{bmatrix} 6 \\ -6 \end{bmatrix} = \begin{bmatrix} 0.5 \\ -0.5 \end{bmatrix}$$
   $$\Delta^T C^{-1} \Delta = \begin{bmatrix} 1 & -1 \end{bmatrix} \begin{bmatrix} 0.5 \\ -0.5 \end{bmatrix} = (1)(0.5) + (-1)(-0.5) = 0.5 + 0.5 = 1.0$$
4. Mahalanobis Distance:
   $$D_M(x, y) = \sqrt{1.0} = \mathbf{1.0}$$

### C. Dissimilarity for Ordinal Attributes
For an ordinal attribute $f$ with ordered states $\{1, 2, \dots, M_f\}$:
1. Replace each attribute value $x_{if}$ with its corresponding integer rank $r_{if} \in \{1, \dots, M_f\}$.
2. Normalize rank into $[0, 1]$ interval:
   $$\mathbf{z_{if} = \frac{r_{if} - 1}{M_f - 1}}$$
3. Compute standard Euclidean or Manhattan distance on the normalized $z_{if}$ values.

---

## 2.2 Designing a Learning System: Mitchell's Checkers Framework

Tom Mitchell defines a learning problem formally:
> *"A computer program is said to learn from experience $E$ with respect to some class of tasks $T$ and performance measure $P$, if its performance at tasks in $T$, as measured by $P$, improves with experience $E$."*

### Checkers Game Formulation:
- **Task ($T$)**: Playing checkers.
- **Performance Measure ($P$)**: Percent of games won against world-class opponents.
- **Training Experience ($E$)**: Playing practice games against itself.

```text
                        MITCHELL'S LEARNING SYSTEM ARCHITECTURE
   +------------------+         Experiment          +--------------------+
   |    EXECUTIVE     | <-------------------------  |     EXPERIMENT     |
   | (Plays game b0)  |                             |     GENERATOR      |
   +------------------+                             +--------------------+
            | Game Trace (History)                            ^
            v                                                 |
   +------------------+                             +--------------------+
   |      CRITIC      |                             |    GENERALIZER     |
   | (Assigns values) | --------------------------> | (LMS Weight Update)|
   +------------------+      Training Examples      +--------------------+
```

### The 5-Step Design Methodology:
1. **Choosing the Training Experience**:
   - Direct vs Indirect feedback (individual move scores vs final win/loss).
   - Degree of control over sequence of training examples (passive observer vs active player).
   - Representativeness of training distribution compared to testing distribution.
2. **Choosing the Target Function**:
   - $V: B \to \mathbb{R}$, where $B$ is any legal board state.
   - If $b$ is a final won state: $V(b) = +100$.
   - If $b$ is a final lost state: $V(b) = -100$.
   - If $b$ is a draw: $V(b) = 0$.
   - If $b$ is non-terminal: $V(b) = V(b')$, where $b'$ is the best achievable successor state.
3. **Choosing a Representation for the Target Function**:
   - A linear evaluation function of board features:
     $$\mathbf{\hat{V}(b) = w_0 + w_1 x_1 + w_2 x_2 + w_3 x_3 + w_4 x_4 + w_5 x_5 + w_6 x_6}$$
   - Features: $x_1 =$ number of black pieces, $x_2 =$ number of red pieces, $x_3 =$ number of black kings, $x_4 =$ number of red kings, $x_5 =$ black pieces threatened, $x_6 =$ red pieces threatened.
4. **Choosing a Function Approximation Algorithm**:
   - Use successor state evaluation as bootstrap training label:
     $$V_{\text{train}}(b) \leftarrow \hat{V}(\text{Successor}(b))$$
5. **Adjusting Weights via LMS Rule (Least Mean Squares)**:
   - For each board state $b$, compute error $E = V_{\text{train}}(b) - \hat{V}(b)$.
   - Update each feature weight:
     $$\mathbf{w_i \leftarrow w_i + \eta \left( V_{\text{train}}(b) - \hat{V}(b) \right) x_i}$$
   - $\eta$ is a small positive learning rate parameter.

---

## 2.3 Concept Learning: Find-S Algorithm Step-by-Step

Concept learning is inferring a boolean-valued function from training examples.
- **Hypothesis Representation**: Conjunction of constraints on attributes:
  - Specific value (e.g., `Sunny`)
  - Wildcard `?` (any value allowed)
  - `Ø` (no value allowed; null hypothesis)

### Find-S Algorithm:
1. Initialize hypothesis to the **maximally specific** hypothesis:
   $$h \leftarrow \langle \emptyset, \emptyset, \dots, \emptyset \rangle$$
2. For each **positive** training instance $x$:
   - For each attribute constraint $a_i$ in $h$:
     - If the constraint $a_i$ is satisfied by $x$, do nothing.
     - Else, replace $a_i$ in $h$ with the next more general constraint that is satisfied by $x$.
3. **Ignore all negative training instances!**
4. Output hypothesis $h$.

### Worked Exam Problem:
| Example | Outlook | Temperature | Humidity | Wind | EnjoySport (Target) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | Sunny | Warm | Normal | Strong | **Yes** |
| 2 | Sunny | Warm | High | Strong | **Yes** |
| 3 | Rainy | Cold | High | Strong | **No** |
| 4 | Sunny | Warm | High | Strong | **Yes** |

- **Step 0**: $h_0 = \langle \emptyset, \emptyset, \emptyset, \emptyset \rangle$
- **Step 1 (Ex 1, +)**: $h_1 = \langle \text{Sunny}, \text{Warm}, \text{Normal}, \text{Strong} \rangle$
- **Step 2 (Ex 2, +)**: Humidity differs (`Normal` vs `High`) $\implies$ generalize to `?`:
  $$h_2 = \langle \text{Sunny}, \text{Warm}, ?, \text{Strong} \rangle$$
- **Step 3 (Ex 3, -)**: Negative example $\implies$ **IGNORED!**
  $$h_3 = \langle \text{Sunny}, \text{Warm}, ?, \text{Strong} \rangle$$
- **Step 4 (Ex 4, +)**: Instance matches $h_3 \implies$ no change:
  $$h_4 = \langle \text{Sunny}, \text{Warm}, ?, \text{Strong} \rangle$$
- **Final Learned Hypothesis**: $\mathbf{\langle \text{Sunny}, \text{Warm}, ?, \text{Strong} \rangle}$

---

## 2.4 Candidate Elimination Algorithm & Version Spaces

- **Version Space ($VS_{H, D}$)**: The subset of all hypotheses in $H$ that are consistent with all observed training examples in $D$.
- **General Boundary ($G$)**: The set of maximally general members of $H$ consistent with $D$. Initialized to $G_0 = \langle ?, ?, \dots, ? \rangle$.
- **Specific Boundary ($S$)**: The set of maximally specific members of $H$ consistent with $D$. Initialized to $S_0 = \langle \emptyset, \emptyset, \dots, \emptyset \rangle$.

```text
               General Boundary (G):    < ?, ?, ?, ? >
                                         /    |    \
                                        v     v     v
                                       [ Intermediate ]
                                       [  Hypotheses  ]
                                         \    |    /
                                          v   v   v
              Specific Boundary (S):   < Sunny, Warm, ?, Strong >
```

### Boundary Update Rules:
- **For a Positive Example $d$**:
  1. Remove from $G$ any hypothesis that is inconsistent with $d$.
  2. For each hypothesis $s \in S$ not consistent with $d$:
     - Remove $s$ from $S$.
     - Add to $S$ all minimal generalizations $h$ of $s$ such that $h$ is consistent with $d$ and some member of $G$ is more general than $h$.
     - Remove from $S$ any hypothesis that is more general than another member in $S$.
- **For a Negative Example $d$**:
  1. Remove from $S$ any hypothesis that is consistent with $d$.
  2. For each hypothesis $g \in G$ that is consistent with $d$:
     - Remove $g$ from $G$.
     - Add to $G$ all minimal specializations $h$ of $g$ such that $h$ is inconsistent with $d$ and some member of $S$ is more specific than $h$.
     - Remove from $G$ any hypothesis that is more specific than another member in $G$.

---

## 2.5 Inductive Bias & The Bias-Variance Tradeoff

### A. Inductive Bias Definition
> The **inductive bias** of a machine learning algorithm is the set of prior assumptions that the learner uses to predict outputs of unseen test instances, beyond the training data alone.

- **Why is inductive bias necessary?**  
  A completely unbiased learner (one that considers every possible hypothesis without preference) cannot generalize. Given training data, an unbiased learner can only act as a rote memorizer/lookup table and cannot classify any new unseen instance with greater than chance probability!

### B. Expected Test Error Decomposition (Bias-Variance Tradeoff)
For a true data-generating process $y = f(x) + \varepsilon$ with noise $\varepsilon \sim \mathcal{N}(0, \sigma^2)$, the expected prediction error of model $\hat{f}(x)$ decomposes into three orthogonal components:
$$\mathbf{\mathbb{E}[(y - \hat{f}(x))^2] = \text{Bias}^2(\hat{f}(x)) + \text{Var}(\hat{f}(x)) + \sigma^2}$$

```text
       High Error ^
                  |       Total Error (U-Curve)
                  |        \              /
                  |         \   Optimal  /        Variance
                  |   Bias   \     |    /       /
                  |      \    \    v   /       /
                  |       \    \------/       /
                  |        \                 /
                  |         \_______________/
                  +------------------------------------->
                   Underfitting             Overfitting
                  (Low Complexity)       (High Complexity)
```

1. **Bias ($\text{Bias}(\hat{f}(x)) = \mathbb{E}[\hat{f}(x)] - f(x)$)**:
   - Error from simplistic assumptions in the learning algorithm.
   - **High Bias $\implies$ Underfitting**: Model is too rigid and fails to capture underlying patterns (e.g., fitting a linear line to quadratic data).
2. **Variance ($\text{Var}(\hat{f}(x)) = \mathbb{E}[(\hat{f}(x) - \mathbb{E}[\hat{f}(x)])^2]$)**:
   - Sensitivity of model prediction to fluctuations in the training set.
   - **High Variance $\implies$ Overfitting**: Model memorizes noise and idiosyncratic fluctuations of the training sample (e.g., high-degree polynomial).
3. **Irreducible Error ($\sigma^2$)**:
   - Inherent noise in the measurement system; cannot be reduced by any learning algorithm.

---

# 5. Unit 3: Regression Analysis

## 3.1 Simple Linear Regression & Full Calculus Derivation of OLS Normal Equations

Simple Linear Regression models the relationship between a single independent variable $X$ and dependent variable $Y$:
$$y_i = \beta_0 + \beta_1 x_i + \varepsilon_i, \quad i = 1, \dots, n$$

We seek estimators $\hat{\beta}_0$ and $\hat{\beta}_1$ that minimize the **Residual Sum of Squares (RSS)** cost function:
$$J(\beta_0, \beta_1) = \sum_{i=1}^n e_i^2 = \sum_{i=1}^n (y_i - \hat{y}_i)^2 = \sum_{i=1}^n (y_i - (\beta_0 + \beta_1 x_i))^2$$

### Calculus Derivation Step-by-Step:

#### Step 1: Partial Derivative with respect to $\beta_0$:
$$\frac{\partial J}{\partial \beta_0} = \sum_{i=1}^n 2(y_i - \beta_0 - \beta_1 x_i)(-1) = -2 \sum_{i=1}^n (y_i - \beta_0 - \beta_1 x_i)$$
Setting $\frac{\partial J}{\partial \beta_0} = 0$:
$$\sum_{i=1}^n y_i - n \beta_0 - \beta_1 \sum_{i=1}^n x_i = 0$$
Dividing across by $n$:
$$\bar{y} - \beta_0 - \beta_1 \bar{x} = 0 \implies \mathbf{\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}} \quad \text{--- (Equation 1)}$$

#### Step 2: Partial Derivative with respect to $\beta_1$:
$$\frac{\partial J}{\partial \beta_1} = \sum_{i=1}^n 2(y_i - \beta_0 - \beta_1 x_i)(-x_i) = -2 \sum_{i=1}^n x_i (y_i - \beta_0 - \beta_1 x_i)$$
Setting $\frac{\partial J}{\partial \beta_1} = 0$:
$$\sum_{i=1}^n x_i y_i - \beta_0 \sum_{i=1}^n x_i - \beta_1 \sum_{i=1}^n x_i^2 = 0 \quad \text{--- (Equation 2)}$$

#### Step 3: Substitute Equation 1 into Equation 2:
$$\sum x_i y_i - (\bar{y} - \beta_1 \bar{x})\sum x_i - \beta_1 \sum x_i^2 = 0$$
Since $\sum x_i = n \bar{x}$:
$$\sum x_i y_i - n \bar{x} \bar{y} + \beta_1 n \bar{x}^2 - \beta_1 \sum x_i^2 = 0$$
$$\sum x_i y_i - n \bar{x} \bar{y} = \beta_1 \left( \sum x_i^2 - n \bar{x}^2 \right)$$
Using algebraic identities $\sum(x_i - \bar{x})(y_i - \bar{y}) = \sum x_i y_i - n\bar{x}\bar{y}$ and $\sum(x_i - \bar{x})^2 = \sum x_i^2 - n\bar{x}^2$:
$$\mathbf{\hat{\beta}_1 = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^n (x_i - \bar{x})^2} = \frac{\text{Cov}(X, Y)}{\text{Var}(X)}}$$

---

## 3.2 Worked Numerical Trace: Hours Studied vs Marks Obtained

### Problem:
Given training data:
- Hours studied ($X$): `[1, 2, 3, 4, 5]`
- Marks obtained ($Y$): `[20, 40, 45, 60, 75]`
1. Find the best-fit regression equation $\hat{y} = \beta_0 + \beta_1 x$.
2. Predict the marks obtained for a student studying $X = 6$ hours.

### Step-by-Step Calculation:
1. Compute Means:
   $$\bar{x} = \frac{1+2+3+4+5}{5} = \frac{15}{5} = \mathbf{3.0}$$
   $$\bar{y} = \frac{20+40+45+60+75}{5} = \frac{240}{5} = \mathbf{48.0}$$
2. Compute deviations and cross products:

| $i$ | $x_i$ | $y_i$ | $x_i - \bar{x}$ | $y_i - \bar{y}$ | $(x_i - \bar{x})^2$ | $(x_i - \bar{x})(y_i - \bar{y})$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 1 | 20 | $-2$ | $-28$ | $4$ | $+56$ |
| 2 | 2 | 40 | $-1$ | $-8$ | $1$ | $+8$ |
| 3 | 3 | 45 | $0$ | $-3$ | $0$ | $0$ |
| 4 | 4 | 60 | $+1$ | $+12$ | $1$ | $+12$ |
| 5 | 5 | 75 | $+2$ | $+27$ | $4$ | $+54$ |
| **Sum** | **15** | **240** | **0** | **0** | $\mathbf{10}$ | $\mathbf{130}$ |

3. Calculate Slope $\hat{\beta}_1$:
   $$\hat{\beta}_1 = \frac{130}{10} = \mathbf{13.0}$$
4. Calculate Intercept $\hat{\beta}_0$:
   $$\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x} = 48 - (13.0 \times 3.0) = 48 - 39 = \mathbf{9.0}$$
5. Regression Equation:
   $$\mathbf{\hat{y} = 9.0 + 13.0 x}$$
6. Prediction for $X = 6$:
   $$\hat{y}(6) = 9.0 + (13.0 \times 6) = 9.0 + 78.0 = \mathbf{87.0\text{ marks}}$$

---

## 3.3 Multiple Linear Regression (MLR)

### Scalar & Matrix Formulation:
For $p$ predictor variables:
$$y_i = \beta_0 + \beta_1 x_{i1} + \beta_2 x_{i2} + \dots + \beta_p x_{ip} + \varepsilon_i$$
In compact matrix form:
$$\mathbf{Y = X \beta + \varepsilon}$$
where:
$$Y = \begin{bmatrix} y_1 \\ \vdots \\ y_n \end{bmatrix} \in \mathbb{R}^{n \times 1}, \quad 
X = \begin{bmatrix} 1 & x_{11} & \dots & x_{1p} \\ \vdots & \vdots & \ddots & \vdots \\ 1 & x_{n1} & \dots & x_{np} \end{bmatrix} \in \mathbb{R}^{n \times (p+1)}, \quad
\beta = \begin{bmatrix} \beta_0 \\ \beta_1 \\ \vdots \\ \beta_p \end{bmatrix} \in \mathbb{R}^{(p+1) \times 1}$$

### Matrix OLS Derivation:
Residual vector $e = Y - X\beta$. Cost function:
$$J(\beta) = e^T e = (Y - X\beta)^T (Y - X\beta) = Y^T Y - 2 \beta^T X^T Y + \beta^T X^T X \beta$$
Taking gradient with respect to vector $\beta$ and equating to 0:
$$\nabla_\beta J(\beta) = -2 X^T Y + 2 X^T X \beta = 0 \implies X^T X \beta = X^T Y$$
$$\mathbf{\hat{\beta} = (X^T X)^{-1} X^T Y}$$

### Multicollinearity & Variance Inflation Factor (VIF):
- **Multicollinearity**: High linear correlation among two or more independent variables.
- Causes $(X^T X)$ to become near-singular (determinant $\approx 0$), inflating standard errors of $\hat{\beta}_j$ and making coefficients unstable.
- **Detection via VIF**:
  $$\mathbf{\text{VIF}_j = \frac{1}{1 - R_j^2}}$$
  where $R_j^2$ is the coefficient of determination when predictor $X_j$ is regressed onto all other remaining predictors.
  - $\text{VIF} = 1$: No collinearity.
  - $\text{VIF} > 5$ or $10$: Severe multicollinearity requiring feature removal or regularization.

---

## 3.4 Polynomial Regression

Models nonlinear curves by adding polynomial powers of predictors:
$$y = \beta_0 + \beta_1 x + \beta_2 x^2 + \beta_3 x^3 + \dots + \beta_d x^d + \varepsilon$$
- **Key Insight**: It is still a **linear model** because it is linear in the parameters $\beta_j$, despite being nonlinear in the feature $x$!
- Can be solved directly using standard multiple linear regression matrix machinery by treating $[x, x^2, \dots, x^d]$ as distinct features.
- High degree $d$ introduces extreme polynomial oscillation and severe overfitting (high variance).

---

## 3.5 Regularization Techniques: Ridge ($L_2$) vs Lasso ($L_1$) vs Elastic Net

Regularization adds a penalty term on coefficient magnitudes to combat overfitting and ill-conditioned matrices.

```text
       RIDGE REGRESSION (L2)                       LASSO REGRESSION (L1)
               Beta2                                       Beta2
                 ^                                           ^
                 |      Contours of RSS                      |      Contours of RSS
            +----+----+                                      /\
           /     |     \                                    /  \
          |      +------|----> Beta1                       /----+----\----> Beta1
           \           /                                   \    |    /
            +---------+                                     \  /
          Circular / Spherical Constraint                    \/
          Shrinks coefficients smoothly toward 0    Rhombus / Polytope Constraint
          (Never hits zero exactly)                 Hits sharp corner on axis: Beta2 = 0
                                                    (Performs feature selection!)
```

### Comparative Summary Table:

| Parameter | Ordinary Least Squares (OLS) | Ridge Regression ($L_2$) | Lasso Regression ($L_1$) |
|---|---|---|---|
| **Penalty Function** | None | $\mathbf{\lambda \sum_{j=1}^p \beta_j^2 = \lambda \|\beta\|_2^2}$ | $\mathbf{\lambda \sum_{j=1}^p |\beta_j| = \lambda \|\beta\|_1}$ |
| **Full Objective Function** | $\|Y - X\beta\|_2^2$ | $\|Y - X\beta\|_2^2 + \lambda \|\beta\|_2^2$ | $\|Y - X\beta\|_2^2 + \lambda \|\beta\|_1$ |
| **Analytical Solution** | $\hat{\beta} = (X^T X)^{-1} X^T Y$ | $\mathbf{\hat{\beta} = (X^T X + \lambda I)^{-1} X^T Y}$ | None (solved via Coordinate Descent) |
| **Matrix Invertibility** | Requires $(X^T X)$ non-singular | **Always invertible** for $\lambda > 0$ | Not matrix inversion based |
| **Feature Selection?** | No | **No** (coefficients shrink but $\ne 0$) | **Yes** (sparse coefficients; drives some to $0$) |
| **Geometric Boundary** | None | Hypersphere / circle | Cross-polytope / rhombus with sharp axes |
| **Best Used When** | $n \gg p$, no multicollinearity | Many correlated features of equal effect | A few dominant features among many noisy ones |

---

## 3.6 Logistic Regression

Used for binary classification tasks where $y \in \{0, 1\}$.

```text
    Probability P(y=1|x)
             1.0 +---------------------------------*********
                 |                               **
                 |                             **
             0.5 |---------------------------* (Threshold Decision Boundary)
                 |                         **
                 |                       **
             0.0 **********--------------------------------+
                                           z = theta^T x
```

### Core Mathematical Formulations:
1. **Sigmoid / Logistic Function**:
   $$\mathbf{\sigma(z) = \frac{1}{1 + e^{-z}} = \frac{e^z}{1 + e^z}}, \quad \text{where } z = \theta^T x$$
   - Maps any real number $z \in (-\infty, +\infty)$ into a valid probability $p \in (0, 1)$.
   - Derivative: $\sigma'(z) = \sigma(z)(1 - \sigma(z))$.
2. **Odds and Odds Ratio**:
   $$\mathbf{\text{Odds} = \frac{p}{1 - p} = \frac{P(y=1|x)}{P(y=0|x)}} \in (0, \infty)$$
3. **Logit (Log-Odds) Link Function**:
   $$\mathbf{\text{Logit}(p) = \ln\left( \frac{p}{1 - p} \right) = \theta^T x = \theta_0 + \theta_1 x_1 + \dots + \theta_p x_p}$$
4. **Decision Boundary**:
   $$\hat{y} = \begin{cases} 1 & \text{if } P(y=1|x) \ge 0.5 \iff \theta^T x \ge 0 \\ 0 & \text{if } P(y=1|x) < 0.5 \iff \theta^T x < 0 \end{cases}$$
5. **Cost Function: Binary Cross-Entropy Loss (Log-Loss)**:
   $$\mathbf{J(\theta) = -\frac{1}{m} \sum_{i=1}^m \left[ y^{(i)} \ln(\hat{y}^{(i)}) + (1 - y^{(i)}) \ln(1 - \hat{y}^{(i)}) \right]}$$
   - MSE is **non-convex** when combined with the sigmoid function (traps gradient descent in local minima).
   - Log-Loss is guaranteed to be **strictly convex**, ensuring convergence to the global minimum!

---

## 3.7 Optimization: Gradient Descent Algorithms

Updates parameters in the negative gradient direction:
$$\theta \leftarrow \theta - \alpha \nabla J(\theta)$$

```text
  BATCH GRADIENT DESCENT             STOCHASTIC (SGD)               MINI-BATCH GRADIENT DESCENT
+-------------------------+      +-------------------------+      +-------------------------+
| Uses ALL m samples/step |      | Uses 1 sample/step      |      | Uses b samples (32-256) |
| Smooth trajectory       |      | Highly noisy trajectory |      | Balanced path           |
| Slow on big data        |      | Fast, escapes minima    |      | GPU vector friendly     |
+-------------------------+      +-------------------------+      +-------------------------+
```

| Criterion | Batch Gradient Descent (BGD) | Stochastic Gradient Descent (SGD) | Mini-Batch Gradient Descent (MBGD) |
|---|---|---|---|
| **Data per Update** | Entire dataset of size $m$ | Exactly $1$ random sample | Mini-batch of size $b$ ($32 \le b \le 256$) |
| **Computational Cost per Step** | $\mathcal{O}(m \cdot p)$ (Heavy) | $\mathcal{O}(p)$ (Very fast) | $\mathcal{O}(b \cdot p)$ (Fast via SIMD/GPU) |
| **Convergence Behavior** | Smooth, direct trajectory to minimum | Fluctuates/oscillates vigorously around minimum | Smooth trajectory with slight stochastic noise |
| **Escape from Local Minima** | Prone to saddle points and local minima | High variance helps escape local minima | Good balance of stability and exploration |
| **Vectorization / Hardware** | Good | Poor (cannot vectorize over 1 sample) | **Optimal** for modern GPU/CPU caches |

---

## 3.8 Regression Evaluation Metrics

1. **Mean Absolute Error (MAE)**:
   $$\text{MAE} = \frac{1}{n} \sum_{i=1}^n |y_i - \hat{y}_i|$$
   - Same units as target $y$. Robust to extreme outliers.
2. **Mean Squared Error (MSE)**:
   $$\text{MSE} = \frac{1}{n} \sum_{i=1}^n (y_i - \hat{y}_i)^2$$
   - Units are squared. Severely penalizes large prediction errors.
3. **Root Mean Squared Error (RMSE)**:
   $$\text{RMSE} = \sqrt{\text{MSE}} = \sqrt{\frac{1}{n} \sum_{i=1}^n (y_i - \hat{y}_i)^2}$$
   - Same units as $y$; sensitive to outliers.
4. **Coefficient of Determination ($R^2$)**:
   $$\mathbf{R^2 = 1 - \frac{\text{SS}_{\text{res}}}{\text{SS}_{\text{tot}}} = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}}$$
   - Represents the percentage of variance in dependent variable $Y$ explained by features $X$.
   - **Fatal Flaw**: $R^2$ **never decreases** when additional predictors are added, even if they are pure random noise!
5. **Adjusted $R^2$**:
   $$\mathbf{\text{Adj } R^2 = 1 - \left[ \frac{(1 - R^2)(n - 1)}{n - p - 1} \right]}$$
   where $n =$ number of observations and $p =$ number of predictor features.
   - Penalizes model complexity; only increases if a newly added feature improves model fit beyond random chance.

---

# 6. Top High-Yield Exam Traps & Examiner Tips

1. ⚠️ **Bessel's Correction in Sample Covariance**:
   - In sample covariance and sample variance, always divide by **$n - 1$**, not $n$!
   - $\text{Cov}(X, Y) = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\mathbf{n - 1}}$.

2. ⚠️ **Tukey's Outlier Rule Boundaries**:
   - $\text{LIF} = Q_1 - 1.5 \times \text{IQR}$, $\text{UIF} = Q_3 + 1.5 \times \text{IQR}$.
   - If a data point equals exactly $Q_1 - 1.5 \times \text{IQR}$, it is **NOT** an outlier (it must fall strictly outside).

3. ⚠️ **Confusion Matrix Metric Inversions**:
   - **Precision**: Denominator is $\text{TP} + \mathbf{FP}$ (predicted positives).
   - **Recall**: Denominator is $\text{TP} + \mathbf{FN}$ (actual real positives).
   - *Mnemonic*: Preci**sion** $\to$ Predi**cted** positives!

4. ⚠️ **Ridge vs Lasso Analytical Invertibility**:
   - When asked why Ridge regression is preferred when predictors exceed sample size ($p > n$):
   - In OLS, $(X^T X)$ has rank at most $n < p \implies$ it is singular and cannot be inverted!
   - In Ridge, adding $\lambda I$ yields $(X^T X + \lambda I)$, which is **strictly positive definite** and **guaranteed invertible** for any $\lambda > 0$!

5. ⚠️ **Linear Regression vs Logistic Regression Cost Function**:
   - Never write MSE as the cost function for Logistic Regression.
   - State clearly: Combining sigmoid $\sigma(z)$ with MSE produces a **non-convex error surface** riddled with local minima. We must use **Binary Cross-Entropy (Log-Loss)** because it is strictly convex.
"""

def generate():
    with open(TARGET_PATH, "w", encoding="utf-8") as f:
        f.write(SUMMARY_CONTENT)
    print(f"Generated master summary at {TARGET_PATH} ({len(SUMMARY_CONTENT)} bytes)")

if __name__ == "__main__":
    generate()
