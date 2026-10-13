# 📦 Machine Learning (24IS51) — Comprehensive Materials & Exam Kit

Welcome to the **Machine Learning (24IS51)** dedicated revision and study package. This directory consolidates all lecture presentations, converted PDFs, vector handwritten notebooks, solved previous year questions (PYQs), laboratory programs with datasets, question papers, and interactive calculation tools in one place.

---

## 🗂️ Directory Structure & Contents

```text
ML_Materials/
│
├── 📖 ML_EXAM_MASTER_SUMMARY.md       -> The definitive high-yield exam revision guide & cheatsheet (49 KB)
├── 📘 ML_ALL_PYQS_SOLVED.md           -> All 20 in-scope exam questions with 100% verified model answers (47 KB)
├── 🌐 ML_EXAM_REVISION_KIT.html       -> Interactive, self-contained offline study dashboard & formula lab (115 KB)
├── 📜 README.md                       -> This directory guide
│
├── 📂 Notes_and_Slides/               -> Lecture presentations (PPTX), converted PDFs, and interactive HTML
│   ├── Unit1/
│   │   ├── ml-ch2-understanding-data.pdf / .pptx
│   │   ├── ml-ch3-basic-concepts-of-learning.pdf / .pptx
│   │   ├── ml-ch3-5-inductive-bias-bias-variance.pdf / .pptx
│   │   ├── ml-ch3-6-modeling-ml-detailed.pdf / .pptx
│   │   ├── ml-ch3-7-learning-frameworks-detailed.pdf / .pptx
│   │   └── unit-1-notes.html          (Interactive textbook notes)
│   ├── Unit2/
│   │   ├── ml-ch4-similarity-based-learning.pdf / .pptx
│   │   └── unit-2-notes.html          (Interactive textbook notes)
│   └── Unit3/
│       ├── ml-ch5-regression-analysis-detailed.pdf / .pptx
│       ├── ml-ch5-regression-problems-solutions.pdf / .pptx
│       ├── ml-ch5-4-validation-of-regression-methods.pdf / .pptx
│       └── unit-3-notes.html          (Interactive textbook notes)
│
├── 📂 Handwritten_Notes/              -> High-resolution vector handwritten notebooks (open-source vector fonts)
│   ├── ml-unit1-handwritten.pdf       (Unit 1 handwritten exam notebook - 35 pages)
│   ├── ml-unit2-handwritten.pdf       (Unit 2 handwritten exam notebook - 32 pages)
│   ├── ml-unit3-handwritten.pdf       (Unit 3 handwritten exam notebook - 15 pages)
│   └── ml-pyq-handwritten.pdf         (Solved PYQs handwritten notebook)
│
├── 📂 Laboratory_Programs/            -> Full Lab Component (ISL56) codes, manuals, and datasets
│   ├── ml-prog1-linear-ridge-regression.pdf / .docx / .ipynb / .html
│   ├── ml-prog1-simple.ipynb / .html
│   ├── ml-prog2-logistic-regression.pdf / .docx / .ipynb / .html
│   ├── ml-prog3.ipynb / .html
│   ├── tableau-introduction.pdf / .pptx
│   ├── syllabus-ml-lab-isl56.pdf
│   └── datasets/                      (winequality-red/white.csv, customer-purchases.xlsx, tableau-sales.xlsx)
│
├── 📂 Previous_Year_Papers/           -> Actual question papers from CIE & SEE examinations
│   ├── ml-cie-1-2-see.pdf             (CIE-1 & CIE-2 Midterm question papers)
│   ├── unit-1-qb.pdf                  (Unit 1 Question Bank)
│   ├── ml-see-2023.pdf                (SEE 2023)
│   ├── ml-see-2024.pdf                (SEE 2024)
│   ├── ml-see-2025.pdf                (SEE 2025)
│   ├── ml-see-july-2026.pdf           (SEE July 2026)
│   ├── ml-see-makeup-2024.pdf         (SEE Makeup 2024)
│   ├── ml-see-supple-aug-2025.pdf     (SEE Supplementary August 2025)
│   └── pyq-answers.html               (Web-ready PYQ browser application)
│
└── 📂 Data_and_Scripts/               -> Underlying dataset and enrichment generation scripts
    ├── ml.json                        (Canonical JSON database containing all 20 questions + model answers)
    ├── build_ml_u1_enriched.py        (Unit 1 enrichment script)
    ├── build_ml_u2_enriched.py        (Unit 2 enrichment script)
    ├── build_ml_u3_enriched.py        (Unit 3 enrichment script)
    ├── generate_ml_u1_assets.py       (Asset generator)
    ├── generate_ml_u2_assets.py       (Asset generator)
    └── generate_ml_u3_assets.py       (Asset generator)
```

