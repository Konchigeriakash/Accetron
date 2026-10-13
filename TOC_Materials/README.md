# 🧠 Theory of Computation (24IS54) — Complete Exam Revision Suite

Welcome to the dedicated **Theory of Computation (Course Code: 24IS54)** exam materials repository for Semester V, Department of Information Science & Engineering.

---

## 🎯 Syllabus Scope for CIE-1 (Strictly Unit 1 & Unit 2)
* **Unit 1: Central Concepts of Automata Theory & Finite Automata**
  * Alphabets ($\Sigma$), Strings ($w$), Length ($|w|$), Empty String ($\epsilon$), Powers ($\Sigma^k$), Kleene Star ($\Sigma^*$), Positive Closure ($\Sigma^+$), Languages ($L$).
  * Deterministic Finite Automata (DFA): Formal 5-tuple $(Q, \Sigma, \delta, q_0, F)$, extended transition function $\hat{\delta}$, language acceptance.
  * Modulo / Divisibility Automata (Binary Divisible by 5, Modulo $m$ construction blueprints).
  * Parity Automata (Even $a$'s and even $b$'s product automaton).
  * Nondeterministic Finite Automata (NFA): Formal definition, non-determinism intuition, acceptance criteria, why swapping states does NOT complement an NFA.
  * Subset Construction (Powerset construction algorithm) for NFA to DFA equivalence.
  * $\epsilon$-NFA: Definition, $\epsilon\text{-CLOSURE}$, conversion to equivalent DFA.
  * Real-world applications: Lexical analyzers (Lex/Flex), text searching (Grep/KMP).
* **Unit 2: Regular Expressions, Regular Languages Properties & Minimization**
  * Regular Expressions (RE): Formal inductive definition, algebraic operators ($+, \cdot, *$), operator precedence, algebraic laws.
  * Thompson's Construction Algorithm: Inductive gadgets converting RE to $\epsilon$-NFA.
  * Converting Finite Automata to RE: State Elimination Method and Arden's Theorem ($R = Q + RP \implies R = QP^*$).
  * Pumping Lemma for Regular Languages: Formal statement ($w = xyz$, $|y| \ge 1$, $|xy| \le p$, $xy^i z \in L$), adversary game method, non-regularity proofs ($0^n 1^n$, $ww^R$, $a^p$).
  * Closure Properties: Union, Concatenation, Star, Complement, Intersection, Difference, Reversal, Homomorphism.
  * Decision Properties: Emptiness ($L = \emptyset$), Finiteness ($|L| < \infty$), Membership ($w \in L$), Equivalence ($L_1 = L_2$).
  * Minimization of Automata: Distinguishable vs Indistinguishable states, Table-Filling Algorithm (Myhill-Nerode).

---

## 📂 Repository File Index

### 🌟 Core Revision Documents (Root)
* **[`TOC_EXAM_MASTER_SUMMARY.md`](./TOC_EXAM_MASTER_SUMMARY.md)**: 24 KB exhaustive theoretical reference with mathematical definitions, theorems, algebraic laws, and DFA design blueprints.
* **[`TOC_ALL_PYQS_SOLVED.md`](./TOC_ALL_PYQS_SOLVED.md)**: All 20 exam questions (5M to 10M) with step-by-step mathematical proofs and state transition tables.
* **[`TOC_EXAM_REVISION_KIT.html`](./TOC_EXAM_REVISION_KIT.html)**: Interactive dark-mode dashboard with search & filter, collapsible PYQ cards, and 4 interactive automata tools.

### 📚 Subdirectories
* **`Notes_and_Slides/`**:
  * `Unit1/unit-1-notes.html`: Complete interactive textbook notes for Unit 1.
  * `Unit2/unit-2-notes.html`: Complete interactive textbook notes for Unit 2.
  * `Archive/toc-notes-complete.pdf`: Complete 45.5 MB course lecture notes PDF.
  * `Archive/toc-unit3-archive.pdf`: Unit 3 archive (Context-Free Grammars & Pushdown Automata).
  * `Archive/toc-unit4-archive.pdf`: Unit 4 archive (Properties of CFLs & Turing Machines).
  * `Archive/toc-unit5-archive.pdf`: Unit 5 archive (Undecidability & Post Correspondence Problem).
* **`Handwritten_Notes/`**:
  * `toc-unit1-handwritten.pdf`: High-scoring student handwritten notes for Unit 1.
  * `toc-unit2-handwritten.pdf`: High-scoring student handwritten notes for Unit 2.
  * `toc-pyq-handwritten.pdf`: Handwritten solved previous year question paper notebook.
* **`Previous_Year_Papers/`**:
  * `toc-see-jan2026.pdf`: SEE January 2026 Question Paper.
  * `toc-see-2025.pdf`: SEE 2025 Question Paper.
  * `toc-see-2024.pdf`: SEE 2024 Question Paper.
  * `toc-cie-1-2-see.pdf`: CIE 1 & 2 Question Paper Compilation.
  * `pyq-answers.html`: Interactive web view of PYQ solutions.
* **`Data_and_Scripts/`**:
  * `toc.json`: Source question bank with 20 comprehensive questions.
  * Python build and enrichment scripts.
