#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ai_materials_kit.py
Generates:
1. AI_Materials/AI_ALL_PYQS_SOLVED.md
2. AI_Materials/AI_EXAM_REVISION_KIT.html
3. AI_Materials/README.md
"""

import os
import json
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
AI_MAT = os.path.join(ROOT, "AI_Materials")
DATA_PYQ = os.path.join(ROOT, "data", "pyq", "ai.json")

def load_ai_data():
    with open(DATA_PYQ, "r", encoding="utf-8") as f:
        return json.load(f)

def clean_html_to_markdown(html_text):
    """Converts HTML snippet to clean Github Flavored Markdown."""
    if not html_text:
        return ""
    text = html_text
    
    # Pre tags containing ASCII diagrams
    text = re.sub(r'<pre class="pyq-ascii-art"[^>]*>([\s\S]*?)</pre>', r'```text\n\1\n```', text)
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
        title = title_match.group(1) if title_match else "Architecture Diagram"
        desc = desc_match.group(1) if desc_match else ""
        return f"\n> 📊 **[Visual Architecture Diagram: {title}]**  \n> *{desc}* (Rendered in SVG format in `AI_EXAM_REVISION_KIT.html`)\n"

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
    md.append("# 📘 Artificial Intelligence (24ISE552) — Complete Solved PYQ Bank")
    md.append("\n> **Department of Information Science & Engineering · Semester V**  ")
    md.append("> **CIE-1 & Semester-End Examination Preparation Kit**  ")
    md.append("> Includes all **22 in-scope exam questions** categorized across Unit 1 and Unit 2 with verified step-by-step model answers, search tree traces, and textbook citations.\n")
    md.append("---\n")
    
    questions = data.get("questions", [])

    # Quick Navigation Table
    md.append("## 📑 Question Navigation Index\n")
    md.append("| Q# | Unit | Marks | Priority | Exam Occurrences | Question Summary |")
    md.append("|---|:---:|:---:|:---:|---|---|")
    
    for idx, q in enumerate(questions, 1):
        q_id = q["id"]
        unit = q["unit"]
        marks = f"{q['marks']}M"
        prio = q.get("priority", "High")
        years = ", ".join(q.get("years", []))
        short_q = q["question"][:65] + "..." if len(q["question"]) > 65 else q["question"]
        short_q = short_q.replace("|", "/")
        md.append(f"| [{idx}](#{q_id}) | Unit {unit} | {marks} | **{prio}** | {years} | {short_q} |")
    
    md.append("\n---\n")

    current_unit = None
    for idx, q in enumerate(questions, 1):
        if q["unit"] != current_unit:
            current_unit = q["unit"]
            unit_titles = {
                1: "Unit 1: Introduction to AI, Intelligent Agents, PEAS Framework & Problem Formulation",
                2: "Unit 2: Uninformed, Informed (Heuristic), Local & Adversarial Search (Minimax & Alpha-Beta)"
            }
            md.append(f"\n# 🏛️ {unit_titles.get(current_unit, f'Unit {current_unit}')}\n")
            md.append("---\n")
            
        q_id = q["id"]
        marks = q["marks"]
        priority = q.get("priority", "High")
        years = ", ".join(q.get("years", []))
        citation = q.get("source_citation", "Russell & Norvig (AIMA 4th ed.) / Rich & Knight")
        question_text = q["question"]
        answer_md = clean_html_to_markdown(q["answer"])
        
        md.append(f"### <a id=\"{q_id}\"></a>Question {idx} [{q_id.upper()}]: {question_text}")
        md.append(f"\n- **Unit:** Unit {current_unit} | **Marks:** {marks} Marks | **Priority:** `{priority}`")
        md.append(f"- **Exam Appearances:** {years}")
        md.append(f"- **Textbook Citation:** *{citation}*\n")
        md.append("#### 💡 Model Answer & Technical Analysis:\n")
        md.append(answer_md)
        md.append("\n---\n")

    # Add out of scope reference list
    if "out_of_scope_questions" in data:
        md.append("\n## 🚫 Out-of-Scope Questions Log (Preserved for SEE / Full Syllabus Reference)\n")
        md.append("| Q# | Paper | Question Summary | Exclusion Reason |")
        md.append("|---|---|---|---|")
        for oos in data["out_of_scope_questions"]:
            oid = oos.get("id", "N/A")
            paper = oos.get("paper", "N/A")
            q_sum = oos.get("question", "")[:65] + "..."
            reason = oos.get("reason", "Outside CIE-1 Cutoff")
            md.append(f"| `{oid}` | {paper} | {q_sum} | {reason} |")
        md.append("\n")

    return "\n".join(md)

def build_readme_md():
    content = """# 📦 Artificial Intelligence (24ISE552) — Comprehensive Materials & Exam Kit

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
| **Unit 2** | Uninformed Search (BFS, DFS, UCS, DLS, IDS, Bidirectional), Heuristic Search (Greedy Best-First, A* Graph Search, Admissibility, Consistency), Local Search (Hill Climbing, Simulated Annealing), Adversarial Games (Minimax, Alpha-Beta pruning) | BFS vs DFS vs IDS comparison table, Bidirectional search efficiency, A* 8-puzzle trace, Admissibility ($h \le h^*$) vs Consistency ($h(n) \le c + h(n')$), Alpha-Beta pruning game tree trace ($\alpha \ge \beta$), Hill climbing failure modes | **10 Questions** (ai-q12 to ai-q20, ai-q22) |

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
"""
    return content

def build_dashboard_html(data):
    questions = data.get("questions", [])
    questions_json = json.dumps([{
        "id": q["id"],
        "unit": q["unit"],
        "marks": q["marks"],
        "priority": q.get("priority", "High"),
        "title": q["question"],
        "years": q.get("years", []),
        "citation": q.get("source_citation", "Russell & Norvig / Rich & Knight"),
        "answer": q["answer"]
    } for q in questions], ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Artificial Intelligence (24ISE552) — Interactive Exam Revision Kit</title>
  <style>
    :root {{
      --bg-primary: #0f172a;
      --bg-secondary: #1e293b;
      --bg-tertiary: #334155;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --accent: #38bdf8;
      --accent-hover: #0ea5e9;
      --border-color: rgba(255, 255, 255, 0.1);
      --card-bg: rgba(30, 41, 59, 0.7);
      --success: #10b981;
      --warning: #f59e0b;
      --purple: #a855f7;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: var(--bg-primary);
      color: var(--text-main);
      line-height: 1.6;
      padding: 0;
      margin: 0;
    }}
    header {{
      background: linear-gradient(135deg, #1e1b4b 0%, #0f172a 100%);
      border-bottom: 1px solid var(--border-color);
      padding: 2.5rem 1.5rem 1.5rem;
      text-align: center;
      position: sticky;
      top: 0;
      z-index: 100;
      backdrop-filter: blur(12px);
    }}
    .badge {{
      display: inline-block;
      padding: 0.25rem 0.75rem;
      border-radius: 9999px;
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 0.75rem;
    }}
    .badge-primary {{ background: rgba(56, 189, 248, 0.2); color: var(--accent); border: 1px solid var(--accent); }}
    .badge-unit {{ background: rgba(168, 85, 247, 0.2); color: var(--purple); border: 1px solid var(--purple); }}
    .badge-marks {{ background: rgba(16, 185, 129, 0.2); color: var(--success); border: 1px solid var(--success); }}
    h1 {{ font-size: 2.2rem; margin-bottom: 0.5rem; font-weight: 800; }}
    .subtitle {{ color: var(--text-muted); font-size: 1rem; max-width: 800px; margin: 0 auto 1.5rem; }}
    .nav-tabs {{
      display: flex;
      justify-content: center;
      gap: 0.5rem;
      flex-wrap: wrap;
      margin-top: 1rem;
    }}
    .nav-btn {{
      background: var(--bg-secondary);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
      padding: 0.6rem 1.2rem;
      border-radius: 8px;
      font-size: 0.9rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
    }}
    .nav-btn:hover {{ color: var(--text-main); background: var(--bg-tertiary); }}
    .nav-btn.active {{
      background: var(--accent);
      color: #0f172a;
      border-color: var(--accent);
      box-shadow: 0 0 15px rgba(56, 189, 248, 0.4);
    }}
    .container {{
      max-width: 1200px;
      margin: 2rem auto;
      padding: 0 1.5rem 4rem;
    }}
    .tab-content {{ display: none; }}
    .tab-content.active {{ display: block; animation: fadeIn 0.3s ease; }}
    @keyframes fadeIn {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: translateY(0); }} }}

    /* Cards & Layout */
    .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 1.5rem; margin-top: 1.5rem; }}
    .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; margin-top: 1.5rem; }}
    .card {{
      background: var(--card-bg);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.5rem;
      backdrop-filter: blur(8px);
      transition: border-color 0.2s, transform 0.2s;
    }}
    .card:hover {{ border-color: rgba(56, 189, 248, 0.4); transform: translateY(-2px); }}
    .card h3 {{ color: var(--accent); font-size: 1.3rem; margin-bottom: 0.75rem; }}
    .card h4 {{ color: var(--text-main); font-size: 1.05rem; margin: 1rem 0 0.5rem; }}

    /* Search & Filter Bar */
    .filter-panel {{
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      padding: 1.25rem;
      border-radius: 12px;
      margin-bottom: 2rem;
      display: flex;
      flex-wrap: wrap;
      gap: 1rem;
      align-items: center;
    }}
    .search-input {{
      flex: 1;
      min-width: 250px;
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.75rem 1rem;
      border-radius: 8px;
      font-size: 0.95rem;
      outline: none;
    }}
    .search-input:focus {{ border-color: var(--accent); box-shadow: 0 0 10px rgba(56, 189, 248, 0.2); }}
    .filter-select {{
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.75rem 1rem;
      border-radius: 8px;
      font-size: 0.9rem;
      outline: none;
      cursor: pointer;
    }}

    /* Question Accordion */
    .q-card {{
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      margin-bottom: 1rem;
      overflow: hidden;
      transition: all 0.2s ease;
    }}
    .q-header {{
      padding: 1.25rem;
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      user-select: none;
    }}
    .q-header:hover {{ background: var(--bg-tertiary); }}
    .q-meta {{ display: flex; gap: 0.5rem; align-items: center; flex-wrap: wrap; margin-bottom: 0.5rem; }}
    .q-title {{ font-size: 1.05rem; font-weight: 600; color: var(--text-main); line-height: 1.4; }}
    .q-body {{
      padding: 1.5rem;
      background: #0f172a;
      border-top: 1px solid var(--border-color);
      display: none;
    }}
    .q-body.open {{ display: block; }}
    pre.pyq-ascii-art, pre {{
      background: #020617;
      padding: 1rem;
      border-radius: 6px;
      border: 1px solid #1e293b;
      overflow-x: auto;
      font-family: monospace;
      font-size: 0.85rem;
      color: #93c5fd;
      margin: 1rem 0;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 1rem 0;
      font-size: 0.9rem;
    }}
    th, td {{
      border: 1px solid var(--border-color);
      padding: 0.75rem 1rem;
      text-align: left;
    }}
    th {{ background: var(--bg-tertiary); color: var(--accent); }}
    tr:nth-child(even) {{ background: rgba(255, 255, 255, 0.02); }}

    /* Calculator Tool */
    .calc-card {{
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.5rem;
      margin-top: 1rem;
    }}
    .calc-row {{
      display: flex;
      gap: 1rem;
      flex-wrap: wrap;
      margin: 1rem 0;
      align-items: center;
    }}
    .calc-input {{
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.6rem 0.8rem;
      border-radius: 6px;
      font-size: 0.95rem;
      width: 130px;
    }}
    .calc-btn {{
      background: var(--accent);
      color: #0f172a;
      border: none;
      padding: 0.6rem 1.2rem;
      border-radius: 6px;
      font-weight: 700;
      cursor: pointer;
    }}
    .calc-result {{
      padding: 1rem;
      background: #020617;
      border-radius: 6px;
      border-left: 4px solid var(--success);
      font-weight: 600;
      color: #34d399;
      margin-top: 1rem;
    }}

    .btn-link {{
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
    }}
    .btn-link:hover {{ background: var(--accent); color: #0f172a; }}
  </style>
</head>
<body>

  <header>
    <span class="badge badge-primary">Department of Information Science & Engineering · Sem V</span>
    <h1>🧠 Artificial Intelligence (24ISE552)</h1>
    <p class="subtitle">Comprehensive Master Revision Kit · Solved PYQs, Search Algorithms, Interactive Tools & Faculty Priority Question Bank</p>
    <div class="nav-tabs">
      <button class="nav-btn active" onclick="switchTab('tab-overview')">📌 Overview</button>
      <button class="nav-btn" onclick="switchTab('tab-summary')">📖 Master Summary</button>
      <button class="nav-btn" onclick="switchTab('tab-pyqs')">🎯 Solved PYQs (22)</button>
      <button class="nav-btn" onclick="switchTab('tab-calc')">🧮 Algorithm Lab</button>
      <button class="nav-btn" onclick="switchTab('tab-library')">📂 Document Library</button>
    </div>
  </header>

  <div class="container">

    <!-- TAB 1: OVERVIEW -->
    <div id="tab-overview" class="tab-content active">
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-unit">Unit 1 Coverage</span>
          <h3>Intelligent Agents & Problem Formulation</h3>
          <p>4 Definitions of AI, Turing Test, Rationality vs Omniscience, PEAS framework (Automated Taxi, Medical Diagnosis, Part-picking robot), Environment 6 properties, 5 Agent Architectures (Simple reflex, Model-based, Goal-based, Utility-based, Learning), Problem-solving formulation, Vacuum World & 8-Puzzle state spaces.</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit1/unit-1-notes.html">📖 Open Unit 1 Interactive Note</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-unit">Unit 2 Coverage</span>
          <h3>Search Strategies & Adversarial Games</h3>
          <p>Uninformed Search (BFS, DFS, Uniform-Cost, DLS, IDS, Bidirectional), Heuristic Search (Greedy Best-First, A* Graph Search, Admissibility, Consistency, Dominance), Local Search (Hill Climbing failure modes, Simulated Annealing, Genetic Algorithms), Adversarial Search (Minimax, Alpha-Beta pruning traces).</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit2/unit-2-notes.html">📖 Open Unit 2 Interactive Note</a>
          </div>
        </div>
      </div>

      <div class="card" style="margin-top: 2rem;">
        <h3>🎯 Fast Navigation to Standalone Documents</h3>
        <p style="margin-bottom: 1rem; color: var(--text-muted);">All materials are consolidated locally within this folder for 100% offline access:</p>
        <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
          <a class="btn-link" href="./AI_EXAM_MASTER_SUMMARY.md">📄 Master Summary Markdown (30 KB)</a>
          <a class="btn-link" href="./AI_ALL_PYQS_SOLVED.md">📄 Solved PYQs Markdown (46 KB)</a>
          <a class="btn-link" href="./Handwritten_Notes/ai-unit1-handwritten.pdf">✍️ Unit 1 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/ai-unit2-handwritten.pdf">✍️ Unit 2 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/ai-pyq-handwritten.pdf">✍️ PYQs Handwritten PDF</a>
          <a class="btn-link" href="./Notes_and_Slides/Syllabus_and_Priority/ai-important-questions.pdf">⭐ Faculty 9 Priority Questions</a>
          <a class="btn-link" href="./Previous_Year_Papers/ai-cie-1-and-2.pdf">📝 CIE 1 & 2 Question Papers</a>
          <a class="btn-link" href="./Previous_Year_Papers/ai-see-2025.pdf">📝 SEE 2025 Question Paper</a>
        </div>
      </div>
    </div>

    <!-- TAB 2: MASTER SUMMARY -->
    <div id="tab-summary" class="tab-content">
      <div class="card">
        <h3>📖 Master Search Algorithm Comparison Table</h3>
        <p>Comprehensive theory and algorithm traces are compiled in <code>AI_EXAM_MASTER_SUMMARY.md</code>. Below is a quick-scan comparison table:</p>
        
        <table>
          <thead>
            <tr>
              <th>Algorithm</th>
              <th>Frontier / Structure</th>
              <th>Time Complexity</th>
              <th>Space Complexity</th>
              <th>Complete?</th>
              <th>Optimal?</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Breadth-First Search (BFS)</strong></td>
              <td>FIFO Queue</td>
              <td><code>O(b^d)</code></td>
              <td><code>O(b^d)</code> (Memory bottleneck)</td>
              <td>Yes</td>
              <td>Yes (if step costs equal)</td>
            </tr>
            <tr>
              <td><strong>Depth-First Search (DFS)</strong></td>
              <td>LIFO Stack</td>
              <td><code>O(b^m)</code></td>
              <td><code>O(bm)</code> (Linear space)</td>
              <td>No</td>
              <td>No</td>
            </tr>
            <tr>
              <td><strong>Iterative Deepening (IDS)</strong></td>
              <td>Repeated DLS</td>
              <td><code>O(b^d)</code></td>
              <td><code>O(bd)</code> (Linear space)</td>
              <td>Yes</td>
              <td>Yes (if step costs equal)</td>
            </tr>
            <tr>
              <td><strong>Uniform Cost Search (UCS)</strong></td>
              <td>Priority Queue by g(n)</td>
              <td><code>O(b^(1 + floor(C*/eps)))</code></td>
              <td><code>O(b^(1 + floor(C*/eps)))</code></td>
              <td>Yes</td>
              <td>Yes (arbitrary costs)</td>
            </tr>
            <tr>
              <td><strong>Bidirectional Search</strong></td>
              <td>Two Frontiers (Fwd/Bwd)</td>
              <td><code>O(b^(d/2))</code></td>
              <td><code>O(b^(d/2))</code></td>
              <td>Yes</td>
              <td>Yes</td>
            </tr>
            <tr>
              <td><strong>A* Search (Tree Search)</strong></td>
              <td>Priority Queue by f=g+h</td>
              <td><code>O(b^d)</code></td>
              <td><code>O(b^d)</code></td>
              <td>Yes</td>
              <td>Yes (if h admissible: h &lt;= h*)</td>
            </tr>
            <tr>
              <td><strong>A* Search (Graph Search)</strong></td>
              <td>PQ with Closed Set</td>
              <td><code>O(b^d)</code></td>
              <td><code>O(b^d)</code></td>
              <td>Yes</td>
              <td>Yes (if h consistent: h &lt;= c + h')</td>
            </tr>
            <tr>
              <td><strong>Minimax Algorithm</strong></td>
              <td>Recursive Game Tree</td>
              <td><code>O(b^m)</code></td>
              <td><code>O(bm)</code></td>
              <td>Yes</td>
              <td>Yes (vs optimal opponent)</td>
            </tr>
            <tr>
              <td><strong>Alpha-Beta Pruning</strong></td>
              <td>Cutoffs [alpha, beta]</td>
              <td><code>O(b^(m/2))</code> (Optimal order)</td>
              <td><code>O(bm)</code></td>
              <td>Yes</td>
              <td>Yes (prunes when alpha &gt;= beta)</td>
            </tr>
          </tbody>
        </table>

        <div style="margin-top: 1.5rem;">
          <a class="btn-link" href="./AI_EXAM_MASTER_SUMMARY.md">📑 Read Full 30KB Master Markdown Summary</a>
        </div>
      </div>
    </div>

    <!-- TAB 3: SOLVED PYQS -->
    <div id="tab-pyqs" class="tab-content">
      <div class="filter-panel">
        <input type="text" id="pyqSearch" class="search-input" placeholder="🔍 Search questions, algorithms, concepts (e.g. A*, Minimax, PEAS, Alpha-Beta)..." oninput="filterPYQs()">
        
        <select id="unitFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Units (1, 2)</option>
          <option value="1">Unit 1 (Intelligent Agents & PEAS)</option>
          <option value="2">Unit 2 (Search & Game Playing)</option>
        </select>

        <select id="marksFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Marks</option>
          <option value="4">4 Marks</option>
          <option value="5">5 Marks</option>
          <option value="6">6 Marks</option>
          <option value="8">8 Marks</option>
        </select>

        <select id="prioFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Priorities</option>
          <option value="High">High Priority (Faculty List)</option>
          <option value="Medium">Medium Priority</option>
        </select>
      </div>

      <div id="pyqContainer">
        <!-- Injected via JavaScript -->
      </div>
    </div>

    <!-- TAB 4: ALGORITHM LAB -->
    <div id="tab-calc" class="tab-content">
      <div class="grid-2">
        
        <!-- Search Complexity Calculator -->
        <div class="calc-card">
          <h3>⚡ Search Complexity Calculator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Compares BFS (<code>b^d</code>), IDS (<code>b^d</code>), and Bidirectional Search (<code>2 * b^(d/2)</code>) node counts.</p>
          <div class="calc-row">
            <label>Branching Factor (b):</label>
            <input type="number" id="calcB" class="calc-input" value="10" min="1">
            <label>Solution Depth (d):</label>
            <input type="number" id="calcD" class="calc-input" value="6" min="1">
            <button class="calc-btn" onclick="calculateSearchComplexity()">Compute Nodes</button>
          </div>
          <div id="searchResult" class="calc-result">BFS / IDS Nodes: 1,000,000 | Bidirectional Nodes: 2,000 (500x faster!)</div>
        </div>

        <!-- Alpha-Beta Cutoff Checker -->
        <div class="calc-card">
          <h3>✂️ Alpha-Beta Cutoff Checker</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Tests whether the current node should be pruned based on the <code>alpha >= beta</code> condition.</p>
          <div class="calc-row">
            <label>Alpha (MAX lower bound):</label>
            <input type="number" id="calcAlpha" class="calc-input" value="5">
            <label>Beta (MIN upper bound):</label>
            <input type="number" id="calcBeta" class="calc-input" value="3">
            <button class="calc-btn" onclick="checkAlphaBeta()">Check Pruning</button>
          </div>
          <div id="abResult" class="calc-result">Condition alpha (5) &gt;= beta (3) is TRUE! <strong>PRUNE REMAINING SUBTREE!</strong></div>
        </div>

        <!-- A* Cost Evaluator & Admissibility Checker -->
        <div class="calc-card">
          <h3>⭐ A* Evaluation & Admissibility Checker</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Computes <code>f(n) = g(n) + h(n)</code> and checks if heuristic is admissible (<code>h(n) &lt;= h*(n)</code>).</p>
          <div class="calc-row">
            <label>Path Cost g(n):</label>
            <input type="number" id="calcG" class="calc-input" value="4">
            <label>Heuristic h(n):</label>
            <input type="number" id="calcH" class="calc-input" value="5">
            <label>True Cost h*(n):</label>
            <input type="number" id="calcHStar" class="calc-input" value="6">
            <button class="calc-btn" onclick="evaluateAStar()">Evaluate A*</button>
          </div>
          <div id="astarResult" class="calc-result">f(n) = 9 | Heuristic h(5) &lt;= h*(6): <strong>ADMISSIBLE (Optimal guaranteed!)</strong></div>
        </div>

        <!-- Simulated Annealing Acceptance Probability -->
        <div class="calc-card">
          <h3>🔥 Simulated Annealing Probability</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Computes probability <code>P = e^(deltaE / T)</code> of accepting a downhill/worse move.</p>
          <div class="calc-row">
            <label>Delta E (Negative change):</label>
            <input type="number" id="calcDeltaE" class="calc-input" value="-2" step="0.5">
            <label>Temperature T:</label>
            <input type="number" id="calcTemp" class="calc-input" value="10" step="1">
            <button class="calc-btn" onclick="calculateAnnealing()">Compute Probability</button>
          </div>
          <div id="saResult" class="calc-result">Acceptance Probability P: <strong>81.87%</strong> (Exploration mode)</div>
        </div>

      </div>
    </div>

    <!-- TAB 5: DOCUMENT LIBRARY -->
    <div id="tab-library" class="tab-content">
      <div class="grid-2">
        <div class="card">
          <h3>✍️ Handwritten Vector Notebooks</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Vector-font handwritten notes designed for rapid visual recall:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Handwritten_Notes/ai-unit1-handwritten.pdf">✍️ Unit 1 Handwritten Notes (28 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/ai-unit2-handwritten.pdf">✍️ Unit 2 Handwritten Notes (27 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/ai-pyq-handwritten.pdf">✍️ Solved PYQs Handwritten Notebook (26 Pages)</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>⭐ Department Faculty Priority Materials</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Official syllabus schemes and faculty 9-question priority list:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Notes_and_Slides/Syllabus_and_Priority/ai-important-questions.pdf">⭐ Faculty 9-Question Priority List (PDF)</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Syllabus_and_Priority/ai-ise552-syllabus.pdf">📑 AI (24ISE552) Syllabus Scheme</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Syllabus_and_Priority/ai-important-questions.jpg">🖼️ Department Notice Board Photo</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>📝 Examination Question Papers</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Official department and university question papers:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Previous_Year_Papers/ai-cie-1-and-2.pdf">📑 CIE-1 and CIE-2 Midterm Papers</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ai-cie1-2022.pdf">📑 CIE-1 2022 Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ai-cie2-2022.pdf">📑 CIE-2 2022 Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ai-see-2025.pdf">📑 SEE 2025 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ai-see-2024.pdf">📑 SEE 2024 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ai-see-jan-2026.pdf">📑 SEE January 2026 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ai-see-may-2023.pdf">📑 SEE May 2023 Question Paper</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>📂 Department Lecture Slides</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Official lecture presentations on agents and search algorithms:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Notes_and_Slides/Unit1/ai-intro-intelligent-agents.pdf">📑 Ch 1: Intelligent Agents</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit1/ai-problem-solving-agents.pdf">📑 Ch 2: Problem Solving Agents</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit2/ai-uninformed-search.pdf">📑 Ch 3: Uninformed Search</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit2/ai-informed-search.pdf">📑 Ch 4: Informed (A*) Search</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit2/ai-adversarial-search.pdf">📑 Ch 5: Adversarial Search</a></li>
          </ul>
        </div>
      </div>
    </div>

  </div>

  <script>
    const questions = {questions_json};

    function switchTab(tabId) {{
      document.querySelectorAll('.tab-content').forEach(tab => tab.classList.remove('active'));
      document.querySelectorAll('.nav-btn').forEach(btn => btn.classList.remove('active'));
      document.getElementById(tabId).classList.add('active');
      event.target.classList.add('active');
    }}

    function renderPYQs(filteredList) {{
      const container = document.getElementById('pyqContainer');
      if (filteredList.length === 0) {{
        container.innerHTML = '<div class="card" style="text-align: center; color: var(--text-muted);">No questions match your filter criteria.</div>';
        return;
      }}
      container.innerHTML = filteredList.map((q, idx) => `
        <div class="q-card" id="${{q.id}}">
          <div class="q-header" onclick="toggleAnswer('${{q.id}}')">
            <div>
              <div class="q-meta">
                <span class="badge badge-unit">Unit ${{q.unit}}</span>
                <span class="badge badge-marks">${{q.marks}} Marks</span>
                <span class="badge" style="background: rgba(245, 158, 11, 0.2); color: var(--warning); border: 1px solid var(--warning);">${{q.priority}} Priority</span>
                <span style="font-size: 0.8rem; color: var(--text-muted);">${{q.years.join(', ')}}</span>
              </div>
              <div class="q-title">Q${{idx + 1}}. ${{q.title}}</div>
            </div>
            <span id="icon-${{q.id}}" style="font-size: 1.2rem; color: var(--accent); margin-left: 1rem;">▼</span>
          </div>
          <div class="q-body" id="body-${{q.id}}">
            <div style="font-size: 0.85rem; color: var(--accent); margin-bottom: 1rem;">
              <strong>Source Citation:</strong> <em>${{q.citation || 'Russell & Norvig / Rich & Knight'}}</em>
            </div>
            ${{q.answer}}
          </div>
        </div>
      `).join('');
    }}

    function toggleAnswer(id) {{
      const body = document.getElementById('body-' + id);
      const icon = document.getElementById('icon-' + id);
      if (body.classList.contains('open')) {{
        body.classList.remove('open');
        icon.textContent = '▼';
      }} else {{
        body.classList.add('open');
        icon.textContent = '▲';
      }}
    }}

    function filterPYQs() {{
      const search = document.getElementById('pyqSearch').value.toLowerCase();
      const unit = document.getElementById('unitFilter').value;
      const marks = document.getElementById('marksFilter').value;
      const prio = document.getElementById('prioFilter').value;

      const filtered = questions.filter(q => {{
        const matchSearch = q.title.toLowerCase().includes(search) || q.answer.toLowerCase().includes(search);
        const matchUnit = (unit === 'all') || (q.unit.toString() === unit);
        const matchMarks = (marks === 'all') || (q.marks.toString() === marks);
        const matchPrio = (prio === 'all') || (q.priority === prio);
        return matchSearch && matchUnit && matchMarks && matchPrio;
      }});

      renderPYQs(filtered);
    }}

    // Calculation functions
    function calculateSearchComplexity() {{
      const b = parseFloat(document.getElementById('calcB').value);
      const d = parseFloat(document.getElementById('calcD').value);
      const bfsNodes = Math.pow(b, d);
      const bidiNodes = 2 * Math.pow(b, d / 2);
      const speedup = Math.round(bfsNodes / bidiNodes);

      document.getElementById('searchResult').innerHTML = 
        `BFS / IDS Nodes: <strong>${{bfsNodes.toLocaleString()}}</strong> | Bidirectional Nodes: <strong>${{Math.round(bidiNodes).toLocaleString()}}</strong> (${{speedup.toLocaleString()}}x reduction!)`;
    }}

    function checkAlphaBeta() {{
      const alpha = parseFloat(document.getElementById('calcAlpha').value);
      const beta = parseFloat(document.getElementById('calcBeta').value);
      if (alpha >= beta) {{
        document.getElementById('abResult').innerHTML = 
          `<span style="color: #f87171;">Pruning Triggered:</span> alpha (${{alpha}}) &gt;= beta (${{beta}}). <strong>PRUNE REMAINING SUBTREE!</strong>`;
      }} else {{
        document.getElementById('abResult').innerHTML = 
          `<span style="color: #34d399;">Continue Search:</span> alpha (${{alpha}}) &lt; beta (${{beta}}). Subtree must be explored.`;
      }}
    }}

    function evaluateAStar() {{
      const g = parseFloat(document.getElementById('calcG').value);
      const h = parseFloat(document.getElementById('calcH').value);
      const hStar = parseFloat(document.getElementById('calcHStar').value);
      const f = g + h;
      const isAdm = h <= hStar;

      document.getElementById('astarResult').innerHTML = 
        `f(n) = g + h = <strong>${{f}}</strong> | Admissibility: h(${{h}}) &lt;= h*(${{hStar}}) is <strong>${{isAdm ? '<span style="color:#34d399">ADMISSIBLE (Optimal)</span>' : '<span style="color:#f87171">INADMISSIBLE (Suboptimal risk)</span>'}}</strong>`;
    }}

    function calculateAnnealing() {{
      const dE = parseFloat(document.getElementById('calcDeltaE').value);
      const T = parseFloat(document.getElementById('calcTemp').value);
      const prob = Math.exp(dE / T);
      const pct = (prob * 100).toFixed(2);

      document.getElementById('saResult').innerHTML = 
        `Acceptance Probability P = e^(${{dE}} / ${{T}}): <strong>${{pct}}%</strong> (${{T > 5 ? 'High exploration' : 'Approaching greedy convergence'}})`;
    }}

    window.addEventListener('DOMContentLoaded', () => {{
      renderPYQs(questions);
    }});
  </script>
</body>
</html>
"""
    return html

def main():
    data = load_ai_data()
    print(f"Loaded {len(data.get('questions', []))} questions from ai.json")

    # 1. Generate AI_ALL_PYQS_SOLVED.md
    pyq_md = build_all_pyqs_md(data)
    pyq_target = os.path.join(AI_MAT, "AI_ALL_PYQS_SOLVED.md")
    with open(pyq_target, "w", encoding="utf-8") as f:
        f.write(pyq_md)
    print(f"Generated {pyq_target} ({len(pyq_md)} bytes)")

    # 2. Generate README.md
    readme_md = build_readme_md()
    readme_target = os.path.join(AI_MAT, "README.md")
    with open(readme_target, "w", encoding="utf-8") as f:
        f.write(readme_md)
    print(f"Generated {readme_target} ({len(readme_md)} bytes)")

    # 3. Generate AI_EXAM_REVISION_KIT.html
    dashboard_html = build_dashboard_html(data)
    dash_target = os.path.join(AI_MAT, "AI_EXAM_REVISION_KIT.html")
    with open(dash_target, "w", encoding="utf-8") as f:
        f.write(dashboard_html)
    print(f"Generated {dash_target} ({len(dashboard_html)} bytes)")

if __name__ == "__main__":
    main()
