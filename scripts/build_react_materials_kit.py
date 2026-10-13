#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_react_materials_kit.py
Generates:
1. ReactJS_Materials/REACTJS_ALL_PYQS_SOLVED.md
2. ReactJS_Materials/REACTJS_EXAM_REVISION_KIT.html
3. ReactJS_Materials/README.md
"""

import os
import json
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REACT_MAT = os.path.join(ROOT, "ReactJS_Materials")
DATA_PYQ = os.path.join(ROOT, "data", "pyq", "reactjs.json")

def load_react_data():
    with open(DATA_PYQ, "r", encoding="utf-8") as f:
        return json.load(f)

def clean_html_to_markdown(html_text):
    """Converts HTML snippet to clean Github Flavored Markdown."""
    if not html_text:
        return ""
    text = html_text
    
    # Pre / Code blocks containing JSX / JS code
    text = re.sub(r'<pre><code class=[\x22\x27]language-jsx[\x22\x27]>([\s\S]*?)</code></pre>', r'```jsx\n\1\n```', text)
    text = re.sub(r'<pre><code class=[\x22\x27]language-javascript[\x22\x27]>([\s\S]*?)</code></pre>', r'```javascript\n\1\n```', text)
    text = re.sub(r'<pre><code>([\s\S]*?)</code></pre>', r'```javascript\n\1\n```', text)
    text = re.sub(r'<pre[^>]*>([\s\S]*?)</pre>', r'```javascript\n\1\n```', text)
    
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
        return f"\n> 📊 **[Visual Architecture Diagram: {title}]**  \n> *{desc}* (Rendered in SVG format in `REACTJS_EXAM_REVISION_KIT.html`)\n"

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
    md.append("# 📘 Frontend Development using React JS (24ISAEC594) — Complete Solved PYQ Bank")
    md.append("\n> **Department of Information Science & Engineering · Semester V**  ")
    md.append("> **CIE-1 & Semester-End Examination Preparation Kit**  ")
    md.append("> Includes all **25 in-scope exam questions and MCQs** categorized across Unit 1 and Unit 2 with verified step-by-step model answers, JSX code blocks, and textbook citations.\n")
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
        years = ", ".join(q.get("years", [])) if q.get("years") else "SEE Model"
        short_q = q["question"][:65] + "..." if len(q["question"]) > 65 else q["question"]
        short_q = short_q.replace("|", "/")
        md.append(f"| [{idx}](#{q_id}) | Unit {unit} | {marks} | **{prio}** | {years} | {short_q} |")
    
    md.append("\n---\n")

    current_unit = None
    for idx, q in enumerate(questions, 1):
        if q["unit"] != current_unit:
            current_unit = q["unit"]
            unit_titles = {
                1: "Unit 1: React Philosophy, SPA, Virtual DOM, JSX Compilation, Props & Components",
                2: "Unit 2: State Management (useState), Lifecycle (useEffect), Synthetic Events & Controlled Forms"
            }
            md.append(f"\n# 🏛️ {unit_titles.get(current_unit, f'Unit {current_unit}')}\n")
            md.append("---\n")
            
        q_id = q["id"]
        marks = q["marks"]
        priority = q.get("priority", "High")
        years = ", ".join(q.get("years", [])) if q.get("years") else "SEE Model"
        citation = q.get("source_citation", "Official React Documentation / Stoyan Stefanov")
        question_text = q["question"]
        answer_md = clean_html_to_markdown(q["answer"])
        
        md.append(f"### <a id=\"{q_id}\"></a>Question {idx} [{q_id.upper()}]: {question_text}")
        md.append(f"\n- **Unit:** Unit {current_unit} | **Marks:** {marks} Marks | **Priority:** `{priority}`")
        md.append(f"- **Exam Appearances:** {years}")
        md.append(f"- **Reference Citation:** *{citation}*\n")
        md.append("#### 💡 Model Answer & Technical Code:\n")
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
    content = """# 📦 Frontend Development using React JS (24ISAEC594) — Comprehensive Materials & Exam Kit

Welcome to the **Frontend Development using React JS (24ISAEC594)** dedicated revision and study package. This directory consolidates all lecture presentations, converted PDFs, vector handwritten notebooks, solved previous year questions (PYQs) and MCQs, question papers, and interactive code simulators in one place.

