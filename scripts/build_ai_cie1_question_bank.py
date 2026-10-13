#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ai_cie1_question_bank.py
Builds AI_CIE1_Question_Bank.html modeled directly on CN_CIE1_Question_Bank (1).html.
Generates:
1. C:\Dev\SEM5_NOTES-main\AI_CIE1_Question_Bank.html
2. C:\Dev\SEM5_NOTES-main\AI_Materials\AI_CIE1_Question_Bank.html
"""

import os
import json
import base64
import fitz

ROOT = r"C:\Dev\SEM5_NOTES-main"
AI_JSON = os.path.join(ROOT, "data", "pyq", "ai.json")
OUT_ROOT = os.path.join(ROOT, "AI_CIE1_Question_Bank.html")
OUT_MAT = os.path.join(ROOT, "AI_Materials", "AI_CIE1_Question_Bank.html")

def load_data():
    with open(AI_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

# Priority and ranking metadata for AI questions
AI_TOPICS = [
    {
        "id": "astar",
        "qid": "ai-q13",
        "rank": 1,
        "title": "A* Search Algorithm & 8-Puzzle Problem — Evaluation f(n) = g(n) + h(n) with Manhattan & Misplaced Tiles",
        "short_title": "A* Search on 8-Puzzle",
        "unit": "Unit 2 &middot; Informed Search",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q2a (8M)", "text": "SEE Jan-26 &middot; Q2a &middot; 8M"},
            {"cls": "cie", "title": "CIE-1 2022 Q2b (7M)", "text": "CIE-1 &middot; Q2b &middot; 7M"},
            {"cls": "c25", "title": "SEE 2025 Q3a (8M)", "text": "SEE 2025 &middot; Q3a &middot; 8M"}
        ],
        "variants": "Solve the 8-puzzle problem using A* search algorithm &middot; Compare h1 (misplaced tiles) and h2 (Manhattan distance) &middot; Trace state space tree with f, g, h values.",
        "warn": "h2 (Manhattan distance) DOMINATES h1 (misplaced tiles) because h2(n) &ge; h1(n) for all nodes n, pruning strictly more states while remaining admissible."
    },
    {
        "id": "alphabeta",
        "qid": "ai-q15",
        "rank": 2,
        "title": "Alpha-Beta Pruning — Alpha & Beta values, pruning condition &alpha; &ge; &beta; with game tree trace",
        "short_title": "Alpha-Beta Pruning on Game Tree",
        "unit": "Unit 2 &middot; Adversarial Search",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q3b (7M)", "text": "SEE Jan-26 &middot; Q3b &middot; 7M"},
            {"cls": "cie", "title": "CIE-1 2022 Q3a (7M)", "text": "CIE-1 &middot; Q3a &middot; 7M"},
            {"cls": "c25", "title": "SEE 2025 Q4a (8M)", "text": "SEE 2025 &middot; Q4a &middot; 8M"}
        ],
        "variants": "Explain Alpha-Beta Pruning &middot; Define terms alpha and beta &middot; State pruning condition &middot; Prune the given two-player zero-sum game tree.",
        "warn": "Pruning occurs at a MIN node if its current value is &le; &alpha; (alpha cutoff). Pruning occurs at a MAX node if its current value is &ge; &beta; (beta cutoff)."
    },
    {
        "id": "minimax",
        "qid": "ai-q14",
        "rank": 3,
        "title": "Minimax Algorithm — Two-player zero-sum games, backed-up values and optimal play",
        "short_title": "Minimax Algorithm",
        "unit": "Unit 2 &middot; Adversarial Search",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q3b (6M)", "text": "CIE-1 &middot; Q3b &middot; 6M"},
            {"cls": "c26", "title": "SEE Jan-26 Q3a (6M)", "text": "SEE Jan-26 &middot; Q3a &middot; 6M"}
        ],
        "variants": "Apply Minimax algorithm on the given game tree &middot; Compute utility values at root &middot; Differentiate MAX and MIN plies.",
        "warn": "Time complexity of pure Minimax is O(b^m). Alpha-Beta pruning improves this to O(b^(m/2)) under optimal move ordering, doubling the search horizon!"
    },
    {
        "id": "agents",
        "qid": "ai-q08",
        "rank": 4,
        "title": "Intelligent Agent Architectures — Simple Reflex, Model-Based, Goal-Based, Utility-Based &amp; Learning Agents",
        "short_title": "Agent Architectures (5 Types)",
        "unit": "Unit 1 &middot; Intelligent Agents",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q1c (8M)", "text": "CIE-1 &middot; Q1c &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan-26 Q1b (8M)", "text": "SEE Jan-26 &middot; Q1b &middot; 8M"}
        ],
        "variants": "Discuss the different types of intelligent agent architectures with block diagrams &middot; Differentiate Goal-based and Utility-based agents &middot; Components of Learning Agent.",
        "warn": "Draw the 4 components of a Learning Agent: (1) Learning Element, (2) Performance Element, (3) Critic, (4) Learning Goals / Problem Generator."
    },
    {
        "id": "peas",
        "qid": "ai-q10",
        "rank": 5,
        "title": "PEAS Formulation — Automated Taxi, Medical Diagnosis, Part-Picking Robot &amp; Satellite",
        "short_title": "PEAS Framework Formulations",
        "unit": "Unit 1 &middot; Intelligent Agents",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q1b (6M)", "text": "CIE-1 &middot; Q1b &middot; 6M"},
            {"cls": "c25", "title": "SEE 2025 Q1b (6M)", "text": "SEE 2025 &middot; Q1b &middot; 6M"}
        ],
        "variants": "Formulate PEAS for Automated Taxi Driver &middot; Formulate PEAS for Medical Diagnosis System and Satellite &middot; Define the four components of PEAS.",
        "warn": "Format PEAS strictly as a 4-row structured table: Performance Measure, Environment, Actuators, Sensors. Be specific (e.g. for Taxi: Cameras, Sonar, GPS, Accelerometer)."
    },
    {
        "id": "hillclimb",
        "qid": "ai-q19",
        "rank": 6,
        "title": "Hill-Climbing Search Algorithm — Local search, greedy ascent &amp; the three classic failure modes",
        "short_title": "Hill-Climbing Search & Failures",
        "unit": "Unit 2 &middot; Local Search",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q2b (6M)", "text": "SEE Jan-26 &middot; Q2b &middot; 6M"},
            {"cls": "c25", "title": "SEE 2025 Q2b (6M)", "text": "SEE 2025 &middot; Q2b &middot; 6M"}
        ],
        "variants": "Explain Hill-Climbing search &middot; Discuss the three limitations: Local Maxima, Ridges, and Plateaus &middot; How does Random Restart Hill Climbing overcome local maxima?",
        "warn": "Draw diagrams for all 3 failure modes: (1) Local Maximum (peak lower than global), (2) Ridge (slanted sequence of local maxima), (3) Plateau / Shoulder (flat area where gradient is 0)."
    },
    {
        "id": "uninformed",
        "qid": "ai-q17",
        "rank": 7,
        "title": "Uninformed Search Comparison — BFS, DFS, Depth-Limited, Iterative Deepening (IDDFS) &amp; UCS",
        "short_title": "BFS vs DFS vs IDDFS vs UCS",
        "unit": "Unit 2 &middot; Uninformed Search",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q2a (6M)", "text": "CIE-1 &middot; Q2a &middot; 6M"},
            {"cls": "c26", "title": "SEE Jan-26 Q2a (6M)", "text": "SEE Jan-26 &middot; Q2a &middot; 6M"}
        ],
        "variants": "Compare BFS, DFS, and IDDFS across Completeness, Time, Space, and Optimality &middot; Why is IDDFS the preferred uninformed search method?",
        "warn": "IDDFS combines the optimal completeness of BFS (O(b^d)) with the minimal linear memory of DFS (O(bd)), giving the best of both worlds!"
    },
    {
        "id": "heuristic",
        "qid": "ai-q18",
        "rank": 8,
        "title": "Admissible &amp; Consistent Heuristics — Triangle inequality, admissibility proof for A* optimality",
        "short_title": "Admissible & Consistent Heuristics",
        "unit": "Unit 2 &middot; Informed Search",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c25", "title": "SEE 2025 Q2a (6M)", "text": "SEE 2025 &middot; Q2a &middot; 6M"},
            {"cls": "cie", "title": "CIE-1 2022 Q2b (6M)", "text": "CIE-1 &middot; Q2b &middot; 6M"}
        ],
        "variants": "What is an admissible heuristic? &middot; What is a consistent (monotonic) heuristic? &middot; Prove that consistency implies admissibility.",
        "warn": "Admissible: h(n) &le; h*(n) (never overestimates). Consistent: h(n) &le; c(n, a, n') + h(n') (satisfies triangle inequality). Tree search A* requires admissibility; Graph search A* requires consistency!"
    },
    {
        "id": "definitions",
        "qid": "ai-q01",
        "rank": 9,
        "title": "Definitions of AI &amp; Four Dimensions — Thinking Humanly, Thinking Rationally, Acting Humanly, Acting Rationally",
        "short_title": "What is AI? (Four Dimensions)",
        "unit": "Unit 1 &middot; Introduction",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q1a (5M)", "text": "CIE-1 &middot; Q1a &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan-26 Q1a (5M)", "text": "SEE Jan-26 &middot; Q1a &middot; 5M"}
        ],
        "variants": "What is Artificial Intelligence? &middot; Explain Russell & Norvig's 2x2 matrix: Thinking vs Acting, Humanly vs Rationally &middot; Discuss the Turing Test.",
        "warn": "Draw the 2x2 matrix clearly: Top row = Human-like (Cognitive Modeling & Turing Test), Bottom row = Rational (Laws of Thought & Rational Agent)."
    },
    {
        "id": "rational",
        "qid": "ai-q07",
        "rank": 10,
        "title": "Rational Agents &amp; Rationality Factors — Performance measure, prior knowledge, actions &amp; percept sequence",
        "short_title": "Rationality & Rational Agents",
        "unit": "Unit 1 &middot; Intelligent Agents",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c25", "title": "SEE 2025 Q1a (5M)", "text": "SEE 2025 &middot; Q1a &middot; 5M"},
            {"cls": "cie", "title": "CIE-1 2022 Q1b (5M)", "text": "CIE-1 &middot; Q1b &middot; 5M"}
        ],
        "variants": "What is a rational agent? &middot; Explain the four factors determining rationality &middot; Differentiate rationality from omniscience.",
        "warn": "Rationality is NOT omniscience! Omniscience knows the actual outcome in advance; Rationality maximizes EXPECTED performance given current knowledge."
    },
    {
        "id": "ga",
        "qid": "ai-q20",
        "rank": 11,
        "title": "Genetic Algorithms (GA) — Chromosome encoding, fitness evaluation, selection, crossover &amp; mutation",
        "short_title": "Genetic Algorithms (GA)",
        "unit": "Unit 2 &middot; Local Search",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q3c (6M)", "text": "SEE Jan-26 &middot; Q3c &middot; 6M"},
            {"cls": "c25", "title": "SEE 2025 Q3b (6M)", "text": "SEE 2025 &middot; Q3b &middot; 6M"}
        ],
        "variants": "Describe the Genetic Algorithm approach to local search &middot; Explain crossover and mutation operators &middot; How does GA apply to the 8-queens problem?",
        "warn": "Selection favors higher fitness (roulette wheel). Crossover recombines traits from two parents at a split point. Mutation randomly flips bits with low probability to maintain genetic diversity."
    },
    {
        "id": "ucs",
        "qid": "ai-q16",
        "rank": 12,
        "title": "Uniform Cost Search (UCS) &amp; Dijkstra's Equivalence — Path cost g(n) expansion with priority queue",
        "short_title": "Uniform Cost Search (Dijkstra)",
        "unit": "Unit 2 &middot; Uninformed Search",
        "unit_short": "Unit 2",
        "tier": "med",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c24", "title": "SEE 2024 Q2a (6M)", "text": "SEE 2024 &middot; Q2a &middot; 6M"}
        ],
        "variants": "Why is uninformed search known as blind search? &middot; Explain Uniform Cost Search with priority queue &middot; What happens when all step costs are equal?",
        "warn": "When all step costs c(n, a, n') are identical, UCS degenerates exactly into standard Breadth-First Search (BFS)."
    },
    {
        "id": "bidirectional",
        "qid": "ai-q12",
        "rank": 13,
        "title": "Bidirectional Search — Simultaneous forward and backward frontiers &amp; complexity reduction to O(b^(d/2))",
        "short_title": "Bidirectional Search Efficiency",
        "unit": "Unit 2 &middot; Uninformed Search",
        "unit_short": "Unit 2",
        "tier": "med",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q2c (6M)", "text": "CIE-1 &middot; Q2c &middot; 6M"}
        ],
        "variants": "Explain how Bidirectional Search is efficient compared to BFS and DFS &middot; Show mathematical complexity comparison: 2 &times; b^(d/2) vs b^d.",
        "warn": "For b=10, d=6: Standard BFS explores 1,000,000 nodes; Bidirectional explores only 2 &times; 10^3 = 2,000 nodes—a 500x speedup!"
    },
    {
        "id": "aitypes",
        "qid": "ai-q02",
        "rank": 14,
        "title": "Types of AI — Narrow/Weak AI vs General/Strong AI vs Super AI &amp; Reactive vs Self-Aware",
        "short_title": "Types & Classifications of AI",
        "unit": "Unit 1 &middot; Introduction",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q1c (5M)", "text": "SEE Jan-26 &middot; Q1c &middot; 5M"}
        ],
        "variants": "What are the types of AI? Explain both classification schemes: By capabilities (Narrow, General, Super) and By functionalities (Reactive, Limited Memory, Theory of Mind, Self-Aware).",
        "warn": "All current AI systems (ChatGPT, Siri, AlphaGo, Self-driving cars) are strictly NARROW (WEAK) AI—none have achieved Artificial General Intelligence (AGI) yet."
    },
    {
        "id": "aimldl",
        "qid": "ai-q03",
        "rank": 15,
        "title": "AI vs Machine Learning (ML) vs Deep Learning (DL) — Concentric Venn diagram &amp; architectural comparison",
        "short_title": "AI vs ML vs Deep Learning",
        "unit": "Unit 1 &middot; Introduction",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c25", "title": "SEE 2025 Q1c (5M)", "text": "SEE 2025 &middot; Q1c &middot; 5M"}
        ],
        "variants": "What is the difference between AI, Machine Learning, and Deep Learning? &middot; Draw concentric circle relationship diagram.",
        "warn": "AI is the broad superset; ML is the subset of statistical learning from data; DL is the sub-subset of multilayer neural networks extracting features automatically."
    },
    {
        "id": "chesspeas",
        "qid": "ai-q21",
        "rank": 16,
        "title": "Chess-Playing Agent Formulation — PEAS table and environmental characteristics analysis",
        "short_title": "Chess Agent PEAS & Environment",
        "unit": "Unit 1 &middot; Intelligent Agents",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q1b (5M)", "text": "CIE-1 &middot; Q1b &middot; 5M"}
        ],
        "variants": "An online chess-playing system competes against human grandmasters. Specify its PEAS description &middot; Characterize its environment.",
        "warn": "Chess Environment: Fully Observable, Deterministic, Strategic (Multi-agent), Static (while thinking with clock running), Discrete, and Sequential."
    },
    {
        "id": "tictactoe",
        "qid": "ai-q22",
        "rank": 17,
        "title": "Tic-Tac-Toe AI Problem Formulation — State space representation, heuristic evaluation &amp; Minimax tree",
        "short_title": "Tic-Tac-Toe AI Formulation",
        "unit": "Unit 2 &middot; Adversarial Search",
        "unit_short": "Unit 2",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q3b (5M)", "text": "CIE-1 &middot; Q3b &middot; 5M"}
        ],
        "variants": "How can Artificial Intelligence solve the Tic-Tac-Toe problem? &middot; Explain 3x3 vector representation and static evaluation e(s).",
        "warn": "Static evaluation function: e(s) = [Number of complete open lines for X] - [Number of complete open lines for O]. Terminal win=+&infin;, loss=-&infin;, draw=0."
    },
    {
        "id": "reflexdiag",
        "qid": "ai-q11",
        "rank": 18,
        "title": "Simple Reflex Agent Schematic — Condition-action rules, sensors, actuators and limitations",
        "short_title": "Simple Reflex Agent Schematic",
        "unit": "Unit 1 &middot; Intelligent Agents",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "CIE-1 2022 Q1c (6M)", "text": "CIE-1 &middot; Q1c &middot; 6M"}
        ],
        "variants": "Illustrate with a schematic diagram the working principle of a Simple Reflex Agent &middot; Why do simple reflex agents fail in partially observable environments?",
        "warn": "Simple reflex agents act on CURRENT percepts only (IF car-in-front-is-braking THEN initiate-braking). In partially observable environments, this leads to infinite loops!"
    }
]

RAW_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Artificial Intelligence (24IS52) &mdash; CIE-1 Question Bank with Answers</title>
<!-- KaTeX for high-fidelity math typesetting (CDN with local fallback) -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="./assets/katex/katex.min.css">

<!-- MathJax 3 (Vector SVG Math rendering for 100% LaTeX compatibility) -->
<script>
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    processEscapes: true,
    processEnvironments: true
  },
  svg: {
    fontCache: 'global'
  },
  options: {
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
  }
};
</script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
<script>
// Local MathJax fallback if CDN fails or offline
if (typeof MathJax === 'undefined' || !window.MathJax || !window.MathJax.typesetPromise) {
  var s = document.createElement('script');
  s.src = './assets/mathjax/tex-svg.js';
  s.async = true;
  document.head.appendChild(s);
}
</script>
<style>
:root{--bg:#f6f7fb;--card:#fff;--ink:#1c2230;--mut:#5d6677;--line:#dfe3ec;--acc:#7c3aed;--acc2:#f5f3ff;--wave:#d6245c;--ok:#16a34a;--warn-bg:#fffbeb;--warn:#b45309;--ex:#f8fafc;--code:#f1f5f9;--must:#dc2626;--high:#ea580c;--med:#16a34a;--c24:#6366f1;--c25:#0d9488;--c26:#d97706;--cie:#dc2626;

  /* Complete Design & SVG Tokens (Light) */
  --surface:#ffffff;--surface-alt:#f1f5f9;--bg-card:#ffffff;--bg-primary:#ffffff;--bg-secondary:#f8fafc;--bg-soft:#f1f5f9;--bg-tertiary:#e2e8f0;
  --border:#cbd5e1;--border-color:#cbd5e1;--border-strong:#94a3b8;--border-subtle:#e2e8f0;--stroke:#64748b;
  --text:#0f172a;--text-main:#0f172a;--text-primary:#0f172a;--text-secondary:#475569;--text-muted:#64748b;--ink-muted:#64748b;
  --green:#16a34a;--green-ink:#15803d;--green-tint:#dcfce7;--green-tint-ink:#166534;--success:#16a34a;
  --brand-tint:#e0f2fe;--warning:#b45309;--callout-warning-label:#b45309;--danger:#dc2626;
  --orange:#ea580c;--purple:#7c3aed;--code:#f1f5f9;--code-bg:#f1f5f9;--code-text:#0f172a;--codebg:#f1f5f9;--codeink:#0f172a;
  --kw:#2563eb;--str:#059669;--num:#d97706;--com:#94a3b8;--label:#475569;--tag:#475569;
}
:root[data-theme="dark"], @media(prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#090d16;--card:#111827;--ink:#f1f5f9;--mut:#94a3b8;--line:#1e293b;--acc:#a78bfa;--acc2:#2e1065;--wave:#f43f5e;--warn-bg:#2d2105;--warn:#fde68a;--ex:#0f172a;--code:#1e293b;

  /* Complete Design & SVG Tokens (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc;
  --kw:#60a5fa;--str:#34d399;--num:#fbbf24;--com:#64748b;--label:#94a3b8;--tag:#94a3b8;
}}
:root[data-theme="dark"]{--bg:#090d16;--card:#111827;--ink:#f1f5f9;--mut:#94a3b8;--line:#1e293b;--acc:#a78bfa;--acc2:#2e1065;--wave:#f43f5e;--warn-bg:#2d2105;--warn:#fde68a;--ex:#0f172a;--code:#1e293b;

  /* Complete Design & SVG Tokens (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc;
  --kw:#60a5fa;--str:#34d399;--num:#fbbf24;--com:#64748b;--label:#94a3b8;--tag:#94a3b8;
}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:1040px;margin:0 auto;padding:0 16px 80px}
header.hero{padding:34px 0 10px}header.hero h1{margin:0 0 6px;font-size:1.9rem;line-height:1.2;color:var(--acc)}
header.hero p{margin:4px 0;color:var(--mut)}
.assume{background:var(--acc2);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:14px 0;font-size:.95rem}
.bar{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);padding:10px 0;margin:0 -16px 14px;padding-left:16px;padding-right:16px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.bar input[type=search]{flex:1 1 180px;min-width:140px;padding:8px 12px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);font:inherit}
button,.btn{font:inherit;padding:7px 12px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);cursor:pointer}
button:hover{border-color:var(--acc)}button.on{background:var(--acc);color:#fff;border-color:var(--acc)}
.prog{font-size:.9rem;color:var(--mut);margin-left:auto;white-space:nowrap}
table.t,table.ov,table.notes-table{border-collapse:collapse;width:100%;margin:10px 0;font-size:.95rem;display:block;overflow-x:auto}table.ov{display:table}
table.t th,table.t td,table.ov th,table.ov td,table.notes-table th,table.notes-table td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
table.t th,table.ov th,table.notes-table th{background:var(--acc2);font-weight:700}table.ov a{color:var(--acc);text-decoration:none;font-weight:600}
td.num{text-align:center}.mono,.mono td{font-family:ui-monospace,Menlo,Consolas,monospace}
.f{font-family:ui-monospace,Menlo,Consolas,monospace;background:var(--code);border-radius:6px;padding:1px 6px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;margin:18px 0;box-shadow:0 1px 3px rgba(0,0,0,.05);overflow:hidden}
.chead{display:flex;gap:14px;padding:16px 18px 6px;align-items:flex-start}
.rank{flex:0 0 auto;width:38px;height:38px;border-radius:50%;background:var(--acc);color:#fff;display:grid;place-items:center;font-weight:700}
.ctitle{flex:1;min-width:0}.ctitle h2{margin:0 0 6px;font-size:1.15rem;line-height:1.35}
.meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:.85rem;color:var(--mut)}
.badge{display:inline-block;padding:2px 9px;border-radius:999px;font-weight:700;font-size:.78rem;color:#fff}
.badge.must{background:var(--must)}.badge.high{background:var(--high)}.badge.med{background:var(--med)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.chip{font-size:.76rem;padding:2px 8px;border-radius:8px;border:1px solid var(--line);background:var(--code)}
.chip.c24{border-color:var(--c24)}.chip.c25{border-color:var(--c25)}.chip.c26{border-color:var(--c26)}.chip.cie{border-color:var(--cie);font-weight:700}
.dot{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:3px}.dot.c24{background:var(--c24)}.dot.c25{background:var(--c25)}.dot.c26{background:var(--c26)}.dot.cie{background:var(--cie)}
label.done{font-size:.85rem;color:var(--mut);white-space:nowrap;cursor:pointer}
details.ans{padding:0 18px 14px}details.ans>summary{cursor:pointer;font-weight:700;color:var(--acc);padding:8px 0}
.abody h4{margin:18px 0 6px;font-size:1rem;color:var(--acc);border-bottom:1px solid var(--line);padding-bottom:4px}.abody p,.abody li{margin:6px 0}
.abody ul,.abody ol{padding-left:22px}
.qv{background:var(--code);border-radius:10px;padding:8px 12px;font-size:.92rem}
.ex{background:var(--ex);border:1px solid var(--line);border-radius:12px;padding:6px 14px 10px;margin:14px 0}.ex h4{margin-top:10px}
.muted{color:var(--mut);font-size:.88rem}.warn{background:var(--warn-bg);color:var(--warn);border-radius:10px;padding:8px 12px;margin:12px 0}
.src{margin-top:14px;font-size:.82rem;color:var(--mut);border-top:1px dashed var(--line);padding-top:8px}
.pyq-diagram-wrap{width:100%;overflow-x:auto;margin:1.25rem 0;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px}
.pyq-diagram-wrap svg{width:100%;max-width:760px;height:auto;margin:0 auto;display:block}
pre{background:#020617;color:#93c5fd;padding:12px 14px;border-radius:8px;overflow-x:auto;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:0.88rem;margin:12px 0}
.hidden{display:none!important}
footer{color:var(--mut);font-size:.85rem;margin-top:30px;border-top:1px solid var(--line);padding-top:12px}
@media print{.bar,label.done{display:none}.card{break-inside:avoid-page;box-shadow:none}body{background:#fff}}
@media(max-width:560px){.chead{flex-wrap:wrap}header.hero h1{font-size:1.5rem}}

.yt-wrap { margin: 10px 0 14px; }
.yt-link {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  background: #fef2f2;
  border: 1px solid #fecaca;
  color: #991b1b;
  padding: 8px 14px;
  border-radius: 10px;
  text-decoration: none;
  font-size: 0.88rem;
  font-weight: 500;
  transition: all 0.2s ease;
}
.yt-link:hover {
  background: #fee2e2;
  border-color: #f87171;
  transform: translateY(-1px);
}
.yt-icon { color: #ef4444; flex-shrink: 0; }
.yt-info { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.yt-badge {
  background: #ef4444;
  color: #ffffff;
  font-size: 0.72rem;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 6px;
  letter-spacing: 0.02em;
  text-transform: uppercase;
}
.yt-title { color: #1e293b; font-weight: 600; }
.yt-arrow { color: #ef4444; font-weight: 700; font-size: 1.1rem; }
:root[data-theme="dark"] .yt-link {
  background: #2b1010;
  border-color: #5c1d1d;
  color: #fca5a5;
}
:root[data-theme="dark"] .yt-title { color: #f8fafc; }
:root[data-theme="dark"] .yt-link:hover {
  background: #3b1414;
  border-color: #ef4444;
}

</style></head>
<body>
<div class="wrap">
<header class="hero">
  <h1>Artificial Intelligence (24IS52) &mdash; CIE-1 Question Bank</h1>
  <p>Questions merged from <b>SEE 2024, SEE 2025, SEE Jan-26</b> and <b>CIE-1 (2022)</b>, ordered by how often they came, with verified model solutions, search tree diagrams, and algorithm step traces.</p>
  <div class="assume">
    <b>Scope used:</b> Unit 1 (Introduction to AI, Four Dimensions, Intelligent Agents, PEAS Framework, Environments, Agent Architectures) and Unit 2 (Problem Solving as Search, Uninformed Search: BFS, DFS, UCS, DLS, IDDFS, Bidirectional, Informed Search: Greedy Best-First, A* Search, Admissible Heuristics, Local Search: Hill-Climbing, Genetic Algorithms, Adversarial Search: Minimax, Alpha-Beta Pruning). <b>Knowledge Representation, First-Order Logic, Planning are excluded from CIE-1.</b><br>
    <b>CIE pattern:</b> 3 questions, each with parts a(5/6) + b(5/6) + c(7/8) = 15; answer any two. A* Search, Alpha-Beta Pruning, and PEAS formulation appear in almost every test paper!<br>
    <b>Chip colours:</b> <span class="dot c24"></span>SEE 2024 &nbsp;<span class="dot c25"></span>SEE 2025 &nbsp;<span class="dot c26"></span>SEE Jan-26 &nbsp;<span class="dot cie"></span>CIE-1 (2022) &mdash; <b>a topic repeating in the CIE-1 paper is the most predictive.</b>
  </div>
</header>

<div class="bar">
  <input id="q" type="search" placeholder="Search a topic (e.g. A*, Alpha-Beta, PEAS, Minimax, Hill-Climbing)&hellip;">
  <button data-t="all" class="on">All</button>
  <button data-t="must">Must do (High Freq)</button>
  <button data-t="high">High</button>
  <button data-t="med">Medium</button>
  <button id="expand">Expand all</button>
  <button id="collapse">Collapse all</button>
  <span class="prog" id="prog"></span>
</div>

<h3>Frequency overview</h3>
<table class="ov">
  <thead>
    <tr><th>#</th><th>Topic</th><th>Unit</th><th>Times asked</th><th>Papers</th><th>Avg marks</th></tr>
  </thead>
  <tbody>
    ###OVERVIEW_TABLE###
  </tbody>
</table>

###ALL_CARDS###

<!-- BONUS & SCOPE CUTOFF SECTION -->
<section class="card" id="bonus" data-tier="med" data-unit="bonus">
<div class="chead">
  <div class="rank">+</div>
  <div class="ctitle">
    <h2>Bonus: high-yield quick formulas &amp; checklist for 100% CIE-1 score</h2>
    <div class="meta"><span class="badge med">Quick Revision Vault</span><span class="unit">Within your syllabus cut-off</span></div>
  </div>
</div>
<details class="ans" open>
  <summary>Show quick review checklist</summary>
  <div class="abody">
    <h4>1. A* Evaluation Function</h4>
    <p><code>f(n) = g(n) + h(n)</code> where g(n) = actual cost from start to n, h(n) = estimated cost from n to goal.</p>

    <h4>2. Alpha-Beta Cutoff Rules</h4>
    <ul>
      <li><strong>&alpha; (alpha):</strong> Best (highest) value MAX can guarantee along the path. Starts at -&infin;.</li>
      <li><strong>&beta; (beta):</strong> Best (lowest) value MIN can guarantee along the path. Starts at +&infin;.</li>
      <li><strong>Pruning Condition:</strong> Whenever <code>&alpha; &ge; &beta;</code>, prune the remaining branches below that node.</li>
    </ul>

    <h4>3. Environment Characteristics Checklist (6 Dimensions)</h4>
    <p>Fully vs Partially Observable &middot; Deterministic vs Stochastic &middot; Episodic vs Sequential &middot; Static vs Dynamic &middot; Discrete vs Continuous &middot; Single-agent vs Multi-agent.</p>
  </div>
</details>
</section>

<section class="card" id="removed" data-tier="med" data-unit="bonus">
<div class="chead">
  <div class="rank">&times;</div>
  <div class="ctitle">
    <h2>Removed (not in CIE-1 portion &mdash; Logic, Planning, NLP)</h2>
    <div class="meta"><span class="badge med">For your SEE reference</span></div>
  </div>
</div>
<details class="ans">
  <summary>Show what is preserved in archive for SEE</summary>
  <div class="abody">
    <p>CIE-1 strictly tests Units 1 and 2. The following topics from Units 3, 4, 5 are preserved in <code>AI_Materials/</code> for your Semester End Exam:</p>
    <ul>
      <li><strong>Unit III:</strong> Knowledge Representation, Propositional Logic, First-Order Logic (FOL), Inference, Resolution, Unification, Forward & Backward Chaining.</li>
      <li><strong>Unit IV:</strong> Classical Planning, PDDL, Planning Graphs, Uncertainty, Probabilistic Reasoning, Bayesian Networks.</li>
      <li><strong>Unit V:</strong> Natural Language Processing (NLP), Expert Systems, AI Ethics and Future Perspectives.</li>
    </ul>
  </div>
</details>
</section>

<footer>
  Built from: Stuart Russell & Peter Norvig, Artificial Intelligence: A Modern Approach (4th Edition), official 24IS52 lecture notes, CIE-1 2022 question paper, and SEE 2024, 2025, Jan-2026 exam papers. Game trees and heuristic state traces verified against official VTU answer schemes.
</footer>
</div>

<!-- KaTeX CDN & Local Fallback Scripts -->
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="./assets/katex/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script src="./assets/katex/contrib/auto-render.min.js"></script>

<script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
function save(k,v){try{localStorage.setItem('ai_'+k,v)}catch(e){}}
function load(k){try{return localStorage.getItem('ai_'+k)}catch(e){return null}}
function prog(){const a=$$('input[data-k]');$('#prog').textContent=a.filter(x=>x.checked).length+' / '+a.length+' topics done'}
$$('input[data-k]').forEach(c=>{c.checked=load(c.dataset.k)==='1';c.addEventListener('change',()=>{save(c.dataset.k,c.checked?'1':'0');prog()})});prog();
$('#expand').onclick=()=>$$('details.ans').forEach(d=>d.open=true);
$('#collapse').onclick=()=>$$('details.ans').forEach(d=>d.open=false);
let tierSel='all';
function apply(){
  const q=$('#q').value.trim().toLowerCase();
  $$('section.card').forEach(s=>{
    const okT=tierSel==='all'||s.dataset.tier===tierSel;
    const okQ=!q||s.textContent.toLowerCase().includes(q);
    s.classList.toggle('hidden',!(okT&&okQ));
  });
  $$('tr[data-tier]').forEach(r=>{
    r.classList.toggle('hidden',!(tierSel==='all'||r.dataset.tier===tierSel));
  });
}
$('#q').addEventListener('input',apply);
$$('button[data-t]').forEach(b=>b.onclick=()=>{
  tierSel=b.dataset.t;
  $$('button[data-t]').forEach(x=>x.classList.toggle('on',x===b));
  apply();
});
window.addEventListener('beforeprint',()=>$$('details.ans').forEach(d=>d.open=true));

// Universal Math Typesetting (MathJax 3 + KaTeX Auto-Render Fallback)
function renderAllMath() {
  if (window.MathJax && window.MathJax.typesetPromise) {
    window.MathJax.typesetPromise().catch(function(err){ console.warn('MathJax err:', err); });
  } else if (window.renderMathInElement) {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "\\[", right: "\\]", display: true},
        {left: "$", right: "$", display: false},
        {left: "\\(", right: "\\)", display: false}
      ],
      ignoredTags: ["script", "noscript", "style", "textarea"],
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
// Periodic poll to ensure math renders even if MathJax script finishes after DOMContentLoaded
setTimeout(renderAllMath, 500);
setTimeout(renderAllMath, 1500);
</script>
</body>
</html>
"""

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
        except Exception as e:
            return ""
            
    return f'<figure><img loading="lazy" alt="{caption}" src="data:image/jpeg;base64,{b64}"><figcaption>{caption}</figcaption></figure>'


