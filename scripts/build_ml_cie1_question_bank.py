#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ml_cie1_question_bank.py
Generates the complete Master CIE-1 Question Bank & Study Guide for Machine Learning (24IS51),
matching the interactive, high-yield architecture of ReactJS_CIE_Unit1-2_Study_Guide.html:
- Sticky Top Navigation Bar with Progress Bar (Cards Done tracker via localStorage)
- Instant Real-Time Search Filter
- 🧠 Self-Test Active Recall Mode (toggles answer visibility with Reveal button)
- Dark / Light Theme Toggle with Persistent Preference
- 🧭 Game Plan Compass (4-card strategy grid)
- 🔍 Past-Paper Analysis Matrix with Verdicts
- 🔥 Frequency & Priority Heat Board
- 📝 Interactive Part A · MCQs Quiz Engine with instant feedback and score tracking
- Question Cards with verified Gate Smashers YouTube pills, responsive SVG Exam Diagrams,
  Faculty PPT Slide screenshots, KaTeX step-by-step proofs, and common pitfalls
- 📐 Formula Cheat-Sheet (2-column quick reference)
- 🌙 Night-Before 30-Minute Revision Checklist
"""

import os
import sys
import json
import base64
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ML_JSON = os.path.join(ROOT, "data", "pyq", "ml.json")
OUT_ROOT = os.path.join(ROOT, "ML_CIE1_Question_Bank.html")
OUT_MAT = os.path.join(ROOT, "ML_Materials", "ML_CIE1_Question_Bank.html")

_scripts_dir = os.path.dirname(os.path.abspath(__file__))
if _scripts_dir not in sys.path:
    sys.path.insert(0, _scripts_dir)
from build_ml_diagrams import get_ml_exam_diagrams

def load_data():
    with open(ML_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

# 20 Ranked Curriculum Topics
ML_TOPICS = [
    {
        "id": "cm",
        "qid": "ml-q03",
        "rank": 1,
        "unit_num": 1,
        "title": "Confusion Matrix & Performance Metrics — Accuracy, Precision, Recall, F1-Score, Specificity with Numerical",
        "short_title": "Confusion Matrix & Metrics",
        "unit": "Unit 1 &middot; Data Analysis Part 1",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2026 Q2.a (6M)", "text": "CIE-1 &middot; Q2a &middot; 6M"},
            {"cls": "c26", "title": "SEE June/July 2026 Q1.b (8M)", "text": "SEE 2026 &middot; Q1b &middot; 8M"}
        ],
        "variants": "A binary classifier produces confusion matrix TP=85, FP=15, FN=10, TN=90. Calculate Accuracy, Precision, Recall, Specificity, F1-score &middot; When is Recall favored over Precision?",
        "warn": "In medical screening, FALSE NEGATIVES are fatal, so Recall (Sensitivity) is prioritized over Precision. For spam filtering, False Positives are worse, so Precision is prioritized."
    },
    {
        "id": "finds",
        "qid": "ml-q08",
        "rank": 2,
        "unit_num": 2,
        "title": "Concept Learning & Find-S Algorithm — Specific boundary generalization with EnjoySport dataset",
        "short_title": "Find-S Algorithm & Concept Learning",
        "unit": "Unit 2 &middot; Learning Theory",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2026 Q2.b (6M)", "text": "CIE-1 &middot; Q2b &middot; 6M"},
            {"cls": "c26", "title": "SEE June/July 2026 Q4.b (6M)", "text": "SEE 2026 &middot; Q4b &middot; 6M"}
        ],
        "variants": "Explain Concept Learning and the Find-S Algorithm &middot; Trace Find-S step-by-step on EnjoySport dataset &middot; Why does Find-S ignore negative training examples?",
        "warn": "Find-S ignores negative examples completely because it only generalizes the most specific hypothesis 'S'. State this limitation clearly in 6-mark answers."
    },
    {
        "id": "ce",
        "qid": "ml-q09",
        "rank": 3,
        "unit_num": 2,
        "title": "Candidate Elimination Algorithm — Version space, G and S boundary sets with EnjoySport step trace",
        "short_title": "Candidate Elimination Algorithm",
        "unit": "Unit 2 &middot; Learning Theory",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2026 Q3.b (6M)", "text": "CIE-1 &middot; Q3b &middot; 6M"},
            {"cls": "c26", "title": "SEE June/July 2026 Q3.b (8M)", "text": "SEE 2026 &middot; Q3b &middot; 8M"}
        ],
        "variants": "Explain the Candidate Elimination Algorithm in Concept Learning &middot; Trace G and S sets on given training examples &middot; What happens when training data is noisy?",
        "warn": "When a negative example arrives, generalize NONE of S, but specialize G to become minimally specific while remaining consistent with all positive examples seen so far."
    },
    {
        "id": "slrnum",
        "qid": "ml-q11",
        "rank": 4,
        "unit_num": 3,
        "title": "Simple Linear Regression Numerical — Hours studied vs Marks obtained with closed-form derivation",
        "short_title": "Linear Regression Numerical (Hours vs Marks)",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2026 Q1.c (3M)", "text": "CIE-1 &middot; Q1c &middot; 3M"},
            {"cls": "c25", "title": "SEE May 2023 Q1 (8M)", "text": "SEE 2023 &middot; Q1 &middot; 8M"}
        ],
        "variants": "Given hours studied (X) and marks (Y), calculate slope b1 and intercept b0 &middot; Predict marks for 7 hours of study &middot; Calculate R^2 coefficient of determination.",
        "warn": "Show all intermediate sum columns in a clear table: X, Y, (X - X_bar), (Y - Y_bar), and their products. Slope formula is b1 = Sum((X - X_bar)(Y - Y_bar)) / Sum((X - X_bar)^2)."
    },
    {
        "id": "slrder",
        "qid": "ml-q12",
        "rank": 5,
        "unit_num": 3,
        "title": "Ordinary Least Squares (OLS) Derivation — Closed-form formulas for slope (b1) and intercept (b0)",
        "short_title": "OLS Slope & Intercept Derivation",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "must",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c25", "title": "SEE May 2023 Q1 (10M)", "text": "SEE 2023 &middot; Q1 &middot; 10M"},
            {"cls": "cie", "title": "Faculty Lecture PPT Chapter 5.1", "text": "CIE-1 Core Focus &middot; 8M"}
        ],
        "variants": "Derive the closed-form formulas for slope and intercept by minimizing Sum of Squared Errors (SSE) using partial derivatives &middot; Set dSSE/db0 = 0 and dSSE/db1 = 0.",
        "warn": "Set up SSE = Sum(yi - (b0 + b1*xi))^2. Differentiating with respect to b0 gives b0 = y_bar - b1*x_bar. Substitute this into the b1 equation to solve."
    },
    {
        "id": "bv",
        "qid": "ml-q10",
        "rank": 6,
        "unit_num": 2,
        "title": "Bias-Variance Tradeoff &amp; Model Complexity — Underfitting, Overfitting, Decomposition &amp; Optimal Spot",
        "short_title": "Bias-Variance Tradeoff",
        "unit": "Unit 2 &middot; Learning Theory",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2026 Q3.a (6M)", "text": "CIE-1 &middot; Q3a &middot; 6M"},
            {"cls": "c26", "title": "SEE June/July 2026 Q1.c (6M)", "text": "SEE 2026 &middot; Q1c &middot; 6M"},
            {"cls": "c26", "title": "SEE June/July 2026 Q2.b (7M)", "text": "SEE 2026 &middot; Q2b &middot; 7M"}
        ],
        "variants": "Explain how Bias and Variance change with model complexity &middot; Draw the U-shaped total error curve &middot; Define reducible vs irreducible error.",
        "warn": "Total Expected Error = Bias^2 + Variance + Irreducible Error (&sigma;^2). High bias = underfitting; high variance = overfitting."
    },
    {
        "id": "reg",
        "qid": "ml-q14",
        "rank": 7,
        "unit_num": 3,
        "title": "Regularization in Regression — Ridge (L2 penalty) vs Lasso (L1 penalty) and Elastic Net",
        "short_title": "Ridge vs Lasso Regularization",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Faculty docx Linear & Ridge Regression", "text": "CIE-1 Core Focus &middot; 8M"},
            {"cls": "c26", "title": "NPTEL Regression Week 2", "text": "Exam Question Bank &middot; 8M"}
        ],
        "variants": "Explain the need for regularization in regression &middot; Differentiate Ridge (L2) and Lasso (L1) regression mathematically &middot; Why does Lasso perform feature selection?",
        "warn": "Lasso uses diamond-shaped L1 constraint contours that intersect axes at sharp corners, forcing coefficients to exactly zero (sparse feature selection). Ridge shrinks coefficients close to zero but never exactly zero."
    },
    {
        "id": "logreg",
        "qid": "ml-q15",
        "rank": 8,
        "unit_num": 3,
        "title": "Logistic Regression vs Linear Regression — Sigmoid Function, Odds Ratio, Logit &amp; Cross-Entropy Loss",
        "short_title": "Logistic vs Linear Regression",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2026 Q2.c (3M)", "text": "CIE-1 &middot; Q2c &middot; 3M"},
            {"cls": "c25", "title": "SEE May 2023 Q1 (6M)", "text": "SEE 2023 &middot; Q1 &middot; 6M"}
        ],
        "variants": "Differentiate Logistic Regression and Linear Regression &middot; Why can Linear Regression not be used for binary classification? &middot; Explain the Sigmoid activation.",
        "warn": "Linear regression predictions are unbounded (-&infin; to +&infin;) and sensitive to outliers. Logistic regression squashes outputs between [0, 1] via &sigma;(z) = 1 / (1 + e^-z)."
    },
    {
        "id": "supunsup",
        "qid": "ml-q01",
        "rank": 9,
        "unit_num": 1,
        "title": "Supervised vs Unsupervised vs Reinforcement Learning — Definitions, Paradigms &amp; Real-World Examples",
        "short_title": "Supervised vs Unsupervised Learning",
        "unit": "Unit 1 &middot; Introduction",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2026 Q1.a (6M)", "text": "CIE-1 &middot; Q1a &middot; 6M"},
            {"cls": "c26", "title": "SEE June/July 2026 Q2.a (7M)", "text": "SEE 2026 &middot; Q2a &middot; 7M"}
        ],
        "variants": "Explain the difference between Supervised and Unsupervised Learning &middot; Differentiate Classification vs Regression &middot; Give real-world examples for each paradigm.",
        "warn": "Supervised learning learns mapping f: X &rarr; Y from labeled pairs. Unsupervised learning discovers latent patterns/clusters from unlabeled data X without ground truth Y."
    },
    {
        "id": "pca",
        "qid": "ml-q06",
        "rank": 10,
        "unit_num": 2,
        "title": "Principal Component Analysis (PCA) — Eigenvalues and Eigenvectors of 2x2 Covariance Matrix with Numerical",
        "short_title": "PCA & Eigenvalues Numerical",
        "unit": "Unit 2 &middot; Data Analysis Part 2",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-2 2026 Q2.c (6M)", "text": "CIE-2 &middot; Q2c &middot; 6M"},
            {"cls": "c26", "title": "SEE June/July 2026 Q9.a (7M)", "text": "SEE 2026 &middot; Q9a &middot; 7M"}
        ],
        "variants": "Given covariance matrix C = [[4, 2], [2, 3]], find eigenvalues and principal eigenvectors &middot; Calculate proportion of variance explained by the first principal component.",
        "warn": "Solve characteristic equation det(C - &lambda;I) = 0 &rArr; &lambda;^2 - 7&lambda; + 8 = 0. The larger eigenvalue corresponds to PC1 capturing maximum variance."
    },
    {
        "id": "designsys",
        "qid": "ml-q07",
        "rank": 11,
        "unit_num": 2,
        "title": "Designing a Learning System — Tom Mitchell's 5-step methodology (Checkers Game Walkthrough)",
        "short_title": "Designing a Learning System (Mitchell)",
        "unit": "Unit 2 &middot; Learning Theory",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "c25", "title": "SEE May 2023 Q2 (10M)", "text": "SEE 2023 &middot; Q2 &middot; 10M"},
            {"cls": "cie", "title": "Unit-1 QB Q2a & Q2b (10M)", "text": "Unit-1 QB &middot; 10M"}
        ],
        "variants": "Describe the 5-step methodology for designing a learning system using Checkers game: (1) Training Experience, (2) Target Function, (3) Target Representation, (4) Learning Algorithm, (5) Final Design.",
        "warn": "Remember Mitchell's formal definition: A computer program learns from Experience E with respect to Task T and Performance P if P at task T improves with E."
    },
    {
        "id": "pipeline",
        "qid": "ml-q02",
        "rank": 12,
        "unit_num": 1,
        "title": "Machine Learning 7-Step Pipeline — Data Collection to Model Deployment &amp; Monitoring",
        "short_title": "7-Step ML Process Pipeline",
        "unit": "Unit 1 &middot; Introduction",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE June/July 2026 Q1.a (6M)", "text": "SEE 2026 &middot; Q1a &middot; 6M"},
            {"cls": "c24", "title": "SEE July 2024 Q1 (6M)", "text": "SEE 2024 &middot; Q1 &middot; 6M"}
        ],
        "variants": "Describe the complete 7-step machine learning process pipeline &middot; Draw diagram showing data preparation, feature engineering, model training, and evaluation.",
        "warn": "Emphasize that the ML pipeline is iterative with feedback loops (model evaluation often triggers re-feature engineering or hyperparameter tuning)."
    },
    {
        "id": "dissim",
        "qid": "ml-q05",
        "rank": 13,
        "unit_num": 2,
        "title": "Attribute Types &amp; Dissimilarity Computation — Nominal, Symmetric/Asymmetric Binary, Ordinal &amp; Numeric",
        "short_title": "Data Dissimilarity & Attribute Types",
        "unit": "Unit 2 &middot; Data Analysis Part 2",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2026 Q1.b (6M)", "text": "CIE-1 &middot; Q1b &middot; 6M"},
            {"cls": "c26", "title": "SEE June/July 2026 Q3.a (6M)", "text": "SEE 2026 &middot; Q3a &middot; 6M"}
        ],
        "variants": "Explain how dissimilarity is computed for Ordinal, Nominal, and Binary attributes &middot; Show formula for mapping ordinal ranks r_if to normalized range [0, 1].",
        "warn": "For ordinal attributes with M levels: replace rank r with z_if = (r_if - 1) / (M_f - 1), then compute Euclidean distance on z_if."
    },
    {
        "id": "covar",
        "qid": "ml-q04",
        "rank": 14,
        "unit_num": 1,
        "title": "Covariance &amp; Pearson's Correlation Coefficient — Mathematical Formulas, Bounds [-1, +1] &amp; Numerical",
        "short_title": "Covariance & Pearson's Correlation",
        "unit": "Unit 1 &middot; Data Analysis Part 1",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Faculty Docx Problem 1 & 3", "text": "CIE-1 Core Focus &middot; 6M"}
        ],
        "variants": "Define Covariance and Pearson's Correlation Coefficient &middot; Given dataset X={2,4,6}, Y={3,5,7}, calculate Cov(X,Y) and r_xy &middot; Differentiate Covariance and Correlation.",
        "warn": "Covariance indicates direction only and depends on units of measurement; Pearson's correlation r is normalized by standard deviations, making it scale-invariant between -1 and +1."
    },
    {
        "id": "mlr",
        "qid": "ml-q13",
        "rank": 15,
        "unit_num": 3,
        "title": "Multiple Linear Regression — Matrix Notation Y = Xb + e, Normal Equations, OLS Estimator &amp; Assumptions",
        "short_title": "Multiple Linear Regression in Matrix Form",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "med",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE June/July 2026 Q5.a (8M)", "text": "SEE 2026 &middot; Q5a &middot; 8M"}
        ],
        "variants": "Formulate Multiple Linear Regression in matrix form Y = X&beta; + &epsilon; &middot; Derive the OLS normal equations (X^T X)&beta; = X^T Y &middot; State Gauss-Markov assumptions.",
        "warn": "The design matrix X must have full column rank so that (X^T X) is non-singular and invertible; otherwise multicollinearity prevents unique OLS solutions."
    },
    {
        "id": "gd",
        "qid": "ml-q18",
        "rank": 16,
        "unit_num": 3,
        "title": "Gradient Descent Optimization — Batch, Stochastic (SGD), and Mini-Batch with Learning Rate &alpha;",
        "short_title": "Gradient Descent Optimization",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Faculty Lecture PPT Chapter 5.2", "text": "CIE-1 Core Focus &middot; 7M"}
        ],
        "variants": "Explain Gradient Descent optimization for Linear Regression &middot; Compare Batch GD, Stochastic GD (SGD), and Mini-batch GD in a comparison table.",
        "warn": "Weight update formula is w := w - &alpha; &nabla;J(w). If &alpha; is too large, the algorithm diverges/overshoots; if too small, convergence is excessively slow."
    },
    {
        "id": "metrics",
        "qid": "ml-q19",
        "rank": 17,
        "unit_num": 3,
        "title": "Regression Evaluation Metrics — MSE, RMSE, MAE, R^2, and Adjusted R^2 Mathematical Formulations",
        "short_title": "Regression Metrics (MSE, RMSE, R^2)",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "c25", "title": "SEE May 2023 Q1 (7M)", "text": "SEE 2023 &middot; Q1 &middot; 7M"}
        ],
        "variants": "Define and compare MSE, RMSE, MAE, R^2, and Adjusted R^2 &middot; Why is RMSE preferred over MSE? &middot; When does R^2 give misleading results?",
        "warn": "R^2 always increases or stays constant as new features are added even if they are irrelevant; Adjusted R^2 penalizes superfluous degrees of freedom."
    },
    {
        "id": "boxplot",
        "qid": "ml-q20",
        "rank": 18,
        "unit_num": 1,
        "title": "Five-Number Summary &amp; Outlier Detection — Min, Q1, Median, Q3, Max, and 1.5xIQR Rule with Numerical",
        "short_title": "Boxplot & 1.5xIQR Outlier Rule",
        "unit": "Unit 1 &middot; Data Analysis Part 1",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Sridhar & Vijayalakshmi Ch. 2.4", "text": "CIE-1 Core Focus &middot; 6M"}
        ],
        "variants": "Explain Five-Number Summary and Outlier Detection using 1.5*IQR rule &middot; Given dataset [10, 12, 14, 15, 17, 18, 20, 22, 50], identify outliers mathematically.",
        "warn": "IQR = Q3 - Q1. Lower fence = Q1 - 1.5*IQR; Upper fence = Q3 + 1.5*IQR. Any observation outside [Lower, Upper] is flagged as an outlier."
    },
    {
        "id": "poly",
        "qid": "ml-q17",
        "rank": 19,
        "unit_num": 3,
        "title": "Polynomial Regression — Non-linear feature expansion using linear model parameters &amp; Overfitting",
        "short_title": "Polynomial Regression",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c24", "title": "SEE July 2024 Q3 (6M)", "text": "SEE 2024 &middot; Q3 &middot; 6M"}
        ],
        "variants": "What is Polynomial Regression? How is it implemented using linear regression techniques? &middot; Explain why higher-degree polynomials lead to overfitting.",
        "warn": "Polynomial regression is still a linear model because it is linear in the parameters &beta;, even though it is non-linear with respect to the input feature x."
    },
    {
        "id": "sigmoid",
        "qid": "ml-q16",
        "rank": 20,
        "unit_num": 3,
        "title": "Sigmoid Activation, Odds Ratio &amp; Logit Function — Mathematical Derivation and Sigmoid curve",
        "short_title": "Sigmoid, Odds Ratio & Logit",
        "unit": "Unit 3 &middot; Regression Analysis",
        "unit_short": "Unit 3",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Faculty docx Logistic Regression", "text": "CIE-1 Core Focus &middot; 6M"}
        ],
        "variants": "Explain Sigmoid function, Odds Ratio, and Logit formula &middot; Derive the Logit link function log(p / (1 - p)) = w^T x from the sigmoid probability equation.",
        "warn": "Odds ratio is p / (1 - p). Logit is ln(Odds). When probability p = 0.5, Odds = 1 and Logit = 0 (the classification decision boundary)."
    }
]

# Verified Gate Smashers YouTube Video Links (Accurately Mapped)
GATE_SMASHERS_ML = {
    # Unit 1
    "ml-q01": {
        "title": "Lec-23: Supervised vs Unsupervised learning with real life example",
        "url": "https://www.youtube.com/watch?v=fM8XdC1EweU"
    },
    "ml-q02": {
        "title": "New to ML? Follow These Steps to Build Any Machine Learning Model",
        "url": "https://www.youtube.com/watch?v=fmxmNwAB0_Y"
    },
    "ml-q03": {
        "title": "Confusion Matrix: TP, TN, FP & FN Explained",
        "url": "https://www.youtube.com/watch?v=PANwXKeyoP0"
    },
    "ml-q04": {
        "title": "Lec-27: Pearson's Correlation Coefficient | Supervised Learning",
        "url": "https://www.youtube.com/watch?v=9Zzqb82lkcU"
    },
    "ml-q05": {
        "title": "Lec-7: Distance Measures & kNN Classification with Real Life Example",
        "url": "https://www.youtube.com/watch?v=O1nWXTXcCwI"
    },
    "ml-q20": {
        "title": "Lec-20: Anomalies & Outliers in Data Mining",
        "url": "https://www.youtube.com/watch?v=jhqLc50MpTI"
    },
    # Unit 2
    "ml-q06": {
        "title": "Lec-46: Principal Component Analysis (PCA) Explained",
        "url": "https://www.youtube.com/watch?v=Dv-Kk7PDEas"
    },
    "ml-q10": {
        "title": "Lec-43: Bias & Variance Tradeoff Explained: How to Fix Overfitting & Underfitting?",
        "url": "https://www.youtube.com/watch?v=O-qONAxkvK0"
    },
    # Unit 3
    "ml-q11": {
        "title": "Lec-4: Linear Regression with Real life examples & Calculations",
        "url": "https://www.youtube.com/watch?v=zUQr6HAAKp4"
    },
    "ml-q12": {
        "title": "Lec-3: Introduction to Regression with Real Life Examples",
        "url": "https://www.youtube.com/watch?v=cHT-qLnRm0E"
    },
    "ml-q13": {
        "title": "Lec-39: Multiple Linear Regression (MLR) | Machine Learning",
        "url": "https://www.youtube.com/watch?v=5nJHkOePfcA"
    },
    "ml-q14": {
        "title": "Ridge and Lasso Regression | Machine Learning",
        "url": "https://www.youtube.com/watch?v=9hU2RZ_Y3DA"
    },
    "ml-q15": {
        "title": "Lec-6: Linear Regression Vs. Logistic Regression | Supervised Learning",
        "url": "https://www.youtube.com/watch?v=BVP1EDKb6_g"
    },
    "ml-q16": {
        "title": "Lec-5: Logistic Regression & Sigmoid Function with Simplest Example",
        "url": "https://www.youtube.com/watch?v=r8OjlgWpAI0"
    },
    "ml-q18": {
        "title": "Introduction to Gradient Descent | How Models Minimize Loss",
        "url": "https://www.youtube.com/watch?v=vtOI7NgXMQQ"
    },
    "ml-q19": {
        "title": "Lec-38: Mean Squared Error (MSE) | Machine Learning",
        "url": "https://www.youtube.com/watch?v=nuVFE_KaEz4"
    }
}

# Verified Faculty PPT Slide Images
ML_SLIDE_SPECS = {
    "ml-q04": [
        ("notes/ml/recent-notes/ml-ch5-regression-problems-solutions.pdf", 15, "Unit 1 PPT &middot; slide 15 &mdash; Pearson Correlation Calculation Table")
    ],
    "ml-q07": [
        ("notes/ml/recent-notes/ml-ch3-basic-concepts-of-learning.pdf", 5, "Unit 2 PPT &middot; slide 5 &mdash; Design of a Learning System: Task T, Experience E, Performance P Framework")
    ],
    "ml-q08": [
        ("notes/ml/recent-notes/ml-ch3-basic-concepts-of-learning.pdf", 8, "Unit 2 PPT &middot; slide 8 &mdash; EnjoySport Concept Learning Training Data Table")
    ],
    "ml-q09": [
        ("notes/ml/recent-notes/ml-ch3-basic-concepts-of-learning.pdf", 14, "Unit 2 PPT &middot; slide 14 &mdash; Candidate-Elimination: Version Space Dual Boundaries S and G")
    ],
    "ml-q11": [
        ("notes/ml/recent-notes/ml-ch5-regression-problems-solutions.pdf", 35, "Unit 3 PPT &middot; slide 35 &mdash; Linear Regression Worked Problem: Slope &amp; Intercept Calculation Table")
    ],
    "ml-q20": [
        ("notes/ml/recent-notes/ml-ch2-understanding-data.pdf", 30, "Unit 1 PPT &middot; slide 30 &mdash; Five-Point Summary and Box Plot Anatomy")
    ]
}

_slide_cache = {}

def get_slide_html(pdf_rel, page_num, caption):
    cache_key = (pdf_rel, page_num)
    if cache_key in _slide_cache:
        b64 = _slide_cache[cache_key]
    else:
        pdf_path = os.path.join(ROOT, pdf_rel)
        if not os.path.exists(pdf_path):
            return ""
        try:
            doc = fitz.open(pdf_path)
            if page_num < 1 or page_num > len(doc):
                return ""
            page = doc.load_page(page_num - 1)
            pix = page.get_pixmap(dpi=110)
            img_bytes = pix.tobytes(output="jpeg", jpg_quality=75)
            b64 = base64.b64encode(img_bytes).decode('ascii')
            _slide_cache[cache_key] = b64
        except Exception:
            return ""
            
    return f'<figure><img loading="lazy" alt="{caption}" src="data:image/jpeg;base64,{b64}"><figcaption>{caption}</figcaption></figure>'

def format_ml_answer(ans):
    if not isinstance(ans, dict):
        return str(ans)
    
    html_parts = []
    order = [
        'overview', 'definition', 'definitions', 'concept_learning_def', 'mitchell_definition', 
        'five_number_summary', 'given', 'given_data', 'given_calculation',
        'derivation', 'derivation_b0', 'derivation_b1', 'model_equation', 'cost_function', 
        'objective', 'algorithm', 'find_s_algorithm', 'candidate_elimination_algorithm',
        'matrix_formulation', 'normal_equations', 'properties', 'key_points', 
        'ridge_regression', 'lasso_regression', 'comparison_table', 'comparison', 
        'seven_steps', 'modules', 'step_trace', 'worked_example', 'calculation', 
        'step_by_step_calculation', 'numerical_solution', 'prediction', 
        'pros_and_cons', 'advantages_disadvantages', 'when_to_use', 'conclusion'
    ]
    
    handled = set()
    for key in order:
        if key in ans:
            handled.add(key)
            val = ans[key]
            title = key.replace('_', ' ').title()
            
            if isinstance(val, dict):
                html_parts.append(f'<h4>{title}</h4>')
                if 'headers' in val and 'rows' in val:
                    h_tr = "".join([f'<th>{h}</th>' for h in val['headers']])
                    r_trs = "".join([f'<tr>{"".join([f"<td>{c}</td>" for c in row])}</tr>' for row in val['rows']])
                    html_parts.append(f'<div class="tscroll"><table><thead><tr>{h_tr}</tr></thead><tbody>{r_trs}</tbody></table></div>')
                else:
                    for subk, subv in val.items():
                        html_parts.append(f'<p><strong>{subk.title()}:</strong> {subv}</p>')
            elif isinstance(val, list):
                html_parts.append(f'<h4>{title}</h4>')
                lis = "".join([f'<li>{item}</li>' for item in val])
                html_parts.append(f'<ul>{lis}</ul>')
            elif isinstance(val, str):
                html_parts.append(f'<h4>{title}</h4><p>{val}</p>')
                
    for key, val in ans.items():
        if key not in handled:
            title = key.replace('_', ' ').title()
            if isinstance(val, dict):
                html_parts.append(f'<h4>{title}</h4>')
                if 'headers' in val and 'rows' in val:
                    h_tr = "".join([f'<th>{h}</th>' for h in val['headers']])
                    r_trs = "".join([f'<tr>{"".join([f"<td>{c}</td>" for c in row])}</tr>' for row in val['rows']])
                    html_parts.append(f'<div class="tscroll"><table><thead><tr>{h_tr}</tr></thead><tbody>{r_trs}</tbody></table></div>')
                else:
                    for subk, subv in val.items():
                        html_parts.append(f'<p><strong>{subk.title()}:</strong> {subv}</p>')
            elif isinstance(val, list):
                html_parts.append(f'<h4>{title}</h4>')
                lis = "".join([f'<li>{item}</li>' for item in val])
                html_parts.append(f'<ul>{lis}</ul>')
            elif isinstance(val, str):
                html_parts.append(f'<h4>{title}</h4><p>{val}</p>')
            
    return '\n'.join(html_parts)

TOPIC_AIDS = {
    "cm": {
        "analogy": "🗣️ <b>Airport Security / Cancer Screening:</b> A false alarm (False Positive) is an inconvenience, but a missed bomb or cancer (False Negative) is fatal. That is why in medical screening, <b>Recall (Sensitivity)</b> is prioritized over Precision.",
        "mnemo": "Accuracy = (TP + TN) / All · Recall = TP / (TP + FN) · Precision = TP / (TP + FP) · F1 = 2PR / (P + R)",
        "tip": "Draw the 2×2 grid with clear predicted vs actual axis labels. Show every fraction before writing decimal values."
    },
    "finds": {
        "analogy": "🗣️ <b>Cautious Detective:</b> Starts believing no one is a suspect (most specific hypothesis $S_0 = \\langle \\emptyset, \\emptyset, \\dots \\rangle$), updates only upon seeing indisputable positive proof, and completely ignores all negative evidence.",
        "mnemo": "Start at Specific S₀ = <∅, ∅, ∅, ∅> → Generalize on POSITIVE examples only → Ignore NEGATIVE examples completely",
        "tip": "Explain clearly why Find-S ignores negative rows: because S is already maximally specific and consistent with all previous positive examples, negative examples can never force S to generalize."
    },
    "ce": {
        "analogy": "🗣️ <b>Bracket Tournament:</b> The Specific boundary ($S$) climbs up from the bottom, while the General boundary ($G$) steps down from the top, sandwiching the true concept inside the Version Space.",
        "mnemo": "Positive instance: Generalize S (keep consistent with G) · Negative instance: Specialize G (keep consistent with S)",
        "tip": "When specializing G on a negative example, ensure each candidate in G remains more general than the current S hypothesis."
    },
    "slrnum": {
        "analogy": "🗣️ <b>Best-Fit Balance Beam:</b> The linear regression line pivots at the exact sample centroid $(\\bar{x}, \\bar{y})$ so that positive and negative residuals perfectly balance to zero.",
        "mnemo": "Slope b₁ = Σ(x - x̄)(y - ȳ) / Σ(x - x̄)² · Intercept b₀ = ȳ - b₁·x̄ · Predicted ŷ = b₀ + b₁·x",
        "tip": "Tabulate all intermediate columns cleanly: x, y, (x - x̄), (y - ȳ), (x - x̄)(y - ȳ), and (x - x̄)². Show totals at the bottom of the table."
    },
    "slrder": {
        "analogy": "🗣️ <b>Valley Bottom:</b> Sum of Squared Errors $S(\\beta_0, \\beta_1)$ forms a parabolic bowl. Setting partial derivatives to zero finds the unique bottom of the bowl with zero slope.",
        "mnemo": "Step 1: ∂S/∂b₀ = 0 ⇒ b₀ = ȳ - b₁·x̄ · Step 2: ∂S/∂b₁ = 0 ⇒ substitute b₀ ⇒ solve b₁",
        "tip": "Remember to differentiate with respect to b₀ first. Substituting b₀ into the b₁ derivative eliminates one variable immediately."
    },
    "bv": {
        "analogy": "🗣️ <b>Archery Target:</b> High Bias = consistently hitting the wrong corner (rigid / underfitting). High Variance = arrows scattered wildly all over (erratic / overfitting). Optimal spot = bullseye with minimum total error.",
        "mnemo": "Total Expected Error = Bias² + Variance + σ² (irreducible noise) · U-shaped total error curve",
        "tip": "Draw the U-shaped total error curve with model complexity on the x-axis. Label Underfitting on the left, Overfitting on the right, and the minimum error vertex."
    },
    "reg": {
        "analogy": "🗣️ <b>Ball vs Diamond:</b> Lasso's diamond-shaped constraint has sharp corners on the coordinate axes where contours make contact, forcing coefficients to exactly 0 (sparsity / feature selection). Ridge's round circle pulls weights close to 0 without touching axes.",
        "mnemo": "Lasso = L1 = |w| = Diamond = Automatic Feature Selection · Ridge = L2 = w² = Circle = Weight Shrinkage",
        "tip": "Draw the 2D contour diagram showing circular contours of RSS touching the diamond L1 vertex on an axis and the circular L2 boundary off-axis."
    },
    "logreg": {
        "analogy": "🗣️ <b>Dimmer vs Probability Switch:</b> Linear regression is an unbounded ruler ($-\\infty$ to $+\\infty$), making it predict absurd probabilities like $1.8$ or $-0.4$. Logistic regression bends the line into an S-curve bounded between $0$ and $1$.",
        "mnemo": "Linear: continuous y ∈ [-∞, +∞] · Logistic: class probability p ∈ [0, 1] via Sigmoid σ(z) = 1 / (1 + e⁻ᶻ)",
        "tip": "Explain why MSE cannot be used in logistic regression: it leads to a non-convex loss function with multiple local minima. Cross-Entropy loss is convex."
    },
    "supunsup": {
        "analogy": "🗣️ <b>Teacher with Answer Key vs Treasure Hunt:</b> Supervised learning trains with labeled examples $(x, y)$. Unsupervised learning explores unlabeled data $x$ to discover intrinsic clusters. Reinforcement learning learns through trial-and-error rewards.",
        "mnemo": "Supervised = Labeled (X, Y) · Unsupervised = Unlabeled (X) · Reinforcement = State-Action-Reward interactions",
        "tip": "Use a clear comparison table with 4 columns: Attribute, Supervised, Unsupervised, Reinforcement Learning."
    },
    "pca": {
        "analogy": "🗣️ <b>Finding the Best Shadow Angle:</b> Rotating a 3D object to find the 2D projection angle that casts the widest shadow (preserves maximum variance and information).",
        "mnemo": "det(C - λI) = 0 → Find roots λ₁ ≥ λ₂ → Principal Component PC1 along eigenvector of λ₁ → Variance % = λ₁ / Σλ",
        "tip": "Show characteristic polynomial: λ² - Tr(C)·λ + det(C) = 0. Verify that λ₁ + λ₂ equals the trace of matrix C."
    },
    "designsys": {
        "analogy": "🗣️ <b>Checkers Master & Apprentice:</b> Experiment Generator sets up practice board states &rarr; Performance System plays moves &rarr; Critic evaluates final game outcome &rarr; Generalizer adjusts board evaluation weights via LMS.",
        "mnemo": "Mitchell Definition: T-E-P Framework · 4 Modules: Experiment Generator → Performance System → Critic → Generalizer",
        "tip": "Memorize Mitchell's exact quote: A computer program learns from Experience E with respect to Task T and Performance P if P at T improves with E."
    },
    "pipeline": {
        "analogy": "🗣️ <b>Gourmet Cooking:</b> Data Collection (raw ingredients) &rarr; Data Cleaning (washing/prepping) &rarr; Feature Engineering (slicing) &rarr; Model Training (cooking) &rarr; Model Evaluation (tasting) &rarr; Deployment (serving) &rarr; Monitoring (feedback).",
        "mnemo": "Collect → Clean → Engineer Features → Train Model → Evaluate → Deploy → Monitor (with feedback loops)",
        "tip": "Emphasize that the pipeline is not a one-way street: evaluation metrics regularly trigger feedback loops back to feature engineering or model selection."
    },
    "dissim": {
        "analogy": "🗣️ <b>Normalizing Letter Grades:</b> Before calculating distance between ranks (Fair=1, Good=2, Excellent=3), map ranks equally onto $[0, 1]$ so that Fair=0.0, Good=0.5, Excellent=1.0.",
        "mnemo": "Ordinal normalization: z_if = (r_if - 1) / (M_f - 1) ∈ [0, 1] · Dissimilarity: d(i, j) = |z_i - z_j|",
        "tip": "Write the 3-step pipeline: (1) Replace categorical state with integer rank, (2) Normalize to [0, 1], (3) Compute Manhattan/Euclidean distance."
    },
    "covar": {
        "analogy": "🗣️ <b>Height vs Shoe Size:</b> Covariance tells you both grow together (positive sign) but gives arbitrary units. Pearson's $r$ divides by standard deviations to create an absolute scale between $-1$ and $+1$.",
        "mnemo": "Cov(X, Y) = Σ(x - x̄)(y - ȳ) / (n - 1) · Pearson's r = Cov(X, Y) / (s_x · s_y) ∈ [-1, +1]",
        "tip": "State clearly that Covariance is sensitive to units and scale, whereas Pearson's r is dimensionless and bounded between -1 and +1."
    },
    "mlr": {
        "analogy": "🗣️ <b>Orthogonal Shadow:</b> Multiple linear regression projects the observed target vector $Y$ perpendicularly onto the hyperplane spanned by feature matrix $X$.",
        "mnemo": "Model: Y = Xβ + ε · Normal Equations: (XᵀX)β = XᵀY · OLS Estimator: β̂ = (XᵀX)⁻¹ XᵀY",
        "tip": "Mention the Gauss-Markov theorem: OLS is the Best Linear Unbiased Estimator (BLUE) when errors are homoscedastic and uncorrelated."
    },
    "gd": {
        "analogy": "🗣️ <b>Descent in Thick Fog:</b> Take steps downhill proportional to slope steepness. Step size (learning rate $\\alpha$) too large &rarr; stumble across ravine (divergence); too small &rarr; takes hours to reach the bottom.",
        "mnemo": "Parameter Update: w := w - α · ∇J(w) · Batch GD (all N) vs Stochastic GD (1 sample) vs Mini-Batch (batch 32-64)",
        "tip": "Draw the elliptical loss contours showing the smooth trajectory of Batch GD vs the zig-zag oscillation of SGD."
    },
    "metrics": {
        "analogy": "🗣️ <b>Error Rulers:</b> MSE heavily penalizes large blunders (squared errors); RMSE brings numbers back to original units (Marks); $R^2$ measures fraction of total variance explained by regression line.",
        "mnemo": "MSE = Σ(y - ŷ)² / n · RMSE = √MSE · R² = 1 - (SS_res / SS_tot) = Explained Variance / Total Variance",
        "tip": "Highlight that R² can give misleading confidence when adding useless features; Adjusted R² includes a penalty for additional degrees of freedom."
    },
    "boxplot": {
        "analogy": "🗣️ <b>Security Perimeter:</b> The middle 50% of data lives inside the box ($IQR = Q_3 - Q_1$). Anyone standing beyond $1.5 \\times IQR$ outside the fences is flagged as an outlier.",
        "mnemo": "Five-Number Summary: Min, Q1, Median (Q2), Q3, Max · IQR = Q3 - Q1 · Fences: [Q1 - 1.5·IQR, Q3 + 1.5·IQR]",
        "tip": "Always sort data in ascending order first before computing median and quartiles. Show calculation of IQR and both fence boundaries."
    },
    "poly": {
        "analogy": "🗣️ <b>Bending a Stiff Wire:</b> Adding powers $x^2, x^3$ as new features lets a linear model fit curved relationships. If the degree is too high, the curve wiggles violently between sample points (overfitting).",
        "mnemo": "Model: y = β₀ + β₁x + β₂x² + ... + β_d·xᵈ · Linear in parameters β, non-linear in input feature x",
        "tip": "Emphasize that Polynomial Regression is still classified as a Linear Model because it is linear in parameters β."
    },
    "sigmoid": {
        "analogy": "🗣️ <b>Betting Odds to Probability:</b> Probability $p$ is confined to $[0, 1]$; Odds $\\frac{p}{1-p}$ ranges from $0$ to $\\infty$; Log-Odds (Logit) stretches from $-\\infty$ to $+\\infty$, perfectly matching a linear model $w^T x$.",
        "mnemo": "Sigmoid: σ(z) = 1 / (1 + e⁻ᶻ) · Odds = p / (1 - p) · Logit = ln(Odds) = ln(p / (1 - p)) = wᵀx",
        "tip": "Show that when probability p = 0.5, Odds = 1.0, and Logit = 0.0, which forms the linear decision boundary wᵀx = 0."
    }
}

PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Machine Learning (24IS51) — CIE-1 Exam Study Guide & Model Answers</title>

<!-- KaTeX for high-fidelity mathematical typesetting -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="./assets/katex/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="./assets/katex/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>

<style>
:root{
  --bg:#f4f6fb; --card:#ffffff; --ink:#1b2236; --muted:#5b6784; --line:#e2e7f1;
  --brand:#059669; --brand2:#0284c7; --accent:#f59e0b; --good:#16a34a; --bad:#dc2626;
  --codebg:#0f172a; --codeink:#e2e8f0; --chip:#eaf0ff; --warn:#fffbeb; --warnline:#fde68a;
  --must:#dc2626; --high:#ea580c; --med:#16a34a; --cie:#dc2626; --c24:#6366f1; --c25:#0d9488; --c26:#d97706;
  --yt:#ef4444;

  /* Complete Design & SVG Tokens (Light) */
  --surface:#ffffff;--surface-alt:#f1f5f9;--bg-card:#ffffff;--bg-primary:#ffffff;--bg-secondary:#f8fafc;--bg-soft:#f1f5f9;--bg-tertiary:#e2e8f0;
  --border:#cbd5e1;--border-color:#cbd5e1;--border-strong:#94a3b8;--border-subtle:#e2e8f0;--stroke:#64748b;
  --text:#0f172a;--text-main:#0f172a;--text-primary:#0f172a;--text-secondary:#475569;--text-muted:#64748b;--ink-muted:#64748b;
  --green:#16a34a;--green-ink:#15803d;--green-tint:#dcfce7;--green-tint-ink:#166534;--success:#16a34a;
  --brand-tint:#e0f2fe;--warning:#b45309;--callout-warning-label:#b45309;--danger:#dc2626;
  --orange:#ea580c;--purple:#7c3aed;--code:#f1f5f9;--code-bg:#f1f5f9;--code-text:#0f172a;--codebg:#f1f5f9;--codeink:#0f172a;
  --kw:#2563eb;--str:#059669;--num:#d97706;--com:#94a3b8;--label:#475569;--tag:#475569;

}
:root[data-theme="dark"]{
  --bg:#0b1020; --card:#131a2e; --ink:#e6ebf7; --muted:#9aa7c7; --line:#243053;
  --chip:#1b2547; --warn:#2a2007; --warnline:#78350f; --codebg:#070b17;
  --brand:#10b981; --brand2:#38bdf8;

  /* Complete Design & SVG Tokens (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc;
  --kw:#60a5fa;--str:#34d399;--num:#fbbf24;--com:#64748b;--label:#94a3b8;--tag:#94a3b8;

}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:120px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--brand);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1040px;margin:0 auto;padding:0 16px}

/* top sticky bar */
.top{position:sticky;top:0;z-index:50;background:linear-gradient(90deg,#064e3b,#0f766e 60%,#1e3a8a);color:#fff;box-shadow:0 2px 14px rgba(0,0,0,.25)}
.top .row{display:flex;align-items:center;gap:10px;padding:8px 0;flex-wrap:wrap}
.logo{font-weight:800;letter-spacing:.3px;font-size:15px;display:flex;align-items:center;gap:6px}
.logo b{color:#6ee7b7}
.prog{flex:1;min-width:120px;height:10px;background:#ffffff26;border-radius:99px;overflow:hidden}
.prog i{display:block;height:100%;width:0;background:linear-gradient(90deg,#34d399,#a3e635);transition:width .3s}
.pcount{font-size:13px;opacity:.95;min-width:78px;font-weight:600}
.btn{border:1px solid #ffffff55;background:#ffffff1a;color:#fff;border-radius:8px;padding:5px 10px;font-size:13px;cursor:pointer;transition:all .2s}
.btn:hover{background:#ffffff33}
.btn.on{background:var(--accent);color:#1b1b1b;border-color:var(--accent);font-weight:700}
.nav{display:flex;gap:6px;overflow-x:auto;padding:0 0 8px;scrollbar-width:thin}
.nav a{white-space:nowrap;color:#d1fae5;text-decoration:none;font-size:13px;padding:3px 10px;border-radius:99px;background:#ffffff14;transition:all .2s}
.nav a:hover{background:#ffffff2e;color:#fff}
.search{padding:5px 10px;border-radius:8px;border:1px solid #ffffff55;background:#ffffff1a;color:#fff;font-size:13px;min-width:170px}
.search::placeholder{color:#a7f3d0}

/* hero */
.hero{margin:22px 0;padding:26px;border-radius:18px;color:#fff;background:radial-gradient(1200px 300px at 90% -20%,#10b98155,transparent),linear-gradient(135deg,#064e3b,#047857 55%,#1e3a8a);box-shadow:0 4px 20px rgba(0,0,0,.15)}
.hero h1{margin:0 0 6px;font-size:clamp(24px,3.8vw,36px);line-height:1.2}
.hero p{margin:4px 0;opacity:.95;font-size:15px}
.pills{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.pill{background:#ffffff24;border:1px solid #ffffff44;border-radius:99px;padding:4px 12px;font-size:13px;font-weight:500}

h2.sec-h{font-size:24px;margin:36px 0 6px;display:flex;align-items:center;gap:10px}
h2.sec-h small{font-size:13px;font-weight:500;color:var(--muted)}
.lead{color:var(--muted);margin:0 0 14px;font-size:15px}

.card,.q{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:14px 0;box-shadow:0 1px 3px rgba(0,0,0,.04);transition:border-color .2s}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.mini{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.mini h4{margin:0 0 6px;color:var(--brand);font-size:15px}
.callout{background:var(--warn);border:1px solid var(--warnline);border-radius:10px;padding:10px 14px;margin:12px 0;font-size:14.5px}
.callout.warn{background:#fffbeb;border-color:#fde68a;color:#92400e}
:root[data-theme="dark"] .callout.warn{background:#2a2007;border-color:#78350f;color:#fde68a}
.callout.idea{background:#ecfdf5;border-color:#a7f3d0;color:#065f46}
:root[data-theme="dark"] .callout.idea{background:#062d22;border-color:#065f46;color:#a7f3d0}
table{border-collapse:collapse;width:100%;font-size:14.5px;margin:10px 0}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--chip)}
.tscroll{overflow-x:auto}
.badge{display:inline-block;padding:2px 9px;border-radius:999px;font-weight:700;font-size:.76rem;color:#fff}
.badge.must{background:var(--must)}.badge.high{background:var(--high)}.badge.med{background:var(--med)}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px}
.dot.cie{background:var(--cie)}.dot.c26{background:var(--c26)}.dot.c25{background:var(--c25)}.dot.c24{background:var(--c24)}

/* mnemonics and analogies */
.mnemo{display:inline-block;margin:6px 0 10px;padding:6px 12px;border-radius:8px;background:linear-gradient(90deg,#fef3c7,#fde68a);color:#78350f;font-weight:700;font-size:13.5px;border:1px solid #fcd34d}
:root[data-theme="dark"] .mnemo{background:#2a2007;border-color:#78350f;color:#fde68a}
.analogy{border-left:4px solid var(--brand2);padding:8px 14px;margin:10px 0;background:var(--chip);border-radius:0 8px 8px 0;font-size:14.5px;line-height:1.55}

/* question cards */
.q.done{border-color:var(--good);box-shadow:0 0 0 2px rgba(22,163,74,.25)}
.qh{display:flex;gap:12px;align-items:flex-start;justify-content:space-between}
.rank{flex:0 0 auto;width:34px;height:34px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;font-weight:700;font-size:14px}
.qh h3{margin:4px 0 6px;font-size:17.5px;line-height:1.35}
.qtags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:4px}
.tag{font-size:12px;padding:2px 9px;border-radius:99px;background:var(--chip);color:var(--brand);font-weight:600}
.tag.must{background:#fee2e2;color:#b91c1c}
.tag.high{background:#ffedd5;color:#c2410c}
.tag.med{background:#dcfce7;color:#15803d}
.tag.cie{background:#fef2f2;border:1px solid #fecaca;color:#dc2626;font-weight:700}
.tag.see{background:#eff6ff;border:1px solid #bfdbfe;color:#1d4ed8}
.tag.marks{background:#fef3c7;color:#92400e}
:root[data-theme="dark"] .tag.must{background:#4a1a1a;color:#fca5a5}
:root[data-theme="dark"] .tag.high{background:#3d2209;color:#fdba74}
:root[data-theme="dark"] .tag.med{background:#12361f;color:#86efac}
:root[data-theme="dark"] .tag.cie{background:#450a0a;border-color:#7f1d1d;color:#fca5a5}
:root[data-theme="dark"] .tag.see{background:#172554;border-color:#1e40af;color:#93c5fd}
:root[data-theme="dark"] .tag.marks{background:#3b2f0b;color:#fcd34d}

.donebtn{flex:none;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:8px;padding:5px 12px;cursor:pointer;font-size:13px;font-weight:600}
.q.done .donebtn{background:var(--good);color:#fff;border-color:var(--good)}
.also{font-size:13.5px;color:var(--muted);margin:4px 0 8px;line-height:1.45}
.also b{color:var(--ink)}

.ans h4{margin:18px 0 6px;font-size:15px;color:var(--brand);text-transform:uppercase;letter-spacing:.5px;border-bottom:1px solid var(--line);padding-bottom:3px}
.ans ul,.ans ol{margin:4px 0 8px 20px;padding:0}
.ans li{margin:3px 0}
.src{margin-top:12px;padding-top:8px;border-top:1px dashed var(--line);font-size:13px;color:var(--muted)}
.src span{background:var(--chip);border-radius:6px;padding:1px 8px;margin-right:4px;display:inline-block}

/* Active recall reveal */
.reveal{display:none;margin-top:10px}
body.selftest .reveal{display:inline-block}
body.selftest .q:not(.open) .ans,body.selftest .q:not(.open) .src{display:none}
.revbtn{border:1px dashed var(--brand);color:var(--brand);background:transparent;border-radius:8px;padding:6px 14px;cursor:pointer;font-weight:600}
.revbtn:hover{background:var(--chip)}

/* YouTube link */
.yt-wrap{margin:10px 0 14px}
.yt-link{display:inline-flex;align-items:center;gap:10px;background:color-mix(in srgb,#ef4444 12%,var(--bg));border:1px solid color-mix(in srgb,#ef4444 35%,var(--line));color:#ef4444;padding:8px 14px;border-radius:8px;font-size:.88rem;text-decoration:none;transition:all .2s ease-in-out;font-weight:600}
.yt-link:hover{background:#ef4444;color:#ffffff;border-color:#ef4444;transform:translateY(-1px);box-shadow:0 4px 12px rgba(239,68,68,.25)}
.yt-icon{flex-shrink:0;color:#ef4444;transition:color .2s}
.yt-link:hover .yt-icon{color:#ffffff}
.yt-badge{font-size:.75rem;background:color-mix(in srgb,#ef4444 25%,transparent);padding:2px 8px;border-radius:4px;font-weight:700;margin-left:6px;color:#f87171}
.yt-link:hover .yt-badge{background:rgba(0,0,0,.25);color:#ffffff}

/* Diagrams and Figures */
figure{margin:16px 0;max-width:100%;box-sizing:border-box}
figure img{max-width:100%;width:auto;height:auto;border:1px solid var(--line);border-radius:10px;background:#fff;display:block;margin:0 auto;box-sizing:border-box}
figure.exam-diag{background:#ffffff;border:1.5px solid var(--line);border-radius:14px;padding:16px 18px;margin:18px 0;box-shadow:0 2px 10px rgba(0,0,0,.04);text-align:center;box-sizing:border-box;overflow-x:auto}
:root[data-theme="dark"] figure.exam-diag{background:#161e33;border-color:#2a3658}
figure.exam-diag svg{max-width:100%;width:100%;height:auto;display:block;margin:0 auto}
.diag-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;padding-bottom:8px;border-bottom:1px dashed var(--line);flex-wrap:wrap;gap:8px}
.diag-badge{display:inline-flex;align-items:center;gap:6px;background:#e0f2fe;color:#0369a1;border:1px solid #bae6fd;font-size:.76rem;font-weight:700;padding:3px 10px;border-radius:999px;text-transform:uppercase;letter-spacing:.03em}
:root[data-theme="dark"] .diag-badge{background:#0c4a6e;color:#7dd3fc;border-color:#0369a1}
.diag-tip{font-size:.78rem;color:var(--muted);font-style:italic}
figcaption{font-size:.84rem;color:var(--ink);margin-top:10px;font-weight:600;text-align:center;line-height:1.4}
.figrow{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px;margin:16px 0}

/* Frequency Board */
.bar{display:flex;align-items:center;gap:10px;margin:8px 0}
.bar .lab{flex:0 0 240px;font-size:14.5px}
.bar .track{flex:1;background:var(--chip);border-radius:99px;height:22px;overflow:hidden}
.bar .fill{height:100%;border-radius:99px;display:flex;align-items:center;padding-left:10px;color:#fff;font-size:12px;font-weight:700;background:linear-gradient(90deg,#059669,#10b981)}
@media(max-width:640px){.bar{flex-direction:column;align-items:stretch;gap:3px}.bar .lab{flex:none}}

.cheat{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(310px,1fr))}
.hidden{display:none!important}
footer.end{margin:40px 0 60px;text-align:center;color:var(--muted);font-size:14px}
.checklist label{display:block;padding:5px 0;cursor:pointer;font-size:14.5px}
@media print{.top,.donebtn,.reveal{display:none!important}body{background:#fff}.q,.card{box-shadow:none;break-inside:avoid}}
</style>
</head>
<body>

<div class="top">
 <div class="wrap">
  <div class="row">
   <div class="logo">🤖 Machine Learning <b>(24IS51)</b> · CIE Prep</div>
   <div class="prog" title="Questions marked done"><i id="progbar"></i></div>
   <div class="pcount" id="pcount">0 / 20 done</div>
   <input id="search" class="search" type="search" placeholder="🔎 search topics (e.g. Confusion Matrix, Find-S, Ridge, OLS)…">
   <button class="btn" id="stbtn" title="Hide answers until you click Reveal">🧠 Self-test: OFF</button>
   <button class="btn" id="thbtn">🌙</button>
  </div>
  <nav class="nav">
   <a href="#plan">🧭 Game plan</a>
   <a href="#strategy">🎯 30/30 Exam Strategy</a>
   <a href="#paper-analysis">🔍 Past-papers</a>
   <a href="#heat">🔥 Frequency</a>
   <a href="#g-unit1">① Unit 1</a>
   <a href="#g-unit2">② Unit 2</a>
   <a href="#g-unit3">③ Unit 3</a>
   <a href="#cheat">📐 Formula Sheet</a>
   <a href="#night">🌙 Night-before</a>
  </nav>
 </div>
</div>

<div class="wrap">

<div class="hero">
  <h1>Machine Learning (24IS51) — CIE-1 Survival Kit & Study Guide</h1>
  <p><b>Unit 1 (Intro & Data Analysis 1) + Unit 2 (Data Analysis 2 & Learning Theory) + Unit 3 (Regression Analysis)</b></p>
  <p>Tailored directly to Ramaiah Institute of Technology CIE-1 scheme: 3 questions of 15 marks, answer any 2 &rarr; structured step-by-step model answers &rarr; hand-drawn vector exam diagrams &rarr; memory mnemonics & analogies &rarr; faculty PPT slides &rarr; Gate Smashers video lectures.</p>
  <div class="pills">
    <span class="pill">CIE Pattern: 3 Qs × 15M</span>
    <span class="pill">Attempt any 2 of 3 = 30M</span>
    <span class="pill">Time: 1 Hour (60 Min)</span>
    <span class="pill">4 Full Numericals</span>
    <span class="pill">20 In-Scope Questions</span>
  </div>
</div>

<h2 class="sec-h" id="plan">🧭 Game plan <small>read this first, 2 minutes</small></h2>
<div class="grid">
 <div class="mini"><h4>How this file works</h4>
  <ul style="margin:0 0 0 18px;padding:0">
   <li>Each card = <b>analogy + mnemonic + KaTeX proof/table + vector exam diagram + slide screenshot + pitfall</b>.</li>
   <li>Tick <b>☐ Done</b> on a card when you can write it from memory (saved in your browser).</li>
   <li><b>🧠 Self-test</b> (top bar) hides answers until you press Reveal for active recall practice.</li>
   <li><span class="tag see">SEE</span> / <span class="tag cie">CIE-1</span> badges indicate exact exam provenance.</li>
  </ul></div>
 <div class="mini"><h4>Numerical & 6-Mark Exam Template</h4>
  <ol style="margin:0 0 0 18px;padding:0">
   <li><b>Given data table</b> (list values clearly with symbols).</li>
   <li><b>Formula & Definitions</b> (write the general formula first).</li>
   <li><b>Step-by-step substitution</b> (show all intermediate sums).</li>
   <li><b>Final boxed answer with units</b> + draw the neat labeled diagram.</li>
  </ol></div>
 <div class="mini"><h4>Smart choice: any 2 of 3</h4>
  <p style="margin:0">CIE gives 3 questions (15M each) with parts (a, b, c). Always choose questions containing <b>numericals</b> (Confusion Matrix, Linear Regression, PCA, Find-S) because math steps award 100% full marks with zero partial subjective deductions!</p></div>
 <div class="mini"><h4>If you only have 2 hours</h4>
  <p style="margin:0">① Confusion Matrix numerical (30 min) → ② OLS Derivation + Linear Regression numerical (35 min) → ③ Bias-Variance tradeoff curve (20 min) → ④ Find-S & Candidate Elimination steps (25 min) → ⑤ Ridge vs Lasso contours (10 min).</p></div>
</div>

<h2 class="sec-h" id="strategy">🎯 CIE-1 Exam Paper Blueprint & 30/30 Strategy <small>how to score full marks in 60 minutes</small></h2>
<div class="card">
  <div class="grid">
    <div class="mini">
      <h4>Paper Layout (3 Questions &times; 15M)</h4>
      <p style="margin:0;font-size:14.5px">
        <b>Question 1 (Unit 1 &middot; 15M):</b><br>
        &bull; 1.a (6M): Supervised vs Unsupervised vs RL or 7-Step Pipeline<br>
        &bull; 1.b (6M): Ordinal Dissimilarity / Distance Measures<br>
        &bull; 1.c (3M): Covariance / Pearson's r / Central Tendency
      </p>
    </div>
    <div class="mini">
      <h4>Question 2 (Unit 2 &middot; 15M)</h4>
      <p style="margin:0;font-size:14.5px">
        <b>Core Learning Theory & Diagnostic:</b><br>
        &bull; 2.a (6M/8M): Confusion Matrix Worked Numerical (Accuracy, Precision, Recall, F1)<br>
        &bull; 2.b (6M): Find-S Trace on EnjoySport dataset<br>
        &bull; 2.c (3M/7M): Bias-Variance Tradeoff or Mitchell's Checkers Framework
      </p>
    </div>
    <div class="mini">
      <h4>Question 3 (Unit 3 &middot; 15M)</h4>
      <p style="margin:0;font-size:14.5px">
        <b>Regression Analysis:</b><br>
        &bull; 3.a (8M): OLS Slope & Intercept Calculus Derivation<br>
        &bull; 3.b (7M): Linear Regression Hours vs Marks Worked Problem<br>
        &bull; 3.c (6M/8M): Ridge (L2) vs Lasso (L1) Regularization or Logistic Sigmoid
      </p>
    </div>
  </div>
  <div class="callout idea" style="margin-top:14px">
    💡 <b>Golden Exam Pairing Strategy:</b> Choose <b>Question 2</b> + <b>Question 3</b>!
    Both questions are heavily dominated by <b>mathematics, formulas, and worked tables</b> (Confusion Matrix arithmetic, Find-S hypothesis trace, OLS calculus proof, and Hours vs Marks calculation table). Evaluating examiners award 100% full marks for correct calculations and diagrams, removing all subjective deductions.
  </div>
</div>

<h3 style="margin:28px 0 6px" id="paper-analysis">🔍 Past-paper analysis — every question, with a verdict</h3>
<p class="lead">Papers analyzed: <b>Ramaiah CIE-1 2026, SEE June/July 2026, SEE July 2024, SEE May 2023</b>. All 20 questions matched strictly against the 2024 Scheme syllabus (AY 2026-27).</p>
<div class="tscroll">
<table class="ov">
  <thead>
    <tr><th>#</th><th>Topic</th><th>Unit</th><th>Times asked</th><th>Papers</th><th>Avg marks</th></tr>
  </thead>
  <tbody>
###OVERVIEW_TABLE###
  </tbody>
</table>
</div>

<h2 class="sec-h" id="heat">🔥 Frequency board <small>ranked by exam occurrences</small></h2>
<p class="lead">Topics categorized by recurrence across Ramaiah CIE and VTU SEE papers. Top tiers are guaranteed marks.</p>
<div class="card">
 <div class="bar"><div class="lab"><b>① Confusion Matrix & Metrics</b><br><small>CIE-1 Q2a, SEE Q1b, SEE May-23</small></div><div class="track"><div class="fill" style="width:100%">3 hits · MUST DO NUMERICAL</div></div></div>
 <div class="bar"><div class="lab"><b>② Concept Learning & Find-S / CE</b><br><small>CIE-1 Q2b, Q3b, SEE Q3b, Q4b</small></div><div class="track"><div class="fill" style="width:100%">3 hits · MUST DO TRACE</div></div></div>
 <div class="bar"><div class="lab"><b>③ Linear Regression (OLS + Problem)</b><br><small>CIE-1 Q1c, SEE May-23 Q1 (18M combined)</small></div><div class="track"><div class="fill" style="width:100%">3 hits · MUST DO DERIVATION</div></div></div>
 <div class="bar"><div class="lab"><b>④ Bias-Variance Tradeoff</b><br><small>CIE-1 Q3a, SEE Q1c, SEE Q2b</small></div><div class="track"><div class="fill" style="width:100%">3 hits · CORE THEORY</div></div></div>
 <div class="bar"><div class="lab"><b>⑤ Ridge vs Lasso Regularization</b><br><small>Faculty Docx, NPTEL QB, SEE</small></div><div class="track"><div class="fill" style="width:75%">2 hits · HIGH FREQ</div></div></div>
 <div class="bar"><div class="lab"><b>⑥ PCA & 2×2 Covariance Numerical</b><br><small>CIE-2 Q2c, SEE Q9a</small></div><div class="track"><div class="fill" style="width:75%">2 hits · HIGH FREQ NUMERICAL</div></div></div>
</div>

<h2 class="sec-h" id="g-unit1">① Unit 1: Introduction & Data Analysis Part 1</h2>
<p class="lead">Machine Learning paradigms, 7-step pipeline, central tendency, covariance, correlation, and boxplots.</p>
###UNIT1_CARDS###

<h2 class="sec-h" id="g-unit2">② Unit 2: Data Analysis Part 2 & Learning Theory</h2>
<p class="lead">Proximity measures, PCA dimensionality reduction, Tom Mitchell's checkers learning framework, Find-S, Candidate Elimination, and Bias-Variance tradeoff.</p>
###UNIT2_CARDS###

<h2 class="sec-h" id="g-unit3">③ Unit 3: Regression Analysis (In-Scope Portion)</h2>
<p class="lead">Simple linear regression OLS derivations, worked numericals, matrix MLR formulation, Ridge (L2) vs Lasso (L1) regularization, Logistic Regression, Sigmoid activation, and Gradient Descent.</p>
###UNIT3_CARDS###

<h2 class="sec-h" id="cheat">📐 Formula & Concept Cheat-Sheet <small>quick exam reference</small></h2>
<div class="cheat">
 <div class="mini">
   <h4>1. Classification Metrics</h4>
   <p>$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$</p>
   <p>$$\text{Precision} = \frac{TP}{TP + FP}, \quad \text{Recall} = \frac{TP}{TP + FN}$$</p>
   <p>$$\text{F1} = \frac{2 \cdot P \cdot R}{P + R}, \quad \text{Specificity} = \frac{TN}{TN + FP}$$</p>
 </div>
 <div class="mini">
   <h4>2. OLS Simple Linear Regression</h4>
   <p>$$\text{Slope } \beta_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \frac{n\sum xy - \sum x \sum y}{n\sum x^2 - (\sum x)^2}$$</p>
   <p>$$\text{Intercept } \beta_0 = \bar{y} - \beta_1 \bar{x}$$</p>
 </div>
 <div class="mini">
   <h4>3. Covariance & Pearson's Correlation</h4>
   <p>$$\text{Cov}(X, Y) = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{n - 1}$$</p>
   <p>$$r_{xy} = \frac{\text{Cov}(X, Y)}{s_x \cdot s_y} \in [-1, +1]$$</p>
 </div>
 <div class="mini">
   <h4>4. Regularization Penalties</h4>
   <p><b>Ridge (L2):</b> $J = \text{RSS} + \lambda \sum_{j=1}^p \beta_j^2$ (circular constraint)</p>
   <p><b>Lasso (L1):</b> $J = \text{RSS} + \lambda \sum_{j=1}^p |\beta_j|$ (diamond constraint &rarr; sparsity)</p>
 </div>
 <div class="mini">
   <h4>5. Logistic Sigmoid & Logit</h4>
   <p>$$\sigma(z) = \frac{1}{1 + e^{-z}}, \quad \text{Odds} = \frac{p}{1 - p}$$</p>
   <p>$$\text{Logit}(p) = \ln\left(\frac{p}{1 - p}\right) = \beta_0 + \beta_1 x$$</p>
 </div>
 <div class="mini">
   <h4>6. Outlier Fences & Ordinal Distances</h4>
   <p>$$\text{IQR} = Q_3 - Q_1, \quad [\text{Lower}, \text{Upper}] = [Q_1 - 1.5\text{IQR}, Q_3 + 1.5\text{IQR}]$$</p>
   <p>$$\text{Ordinal Normalization: } z_{if} = \frac{r_{if} - 1}{M_f - 1} \in [0, 1]$$</p>
 </div>
</div>

<h2 class="sec-h" id="night">🌙 Night-Before 30-Minute Revision Checklist</h2>
<div class="card checklist">
  <label><input type="checkbox"> <b>Confusion Matrix:</b> Memorized TP, FP, FN, TN quadrant positions and recall formula.</label>
  <label><input type="checkbox"> <b>OLS Derivation:</b> Know partial derivatives $\frac{\partial S}{\partial \beta_0}=0$ and $\frac{\partial S}{\partial \beta_1}=0$ cold.</label>
  <label><input type="checkbox"> <b>Linear Regression Numerical:</b> Set up intermediate columns $(x-\bar{x})$, $(y-\bar{y})$, products, and squared terms.</label>
  <label><input type="checkbox"> <b>Bias-Variance Tradeoff:</b> Can sketch the U-shaped total error curve with underfitting/overfitting zones.</label>
  <label><input type="checkbox"> <b>Find-S Algorithm:</b> Trace EnjoySport row-by-row; ignore negative rows; generalize only 'S'.</label>
  <label><input type="checkbox"> <b>Candidate Elimination:</b> Specialize G on negative instances; generalize S on positive instances.</label>
  <label><input type="checkbox"> <b>Ridge vs Lasso:</b> Can draw the diamond (L1) vs circle (L2) contour intersection diagram.</label>
  <label><input type="checkbox"> <b>PCA Numerical:</b> Solve $\det(C - \lambda I) = 0$ for eigenvalues and compute variance explained ratio.</label>
  <label><input type="checkbox"> <b>Mitchell's Checkers Loop:</b> Draw the 4 modules: Experiment Generator &rarr; Performance System &rarr; Critic &rarr; Generalizer.</label>
  <label><input type="checkbox"> <b>Sigmoid Curve:</b> Sketch S-curve with asymptotes at 0 and 1, midpoint at $z=0, P=0.5$.</label>
</div>

<footer class="end">
  <p>Department of Information Science & Engineering &middot; Ramaiah Institute of Technology</p>
  <p>Machine Learning (24IS51) &middot; CIE-1 Master Question Bank &middot; AY 2026-27 Syllabus</p>
</footer>

</div><!-- /wrap -->

<script>
(function(){
 var LS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},
         set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};

 /* ---------- theme ---------- */
 var th=document.getElementById('thbtn');
 function applyTh(d){
  document.documentElement.setAttribute('data-theme',d?'dark':'light');
  th.textContent=d?'☀️':'🌙';
 }
 var dark=LS.get('ml-theme')==='dark'||(window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches);
 applyTh(dark);
 th.onclick=function(){dark=!dark; applyTh(dark); LS.set('ml-theme',dark?'dark':'light');};

 /* ---------- progress & cards done ---------- */
 var cards=[].slice.call(document.querySelectorAll('article.q'));
 var saved={}; try{saved=JSON.parse(LS.get('ml-done')||'{}')}catch(e){saved={}}
 function upd(){
  var d=cards.filter(function(c){return c.classList.contains('done')}).length;
  document.getElementById('pcount').textContent=d+' / '+cards.length+' done';
  document.getElementById('progbar').style.width=(cards.length?d*100/cards.length:0)+'%';
 }
 cards.forEach(function(c){
  var k=c.getAttribute('data-key'), b=c.querySelector('.donebtn');
  function paint(){if(b) b.textContent=c.classList.contains('done')?'✅ Done':'☐ Done'}
  if(saved[k]) c.classList.add('done'); paint();
  if(b){
   b.onclick=function(){
    c.classList.toggle('done');
    saved[k]=c.classList.contains('done')?1:0;
    LS.set('ml-done',JSON.stringify(saved));
    paint();
    upd();
   };
  }
  var r=c.querySelector('.revbtn');
  if(r){
   r.onclick=function(){
    c.classList.toggle('open');
    r.textContent=c.classList.contains('open')?'🙈 Hide answer':'👁 Reveal answer';
    renderAllMath();
   };
  }
 });
 upd();

 /* ---------- self-test mode ---------- */
 var st=document.getElementById('stbtn');
 st.onclick=function(){
  var on=document.body.classList.toggle('selftest');
  st.classList.toggle('on',on);
  st.textContent='🧠 Self-test: '+(on?'ON':'OFF');
  if(!on) cards.forEach(function(c){c.classList.remove('open')});
  renderAllMath();
 };

 /* ---------- real-time search ---------- */
 var sb=document.getElementById('search');
 sb.oninput=function(){
  var q=sb.value.trim().toLowerCase();
  cards.forEach(function(c){
   c.classList.toggle('hidden',q&&c.textContent.toLowerCase().indexOf(q)<0);
  });
 };

})();

/* ---------- KaTeX Auto-Render ---------- */
function renderAllMath() {
  if (typeof renderMathInElement === "function") {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "\\[", right: "\\]", display: true},
        {left: "$", right: "$", display: false},
        {left: "\\(", right: "\\)", display: false}
      ],
      ignoredTags: ["script", "noscript", "style", "textarea", "svg"],
      throwOnError: false
    });
  }
}
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", renderAllMath);
} else {
  renderAllMath();
}
window.addEventListener("load", renderAllMath);
setTimeout(renderAllMath, 200);
setTimeout(renderAllMath, 800);
</script>
</body>
</html>
"""

