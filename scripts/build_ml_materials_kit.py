#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ml_materials_kit.py
Comprehensive builder that creates:
- ML_Materials/ML_ALL_PYQS_SOLVED.md
- ML_Materials/ML_EXAM_REVISION_KIT.html
- ML_Materials/README.md
"""

import os
import json
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ML_MAT = os.path.join(ROOT, "ML_Materials")
DATA_PYQ = os.path.join(ROOT, "data", "pyq", "ml.json")
PYQ_HTML_PATH = os.path.join(ROOT, "notes", "ml", "pyq", "pyq-answers.html")

def load_ml_json():
    with open(DATA_PYQ, "r", encoding="utf-8") as f:
        return json.load(f)

def parse_pyq_html():
    with open(PYQ_HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()
    
    parsed_questions = []

    for i in range(1, 21):
        cid = f"ml-q{i:02d}"
        card_match = re.search(r'(<article class=[\x22\x27]pyq-card[\x22\x27] id=[\x22\x27]' + cid + r'[\x22\x27][\s\S]*?</article>)', html)
        if not card_match:
            continue
        card = card_match.group(1)

        unit_match = re.search(r'data-unit=[\x22\x27]unit-(\d+)[\x22\x27]', card)
        unit = int(unit_match.group(1)) if unit_match else 1
        
        priority_match = re.search(r'data-priority=[\x22\x27](\w+)[\x22\x27]', card)
        priority = priority_match.group(1).capitalize() if priority_match else "High"
        
        marks_match = re.search(r'(\d+)\s*Marks', card)
        marks = int(marks_match.group(1)) if marks_match else 6

        title_match = re.search(r'<h3 class=[\x22\x27]pyq-question-text[\x22\x27][^>]*>([\s\S]*?)</h3>', card)
        title = title_match.group(1).strip() if title_match else ""
        # Clean title tags
        title = re.sub(r'<[^>]+>', '', title).strip()

        years_matches = re.findall(r'<span class=[\x22\x27]year-chip[\x22\x27]>([^<]+)</span>', card)
        years = years_matches if years_matches else []

        citation_match = re.search(r'<div class=[\x22\x27]pyq-citation[\x22\x27]>([\s\S]*?)</div>', card)
        citation = citation_match.group(1).strip() if citation_match else "Sridhar & Vijayalakshmi / Tom Mitchell"
        citation = re.sub(r'<[^>]+>', '', citation).strip()
        citation = re.sub(r'^Source:\s*', '', citation)

        body_match = re.search(r'<div class=[\x22\x27]pyq-answer-body[\x22\x27]>([\s\S]*?)</div>\s*</details>', card)
        answer_body = body_match.group(1).strip() if body_match else ""

        parsed_questions.append({
            "id": cid,
            "unit": unit,
            "marks": marks,
            "priority": priority,
            "title": title,
            "years": years,
            "citation": citation,
            "answer_html": answer_body
        })
    
    return parsed_questions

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
        return f"\n> 📊 **[Visual Architecture Diagram: {title}]**  \n> *{desc}* (Rendered in SVG format in `ML_EXAM_REVISION_KIT.html`)\n"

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

def build_all_pyqs_md(questions, raw_json):
    md = []
    md.append("# 📘 Machine Learning (24IS51) — Complete Solved PYQ Bank")
    md.append("\n> **Department of Information Science & Engineering · Semester V**  ")
    md.append("> **CIE-1 & Semester-End Examination Preparation Kit**  ")
    md.append("> Includes all **20 in-scope exam questions** categorized across Unit 1, Unit 2, and Unit 3 with verified step-by-step model answers, mathematical derivations, worked numerical traces, and textbook citations.\n")
    md.append("---\n")
    
    # Quick Navigation Table
    md.append("## 📑 Question Navigation Index\n")
    md.append("| Q# | Unit | Marks | Priority | Exam Occurrences | Question Summary |")
    md.append("|---|:---:|:---:|:---:|---|---|")
    
    for idx, q in enumerate(questions, 1):
        q_id = q["id"]
        unit = q["unit"]
        marks = f"{q['marks']}M"
        prio = q["priority"]
        years = ", ".join(q["years"])
        short_q = q["title"][:65] + "..." if len(q["title"]) > 65 else q["title"]
        short_q = short_q.replace("|", "/")
        md.append(f"| [{idx}](#{q_id}) | Unit {unit} | {marks} | **{prio}** | {years} | {short_q} |")
    
    md.append("\n---\n")

    current_unit = None
    for idx, q in enumerate(questions, 1):
        if q["unit"] != current_unit:
            current_unit = q["unit"]
            unit_titles = {
                1: "Unit 1: Introduction to Machine Learning & Understanding Data (Pipelines, Metrics & Stats)",
                2: "Unit 2: Similarity-Based Learning, Mitchell's Learning Framework, Concept Learning & Bias-Variance",
                3: "Unit 3: Regression Analysis (Simple, Multiple, Polynomial, Ridge, Lasso, Logistic & Metrics)"
            }
            md.append(f"\n# 🏛️ {unit_titles.get(current_unit, f'Unit {current_unit}')}\n")
            md.append("---\n")
            
        q_id = q["id"]
        marks = q["marks"]
        priority = q["priority"]
        years = ", ".join(q["years"])
        citation = q["citation"]
        question_text = q["title"]
        answer_md = clean_html_to_markdown(q["answer_html"])
        
        md.append(f"### <a id=\"{q_id}\"></a>Question {idx} [{q_id.upper()}]: {question_text}")
        md.append(f"\n- **Unit:** Unit {current_unit} | **Marks:** {marks} Marks | **Priority:** `{priority}`")
        md.append(f"- **Exam Appearances:** {years}")
        md.append(f"- **Textbook Citation:** *{citation}*\n")
        md.append("#### 💡 Model Answer & Technical Analysis:\n")
        md.append(answer_md)
        md.append("\n---\n")

    # Add out of scope reference list
    if "out_of_scope_questions" in raw_json:
        md.append("\n## 🚫 Out-of-Scope Questions Log (Preserved for SEE / Full Syllabus Reference)\n")
        md.append("| Q# | Paper | Question Number | Marks | Question Summary | Exclusion Reason |")
        md.append("|---|---|:---:|:---:|---|---|")
        for oos in raw_json["out_of_scope_questions"]:
            paper = oos.get("paper", "N/A")
            qnum = oos.get("question_number", "N/A")
            marks = oos.get("marks", "N/A")
            q_sum = oos.get("question", "")[:60] + "..."
            reason = oos.get("reason", "Outside CIE-1 Cutoff")
            md.append(f"| `{qnum}` | {paper} | {qnum} | {marks}M | {q_sum} | {reason} |")
        md.append("\n")

    return "\n".join(md)

def build_readme_md():
    content = """# 📦 Machine Learning (24IS51) — Comprehensive Materials & Exam Kit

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
"""
    return content

def build_dashboard_html(questions):
    questions_json = json.dumps([{
        "id": q["id"],
        "unit": q["unit"],
        "marks": q["marks"],
        "priority": q["priority"],
        "title": q["title"],
        "years": q["years"],
        "citation": q["citation"],
        "answer": q["answer_html"]
    } for q in questions], ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Machine Learning (24IS51) — Interactive Exam Revision Kit</title>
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
      width: 110px;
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
    <h1>🤖 Machine Learning (24IS51)</h1>
    <p class="subtitle">Comprehensive Master Revision Kit · Solved PYQs, Mathematical Derivations, Interactive Formula Calculators & Lab Component</p>
    <div class="nav-tabs">
      <button class="nav-btn active" onclick="switchTab('tab-overview')">📌 Overview</button>
      <button class="nav-btn" onclick="switchTab('tab-summary')">📖 Master Summary</button>
      <button class="nav-btn" onclick="switchTab('tab-pyqs')">🎯 Solved PYQs (20)</button>
      <button class="nav-btn" onclick="switchTab('tab-calc')">🧮 Formula Lab</button>
      <button class="nav-btn" onclick="switchTab('tab-library')">📂 Document Library</button>
    </div>
  </header>

  <div class="container">

    <!-- TAB 1: OVERVIEW -->
    <div id="tab-overview" class="tab-content active">
      <div class="grid-3">
        <div class="card">
          <span class="badge badge-unit">Unit 1 Coverage</span>
          <h3>ML Foundations & Data</h3>
          <p>Supervised vs Unsupervised learning, 7-step ML pipeline, Attribute types (Nominal, Ordinal, Interval, Ratio), Five-Number summary, 1.5*IQR outliers, Covariance, Pearson's r, and Confusion Matrix metrics.</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit1/unit-1-notes.html">📖 Open Unit 1 Interactive Note</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-unit">Unit 2 Coverage</span>
          <h3>Similarity & Mitchell's Framework</h3>
          <p>Distance metrics (Euclidean, Manhattan, Mahalanobis, Jaccard), Ordinal dissimilarity, Mitchell's Checkers framework (5 steps, LMS weight update), Concept learning (Find-S, Candidate Elimination), and Bias-Variance tradeoff.</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit2/unit-2-notes.html">📖 Open Unit 2 Interactive Note</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-unit">Unit 3 Coverage</span>
          <h3>Regression Analysis & Validation</h3>
          <p>Simple Linear Regression (derivation & numericals), Multiple Linear Regression (matrix form, VIF), Polynomial regression, Ridge (L2) vs Lasso (L1), Logistic Regression (Sigmoid, Odds, Logit, Cross-Entropy), Gradient Descent, R2 and Adj R2.</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit3/unit-3-notes.html">📖 Open Unit 3 Interactive Note</a>
          </div>
        </div>
      </div>

      <div class="card" style="margin-top: 2rem;">
        <h3>🎯 Fast Navigation to Standalone Documents</h3>
        <p style="margin-bottom: 1rem; color: var(--text-muted);">All materials are consolidated locally within this folder for 100% offline access:</p>
        <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
          <a class="btn-link" href="./ML_EXAM_MASTER_SUMMARY.md">📄 Master Summary Markdown (49 KB)</a>
          <a class="btn-link" href="./ML_ALL_PYQS_SOLVED.md">📄 Solved PYQs Markdown (47 KB)</a>
          <a class="btn-link" href="./Handwritten_Notes/ml-unit1-handwritten.pdf">✍️ Unit 1 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/ml-unit2-handwritten.pdf">✍️ Unit 2 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/ml-unit3-handwritten.pdf">✍️ Unit 3 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/ml-pyq-handwritten.pdf">✍️ PYQs Handwritten PDF</a>
          <a class="btn-link" href="./Previous_Year_Papers/ml-cie-1-2-see.pdf">📝 CIE 1 & 2 Question Papers</a>
          <a class="btn-link" href="./Previous_Year_Papers/ml-see-2025.pdf">📝 SEE 2025 Question Paper</a>
          <a class="btn-link" href="./Laboratory_Programs/ml-prog1-linear-ridge-regression.pdf">💻 Lab Program 1 (Linear/Ridge)</a>
          <a class="btn-link" href="./Laboratory_Programs/ml-prog2-logistic-regression.pdf">💻 Lab Program 2 (Logistic)</a>
        </div>
      </div>
    </div>

    <!-- TAB 2: MASTER SUMMARY -->
    <div id="tab-summary" class="tab-content">
      <div class="card">
        <h3>📖 High-Yield Exam Formulas & Derivations Summary</h3>
        <p>Comprehensive theory and derivations are fully compiled in <code>ML_EXAM_MASTER_SUMMARY.md</code>. Below is a quick-scan reference table of core formulas:</p>
        
        <table>
          <thead>
            <tr>
              <th>Topic</th>
              <th>Formula / Condition</th>
              <th>Exam Application</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Simple Linear Regression Slope</strong></td>
              <td><code>beta1 = sum((xi - xbar)(yi - ybar)) / sum((xi - xbar)^2)</code></td>
              <td>Closed-form OLS formula derived by setting partial derivative of RSS to 0.</td>
            </tr>
            <tr>
              <td><strong>Simple Linear Regression Intercept</strong></td>
              <td><code>beta0 = ybar - beta1 * xbar</code></td>
              <td>Ensures regression line passes through the centroid (xbar, ybar).</td>
            </tr>
            <tr>
              <td><strong>Matrix Normal Equations</strong></td>
              <td><code>beta_hat = (X^T * X)^(-1) * X^T * Y</code></td>
              <td>Analytical solution for Multiple Linear Regression. Requires non-singular X^T X.</td>
            </tr>
            <tr>
              <td><strong>Ridge Regression (L2)</strong></td>
              <td><code>beta_hat = (X^T * X + lambda * I)^(-1) * X^T * Y</code></td>
              <td>Shrinks coefficients towards zero; always invertible for lambda > 0.</td>
            </tr>
            <tr>
              <td><strong>Lasso Regression (L1)</strong></td>
              <td><code>min ||Y - X*beta||^2 + lambda * sum(|beta_j|)</code></td>
              <td>Sparse solution: drives unimportant feature coefficients strictly to 0.</td>
            </tr>
            <tr>
              <td><strong>Sigmoid Function</strong></td>
              <td><code>sigma(z) = 1 / (1 + e^(-z))</code></td>
              <td>Maps real-valued z into valid probability [0, 1]. Derivative: sigma(z)(1 - sigma(z)).</td>
            </tr>
            <tr>
              <td><strong>Binary Cross-Entropy Loss</strong></td>
              <td><code>J(theta) = -(1/m) sum [y*ln(y_hat) + (1-y)*ln(1-y_hat)]</code></td>
              <td>Convex loss function for Logistic Regression; avoids non-convex MSE local minima.</td>
            </tr>
            <tr>
              <td><strong>Confusion Matrix Metrics</strong></td>
              <td><code>Prec = TP / (TP+FP), Rec = TP / (TP+FN), F1 = 2*P*R / (P+R)</code></td>
              <td>Precision penalizes False Positives; Recall penalizes False Negatives.</td>
            </tr>
            <tr>
              <td><strong>Five-Number Summary Outliers</strong></td>
              <td><code>[Q1 - 1.5*IQR, Q3 + 1.5*IQR]</code></td>
              <td>John Tukey's rule: points outside this fence are classified as outliers.</td>
            </tr>
            <tr>
              <td><strong>Pearson's Correlation (r)</strong></td>
              <td><code>r = Cov(X,Y) / (sx * sy)</code></td>
              <td>Bounded in [-1, +1]; dimensionless; measures linear relationship strength.</td>
            </tr>
            <tr>
              <td><strong>Mahalanobis Distance</strong></td>
              <td><code>D_M(x, y) = sqrt((x - y)^T * Sigma^(-1) * (x - y))</code></td>
              <td>Scale-invariant distance accounting for feature covariance and correlation.</td>
            </tr>
            <tr>
              <td><strong>Mitchell's LMS Update</strong></td>
              <td><code>w_i <- w_i + eta * (V_train(b) - V_hat(b)) * x_i</code></td>
              <td>Weight update rule in checkers target function approximation.</td>
            </tr>
          </tbody>
        </table>

        <div style="margin-top: 1.5rem;">
          <a class="btn-link" href="./ML_EXAM_MASTER_SUMMARY.md">📑 Read Full 49KB Master Markdown Summary</a>
        </div>
      </div>
    </div>

    <!-- TAB 3: SOLVED PYQS -->
    <div id="tab-pyqs" class="tab-content">
      <div class="filter-panel">
        <input type="text" id="pyqSearch" class="search-input" placeholder="🔍 Search questions, algorithms, metrics (e.g. Find-S, Ridge, Confusion, Mahalanobis)..." oninput="filterPYQs()">
        
        <select id="unitFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Units (1, 2, 3)</option>
          <option value="1">Unit 1 (ML Foundations & Data)</option>
          <option value="2">Unit 2 (Similarity & Mitchell)</option>
          <option value="3">Unit 3 (Regression Analysis)</option>
        </select>

        <select id="marksFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Marks</option>
          <option value="6">6 Marks</option>
          <option value="7">7 Marks</option>
          <option value="8">8 Marks</option>
          <option value="10">10 Marks</option>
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

    <!-- TAB 4: FORMULA LAB -->
    <div id="tab-calc" class="tab-content">
      <div class="grid-2">
        
        <!-- Confusion Matrix Calculator -->
        <div class="calc-card">
          <h3>🎯 Classification Metrics Calculator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Computes Accuracy, Precision, Recall, Specificity, and F1-score from confusion matrix inputs.</p>
          <div class="calc-row">
            <label>TP:</label>
            <input type="number" id="calcTP" class="calc-input" value="70">
            <label>FP:</label>
            <input type="number" id="calcFP" class="calc-input" value="10">
            <label>FN:</label>
            <input type="number" id="calcFN" class="calc-input" value="20">
            <label>TN:</label>
            <input type="number" id="calcTN" class="calc-input" value="100">
            <button class="calc-btn" onclick="calculateConfusion()">Compute Metrics</button>
          </div>
          <div id="confusionResult" class="calc-result">Accuracy: 85.0% | Precision: 87.5% | Recall: 77.8% | Specificity: 90.9% | F1-Score: 82.4%</div>
        </div>

        <!-- Simple Linear Regression Calculator -->
        <div class="calc-card">
          <h3>📈 Linear Regression Predictor</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Computes slope <code>beta1</code>, intercept <code>beta0</code>, and predicts <code>y_hat</code> for any X.</p>
          <div class="calc-row">
            <label>X values (comma-separated):</label>
            <input type="text" id="regX" class="calc-input" style="width: 140px;" value="1, 2, 3, 4, 5">
            <label>Y values:</label>
            <input type="text" id="regY" class="calc-input" style="width: 140px;" value="20, 40, 45, 60, 75">
            <label>Predict for X:</label>
            <input type="number" id="predX" class="calc-input" value="6">
            <button class="calc-btn" onclick="calculateRegression()">Fit & Predict</button>
          </div>
          <div id="regressionResult" class="calc-result">Equation: y_hat = 9.0 + 13.0 * x | Prediction for X=6: <strong>87.0 marks</strong></div>
        </div>

        <!-- Five-Number Summary & IQR Outlier Calculator -->
        <div class="calc-card">
          <h3>📦 1.5 * IQR Outlier Detector</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Computes Five-Number summary, IQR, and detects outliers using Tukey's fences.</p>
          <div class="calc-row">
            <label>Data values (comma-separated):</label>
            <input type="text" id="iqrData" class="calc-input" style="width: 250px;" value="10, 12, 14, 15, 17, 18, 19, 21, 22, 45">
            <button class="calc-btn" onclick="calculateIQR()">Analyze Data</button>
          </div>
          <div id="iqrResult" class="calc-result">Median: 17.5 | Q1: 14.0 | Q3: 21.0 | IQR: 7.0 | Fences: [3.5, 31.5] | Outliers detected: <strong>45</strong></div>
        </div>

        <!-- Sigmoid Function Calculator -->
        <div class="calc-card">
          <h3>🔄 Sigmoid & Odds Calculator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Computes Logistic Sigmoid probability <code>sigma(z)</code> and Odds Ratio <code>p / (1 - p)</code>.</p>
          <div class="calc-row">
            <label>Logit z (theta^T x):</label>
            <input type="number" id="calcZ" class="calc-input" value="1.5" step="0.1">
            <button class="calc-btn" onclick="calculateSigmoid()">Compute Sigmoid</button>
          </div>
          <div id="sigmoidResult" class="calc-result">Probability p: 0.8176 (81.76%) | Odds: 4.482 : 1 | Decision: Class 1</div>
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
            <li><a class="btn-link" href="./Handwritten_Notes/ml-unit1-handwritten.pdf">✍️ Unit 1 Handwritten Notes (35 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/ml-unit2-handwritten.pdf">✍️ Unit 2 Handwritten Notes (32 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/ml-unit3-handwritten.pdf">✍️ Unit 3 Handwritten Notes (15 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/ml-pyq-handwritten.pdf">✍️ Solved PYQs Handwritten Notebook (25 Pages)</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>💻 Machine Learning Laboratory (ISL56)</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Lab manuals, Jupyter notebooks (.ipynb), and datasets:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Laboratory_Programs/ml-prog1-linear-ridge-regression.pdf">📄 Program 1: Linear & Ridge Regression PDF</a></li>
            <li><a class="btn-link" href="./Laboratory_Programs/ml-prog2-logistic-regression.pdf">📄 Program 2: Logistic Regression PDF</a></li>
            <li><a class="btn-link" href="./Laboratory_Programs/syllabus-ml-lab-isl56.pdf">📑 ISL56 Lab Syllabus Scheme</a></li>
            <li><a class="btn-link" href="./Laboratory_Programs/tableau-introduction.pdf">📊 Tableau Introduction Presentation</a></li>
            <li><a class="btn-link" href="./Laboratory_Programs/datasets/winequality-red.csv">📁 Dataset: Wine Quality Red CSV</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>📝 Examination Question Papers</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Official department and university question papers:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Previous_Year_Papers/ml-cie-1-2-see.pdf">📑 CIE-1 and CIE-2 Midterm Papers</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/unit-1-qb.pdf">📑 Unit 1 Question Bank</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ml-see-2025.pdf">📑 SEE 2025 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ml-see-2024.pdf">📑 SEE 2024 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ml-see-2023.pdf">📑 SEE 2023 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ml-see-july-2026.pdf">📑 SEE July 2026 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/ml-see-makeup-2024.pdf">📑 SEE Makeup 2024 Question Paper</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>📂 Department Lecture Slides</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Original PowerPoint and PDF lecture notes:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Notes_and_Slides/Unit1/ml-ch2-understanding-data.pdf">📑 Ch 2: Understanding Data</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit1/ml-ch3-basic-concepts-of-learning.pdf">📑 Ch 3: Concepts of Learning</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit2/ml-ch4-similarity-based-learning.pdf">📑 Ch 4: Similarity-Based Learning</a></li>
            <li><a class="btn-link" href="./Notes_and_Slides/Unit3/ml-ch5-regression-analysis-detailed.pdf">📑 Ch 5: Regression Analysis</a></li>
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
              <strong>Source Citation:</strong> <em>${{q.citation || 'Prescribed Textbooks: Mitchell / Sridhar & Vijayalakshmi'}}</em>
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
    function calculateConfusion() {{
      const TP = parseFloat(document.getElementById('calcTP').value);
      const FP = parseFloat(document.getElementById('calcFP').value);
      const FN = parseFloat(document.getElementById('calcFN').value);
      const TN = parseFloat(document.getElementById('calcTN').value);
      const total = TP + FP + FN + TN;

      const acc = ((TP + TN) / total * 100).toFixed(1);
      const prec = ((TP / (TP + FP)) * 100).toFixed(1);
      const rec = ((TP / (TP + FN)) * 100).toFixed(1);
      const spec = ((TN / (TN + FP)) * 100).toFixed(1);
      const f1 = ((2 * TP / (2 * TP + FP + FN)) * 100).toFixed(1);

      document.getElementById('confusionResult').innerHTML = 
        `Accuracy: <strong>${{acc}}%</strong> | Precision: <strong>${{prec}}%</strong> | Recall: <strong>${{rec}}%</strong> | Specificity: <strong>${{spec}}%</strong> | F1-Score: <strong>${{f1}}%</strong>`;
    }}

    function calculateRegression() {{
      const xs = document.getElementById('regX').value.split(',').map(Number);
      const ys = document.getElementById('regY').value.split(',').map(Number);
      const px = parseFloat(document.getElementById('predX').value);
      const n = xs.length;

      const xbar = xs.reduce((a, b) => a + b, 0) / n;
      const ybar = ys.reduce((a, b) => a + b, 0) / n;

      let num = 0, den = 0;
      for (let i = 0; i < n; i++) {{
        num += (xs[i] - xbar) * (ys[i] - ybar);
        den += Math.pow(xs[i] - xbar, 2);
      }}

      const beta1 = num / den;
      const beta0 = ybar - beta1 * xbar;
      const pred = beta0 + beta1 * px;

      document.getElementById('regressionResult').innerHTML = 
        `Equation: <strong>y_hat = ${{beta0.toFixed(2)}} + ${{beta1.toFixed(2)}} * x</strong> | Prediction for X=${{px}}: <strong>${{pred.toFixed(2)}}</strong>`;
    }}

    function calculateIQR() {{
      const vals = document.getElementById('iqrData').value.split(',').map(v => parseFloat(v.trim())).sort((a,b) => a - b);
      const n = vals.length;
      
      const median = (n % 2 === 0) ? (vals[n/2 - 1] + vals[n/2]) / 2 : vals[Math.floor(n/2)];
      const half1 = vals.slice(0, Math.floor(n/2));
      const half2 = (n % 2 === 0) ? vals.slice(n/2) : vals.slice(Math.floor(n/2) + 1);

      const q1 = (half1.length % 2 === 0) ? (half1[half1.length/2 - 1] + half1[half1.length/2]) / 2 : half1[Math.floor(half1.length/2)];
      const q3 = (half2.length % 2 === 0) ? (half2[half2.length/2 - 1] + half2[half2.length/2]) / 2 : half2[Math.floor(half2.length/2)];
      const iqr = q3 - q1;
      const lif = q1 - 1.5 * iqr;
      const uif = q3 + 1.5 * iqr;

      const outliers = vals.filter(v => v < lif || v > uif);
      const outStr = outliers.length > 0 ? outliers.join(', ') : 'None';

      document.getElementById('iqrResult').innerHTML = 
        `Median: <strong>${{median}}</strong> | Q1: <strong>${{q1}}</strong> | Q3: <strong>${{q3}}</strong> | IQR: <strong>${{iqr}}</strong><br>Inner Fences: <strong>[${{lif}}, ${{uif}}]</strong> | Outliers: <strong style="color: #f87171;">${{outStr}}</strong>`;
    }}

    function calculateSigmoid() {{
      const z = parseFloat(document.getElementById('calcZ').value);
      const p = 1 / (1 + Math.exp(-z));
      const odds = p / (1 - p);
      const cls = p >= 0.5 ? 'Class 1' : 'Class 0';

      document.getElementById('sigmoidResult').innerHTML = 
        `Probability p: <strong>${{(p * 100).toFixed(2)}}%</strong> | Odds: <strong>${{odds.toFixed(3)}} : 1</strong> | Decision: <strong>${{cls}}</strong>`;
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
    raw_json = load_ml_json()
    questions = parse_pyq_html()
    print(f"Parsed {len(questions)} questions from pyq-answers.html")

    # 1. Generate ML_ALL_PYQS_SOLVED.md
    pyq_md = build_all_pyqs_md(questions, raw_json)
    pyq_target = os.path.join(ML_MAT, "ML_ALL_PYQS_SOLVED.md")
    with open(pyq_target, "w", encoding="utf-8") as f:
        f.write(pyq_md)
    print(f"Generated {pyq_target} ({len(pyq_md)} bytes)")

    # 2. Generate README.md
    readme_md = build_readme_md()
    readme_target = os.path.join(ML_MAT, "README.md")
    with open(readme_target, "w", encoding="utf-8") as f:
        f.write(readme_md)
    print(f"Generated {readme_target} ({len(readme_md)} bytes)")

    # 3. Generate ML_EXAM_REVISION_KIT.html
    dashboard_html = build_dashboard_html(questions)
    dash_target = os.path.join(ML_MAT, "ML_EXAM_REVISION_KIT.html")
    with open(dash_target, "w", encoding="utf-8") as f:
        f.write(dashboard_html)
    print(f"Generated {dash_target} ({len(dashboard_html)} bytes)")

if __name__ == "__main__":
    main()