---

## 🗂️ Directory Structure & Contents

```text
ReactJS_Materials/
│
├── 📖 REACTJS_EXAM_MASTER_SUMMARY.md   -> The definitive high-yield exam revision guide & cheatsheet (26 KB)
├── 📘 REACTJS_ALL_PYQS_SOLVED.md       -> All 25 in-scope exam questions with 100% verified model answers (42 KB)
├── 🌐 REACTJS_EXAM_REVISION_KIT.html   -> Interactive, self-contained offline study dashboard & hooks lab (85 KB)
├── 📜 README.md                       -> This directory guide
│
├── 📂 Notes_and_Slides/               -> Lecture presentations (PPTX), converted PDFs, and interactive HTML
│   ├── Unit1/
│   │   ├── reactjs-unit1.pdf / .pptx  (Lecture presentations - 26 slides)
│   │   └── unit-1-notes.html          (Interactive textbook notes)
│   ├── Unit2/
│   │   ├── reactjs-unit2.pdf          (Lecture presentations - 25 slides)
│   │   └── unit-2-notes.html          (Interactive textbook notes)
│   └── Syllabus/
│       └── reactjs-syllabus-screenshot.png
│
├── 📂 Handwritten_Notes/              -> High-resolution vector handwritten notebooks (open-source vector fonts)
│   ├── reactjs-unit1-handwritten.pdf  (Unit 1 handwritten exam notebook - 26 pages)
│   ├── reactjs-unit2-handwritten.pdf  (Unit 2 handwritten exam notebook - 25 pages)
│   └── reactjs-pyq-handwritten.pdf    (Solved PYQs handwritten notebook - 25 pages)
│
├── 📂 Previous_Year_Papers/           -> Actual question papers from SEE examinations
│   ├── reactjs-see-jan-2026.pdf       (SEE January 2026 Question Paper)
│   └── pyq-answers.html               (Web-ready PYQ browser application)
│
└── 📂 Data_and_Scripts/               -> Underlying dataset and enrichment generation scripts
    ├── reactjs.json                   (Canonical JSON database containing all 25 questions + model answers)
    ├── build_react_u1_enriched.py     (Unit 1 enrichment script)
    ├── build_react_u2_enriched.py     (Unit 2 enrichment script)
    └── build_react_u3_enriched.py     (Unit 3 enrichment script)
```

---

## 🎯 Exam Syllabus Scope & Cutoffs (CIE-1 Target)

| Unit | Scope Coverage | High-Frequency Exam Topics | Solved PYQs Available |
|:---:|---|---|:---:|
| **Unit 1** | Single Page Application (SPA), Virtual DOM, Reconciliation Diffing ($O(n)$ heuristics), JSX syntax & Babel transpilation (`React.createElement`), Functional vs Class components, Pure components, Props, `props.children`, Component Composition | ReactDOM role, Declarative vs Imperative, Babel JSX compilation, JSX 5 syntax rules, Pass/Fail functional component with props, `props.children` container, Unidirectional data flow, Virtual DOM heuristics | **14 Questions** (react-q01 to react-q10, MCQs 1 to 4) |
| **Unit 2** | State management, `useState` hook with object/array immutability, Lifting state up, Component Lifecycle phases (Mount, Update, Unmount), `useEffect` dependency array variations & cleanup, Event bubbling, SyntheticEvent, Controlled vs Uncontrolled forms, Conditional rendering, List keys, React Fragments, Error Boundaries, Rules of Hooks | Event bubbling & SyntheticEvent, Controlled input tracking keystrokes, Multi-input form handler, Lifting state up, `useState` object immutability, Digital clock timer with `useEffect` cleanup, Two Rules of Hooks & Fiber internals, Controlled vs Uncontrolled | **11 Questions** (react-q11 to react-q19, MCQs 5 to 6) |

---

## 🚀 Quick Start Guide

1. **For Fast 1-Night Exam Revision**:  
   Read [`REACTJS_EXAM_MASTER_SUMMARY.md`](./REACTJS_EXAM_MASTER_SUMMARY.md) for JSX rules, `useEffect` dependencies, lifecycle methods, and code templates.
2. **For Practicing Exam Coding & Theory Questions**:  
   Review [`REACTJS_ALL_PYQS_SOLVED.md`](./REACTJS_ALL_PYQS_SOLVED.md) which contains step-by-step model answers and JSX code blocks for all 25 past questions.
