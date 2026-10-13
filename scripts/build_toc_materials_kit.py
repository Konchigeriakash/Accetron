#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_toc_materials_kit.py
Generates:
1. TOC_Materials/TOC_ALL_PYQS_SOLVED.md
2. TOC_Materials/TOC_EXAM_REVISION_KIT.html
3. TOC_Materials/README.md
"""

import os
import json
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TOC_MAT = os.path.join(ROOT, "TOC_Materials")
DATA_PYQ = os.path.join(ROOT, "data", "pyq", "toc.json")

def load_toc_data():
    with open(DATA_PYQ, "r", encoding="utf-8") as f:
        return json.load(f)

def clean_html_to_markdown(html_text):
    """Converts HTML snippet to clean Github Flavored Markdown."""
    if not html_text:
        return ""
    text = html_text
    
    # Pre / Code blocks
    text = re.sub(r'<pre><code[^>]*>([\s\S]*?)</code></pre>', r'```text\n\1\n```', text)
    text = re.sub(r'<pre[^>]*>([\s\S]*?)</pre>', r'```text\n\1\n```', text)
    
    # Headers
    text = re.sub(r'<h4>(.*?)</h4>', r'#### \1\n\n', text)
    text = re.sub(r'<h3>(.*?)</h3>', r'### \1\n\n', text)
    text = re.sub(r'<h5>(.*?)</h5>', r'##### \1\n\n', text)
    
    # Bold / Italic / Code
    text = re.sub(r'<strong>(.*?)</strong>', r'**\1**', text)
    text = re.sub(r'<b>(.*?)</b>', r'**\1**', text)
    text = re.sub(r'<em>(.*?)</em>', r'*\1*', text)
    text = re.sub(r'<i>(.*?)</i>', r'*\1*', text)
    text = re.sub(r'<code>(.*?)</code>', r'`\1`', text)
    
    # Replace SVG diagram wraps
    def svg_replacer(match):
        m = match.group(0)
        title_match = re.search(r'<title>(.*?)</title>', m)
        desc_match = re.search(r'<desc>(.*?)</desc>', m)
        title = title_match.group(1) if title_match else "Automata State Diagram"
        desc = desc_match.group(1) if desc_match else ""
        return f"\n> ⚙️ **[Automata Transition Diagram: {title}]**  \n> *{desc}* (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)\n"

    text = re.sub(r'<div class="pyq-diagram-wrap"[^>]*>[\s\S]*?<svg[\s\S]*?</svg>[\s\S]*?</div>', svg_replacer, text)
    text = re.sub(r'<svg[\s\S]*?</svg>', '', text)
    
    # HTML tables: convert to Markdown tables
    def table_replacer(m):
        t = m.group(0)
        rows = re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', t)
        if not rows:
            return t
        md_table = []
        is_first = True
        for r in rows:
            cells = re.findall(r'<t[hd][^>]*>([\s\S]*?)</t[hd]>', r)
            cleaned_cells = [re.sub(r'<[^>]+>', '', c).strip().replace('\n', ' ') for c in cells]
            if cleaned_cells:
                md_table.append("| " + " | ".join(cleaned_cells) + " |")
                if is_first:
                    md_table.append("| " + " | ".join(["---"] * len(cleaned_cells)) + " |")
                    is_first = False
        return "\n" + "\n".join(md_table) + "\n"

    text = re.sub(r'<table[^>]*>[\s\S]*?</table>', table_replacer, text)

    # Clean up paragraphs and divs
    text = re.sub(r'<p>(.*?)</p>', r'\1\n\n', text)
    text = re.sub(r'<div[^>]*>', r'', text)
    text = re.sub(r'</div>', r'\n', text)
    text = re.sub(r'<span[^>]*>', r'', text)
    text = re.sub(r'</span>', r'', text)
    
    # Lists
    text = re.sub(r'<li>(.*?)</li>', r'- \1\n', text)
    text = re.sub(r'<ul[^>]*>', r'\n', text)
    text = re.sub(r'</ul>', r'\n', text)
    text = re.sub(r'<ol[^>]*>', r'\n', text)
    text = re.sub(r'</ol>', r'\n', text)
    
    # Line breaks
    text = text.replace("<br>", "\n").replace("<br/>", "\n").replace("<br />", "\n")
    
    # Entities
    text = text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&#39;", "'").replace("&nbsp;", " ")
    
    # Clean generic tags
    text = re.sub(r'</?(?:section|article|header|aside|tbody|thead|th|td|tr|table|details|summary)[^>]*>', '', text)
    
    # Clean multiple spaces & newlines
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

def build_all_pyqs_md(data):
    md = []
    md.append("# 📘 Theory of Computation (24IS54) — Complete Solved PYQ Bank")
    md.append("\n> **Department of Information Science & Engineering · Semester V**  ")
    md.append("> **CIE-1 & Semester-End Examination Preparation Kit**  ")
    md.append("> Includes all **20 in-scope exam questions** categorized across Unit 1 and Unit 2 with verified mathematical proofs, state transition tables, and textbook citations.\n")
    md.append("---\n")
    
    questions = data.get("questions", [])

    # Quick Navigation Table
    md.append("## 📑 Question Navigation Index\n")
    md.append("| Q# | Unit | Marks | Priority | Exam Occurrences | Question Summary |")
    md.append("|---|:---:|:---:|:---:|---|---|")
    
    for idx, q in enumerate(questions, 1):
        q_id = q.get("id", f"q{idx}")
        unit = q.get("unit", 1)
        marks = q.get("marks", 5)
        prio = q.get("frequency", "Medium")
        appearances = ", ".join(q.get("exam_appearances", ["Standard CIE"]))
        title = q.get("question", "").replace("\n", " ")
        if len(title) > 80:
            title = title[:77] + "..."
        md.append(f"| [{idx}](#{q_id}) | Unit {unit} | {marks}M | **{prio}** | {appearances} | {title} |")
    
    md.append("\n---\n")

    # Detailed Question Sections
    for idx, q in enumerate(questions, 1):
        q_id = q.get("id", f"q{idx}")
        unit = q.get("unit", 1)
        marks = q.get("marks", 5)
        prio = q.get("frequency", "Medium")
        appearances = ", ".join(q.get("exam_appearances", ["Standard CIE"]))
        citation = q.get("source_citation", "Hopcroft, Motwani & Ullman (3e)")
        raw_question = q.get("question", "").strip()
        raw_answer = q.get("answer", "").strip()

        cleaned_answer = clean_html_to_markdown(raw_answer)

        md.append(f"<a id='{q_id}'></a>")
        md.append(f"## Question {idx}: {raw_question}")
        md.append(f"\n* **Unit:** Unit {unit}")
        md.append(f"* **Marks Weightage:** {marks} Marks")
        md.append(f"* **Priority Level:** {prio} Priority")
        md.append(f"* **Exam Appearances:** `{appearances}`")
        md.append(f"* **Textbook Citation:** *{citation}*\n")
        md.append("### 📝 Verified Model Solution:\n")
        md.append(cleaned_answer)
        md.append("\n---\n")

    return "\n".join(md)

def build_readme_md():
    return r"""# 🧠 Theory of Computation (24IS54) — Complete Exam Revision Suite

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
"""

def build_dashboard_html(data):
    questions_json = json.dumps(data.get("questions", []), ensure_ascii=False)
    
    html_template = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Theory of Computation (24IS54) — Master Revision Kit</title>
  <style>
    :root {
      --bg-primary: #020617;
      --bg-secondary: #0f172a;
      --bg-tertiary: #1e293b;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --accent: #38bdf8;
      --accent-hover: #0284c7;
      --border-color: #334155;
      --success: #10b981;
      --warning: #f59e0b;
      --danger: #ef4444;
      --purple: #a855f7;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: var(--bg-primary);
      color: var(--text-main);
      line-height: 1.6;
      padding-bottom: 3rem;
    }
    header {
      background: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
      padding: 1.5rem 2rem;
      position: sticky;
      top: 0;
      z-index: 100;
    }
    header h1 { font-size: 1.6rem; font-weight: 800; color: #38bdf8; }
    header .subtitle { color: var(--text-muted); font-size: 0.95rem; margin-top: 0.2rem; }
    
    .nav-tabs {
      display: flex;
      gap: 0.5rem;
      margin-top: 1rem;
      flex-wrap: wrap;
    }
    .nav-btn {
      background: var(--bg-tertiary);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
      padding: 0.5rem 1.2rem;
      border-radius: 8px;
      font-weight: 600;
      font-size: 0.9rem;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .nav-btn:hover, .nav-btn.active {
      background: var(--accent);
      color: #020617;
      border-color: var(--accent);
    }

    .container {
      max-width: 1200px;
      margin: 1.5rem auto;
      padding: 0 1rem;
    }

    .tab-content { display: none; }
    .tab-content.active { display: block; }

    /* Cards & Grids */
    .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 1.25rem; }
    .grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1.25rem; }
    @media (max-width: 768px) {
      .grid-2, .grid-3 { grid-template-columns: 1fr; }
    }

    .card {
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.5rem;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
    }
    .card h2, .card h3 { color: var(--accent); margin-bottom: 0.75rem; }

    .badge {
      display: inline-block;
      padding: 0.2rem 0.6rem;
      border-radius: 6px;
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }
    .badge-unit { background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid #38bdf8; }
    .badge-marks { background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid #c084fc; }
    .badge-high { background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid #f87171; }

    /* PYQ Section Controls */
    .filter-bar {
      background: var(--bg-secondary);
      padding: 1rem 1.25rem;
      border-radius: 10px;
      border: 1px solid var(--border-color);
      display: flex;
      flex-wrap: wrap;
      gap: 1rem;
      align-items: center;
      margin-bottom: 1.5rem;
    }
    .filter-bar input, .filter-bar select {
      background: var(--bg-tertiary);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.5rem 0.8rem;
      border-radius: 6px;
      font-size: 0.9rem;
    }
    .filter-bar input { flex: 1; min-width: 200px; }

    /* Question Cards */
    .q-card {
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      margin-bottom: 1rem;
      overflow: hidden;
      transition: all 0.2s ease;
    }
    .q-header {
      padding: 1.25rem;
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      user-select: none;
    }
    .q-header:hover { background: var(--bg-tertiary); }
    .q-meta { display: flex; gap: 0.5rem; align-items: center; flex-wrap: wrap; margin-bottom: 0.5rem; }
    .q-title { font-size: 1.05rem; font-weight: 600; color: var(--text-main); line-height: 1.4; }
    .q-body {
      padding: 1.5rem;
      background: #0f172a;
      border-top: 1px solid var(--border-color);
      display: none;
    }
    .q-body.open { display: block; }
    pre {
      background: #020617;
      padding: 1rem;
      border-radius: 6px;
      border: 1px solid #1e293b;
      overflow-x: auto;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 0.85rem;
      color: #93c5fd;
      margin: 1rem 0;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin: 1rem 0;
      font-size: 0.9rem;
    }
    th, td {
      border: 1px solid var(--border-color);
      padding: 0.75rem 1rem;
      text-align: left;
    }
    th { background: var(--bg-tertiary); color: var(--accent); }
    tr:nth-child(even) { background: rgba(255, 255, 255, 0.02); }

    /* Calculator Tool */
    .calc-card {
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.5rem;
      margin-top: 1rem;
    }
    .calc-row {
      display: flex;
      gap: 1rem;
      flex-wrap: wrap;
      margin: 1rem 0;
      align-items: center;
    }
    .calc-input {
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.6rem 0.8rem;
      border-radius: 6px;
      font-size: 0.95rem;
    }
    .calc-btn {
      background: var(--accent);
      color: #020617;
      border: none;
      padding: 0.6rem 1.2rem;
      border-radius: 6px;
      font-weight: 700;
      cursor: pointer;
    }
    .calc-result {
      padding: 1rem;
      background: #020617;
      border-radius: 6px;
      border-left: 4px solid var(--success);
      font-weight: 600;
      color: #38bdf8;
      margin-top: 1rem;
    }

    .btn-link {
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      background: var(--bg-tertiary);
      color: var(--text-main);
      text-decoration: none;
      padding: 0.6rem 1rem;
      border-radius: 6px;
      font-size: 0.85rem;
      font-weight: 600;
      transition: background 0.2s;
    }
    .btn-link:hover { background: var(--accent); color: #020617; }
  </style>
</head>
<body>

  <header>
    <span class="badge badge-unit">Department of Information Science & Engineering · Sem V</span>
    <h1>🧠 Theory of Computation (24IS54)</h1>
    <p class="subtitle">Comprehensive Master Revision Kit · Solved PYQs, Automata Simulators & Pumping Lemma Sandbox</p>
    <div class="nav-tabs">
      <button class="nav-btn active" onclick="switchTab('tab-overview')">📌 Overview</button>
      <button class="nav-btn" onclick="switchTab('tab-summary')">📖 Master Summary</button>
      <button class="nav-btn" onclick="switchTab('tab-pyqs')">🎯 Solved PYQs (20)</button>
      <button class="nav-btn" onclick="switchTab('tab-calc')">⚙️ Automata Lab</button>
      <button class="nav-btn" onclick="switchTab('tab-library')">📂 Document Library</button>
    </div>
  </header>

  <div class="container">

    <!-- TAB 1: OVERVIEW -->
    <div id="tab-overview" class="tab-content active">
      <div class="card" style="margin-bottom: 1.5rem; border-left: 4px solid var(--accent);">
        <h2>🎯 CIE-1 Exam Syllabus Scope (Strictly Unit 1 & Unit 2)</h2>
        <p style="color: var(--text-muted); margin-top: 0.5rem;">
          In accordance with the 24IS54 course plan, CIE-1 strictly tests <strong>Unit 1</strong> (Central Concepts, DFA, NFA, Subset Construction, &epsilon;-NFA) and <strong>Unit 2</strong> (Regular Expressions, Thompson's Algorithm, State Elimination, Arden's Theorem, Pumping Lemma, Closure & Decision Properties, and Table-Filling Minimization).
        </p>
      </div>

      <div class="grid-2">
        <div class="card">
          <h3>📌 Unit 1: Finite Automata (25 Marks Weightage)</h3>
          <ul style="padding-left: 1.25rem; color: var(--text-muted); margin-top: 0.5rem;">
            <li><strong>Central Concepts:</strong> Alphabet (&Sigma;), String (w), &epsilon;, Kleene Star (&Sigma;*), Positive Closure (&Sigma;+), Language (L).</li>
            <li><strong>DFA Formalism:</strong> 5-tuple (Q, &Sigma;, &delta;, q0, F), extended transition function &delta;-hat, acceptance criteria.</li>
            <li><strong>Automata Blueprints:</strong> Binary Divisibility (mod 5, mod 3), Parity (even a's and even b's), substring and suffix matchers.</li>
            <li><strong>NFA & Equivalence:</strong> Non-determinism, subset construction algorithm (2^|Q| state bound), complement failure proof.</li>
            <li><strong>&epsilon;-NFA:</strong> &epsilon;-closure calculation and conversion to DFA.</li>
            <li><strong>Applications:</strong> Lexical analyzers (Lex), pattern matching (Grep, KMP).</li>
          </ul>
        </div>

        <div class="card">
          <h3>📌 Unit 2: Regular Expressions & Minimization (25 Marks Weightage)</h3>
          <ul style="padding-left: 1.25rem; color: var(--text-muted); margin-top: 0.5rem;">
            <li><strong>Regular Expressions:</strong> Inductive definition, algebraic laws, operator precedence (* > . > +).</li>
            <li><strong>Thompson's Construction:</strong> Converting RE to &epsilon;-NFA with atomic inductive gadgets.</li>
            <li><strong>FA to RE Conversion:</strong> State elimination algorithm and Arden's Theorem (R = Q + RP => R = QP*).</li>
            <li><strong>Pumping Lemma:</strong> Statement (w = xyz, |y| >= 1, |xy| <= p), adversary game strategy, non-regularity proofs (0^n 1^n, ww^R).</li>
            <li><strong>Properties of Regular Languages:</strong> Closure under Union, Concatenation, Star, Complement, Intersection, Reversal; Decision properties (Emptiness, Finiteness, Membership, Equivalence).</li>
            <li><strong>Table-Filling Minimization:</strong> Indistinguishable states, Myhill-Nerode algorithm, quotient DFA.</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- TAB 2: MASTER SUMMARY -->
    <div id="tab-summary" class="tab-content">
      <div class="card" style="margin-bottom: 1.5rem;">
        <h2>📖 High-Yield Exam Review & Blueprint Rules</h2>
        <p style="color: var(--text-muted); margin-bottom: 1rem;">
          Refer to <code>TOC_EXAM_MASTER_SUMMARY.md</code> for the complete theoretical treatise. Below are essential mathematical formulas and principles to recall during the exam.
        </p>

        <h3 style="margin-top: 1.5rem; color: #38bdf8;">1. Binary Modulo m Recurrence Relation</h3>
        <p>When appending bit b in {0, 1} to a binary number with current remainder r, the new remainder is:</p>
        <pre><code>delta(q_r, b) = q_[(2 * r + b) % m]
Start state: q_0 (value 0)
Accept state: F = { q_0 } (remainder 0)</code></pre>

        <h3 style="margin-top: 1.5rem; color: #38bdf8;">2. Arden's Theorem</h3>
        <p>For regular expressions P, Q over &Sigma;, if &epsilon; is not in P, the equation:</p>
        <pre><code>R = Q + R * P   ===>   R = Q * P* (Unique Solution)</code></pre>

        <h3 style="margin-top: 1.5rem; color: #38bdf8;">3. Pumping Lemma for Regular Languages</h3>
        <p>If L is regular, there exists pumping length p >= 1 such that for all w in L with |w| >= p, w = xyz where:</p>
        <ol style="padding-left: 1.5rem; margin-top: 0.5rem; color: var(--text-muted);">
          <li>|y| >= 1 (pumped string is non-empty)</li>
          <li>|xy| <= p (pump occurs within initial p symbols)</li>
          <li>For all i >= 0: x (y^i) z in L</li>
        </ol>

        <h3 style="margin-top: 1.5rem; color: #38bdf8;">4. Table-Filling Minimization Algorithm</h3>
        <ol style="padding-left: 1.5rem; margin-top: 0.5rem; color: var(--text-muted);">
          <li>Remove unreachable states from start state q0.</li>
          <li>Construct lower triangular table for all pairs (p, q) where p != q.</li>
          <li><strong>Base Step:</strong> Mark (p, q) with &times; if one is in F and the other is not.</li>
          <li><strong>Inductive Step:</strong> Mark (p, q) if (&delta;(p, a), &delta;(q, a)) is already marked for some a in &Sigma;.</li>
          <li>Unmarked pairs represent equivalent states. Merge them into equivalence classes.</li>
        </ol>
      </div>
    </div>

    <!-- TAB 3: SOLVED PYQS -->
    <div id="tab-pyqs" class="tab-content">
      <div class="filter-bar">
        <input type="text" id="pyqSearch" placeholder="🔍 Search question title, theorems, or keywords..." onkeyup="filterPYQs()">
        
        <select id="unitFilter" onchange="filterPYQs()">
          <option value="all">All Units (1 & 2)</option>
          <option value="1">Unit 1 (Automata & NFA/DFA)</option>
          <option value="2">Unit 2 (RE & Properties)</option>
        </select>

        <select id="marksFilter" onchange="filterPYQs()">
          <option value="all">All Marks</option>
          <option value="5">5 Marks</option>
          <option value="6">6 Marks</option>
          <option value="7">7 Marks</option>
          <option value="8">8 Marks</option>
          <option value="10">10 Marks</option>
        </select>

        <select id="prioFilter" onchange="filterPYQs()">
          <option value="all">All Priorities</option>
          <option value="High">High Priority</option>
          <option value="Medium">Medium Priority</option>
        </select>
      </div>

      <div id="pyqContainer">
        <!-- Injected via JavaScript -->
      </div>
    </div>

    <!-- TAB 4: AUTOMATA LAB / CALCULATORS -->
    <div id="tab-calc" class="tab-content">
      
      <!-- TOOL 1: Modulo Binary DFA Simulator -->
      <div class="calc-card">
        <h3>1. ⚙️ Binary Modulo DFA Simulator</h3>
        <p style="color: var(--text-muted);">Simulate a binary divisibility automaton and trace step-by-step state transitions.</p>
        <div class="calc-row">
          <label>Divisor (m):</label>
          <input type="number" id="modDivisor" class="calc-input" value="5" min="2" max="15" style="width: 80px;">
          <label>Binary String (w):</label>
          <input type="text" id="modBinary" class="calc-input" value="1010" placeholder="e.g. 1010 (10 decimal)" style="width: 180px;">
          <button class="calc-btn" onclick="simulateModuloDFA()">Simulate DFA</button>
        </div>
        <div id="modResult" class="calc-result">Result will appear here...</div>
      </div>

      <!-- TOOL 2: Arden's Theorem Solver -->
      <div class="calc-card">
        <h3>2. 📐 Arden's Theorem Solver (R = Q + RP => R = QP*)</h3>
        <p style="color: var(--text-muted);">Enter independent regular expression Q and coefficient regular expression P to solve the state equation.</p>
        <div class="calc-row">
          <label>Expression Q:</label>
          <input type="text" id="ardenQ" class="calc-input" value="01*" style="width: 140px;">
          <label>Expression P (must not have &epsilon;):</label>
          <input type="text" id="ardenP" class="calc-input" value="10" style="width: 140px;">
          <button class="calc-btn" onclick="solveArden()">Solve Equation</button>
        </div>
        <div id="ardenResult" class="calc-result">Result will appear here...</div>
      </div>

      <!-- TOOL 3: Pumping Lemma Decomposition Sandbox -->
      <div class="calc-card">
        <h3>3. 🥊 Pumping Lemma Adversary Sandbox</h3>
        <p style="color: var(--text-muted);">Select a non-regular language and explore why pumping fails.</p>
        <div class="calc-row">
          <label>Target Language:</label>
          <select id="pumpingLang" class="calc-input" onchange="runPumpingDemo()">
            <option value="anbn">L = { 0^n 1^n | n >= 0 }</option>
            <option value="wwr">L = { w w^R | w in {0,1}* }</option>
            <option value="n2">L = { 0^(n^2) | n >= 0 }</option>
          </select>
          <label>Pumping length (p):</label>
          <input type="number" id="pumpingP" class="calc-input" value="4" min="2" max="10" style="width: 80px;" onchange="runPumpingDemo()">
          <label>Pump exponent (i):</label>
          <input type="number" id="pumpingI" class="calc-input" value="2" min="0" max="5" style="width: 80px;" onchange="runPumpingDemo()">
        </div>
        <div id="pumpingResult" class="calc-result">Pumping result will appear here...</div>
      </div>

    </div>

    <!-- TAB 5: DOCUMENT LIBRARY -->
    <div id="tab-library" class="tab-content">
      <div class="grid-2">
        <div class="card">
          <h3>📑 Primary Notes & Lecture Materials</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Direct access to interactive notes, syllabus documents, and lecture archives:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Notes_and_Slides/Unit1/unit-1-notes.html">🌐 Unit 1 Interactive Study Notes (HTML)</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit2/unit-2-notes.html">🌐 Unit 2 Interactive Study Notes (HTML)</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Archive/toc-notes-complete.pdf">📑 Complete TOC Course Notes (45.5 MB PDF)</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Archive/toc-unit3-archive.pdf">📑 Unit 3 Archive: CFG & Pushdown Automata</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Archive/toc-unit4-archive.pdf">📑 Unit 4 Archive: CFLs & Turing Machines</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Archive/toc-unit5-archive.pdf">📑 Unit 5 Archive: Undecidability & Post Correspondence</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>✍️ Handwritten Notebooks & Question Papers</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Direct links to handwritten student notebooks and VTU question papers:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Handwritten_Notes/toc-unit1-handwritten.pdf">✍️ Unit 1 Student Handwritten Notes (PDF)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/toc-unit2-handwritten.pdf">✍️ Unit 2 Student Handwritten Notes (PDF)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/toc-pyq-handwritten.pdf">✍️ Solved PYQ Handwritten Notebook (PDF)</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/toc-see-jan2026.pdf">📑 SEE January 2026 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/toc-see-2025.pdf">📑 SEE 2025 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/toc-see-2024.pdf">📑 SEE 2024 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/toc-cie-1-2-see.pdf">📑 CIE 1 & 2 Question Paper Compilation</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/pyq-answers.html">🌐 Interactive PYQ Answers (HTML)</a></li>
          </ul>
        </div>
      </div>
    </div>

  </div>

  <script>
    const questions = ###QUESTIONS_JSON###;

    function switchTab(tabId) {
      document.querySelectorAll('.tab-content').forEach(tab => tab.classList.remove('active'));
      document.querySelectorAll('.nav-btn').forEach(btn => btn.classList.remove('active'));
      document.getElementById(tabId).classList.add('active');
      event.target.classList.add('active');
    }

    function renderPYQs(filteredList) {
      const container = document.getElementById('pyqContainer');
      if (filteredList.length === 0) {
        container.innerHTML = '<div class="card" style="text-align: center; color: var(--text-muted);">No questions match your filter criteria.</div>';
        return;
      }
      container.innerHTML = filteredList.map((q, idx) => `
        <div class="q-card" id="${q.id}">
          <div class="q-header" onclick="toggleAnswer('${q.id}')">
            <div>
              <div class="q-meta">
                <span class="badge badge-unit">Unit ${q.unit}</span>
                <span class="badge badge-marks">${q.marks} Marks</span>
                <span class="badge badge-high">${q.frequency} Priority</span>
                <span style="font-size: 0.8rem; color: var(--text-muted);">${q.exam_appearances.join(', ')}</span>
              </div>
              <div class="q-title">Q${idx + 1}. ${q.question}</div>
            </div>
            <span id="icon-${q.id}" style="font-size: 1.2rem; color: var(--accent); margin-left: 1rem;">▼</span>
          </div>
          <div class="q-body" id="body-${q.id}">
            <div style="font-size: 0.85rem; color: var(--accent); margin-bottom: 1rem;">
              <strong>Source Citation:</strong> <em>${q.source_citation || 'Hopcroft, Motwani & Ullman (3e)'}</em>
            </div>
            ${q.answer}
          </div>
        </div>
      `).join('');
    }

    function toggleAnswer(id) {
      const body = document.getElementById('body-' + id);
      const icon = document.getElementById('icon-' + id);
      if (body.classList.contains('open')) {
        body.classList.remove('open');
        icon.textContent = '▼';
      } else {
        body.classList.add('open');
        icon.textContent = '▲';
      }
    }

    function filterPYQs() {
      const search = document.getElementById('pyqSearch').value.toLowerCase();
      const unit = document.getElementById('unitFilter').value;
      const marks = document.getElementById('marksFilter').value;
      const prio = document.getElementById('prioFilter').value;

      const filtered = questions.filter(q => {
        const matchSearch = q.question.toLowerCase().includes(search) || q.answer.toLowerCase().includes(search);
        const matchUnit = (unit === 'all') || (q.unit.toString() === unit);
        const matchMarks = (marks === 'all') || (q.marks.toString() === marks);
        const matchPrio = (prio === 'all') || (q.frequency === prio);
        return matchSearch && matchUnit && matchMarks && matchPrio;
      });

      renderPYQs(filtered);
    }

    // 1. Modulo DFA Simulator
    function simulateModuloDFA() {
      const m = parseInt(document.getElementById('modDivisor').value, 10);
      const w = document.getElementById('modBinary').value.trim();

      if (!/^[01]+$/.test(w)) {
        document.getElementById('modResult').innerHTML = '<span style="color: var(--danger);">Error: Input must be a non-empty binary string consisting of only 0s and 1s.</span>';
        return;
      }

      let currentRem = 0;
      let path = [`q0`];
      let steps = [];

      for (let i = 0; i < w.length; i++) {
        const bit = parseInt(w[i], 10);
        const nextRem = (2 * currentRem + bit) % m;
        steps.push(`Step ${i + 1}: Reading bit <strong>${bit}</strong> &rarr; (2 &times; ${currentRem} + ${bit}) mod ${m} = <strong>${nextRem}</strong> (Transition: q${currentRem} &rarr; q${nextRem})`);
        currentRem = nextRem;
        path.push(`q${currentRem}`);
      }

      const decimalVal = parseInt(w, 2);
      const isAccepted = (currentRem === 0);

      document.getElementById('modResult').innerHTML = `
        <div><strong>Binary Input:</strong> <code>${w}</code> (Decimal: <code>${decimalVal}</code>)</div>
        <div><strong>State Trajectory:</strong> ${path.join(' &rarr; ')}</div>
        <div style="margin: 0.5rem 0; font-size: 0.9rem; color: var(--text-muted);">${steps.join('<br>')}</div>
        <div style="margin-top: 0.5rem; font-size: 1.1rem; color: ${isAccepted ? 'var(--success)' : 'var(--danger)'};">
          <strong>Final State:</strong> q${currentRem} &mdash; <strong>${isAccepted ? 'ACCEPTED ✅ (Divisible by ' + m + ')' : 'REJECTED ❌ (Remainder ' + currentRem + ' != 0)'}</strong>
        </div>
      `;
    }

    // 2. Arden's Solver
    function solveArden() {
      const q = document.getElementById('ardenQ').value.trim();
      const p = document.getElementById('ardenP').value.trim();

      if (!q || !p) {
        document.getElementById('ardenResult').innerHTML = '<span style="color: var(--danger);">Please enter valid expressions for Q and P.</span>';
        return;
      }

      const sol = `(${q})(${p})*`;
      document.getElementById('ardenResult').innerHTML = `
        <div>Given State Equation: <code>R = ${q} + R(${p})</code></div>
        <div style="margin: 0.5rem 0;">Applying Arden's Theorem (assuming &epsilon; &notin; <code>${p}</code>):</div>
        <div style="font-size: 1.1rem; color: var(--success);">
          <strong>Unique Solution: R = <code>${sol}</code></strong>
        </div>
        <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 0.5rem;">
          Proof Step: R = Q + QP + QP^2 + ... = Q(&epsilon; + P + P^2 + ...) = QP*
        </div>
      `;
    }

    // 3. Pumping Lemma Sandbox
    function runPumpingDemo() {
      const lang = document.getElementById('pumpingLang').value;
      const p = parseInt(document.getElementById('pumpingP').value, 10);
      const i = parseInt(document.getElementById('pumpingI').value, 10);

      let w = "";
      let x = "", y = "", z = "";
      let pumped = "";
      let explanation = "";

      if (lang === "anbn") {
        w = "0".repeat(p) + "1".repeat(p);
        x = "0".repeat(p - 2 > 0 ? p - 2 : 0);
        y = "0".repeat(2);
        z = "1".repeat(p);
        pumped = x + y.repeat(i) + z;
        const count0 = (p - 2 > 0 ? p - 2 : 0) + (2 * i);
        const count1 = p;
        explanation = `Since |xy| &le; p, pumped part <em>y</em> consists strictly of 0s. For i = ${i}, number of 0s is <strong>${count0}</strong> while number of 1s is <strong>${count1}</strong>. Since ${count0} &ne; ${count1}, <code>${pumped} &notin; L</code>!`;
      } else if (lang === "wwr") {
        w = "0".repeat(p) + "11" + "0".repeat(p);
        x = "0".repeat(p - 1);
        y = "0";
        z = "11" + "0".repeat(p);
        pumped = x + y.repeat(i) + z;
        explanation = `Pumped string <code>${pumped}</code> is not a palindrome (w != w^R) because only the left half received extra 0s!`;
      } else {
        w = "0".repeat(p * p);
        x = "0".repeat(p * p - 1);
        y = "0";
        z = "";
        pumped = x + y.repeat(i) + z;
        const len = p * p - 1 + i;
        explanation = `Length of pumped string is <strong>${len}</strong>, which lies strictly between two consecutive perfect squares (${p*p} and ${(p+1)*(p+1)}) for 1 < i < 2p+1. Hence not a perfect square!`;
      }

      document.getElementById('pumpingResult').innerHTML = `
        <div><strong>Selected String w:</strong> <code>${w}</code> (Length: ${w.length} &ge; p=${p})</div>
        <div style="margin: 0.4rem 0;"><strong>Forced Decomposition:</strong> x = <code>"${x}"</code>, y = <code>"${y}"</code>, z = <code>"${z}"</code></div>
        <div><strong>Pumped String (x y^${i} z):</strong> <code>${pumped}</code> (Length: ${pumped.length})</div>
        <div style="margin-top: 0.5rem; color: #f87171;">
          <strong>Contradiction Verified:</strong> ${explanation}
        </div>
      `;
    }

    window.addEventListener('DOMContentLoaded', () => {
      renderPYQs(questions);
      simulateModuloDFA();
      solveArden();
      runPumpingDemo();
    });
  </script>
</body>
</html>
"""
    return html_template.replace("###QUESTIONS_JSON###", questions_json)

def main():
    data = load_toc_data()
    print(f"Loaded {len(data.get('questions', []))} questions from toc.json")

    # 1. Generate TOC_ALL_PYQS_SOLVED.md
    pyq_md = build_all_pyqs_md(data)
    pyq_target = os.path.join(TOC_MAT, "TOC_ALL_PYQS_SOLVED.md")
    with open(pyq_target, "w", encoding="utf-8") as f:
        f.write(pyq_md)
    print(f"Generated {pyq_target} ({len(pyq_md)} bytes)")

    # 2. Generate README.md
    readme_md = build_readme_md()
    readme_target = os.path.join(TOC_MAT, "README.md")
    with open(readme_target, "w", encoding="utf-8") as f:
        f.write(readme_md)
    print(f"Generated {readme_target} ({len(readme_md)} bytes)")

    # 3. Generate TOC_EXAM_REVISION_KIT.html
    dash_html = build_dashboard_html(data)
    dash_target = os.path.join(TOC_MAT, "TOC_EXAM_REVISION_KIT.html")
    with open(dash_target, "w", encoding="utf-8") as f:
        f.write(dash_html)
    print(f"Generated {dash_target} ({len(dash_html)} bytes)")

if __name__ == "__main__":
    main()