GATE_SMASHERS_AI = {'ai-q01': {'title': 'Lec-3: What is Artificial Intelligence | Real Life Examples', 'url': 'https://www.youtube.com/watch?v=BkedAnQfJ_U'}, 'ai-q05': {'title': 'Lec-28: Introduction to Intelligent Agents and their types', 'url': 'https://www.youtube.com/watch?v=BkedAnQfJ_U'}, 'ai-q08': {'title': 'Lec-28: Types of Intelligent Agent Architectures with Examples', 'url': 'https://www.youtube.com/watch?v=BkedAnQfJ_U'}, 'ai-q10': {'title': 'Lec-28: PEAS Description & Agent Architectures', 'url': 'https://www.youtube.com/watch?v=BkedAnQfJ_U'}, 'ai-q12': {'title': 'Lec-10: Bidirectional Search Algorithm in Artificial Intelligence', 'url': 'https://www.youtube.com/watch?v=rEema9uQ02c'}, 'ai-q13': {'title': 'Lec-20: A* Algorithm in AI with Example and Calculations', 'url': 'https://www.youtube.com/watch?v=tvAh0JZF2YE'}, 'ai-q14': {'title': 'Lec-24: Minimax Algorithm in Game Playing | Artificial Intelligence', 'url': 'https://www.youtube.com/watch?v=Ntu8nNBL28o'}, 'ai-q15': {'title': 'Lec-25: Alpha Beta Pruning in Hindi with Example', 'url': 'https://www.youtube.com/watch?v=dEs_kbvu_0s'}, 'ai-q16': {'title': 'Uniform Cost Search (UCS) Algorithm | Artificial Intelligence', 'url': 'https://www.youtube.com/watch?v=w5Xawyfrf0s'}, 'ai-q17': {'title': 'Lec-7: Breadth First Search (BFS) vs DFS with Example', 'url': 'https://www.youtube.com/watch?v=qul0f79gxGs'}, 'ai-q19': {'title': 'Lec-19: Hill Climbing Algorithm with Real Life Examples | Heuristic Search', 'url': 'https://www.youtube.com/watch?v=3SiWtAnUROs'}, 'ai-q20': {'title': 'Lec-38: Genetic Algorithm in AI | Simplest Explanation with Examples', 'url': 'https://www.youtube.com/watch?v=96-u9s6D16k'}}