---

## 🎯 Exam Syllabus Scope & Cutoffs (CIE-1 Target)

| Unit | Scope Coverage | High-Frequency Exam Topics | Solved PYQs Available |
|:---:|---|---|:---:|
| **Unit 1** | Machine Learning paradigms, 7-step pipeline, Data attributes, Five-Number summary, IQR outliers, Covariance & Correlation, Confusion Matrix metrics | 7-step ML pipeline, Confusion matrix calculations (Accuracy, Precision, Recall, F1, Specificity), Five-Number summary & 1.5*IQR outliers, Covariance & Pearson's r | **5 Questions** (ml-q01 to ml-q04, ml-q20) |
| **Unit 2** | Distance metrics (Euclidean, Manhattan, Mahalanobis, Jaccard), Ordinal dissimilarity, Mitchell's Checkers framework, Concept learning (Find-S, Candidate Elimination), Bias-Variance tradeoff | 5-step Learning System design, Find-S step-by-step trace, Candidate Elimination boundary sets (S & G), Bias-Variance tradeoff with model complexity, Mahalanobis distance calculation | **6 Questions** (ml-q05 to ml-q10) |
| **Unit 3** | Simple Linear Regression (derivation & numericals), Multiple Linear Regression (matrix normal equations & VIF), Polynomial Regression, Regularization (Ridge vs Lasso), Logistic Regression (Sigmoid, Odds, Logit, Cross-Entropy), Gradient Descent, Regression Metrics | OLS slope/intercept calculus derivation, Hours vs Marks numerical prediction, MLR normal equation $(X^T X)^{-1} X^T Y$, Ridge ($L_2$) vs Lasso ($L_1$), Sigmoid & Log-Loss, Gradient Descent variants, $R^2$ vs Adjusted $R^2$ | **9 Questions** (ml-q11 to ml-q19) |

---

## 🚀 Quick Start Guide

1. **For Fast 1-Night Exam Revision**:  
   Read [`ML_EXAM_MASTER_SUMMARY.md`](./ML_EXAM_MASTER_SUMMARY.md) for formulas, derivations, definitions, ASCII flowcharts, and high-yield numerical templates.
2. **For Practicing Exam Numerical & Theory Questions**:  
   Review [`ML_ALL_PYQS_SOLVED.md`](./ML_ALL_PYQS_SOLVED.md) which contains step-by-step model answers for all 20 past paper questions.
3. **For Interactive Browser Study & Formula Calculations**:  
   Double click and open [`ML_EXAM_REVISION_KIT.html`](./ML_EXAM_REVISION_KIT.html) in any modern web browser (Edge, Chrome, Brave, Firefox).
4. **For Printing / Handwritten Practice**:  
   Browse the [`Handwritten_Notes/`](./Handwritten_Notes/) directory for vector handwritten notebook PDFs.
5. **For Lab Practice (ISL56)**:  
   Browse [`Laboratory_Programs/`](./Laboratory_Programs/) for linear/ridge/logistic regression Jupyter notebooks and datasets.
