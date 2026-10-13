# 📦 Artificial Intelligence (24ISE552) — Comprehensive Materials & Exam Kit

Welcome to the **Artificial Intelligence (24ISE552)** dedicated revision and study package. This directory consolidates all lecture presentations, converted PDFs, vector handwritten notebooks, solved previous year questions (PYQs), syllabus documents with faculty priority lists, question papers, and interactive algorithm tools in one place.

---

## 🗂️ Directory Structure & Contents

```text
AI_Materials/
│
├── 📖 AI_EXAM_MASTER_SUMMARY.md       -> The definitive high-yield exam revision guide & cheatsheet (30 KB)
├── 📘 AI_ALL_PYQS_SOLVED.md           -> All 22 in-scope exam questions with 100% verified model answers (46 KB)
├── 🌐 AI_EXAM_REVISION_KIT.html       -> Interactive, self-contained offline study dashboard & search lab (95 KB)
├── 📜 README.md                       -> This directory guide
│
├── 📂 Notes_and_Slides/               -> Lecture presentations, converted PDFs, and interactive HTML
│   ├── Unit1/
│   │   ├── ai-intro-intelligent-agents.pdf
│   │   ├── ai-problem-solving-agents.pdf / -ps.pdf
│   │   └── unit-1-notes.html          (Interactive textbook notes)
│   ├── Unit2/
│   │   ├── ai-uninformed-search.pdf
│   │   ├── ai-informed-search.pdf
│   │   ├── ai-local-search.pdf
│   │   ├── ai-adversarial-search.pdf
│   │   └── unit-2-notes.html          (Interactive textbook notes)
│   └── Syllabus_and_Priority/
│       ├── ai-ise552-syllabus.pdf / .docx
│       ├── ai-syllabus-screenshot.png
│       └── ai-important-questions.pdf / .jpg (Faculty 9-Question Priority List)
│
├── 📂 Handwritten_Notes/              -> High-resolution vector handwritten notebooks (open-source vector fonts)
│   ├── ai-unit1-handwritten.pdf       (Unit 1 handwritten exam notebook - 28 pages)
│   ├── ai-unit2-handwritten.pdf       (Unit 2 handwritten exam notebook - 27 pages)
│   └── ai-pyq-handwritten.pdf         (Solved PYQs handwritten notebook - 26 pages)
│
├── 📂 Previous_Year_Papers/           -> Actual question papers from CIE & SEE examinations
│   ├── ai-cie-1-and-2.pdf             (CIE-1 & CIE-2 Midterm question papers)
│   ├── ai-cie1-2022.pdf               (CIE-1 2022)
│   ├── ai-cie2-2022.pdf               (CIE-2 2022)
│   ├── ai-see-2025.pdf                (SEE 2025)
│   ├── ai-see-2024.pdf                (SEE 2024)
│   ├── ai-see-jan-2026.pdf            (SEE January 2026)
│   ├── ai-see-may-2023.pdf            (SEE May 2023)
│   └── pyq-answers.html               (Web-ready PYQ browser application)
│
└── 📂 Data_and_Scripts/               -> Underlying dataset and enrichment generation scripts
    ├── ai.json                        (Canonical JSON database containing all 22 questions + model answers)
    ├── build_ai_u1_enriched.py        (Unit 1 enrichment script)
    ├── build_ai_u2_enriched.py        (Unit 2 enrichment script)
    ├── build_ai_u3_enriched.py        (Unit 3 enrichment script)
    ├── generate_ai_u1_assets.py       (Asset generator)
    ├── generate_ai_u2_assets.py       (Asset generator)
    └── generate_ai_u3_assets.py       (Asset generator)
```

---

## 🎯 Exam Syllabus Scope & Cutoffs (CIE-1 Target)

| Unit | Scope Coverage | High-Frequency Exam Topics | Solved PYQs Available |
|:---:|---|---|:---:|
| **Unit 1** | Definitions of AI, Turing Test, Rationality vs Omniscience, PEAS specifications, Environment classification, 5 Agent Architectures, Problem formulation, Vacuum & 8-Puzzle state spaces | 4 definitions of AI, Turing test requirements, PEAS tables (Taxi, Medical, Robot), Environment 6 dimensions, 5 Agent diagrams (Simple, Model, Goal, Utility, Learning), 8-Puzzle formulation | **12 Questions** (ai-q01 to ai-q11, ai-q21) |
| **Unit 2** | Uninformed Search (BFS, DFS, UCS, DLS, IDS, Bidirectional), Heuristic Search (Greedy Best-First, A* Graph Search, Admissibility, Consistency), Local Search (Hill Climbing, Simulated Annealing), Adversarial Games (Minimax, Alpha-Beta pruning) | BFS vs DFS vs IDS comparison table, Bidirectional search efficiency, A* 8-puzzle trace, Admissibility ($h \le h^*$) vs Consistency ($h(n) \le c + h(n')$), Alpha-Beta pruning game tree trace ($lpha \ge eta$), Hill climbing failure modes | **10 Questions** (ai-q12 to ai-q20, ai-q22) |

---

## 🚀 Quick Start Guide

1. **For Fast 1-Night Exam Revision**:  
   Read [`AI_EXAM_MASTER_SUMMARY.md`](./AI_EXAM_MASTER_SUMMARY.md) for definitions, algorithm tables, ASCII agent schematics, A* search traces, and Alpha-Beta pruning steps.
2. **For Practicing Exam Numerical & Theory Questions**:  
   Review [`AI_ALL_PYQS_SOLVED.md`](./AI_ALL_PYQS_SOLVED.md) which contains step-by-step model answers for all 22 past paper questions.
3. **For Interactive Browser Study & Algorithm Simulators**:  
   Double click and open [`AI_EXAM_REVISION_KIT.html`](./AI_EXAM_REVISION_KIT.html) in any modern web browser (Edge, Chrome, Brave, Firefox).
4. **For Printing / Handwritten Practice**:  
   Browse the [`Handwritten_Notes/`](./Handwritten_Notes/) directory for vector handwritten notebook PDFs.
5. **For Faculty Priority Questions**:  
   Check [`Notes_and_Slides/Syllabus_and_Priority/ai-important-questions.pdf`](./Notes_and_Slides/Syllabus_and_Priority/ai-important-questions.pdf).