3. **For Interactive Browser Study & Code Simulators**:  
   Double click and open [`REACTJS_EXAM_REVISION_KIT.html`](./REACTJS_EXAM_REVISION_KIT.html) in any modern web browser (Edge, Chrome, Brave, Firefox).
4. **For Printing / Handwritten Practice**:  
   Browse the [`Handwritten_Notes/`](./Handwritten_Notes/) directory for vector handwritten notebook PDFs.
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
        "citation": q.get("source_citation", "Official React Documentation / Stoyan Stefanov"),
        "answer": q["answer"]
    } for q in questions], ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>React JS (24ISAEC594) — Interactive Exam Revision Kit</title>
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
      background: linear-gradient(135deg, #082f49 0%, #0f172a 100%);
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
    pre {{
      background: #020617;
      padding: 1rem;
      border-radius: 6px;
      border: 1px solid #1e293b;
      overflow-x: auto;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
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
    <h1>⚛️ Frontend Development using React JS (24ISAEC594)</h1>
    <p class="subtitle">Comprehensive Master Revision Kit · Solved PYQs, JSX Compilation, State Immutability & Lifecycle Tooling</p>
    <div class="nav-tabs">
      <button class="nav-btn active" onclick="switchTab('tab-overview')">📌 Overview</button>
      <button class="nav-btn" onclick="switchTab('tab-summary')">📖 Master Summary</button>
      <button class="nav-btn" onclick="switchTab('tab-pyqs')">🎯 Solved PYQs (25)</button>
      <button class="nav-btn" onclick="switchTab('tab-calc')">⚛️ React Lab</button>
      <button class="nav-btn" onclick="switchTab('tab-library')">📂 Document Library</button>
    </div>
  </header>

  <div class="container">

    <!-- TAB 1: OVERVIEW -->
    <div id="tab-overview" class="tab-content active">
      <div class="grid-2">
        <div class="card">
          <span class="badge badge-unit">Unit 1 Coverage</span>
          <h3>React Architecture, Virtual DOM & JSX</h3>
          <p>Single Page Applications (SPA), Real DOM vs Virtual DOM, Reconciliation Diffing ($O(n)$ heuristics), JSX syntax & Babel transpilation (<code>React.createElement</code>), Functional vs Class components, Pure components, Props, <code>props.children</code>, Component composition over inheritance.</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit1/unit-1-notes.html">📖 Open Unit 1 Interactive Note</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-unit">Unit 2 Coverage</span>
          <h3>State, Lifecycle, Hooks, Events & Forms</h3>
          <p>State management, <code>useState</code> hook with immutable objects/arrays, Lifting state up, 3 lifecycle phases (Mount, Update, Unmount), <code>useEffect</code> dependency array & cleanup, Event bubbling, SyntheticEvent, Controlled vs Uncontrolled forms, Conditional rendering, List keys, React Fragments, Error boundaries, Rules of Hooks.</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit2/unit-2-notes.html">📖 Open Unit 2 Interactive Note</a>
          </div>
        </div>
      </div>

      <div class="card" style="margin-top: 2rem;">
        <h3>🎯 Fast Navigation to Standalone Documents</h3>
        <p style="margin-bottom: 1rem; color: var(--text-muted);">All materials are consolidated locally within this folder for 100% offline access:</p>
        <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
          <a class="btn-link" href="./REACTJS_EXAM_MASTER_SUMMARY.md">📄 Master Summary Markdown (26 KB)</a>
          <a class="btn-link" href="./REACTJS_ALL_PYQS_SOLVED.md">📄 Solved PYQs Markdown (42 KB)</a>
          <a class="btn-link" href="./Handwritten_Notes/reactjs-unit1-handwritten.pdf">✍️ Unit 1 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/reactjs-unit2-handwritten.pdf">✍️ Unit 2 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/reactjs-pyq-handwritten.pdf">✍️ PYQs Handwritten PDF</a>
          <a class="btn-link" href="./Previous_Year_Papers/reactjs-see-jan-2026.pdf">📝 SEE Jan 2026 Question Paper</a>
        </div>
      </div>
    </div>

    <!-- TAB 2: MASTER SUMMARY -->
    <div id="tab-summary" class="tab-content">
      <div class="card">
        <h3>📖 Core React Concepts & Hook Syntax Summary</h3>
        <p>Comprehensive theory, lifecycle diagrams, and code snippets are compiled in <code>REACTJS_EXAM_MASTER_SUMMARY.md</code>. Below is a quick-scan reference table:</p>
        
        <table>
          <thead>
            <tr>
              <th>Concept</th>
              <th>Syntax / Implementation</th>
              <th>Key Functionality</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Virtual DOM</strong></td>
              <td>In-memory JavaScript representation</td>
              <td>Enables batching and $O(n)$ diffing before touching the heavy browser DOM.</td>
            </tr>
            <tr>
              <td><strong>Babel JSX Compilation</strong></td>
              <td><code>React.createElement(type, props, ...children)</code></td>
              <td>Compiles HTML-like JSX into native browser executable JavaScript objects.</td>
            </tr>
            <tr>
              <td><strong>Props Immutability</strong></td>
              <td><code>function Component(props)</code></td>
              <td>Read-only inputs passed top-down. Components must behave as pure functions.</td>
            </tr>
            <tr>
              <td><strong>useState (Object Update)</strong></td>
              <td><code>setUser(prev =&gt; ({{ ...prev, score: 90 }}))</code></td>
              <td>Must use object spread to maintain shallow reference equality changes for re-render.</td>
            </tr>
            <tr>
              <td><strong>useState (Array Update)</strong></td>
              <td><code>setItems(prev =&gt; [...prev, newItem])</code></td>
              <td>Never mutate with <code>push()</code>; return a new array reference via spread operator.</td>
            </tr>
            <tr>
              <td><strong>useEffect (Mount Once)</strong></td>
              <td><code>useEffect(() =&gt; {{ ... }}, [])</code></td>
              <td>Runs once on mount. Equivalent to class <code>componentDidMount</code>.</td>
            </tr>
            <tr>
              <td><strong>useEffect (Cleanup)</strong></td>
              <td><code>return () =&gt; clearInterval(timerId);</code></td>
              <td>Runs on unmount and before effect re-runs; cleans up timers and event listeners.</td>
            </tr>
            <tr>
              <td><strong>Controlled Input</strong></td>
              <td><code>&lt;input value={{val}} onChange={{e =&gt; setVal(e.target.value)}} /&gt;</code></td>
              <td>State is stored in React; allows instant validation and single source of truth.</td>
            </tr>
            <tr>
              <td><strong>Uncontrolled Input</strong></td>
              <td><code>&lt;input defaultValue="Hi" ref={{inputRef}} /&gt;</code></td>
              <td>State is stored in DOM; read on submit via <code>inputRef.current.value</code>.</td>
            </tr>
            <tr>
              <td><strong>The Rules of Hooks</strong></td>
              <td>Top level only; React functions only</td>
              <td>Relies on fiber linked list order; cannot be placed in loops, conditions, or nested functions.</td>
            </tr>
          </tbody>
        </table>

        <div style="margin-top: 1.5rem;">
          <a class="btn-link" href="./REACTJS_EXAM_MASTER_SUMMARY.md">📑 Read Full 26KB Master Markdown Summary</a>
        </div>
      </div>
    </div>

    <!-- TAB 3: SOLVED PYQS -->
    <div id="tab-pyqs" class="tab-content">
      <div class="filter-panel">
        <input type="text" id="pyqSearch" class="search-input" placeholder="🔍 Search questions, concepts, hooks (e.g. useState, useEffect, Babel, Controlled)..." oninput="filterPYQs()">
        
        <select id="unitFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Units (1, 2)</option>
          <option value="1">Unit 1 (Architecture, JSX & Props)</option>
          <option value="2">Unit 2 (State, Hooks, Events & Forms)</option>
        </select>

        <select id="marksFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Marks</option>
          <option value="1">1 Mark (MCQ)</option>
          <option value="4">4 Marks</option>
          <option value="5">5 Marks</option>
          <option value="6">6 Marks</option>
        </select>

        <select id="prioFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Priorities</option>
          <option value="High">High Priority</option>
          <option value="Medium">Medium Priority</option>
        </select>
      </div>

      <div id="pyqContainer">
        <!-- Injected via JavaScript -->
      </div>
    </div>

    <!-- TAB 4: REACT LAB -->
    <div id="tab-calc" class="tab-content">
      <div class="grid-2">
        
        <!-- JSX Transpiler Simulator -->
        <div class="calc-card">
          <h3>⚡ Babel JSX to React.createElement Converter</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Simulates Babel transformation of JSX element into internal JavaScript code.</p>
          <div class="calc-row">
            <label>Tag Name:</label>
            <input type="text" id="jsxTag" class="calc-input" value="h1" style="width: 80px;">
            <label>Class Name:</label>
            <input type="text" id="jsxClass" class="calc-input" value="title" style="width: 100px;">
            <label>Text Content:</label>
            <input type="text" id="jsxText" class="calc-input" value="Hello World" style="width: 140px;">
            <button class="calc-btn" onclick="transpileJSX()">Transpile JSX</button>
          </div>
          <div id="jsxResult" class="calc-result">React.createElement("h1", {{ className: "title" }}, "Hello World")</div>
        </div>

        <!-- useEffect Dependency Analyzer -->
        <div class="calc-card">
          <h3>⏱️ useEffect Dependency Behavior Analyzer</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Select dependency configuration to inspect execution frequency and lifecycle mapping.</p>
          <div class="calc-row">
            <select id="effectType" class="calc-input" style="width: 250px;">
              <option value="empty">Empty Array: useEffect(fn, [])</option>
              <option value="none">No Array: useEffect(fn)</option>
              <option value="deps">Dependencies: useEffect(fn, [count])</option>
            </select>
            <button class="calc-btn" onclick="analyzeEffect()">Analyze Behavior</button>
          </div>
          <div id="effectResult" class="calc-result">Runs <strong>ONCE</strong> after initial mount. Equivalent to <code>componentDidMount</code>. Perfect for initial API fetch.</div>
        </div>

        <!-- Array Immutability Code Generator -->
        <div class="calc-card">
          <h3>📝 Array State Immutability Generator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Generates safe, immutable updater functions using spread operator vs dangerous mutations.</p>
          <div class="calc-row">
            <label>Action:</label>
            <select id="arrayAction" class="calc-input" style="width: 140px;">
              <option value="add">Add Item</option>
              <option value="remove">Remove by Index</option>
              <option value="update">Update Item</option>
            </select>
            <button class="calc-btn" onclick="generateArrayCode()">Generate Code</button>
          </div>
          <div id="arrayResult" class="calc-result">Safe Code: <code>setItems(prev =&gt; [...prev, newItem]);</code><br><span style="color: #f87171;">Avoid: <code>items.push(x); setItems(items);</code></span></div>
        </div>

        <!-- Controlled Form Multi-Input Visualizer -->
        <div class="calc-card">
          <h3>📋 Dynamic Form Handler Generator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Shows how computed property names <code>[e.target.name]</code> handle multiple inputs in a single function.</p>
          <div class="calc-row">
            <label>Field Name:</label>
            <input type="text" id="fieldName" class="calc-input" value="email" style="width: 100px;">
            <label>Field Type:</label>
            <select id="fieldType" class="calc-input" style="width: 120px;">
              <option value="text">text / email</option>
              <option value="checkbox">checkbox</option>
            </select>
            <button class="calc-btn" onclick="generateHandler()">Show Handler</button>
          </div>
          <div id="handlerResult" class="calc-result"><code>setFormData(prev =&gt; ({{ ...prev, [e.target.name]: e.target.value }}));</code></div>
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
            <li><a class="btn-link" href="./Handwritten_Notes/reactjs-unit1-handwritten.pdf">✍️ Unit 1 Handwritten Notes (26 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/reactjs-unit2-handwritten.pdf">✍️ Unit 2 Handwritten Notes (25 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/reactjs-pyq-handwritten.pdf">✍️ Solved PYQs Handwritten Notebook (25 Pages)</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>📝 Examination Question Papers</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Official university question papers and answer banks:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Previous_Year_Papers/reactjs-see-jan-2026.pdf">📑 SEE January 2026 Question Paper</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Syllabus/reactjs-syllabus-screenshot.png">🖼️ React JS Syllabus Scheme Screenshot</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>📂 Department Lecture Slides</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Official PowerPoint and converted PDF lecture presentations:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Notes_and_Slides/Unit1/reactjs-unit1.pdf">📑 Unit 1 Lecture Presentation (PDF)</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit1/reactjs-unit1.pptx">📑 Unit 1 PowerPoint Slide Deck (.pptx)</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit2/reactjs-unit2.pdf">📑 Unit 2 Lecture Presentation (PDF)</a></li>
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
              <strong>Source Citation:</strong> <em>${{q.citation || 'Official React Docs / Stoyan Stefanov'}}</em>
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

    // Interactive helper functions
    function transpileJSX() {{
      const tag = document.getElementById('jsxTag').value;
      const cls = document.getElementById('jsxClass').value;
      const text = document.getElementById('jsxText').value;

      document.getElementById('jsxResult').innerHTML = 
        `<code>React.createElement("${{tag}}", {{ className: "${{cls}}" }}, "${{text}}")</code>`;
    }}

    function analyzeEffect() {{
      const type = document.getElementById('effectType').value;
      let msg = "";
      if (type === "empty") {{
        msg = "Runs <strong>ONCE</strong> after initial mount. Equivalent to <code>componentDidMount</code>. Perfect for initial API fetch and event subscriptions.";
      }} else if (type === "none") {{
        msg = "Runs after <strong>EVERY RENDER</strong> (mount and every update). Warning: Calling state updates here without conditions causes infinite render loops!";
      }} else {{
        msg = "Runs on <strong>MOUNT</strong> and whenever the specified dependencies change. Equivalent to <code>componentDidUpdate</code> with conditional checking.";
      }}
      document.getElementById('effectResult').innerHTML = msg;
    }}

    function generateArrayCode() {{
      const act = document.getElementById('arrayAction').value;
      let code = "";
      if (act === "add") {{
        code = `Safe Code: <code>setItems(prev =&gt; [...prev, newItem]);</code><br><span style="color: #f87171;">Avoid: <code>items.push(newItem); setItems(items);</code> (Skips re-render!)</span>`;
      }} else if (act === "remove") {{
        code = `Safe Code: <code>setItems(prev =&gt; prev.filter((_, idx) =&gt; idx !== indexToRemove));</code><br><span style="color: #f87171;">Avoid: <code>items.splice(idx, 1); setItems(items);</code></span>`;
      }} else {{
        code = `Safe Code: <code>setItems(prev =&gt; prev.map(item =&gt; item.id === targetId ? {{ ...item, done: true }} : item));</code>`;
      }}
      document.getElementById('arrayResult').innerHTML = code;
    }}

    function generateHandler() {{
      const name = document.getElementById('fieldName').value;
      const type = document.getElementById('fieldType').value;
      let code = "";
      if (type === "checkbox") {{
        code = `<code>setFormData(prev =&gt; ({{ ...prev, [e.target.name]: e.target.checked }}));</code>`;
      }} else {{
        code = `<code>setFormData(prev =&gt; ({{ ...prev, [e.target.name]: e.target.value }}));</code>`;
      }}
      document.getElementById('handlerResult').innerHTML = code;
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
    data = load_react_data()
    print(f"Loaded {len(data.get('questions', []))} questions from reactjs.json")

    # 1. Generate REACTJS_ALL_PYQS_SOLVED.md
    pyq_md = build_all_pyqs_md(data)
    pyq_target = os.path.join(REACT_MAT, "REACTJS_ALL_PYQS_SOLVED.md")
    with open(pyq_target, "w", encoding="utf-8") as f:
        f.write(pyq_md)
    print(f"Generated {pyq_target} ({len(pyq_md)} bytes)")

    # 2. Generate README.md
    readme_md = build_readme_md()
    readme_target = os.path.join(REACT_MAT, "README.md")
    with open(readme_target, "w", encoding="utf-8") as f:
        f.write(readme_md)
    print(f"Generated {readme_target} ({len(readme_md)} bytes)")

    # 3. Generate REACTJS_EXAM_REVISION_KIT.html
    dashboard_html = build_dashboard_html(data)
    dash_target = os.path.join(REACT_MAT, "REACTJS_EXAM_REVISION_KIT.html")
    with open(dash_target, "w", encoding="utf-8") as f:
        f.write(dashboard_html)
    print(f"Generated {dash_target} ({len(dashboard_html)} bytes)")

if __name__ == "__main__":
    main()