def generate_html(data=None):
    if data is None:
        data = load_data()
    in_scope = data.get("in_scope_questions", [])
    q_map = {q["id"]: q for q in in_scope}

    # 1. Overview Table
    table_rows = []
    for cfg in ML_TOPICS:
        dots_html = "".join([f'<span class="dot {p["cls"]}" title="{p["title"]}"></span>' for p in cfg["papers"]])
        row = f"""<tr data-tier="{cfg['tier']}">
  <td>{cfg['rank']}</td>
  <td><a href="#{cfg['id']}">{cfg['short_title']}</a></td>
  <td>{cfg['unit_short']}</td>
  <td class="num"><span class="badge {cfg['tier']}">{cfg['times']}</span></td>
  <td>{dots_html}</td>
  <td class="num">{cfg['avg_marks']}</td>
</tr>"""
        table_rows.append(row)
    overview_table_html = "\n".join(table_rows)

    exam_diagrams = get_ml_exam_diagrams()

    # 2. Group Cards by Unit
    unit_cards = {1: [], 2: [], 3: []}

    for cfg in ML_TOPICS:
        qid = cfg["qid"]
        q_data = q_map.get(qid, {})
        raw_ans = q_data.get("answer", "<p>Model answer in progress...</p>")
        formatted_ans = format_ml_answer(raw_ans)

        # Slide Figures HTML
        slide_specs = ML_SLIDE_SPECS.get(qid, [])
        slides_html = ""
        if slide_specs:
            fig_items = [get_slide_html(s[0], s[1], s[2]) for s in slide_specs]
            fig_items = [f for f in fig_items if f]
            if fig_items:
                if len(fig_items) > 1:
                    slides_html = f'<div class="figrow">{"".join(fig_items)}</div>'
                else:
                    slides_html = fig_items[0]

        exam_diag = exam_diagrams.get(qid, "")
        citation = q_data.get("source_citation", "Tom Mitchell / Sridhar & Vijayalakshmi")
        chips_html = "".join([f'<span class="tag {p["cls"]}">{p["text"]}</span>' for p in cfg["papers"]])

        # YouTube Pill
        yt_cfg = GATE_SMASHERS_ML.get(qid)
        yt_html = ""
        if yt_cfg:
            yt_html = f'''<div class="yt-wrap">
  <a href="{yt_cfg["url"]}" target="_blank" rel="noopener noreferrer" class="yt-link" title="Watch {yt_cfg["title"]} on Gate Smashers YouTube">
    <svg class="yt-icon" viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
    <span><b>Gate Smashers:</b> {yt_cfg["title"]}</span>
    <span class="yt-badge">&#x25B6; Watch Concept</span>
  </a>
</div>'''

        # Learning Aids (Analogy, Mnemonics, Tip)
        aids = TOPIC_AIDS.get(cfg["id"], {})
        analogy_html = f'<div class="analogy">{aids["analogy"]}</div>' if "analogy" in aids else ""
        mnemo_html = f'<div class="mnemo">{aids["mnemo"]}</div><br>' if "mnemo" in aids else ""
        tip_text = aids.get("tip", cfg["warn"])

        card = f"""<article class="q card" id="{cfg['id']}" data-key="{cfg['id']}">
<div class="qh">
  <div style="display:flex;align-items:flex-start;gap:12px;flex:1">
    <div class="rank">{cfg['rank']}</div>
    <div>
      <div class="qtags">
        <span class="tag {cfg['tier']}">{cfg['tier'].upper()} DO</span>
        <span class="tag marks">{cfg['avg_marks']}M</span>
        {chips_html}
      </div>
      <h3>{cfg['title']}</h3>
      <div class="also"><b>Variants asked:</b> {cfg['variants']}</div>
    </div>
  </div>
  <button class="donebtn">☐ Done</button>
</div>

{yt_html}

<div class="reveal"><button class="revbtn">👁 Reveal answer</button></div>

<div class="ans">
  {analogy_html}
  {mnemo_html}
  {exam_diag}
  {slides_html}
  {formatted_ans}
  <div class="callout warn"><b>⚠️ Heads-up / Exam Writing Tip:</b> {tip_text}</div>
</div>
<div class="src">📎 <span>From: {citation}</span></div>
</article>"""

        unit_num = int(cfg["unit_short"].split()[1])
        unit_cards[unit_num].append(card)

    unit1_html = "\n".join(unit_cards[1])
    unit2_html = "\n".join(unit_cards[2])
    unit3_html = "\n".join(unit_cards[3])

    html = PAGE_TEMPLATE.replace("###OVERVIEW_TABLE###", overview_table_html)
    html = html.replace("###UNIT1_CARDS###", unit1_html)
    html = html.replace("###UNIT2_CARDS###", unit2_html)
    html = html.replace("###UNIT3_CARDS###", unit3_html)
    return html

def main():
    print("Generating Master Machine Learning Exam Study Guide...")
    html_content = generate_html()# 

    with open(OUT_ROOT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_ROOT} ({len(html_content)} bytes)") (omitted to keep root clean - saved in materials folder)

    with open(OUT_MAT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_MAT} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