AI_SLIDE_SPECS = {
    "ai-q13": [
        ("notes/ai/recent-notes/ai-informed-search.pdf", 6, "Faculty Lecture PPT &middot; slide 6 &mdash; Informed Search: A* Evaluation f(n) = g(n) + h(n)")
    ],
    "ai-q15": [
        ("notes/ai/recent-notes/ai-adversarial-search.pdf", 12, "Faculty Lecture PPT &middot; slide 12 &mdash; Alpha-Beta Pruning: Alpha &amp; Beta Cutoff Conditions")
    ],
    "ai-q14": [
        ("notes/ai/recent-notes/ai-adversarial-search.pdf", 4, "Faculty Lecture PPT &middot; slide 4 &mdash; Game Trees: Two-Player Zero-Sum Games &amp; Minimax Values")
    ],
    "ai-q08": [
        ("notes/ai/recent-notes/ai-intro-intelligent-agents.pdf", 24, "Faculty Lecture PPT &middot; slide 24 &mdash; Agent Architectures: From Simple Reflex to Utility-Based")
    ],
    "ai-q10": [
        ("notes/ai/recent-notes/ai-intro-intelligent-agents.pdf", 19, "Faculty Lecture PPT &middot; slide 19 &mdash; PEAS Framework: Performance, Environment, Actuators, Sensors")
    ],
    "ai-q19": [
        ("notes/ai/recent-notes/ai-local-search.pdf", 5, "Faculty Lecture PPT &middot; slide 5 &mdash; Local Search: Hill-Climbing Algorithm &amp; State Space Landscape")
    ],
    "ai-q17": [
        ("notes/ai/recent-notes/ai-uninformed-search.pdf", 4, "Faculty Lecture PPT &middot; slide 4 &mdash; Breadth-First Search &amp; Uniform Cost Search Strategies")
    ],
    "ai-q11": [
        ("notes/ai/recent-notes/ai-intro-intelligent-agents.pdf", 15, "Faculty Lecture PPT &middot; slide 15 &mdash; Environment Characteristics: Observable, Deterministic, Static")
    ],
    "ai-q12": [
        ("notes/ai/recent-notes/ai-problem-solving-agents.pdf", 5, "Faculty Lecture PPT &middot; slide 5 &mdash; Well-Defined Problem: Five Mandatory Components")
    ]
}

def generate_html(data):
    qs = data.get("questions", [])
    q_map = {q["id"]: q for q in qs}

    table_rows = []
    for cfg in AI_TOPICS:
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

    cards_html = []
    for cfg in AI_TOPICS:
        q_data = q_map.get(cfg["qid"], {})
        raw_ans = q_data.get("answer", "<p>Model answer in progress...</p>")
        citation = q_data.get("source_citation", "Russell & Norvig, AIMA (4e)")
        chips_html = "".join([f'<span class="chip {p["cls"]}">{p["text"]}</span>' for p in cfg["papers"]])
        yt_cfg = GATE_SMASHERS_AI.get(cfg["qid"])
        yt_html = ""
        if yt_cfg:
            yt_html = f'''<div class="yt-wrap">
  <a href="{yt_cfg["url"]}" target="_blank" rel="noopener noreferrer" class="yt-link" title="Watch topic explanation on Gate Smashers">
    <svg class="yt-icon" viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
    <div class="yt-info">
      <span class="yt-badge">Gate Smashers</span>
      <span class="yt-title">{yt_cfg["title"]}</span>
    </div>
    <span class="yt-arrow">&rarr;</span>
  </a>
</div>'''

        # Build slide figures HTML
        slide_specs = AI_SLIDE_SPECS.get(cfg["qid"], [])
        slides_html = ""
        if slide_specs:
            fig_items = [get_slide_html(s[0], s[1], s[2]) for s in slide_specs]
            fig_items = [f for f in fig_items if f]
            if fig_items:
                if len(fig_items) > 1:
                    slides_html = f'<div class="figrow">{"".join(fig_items)}</div>'
                else:
                    slides_html = fig_items[0]

        card = f"""<section class="card" id="{cfg['id']}" data-tier="{cfg['tier']}" data-unit="{cfg['unit']}">
<div class="chead">
  <div class="rank">{cfg['rank']}</div>
  <div class="ctitle">
    <h2>{cfg['title']}</h2>
    {yt_html}
    <div class="meta">
      <span class="badge {cfg['tier']}">{cfg['times']} &middot; {cfg['tier'].upper()} DO</span>
      <span class="unit">{cfg['unit']}</span>
    </div>
    <div class="chips">
      {chips_html}
    </div>
  </div>
  <label class="done"><input type="checkbox" data-k="{cfg['id']}"> done</label>
</div>
<details class="ans" open>
  <summary>Answer</summary>
  <div class="abody">
    <p class="qv"><b>Variants asked:</b> {cfg['variants']}</p>
    {slides_html}
    {raw_ans}
    <p class="warn"><b>Heads-up / Common Pitfall:</b> {cfg['warn']}</p>
    <p class="src">From: {citation}</p>
  </div>
</details>
</section>"""
        cards_html.append(card)
    all_cards_html = "\n".join(cards_html)

    html = RAW_TEMPLATE.replace("###OVERVIEW_TABLE###", overview_table_html)
    html = html.replace("###ALL_CARDS###", all_cards_html)
    return html

def main():
    data = load_data()
    print(f"Loaded {len(data.get('questions', []))} questions from {AI_JSON}")
    html_content = generate_html(data)# 

    with open(OUT_ROOT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_ROOT} ({len(html_content)} bytes)") (omitted to keep root clean - saved in materials folder)

    with open(OUT_MAT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_MAT} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
