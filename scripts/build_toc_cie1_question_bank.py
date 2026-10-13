#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_toc_cie1_question_bank.py
Builds TOC_CIE1_Question_Bank.html modeled directly on CN_CIE1_Question_Bank (1).html.
Generates:
1. C:\Dev\SEM5_NOTES-main\TOC_CIE1_Question_Bank.html
2. C:\Dev\SEM5_NOTES-main\TOC_Materials\TOC_CIE1_Question_Bank.html
"""

import os
import json
import re
import base64
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOC_JSON = os.path.join(ROOT, "data", "pyq", "toc.json")
OUT_ROOT = os.path.join(ROOT, "TOC_CIE1_Question_Bank.html")
OUT_MAT = os.path.join(ROOT, "TOC_Materials", "TOC_CIE1_Question_Bank.html")

def load_data():
    with open(TOC_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

# Define ranked metadata matching the CN question bank format
TOPIC_CONFIGS = [
    {
        "id": "min",
        "qid": "toc-q11",
        "rank": 1,
        "title": "Table-Filling Algorithm (Myhill-Nerode Minimization) — step-by-step reduction & quotient DFA",
        "short_title": "DFA Minimization (Table-Filling)",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "9",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q3b (10M)", "text": "SEE Jan-26 &middot; Q3b &middot; 10M"},
            {"cls": "cie", "title": "CIE-1 (2025) Q1b (8M)", "text": "CIE-1 (2025) &middot; Q1b &middot; 8M"},
            {"cls": "c25", "title": "SEE 2025 Q4b (10M)", "text": "SEE 2025 &middot; Q4b &middot; 10M"}
        ],
        "variants": "Explain the Table-Filling Algorithm with an illustrative DFA &middot; Minimize the given DFA using Myhill-Nerode theorem &middot; Find the minimal equivalent DFA using indistinguishability table.",
        "warn": "Always check for UNREACHABLE states from the start state first. If an unreachable state is not removed before constructing the table, the resulting quotient DFA will have extraneous states and you will lose 2 to 3 marks."
    },
    {
        "id": "enfa",
        "qid": "toc-q07",
        "rank": 2,
        "title": "Conversion of &epsilon;-NFA to DFA via Subset Construction &amp; &epsilon;-CLOSURE",
        "short_title": "&epsilon;-NFA to DFA Conversion",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "CIE-1 (2025) Q2a (8M)", "text": "CIE-1 (2025) &middot; Q2a &middot; 8M"},
            {"cls": "c25", "title": "SEE 2025 Q2c (10M)", "text": "SEE 2025 &middot; Q2c &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan-26 Q2a (4M)", "text": "SEE Jan-26 &middot; Q2a &middot; 4M"}
        ],
        "variants": "Define &epsilon;-closure &middot; Convert given &epsilon;-NFA to equivalent DFA showing transition table &middot; Explain subset construction for automata with null transitions.",
        "warn": "Remember that the start state of the equivalent DFA is NOT just {q0}, but &epsilon;-CLOSURE(q0). Any subset containing at least one original accept state must be marked as a final state in the DFA."
    },
    {
        "id": "re",
        "qid": "toc-q08",
        "rank": 3,
        "title": "Regular Expressions — inductive definition, operators, precedence &amp; algebraic laws",
        "short_title": "Regular Expressions & Laws",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q4a (6M)", "text": "SEE Jan-26 &middot; Q4a &middot; 6M"},
            {"cls": "c25", "title": "SEE 2025 Q3a (10M)", "text": "SEE 2025 &middot; Q3a &middot; 10M"},
            {"cls": "cie", "title": "CIE-1 (2025)", "text": "CIE-1 (2025) &middot; Q2a &middot; 7M"}
        ],
        "variants": "Define Regular Expression inductively &middot; State operator precedence &middot; List algebraic laws of regular expressions (distributive, idempotent, identities).",
        "warn": "Remember concatenation is NOT commutative (LM &ne; ML in general). Only the union operator '+' is commutative (L + M = M + L)."
    },
    {
        "id": "concepts",
        "qid": "toc-q01",
        "rank": 4,
        "title": "Central Concepts of Automata Theory — Alphabets (&Sigma;), Strings, &epsilon;, &Sigma;*, &Sigma;+, Languages &amp; FA",
        "short_title": "Central Concepts (&Sigma;, Strings, Languages)",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "CIE-1 (2025) Q1a (7M)", "text": "CIE-1 (2025) &middot; Q1a &middot; 7M"},
            {"cls": "c26", "title": "SEE Jan-26 Q1a (4M)", "text": "SEE Jan-26 &middot; Q1a &middot; 4M"}
        ],
        "variants": "Define the central concepts of automata theory with examples &middot; Differentiate between &Sigma;* and &Sigma;+ &middot; What is the difference between &empty; and {&epsilon;}?",
        "warn": "Distinguish empty language &empty; (contains 0 strings, length 0) from language {&epsilon;} (contains 1 string &epsilon;, length 0). &empty; &ne; {&epsilon;}."
    },
    {
        "id": "elim",
        "qid": "toc-q10",
        "rank": 5,
        "title": "State Elimination Method — converting Finite Automata to Regular Expressions",
        "short_title": "State Elimination (FA to RE)",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "2&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "CIE-1 (2025) Q3b (8M)", "text": "CIE-1 (2025) &middot; Q3b &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan-26 Q3c (5M)", "text": "SEE Jan-26 &middot; Q3c &middot; 5M"}
        ],
        "variants": "Explain the state elimination method to convert FA to RE &middot; Find the regular expression of the given transition diagram by eliminating intermediate states.",
        "warn": "Always add a new unique start state s_new &rarr;&epsilon;&rarr; q0 and a new unique accept state f_new with &epsilon;-transitions from original finals. If this step is skipped, loopbacks from accept states corrupt the formula."
    },
    {
        "id": "thompson",
        "qid": "toc-q09",
        "rank": 6,
        "title": "Thompson's Construction Algorithm — converting Regular Expression to &epsilon;-NFA",
        "short_title": "Thompson's Construction (RE to &epsilon;-NFA)",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "CIE-1 (2025) Q2b (7M)", "text": "CIE-1 (2025) &middot; Q2b &middot; 7M"},
            {"cls": "c26", "title": "SEE Jan-26 Q3a (5M)", "text": "SEE Jan-26 &middot; Q3a &middot; 5M"}
        ],
        "variants": "Explain Thompson's construction with inductive gadgets &middot; Construct &epsilon;-NFA for (a+b)*abb &middot; Show gadgets for union, concatenation, and Kleene star.",
        "warn": "In Thompson's construction, each gadget MUST have exactly ONE start state with no incoming edges, and exactly ONE final state with no outgoing edges."
    },
    {
        "id": "parity",
        "qid": "toc-q04",
        "rank": 7,
        "title": "Parity Product Automaton — DFA for strings with even number of a's and even number of b's",
        "short_title": "Even a's & Even b's DFA (Parity)",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "9",
        "papers": [
            {"cls": "c25", "title": "SEE 2025 Q1a (10M)", "text": "SEE 2025 &middot; Q1a &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan-26 Q1b (8M)", "text": "SEE Jan-26 &middot; Q1b &middot; 8M"}
        ],
        "variants": "Construct DFA accepting strings with even number of a's and even b's &middot; Design 4-state product automaton for parity &middot; Trace execution for string 'aabbbb'.",
        "warn": "State q_ee is BOTH the start state and the accepting state. Make sure you draw double circles around q_ee."
    },
    {
        "id": "dfa",
        "qid": "toc-q02",
        "rank": 8,
        "title": "Deterministic Finite Automata (DFA) — 5-tuple (Q, &Sigma;, &delta;, q0, F), &delta;-hat &amp; acceptance",
        "short_title": "DFA Definition & Extended &delta;",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q1c (8M)", "text": "SEE Jan-26 &middot; Q1c &middot; 8M"},
            {"cls": "c25", "title": "SEE 2025 Q2a (5M)", "text": "SEE 2025 &middot; Q2a &middot; 5M"}
        ],
        "variants": "Define DFA formally &middot; Explain 5 tuples &middot; Define extended transition function &delta;-hat using inductive definition &middot; Define language acceptance L(M).",
        "warn": "Don't forget the inductive basis for &delta;-hat: &delta;-hat(q, &epsilon;) = q. The inductive step is &delta;-hat(q, xa) = &delta;(&delta;-hat(q, x), a)."
    },
    {
        "id": "patterns",
        "qid": "toc-q05",
        "rank": 9,
        "title": "Substring, Prefix &amp; Suffix Pattern DFAs — Starts with 'ab', Substring '001', Ends with '01'",
        "short_title": "Substring & Prefix/Suffix DFAs",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c24", "title": "SEE 2024 Q1b (8M)", "text": "SEE 2024 &middot; Q1b &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan-26 Q1b (8M)", "text": "SEE Jan-26 &middot; Q1b &middot; 8M"}
        ],
        "variants": "Construct DFA for strings starting with 'ab' &middot; DFA for strings containing substring '001' &middot; DFA for strings ending with '01'.",
        "warn": "For 'starts with ab', once a mismatch occurs at the start, the transition MUST go to a permanent dead state (trap state) that loops to itself on all inputs."
    },
    {
        "id": "nfa",
        "qid": "toc-q06",
        "rank": 10,
        "title": "Nondeterministic Finite Automata (NFA) — definition, 5-tuple &amp; why swapping accept states fails for complement",
        "short_title": "NFA & Complement Failure Proof",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c24", "title": "SEE 2024 Q1c (4M)", "text": "SEE 2024 &middot; Q1c &middot; 4M"},
            {"cls": "c26", "title": "SEE Jan-26 Q2c (8M)", "text": "SEE Jan-26 &middot; Q2c &middot; 8M"}
        ],
        "variants": "Define NFA with 5-tuples &middot; Explain why swapping accepting and non-accepting states of an NFA does not necessarily produce its complement language.",
        "warn": "In an NFA, a single string can have multiple paths—one ending in accept, another in reject. Swapping states means the rejected path now accepts, so both machines accept the string!"
    },
    {
        "id": "mod5",
        "qid": "toc-q03",
        "rank": 11,
        "title": "Binary Divisible by 5 DFA — Modulo 5 State Arithmetic Blueprint (r_new = (2r + b) mod 5)",
        "short_title": "Binary Divisibility by 5 DFA",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "1&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c24", "title": "SEE 2024 Q1a (8M)", "text": "SEE 2024 &middot; Q1a &middot; 8M"}
        ],
        "variants": "Construct DFA accepting binary numbers divisible by 5 &middot; Show transition table for modulo 5 arithmetic &middot; Trace binary string 1010 (10 decimal).",
        "warn": "State q0 is the remainder 0 state and is the ONLY accept state. When computing next state for bit b, formula is (2 * current_rem + b) % 5."
    },
    {
        "id": "pumping",
        "qid": "toc-q12",
        "rank": 12,
        "title": "The Pumping Lemma for Regular Languages — formal statement &amp; proof that L = {0^n 1^n} is non-regular",
        "short_title": "Pumping Lemma & 0^n 1^n Proof",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "1&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c24", "title": "SEE 2024 (8M)", "text": "SEE 2024 &middot; Q4a &middot; 8M"},
            {"cls": "cie", "title": "Core Syllabus Requirement", "text": "CIE-1 Core Focus &middot; 8M"}
        ],
        "variants": "State and explain the Pumping Lemma for regular languages &middot; Using Pumping Lemma, prove that L = {0^n 1^n | n &ge; 0} is not regular.",
        "warn": "In the proof, condition 2 states |xy| &le; p. Because the string chosen is 0^p 1^p, this guarantees substring y consists entirely of 0s. Pumping up (i=2) creates more 0s than 1s."
    },
    {
        "id": "closure",
        "qid": "toc-q13",
        "rank": 13,
        "title": "Closure Properties of Regular Languages — Union, Concatenation, Star, Complement &amp; Intersection",
        "short_title": "Closure Properties of Regular Languages",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "1&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c25", "title": "SEE 2025 (8M)", "text": "SEE 2025 &middot; Q3c &middot; 8M"}
        ],
        "variants": "State and prove closure of regular languages under union, concatenation, Kleene star, complement, and intersection.",
        "warn": "Prove intersection closure either by Product DFA construction (F = F1 &times; F2) or via De Morgan's Law: L1 &cap; L2 = ~((~L1) &cup; (~L2))."
    },
    {
        "id": "arden",
        "qid": "toc-q17",
        "rank": 14,
        "title": "Arden's Theorem — statement, mathematical uniqueness proof &amp; solving state equation systems",
        "short_title": "Arden's Theorem (R = Q + RP &rArr; QP*)",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q4b (6M)", "text": "SEE Jan-26 &middot; Q4b &middot; 6M"}
        ],
        "variants": "State and prove Arden's theorem &middot; Show that R = Q + RP has unique solution R = QP* if &epsilon; &notin; P &middot; Solve regular expression from DFA using Arden's theorem.",
        "warn": "Arden's theorem holds uniquely ONLY if &epsilon; &notin; P. If P contains &epsilon;, then R = QP* is a solution, but it is not unique."
    },
    {
        "id": "apps",
        "qid": "toc-q15",
        "rank": 15,
        "title": "Real-World Applications of Finite Automata — Lexical Analysis in Compilers &amp; Grep Text Search",
        "short_title": "Applications of FA (Lex / Grep)",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "CIE-1 (2025) Q3b (8M)", "text": "CIE-1 (2025) &middot; Q3b &middot; 8M"}
        ],
        "variants": "Discuss two real-world computer science applications of finite automata &middot; Explain how lexical analyzers use DFA to generate tokens &middot; How does grep text search use automata?",
        "warn": "Highlight the compilation pipeline: Regex tokens &rarr; Thompson's &epsilon;-NFA &rarr; Subset Construction DFA &rarr; Minimized DFA for O(n) runtime token recognition."
    },
    {
        "id": "indist",
        "qid": "toc-q16",
        "rank": 16,
        "title": "Indistinguishable States, State Equivalence Relation &amp; Quotient Automata Formalism",
        "short_title": "State Equivalence & Indistinguishability",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q4c (5M)", "text": "SEE Jan-26 &middot; Q4c &middot; 5M"}
        ],
        "variants": "What are indistinguishable states? &middot; Define state equivalence relation formally &middot; Explain quotient automaton.",
        "warn": "States p and q are equivalent (p ~ q) iff for ALL strings w in &Sigma;*, &delta;-hat(p, w) &in; F &hArr; &delta;-hat(q, w) &in; F."
    },
    {
        "id": "patdfa",
        "qid": "toc-q18",
        "rank": 17,
        "title": "Binary Pattern DFA — strings over {0, 1} not containing substring '01'",
        "short_title": "Forbidden Substring DFA ('Not 01')",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "CIE-1 (2025) Q3a (7M)", "text": "CIE-1 (2025) &middot; Q3a &middot; 7M"}
        ],
        "variants": "Construct DFA accepting strings that do not contain substring '01' &middot; DFA for language 1*0*.",
        "warn": "Strings not containing '01' must follow the regular expression 1*0*. Once '0' is followed by '1', the machine transitions to a dead state."
    },
    {
        "id": "noconsec",
        "qid": "toc-q19",
        "rank": 18,
        "title": "Forbidden Sequence DFA — strings over {a, b} where no two consecutive a's occur",
        "short_title": "No Consecutive a's DFA",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "CIE-1 (2025) Q3a (7M)", "text": "CIE-1 (2025) &middot; Q3a &middot; 7M"}
        ],
        "variants": "Construct DFA for strings having no two consecutive a's &middot; DFA for (b + ab)*(e + a).",
        "warn": "State tracking: State q0 has no trailing a (accept), state q1 has one trailing a (accept), reading a second 'a' from q1 leads to trap state q2 (reject)."
    },
    {
        "id": "nfa011",
        "qid": "toc-q20",
        "rank": 19,
        "title": "NFA to DFA Subset Construction — strings over {0, 1} ending with '011'",
        "short_title": "Strings Ending in '011' (NFA to DFA)",
        "unit": "Unit 1 &middot; Finite Automata",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "1&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan-26 Q2b (8M)", "text": "SEE Jan-26 &middot; Q2b &middot; 8M"}
        ],
        "variants": "Design an NFA for strings ending in 011 and convert it to DFA using subset construction &middot; Show power-set transition table.",
        "warn": "Although NFA has only 4 states, DFA states correspond to subsets of {q0, q1, q2, q3}. Only 4 reachable subset states emerge during execution!"
    },
    {
        "id": "decision",
        "qid": "toc-q14",
        "rank": 20,
        "title": "Decision Properties of Regular Languages — Emptiness, Finiteness, Membership &amp; Equivalence Algorithms",
        "short_title": "Decision Properties (Emptiness, Finiteness)",
        "unit": "Unit 2 &middot; Regular Expressions & Minimization",
        "unit_short": "Unit 2",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Syllabus Core Requirement", "text": "Hopcroft & Ullman Ch. 4 &middot; 6M"}
        ],
        "variants": "Explain the major decision algorithms for regular languages &middot; How do you test if L = &empty;? &middot; How do you test equivalence of two DFAs?",
        "warn": "Equivalence of two DFAs M1 and M2 is decided by constructing the symmetric difference (M1 &cap; ~M2) &cup; (~M1 &cap; M2) and testing if it is empty."
    }
]

RAW_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Theory of Computation (24IS54) &mdash; CIE-1 Question Bank with Answers</title>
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
:root{--bg:#f6f7fb;--card:#fff;--ink:#1c2230;--mut:#5d6677;--line:#dfe3ec;--acc:#2563eb;--acc2:#eff6ff;--wave:#d6245c;--ok:#16a34a;--warn-bg:#fffbeb;--warn:#b45309;--ex:#f8fafc;--code:#f1f5f9;--must:#dc2626;--high:#ea580c;--med:#16a34a;--c24:#6366f1;--c25:#0d9488;--c26:#d97706;--cie:#dc2626;

  /* Complete Design & SVG Tokens (Light) */
  --surface:#ffffff;--surface-alt:#f1f5f9;--bg-card:#ffffff;--bg-primary:#ffffff;--bg-secondary:#f8fafc;--bg-soft:#f1f5f9;--bg-tertiary:#e2e8f0;
  --border:#cbd5e1;--border-color:#cbd5e1;--border-strong:#94a3b8;--border-subtle:#e2e8f0;--stroke:#64748b;
  --text:#0f172a;--text-main:#0f172a;--text-primary:#0f172a;--text-secondary:#475569;--text-muted:#64748b;--ink-muted:#64748b;
  --green:#16a34a;--green-ink:#15803d;--green-tint:#dcfce7;--green-tint-ink:#166534;--success:#16a34a;
  --brand-tint:#e0f2fe;--warning:#b45309;--callout-warning-label:#b45309;--danger:#dc2626;
  --orange:#ea580c;--purple:#7c3aed;--code:#f1f5f9;--code-bg:#f1f5f9;--code-text:#0f172a;--codebg:#f1f5f9;--codeink:#0f172a;
  --kw:#2563eb;--str:#059669;--num:#d97706;--com:#94a3b8;--label:#475569;--tag:#475569;
}
:root[data-theme="dark"], @media(prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#090d16;--card:#111827;--ink:#f1f5f9;--mut:#94a3b8;--line:#1e293b;--acc:#60a5fa;--acc2:#172554;--wave:#f43f5e;--warn-bg:#2d2105;--warn:#fde68a;--ex:#0f172a;--code:#1e293b;

  /* Complete Design & SVG Tokens (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc;
  --kw:#60a5fa;--str:#34d399;--num:#fbbf24;--com:#64748b;--label:#94a3b8;--tag:#94a3b8;
}}
:root[data-theme="dark"]{--bg:#090d16;--card:#111827;--ink:#f1f5f9;--mut:#94a3b8;--line:#1e293b;--acc:#60a5fa;--acc2:#172554;--wave:#f43f5e;--warn-bg:#2d2105;--warn:#fde68a;--ex:#0f172a;--code:#1e293b;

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
figure{margin:12px 0}figure img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:10px;background:#fff;display:block}
figcaption{font-size:.78rem;color:var(--mut);margin-top:4px}
.figrow{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}
.pyq-diagram-wrap{width:100%;overflow-x:auto;margin:1.25rem 0;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px}
.pyq-diagram-wrap svg{width:100%;max-width:760px;height:auto;margin:0 auto;display:block}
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
  <h1>Theory of Computation (24IS54) &mdash; CIE-1 Question Bank</h1>
  <p>Questions merged from <b>SEE 2024, SEE 2025, SEE Jan-26</b> and <b>CIE-1 (2025)</b>, ordered by how often they came, with verified model answers built from your Unit 1 and Unit 2 notes and textbook sources.</p>
  <div class="assume">
    <b>Scope used:</b> Unit 1 (Central Concepts, DFA, NFA, Subset Construction, &epsilon;-NFA, Applications) and Unit 2 (Regular Expressions, Thompson's Construction, State Elimination, Arden's Theorem, Pumping Lemma, Closure & Decision Properties, and Table-Filling Minimization). Units 3, 4, and 5 (CFG, Pushdown Automata, Turing Machines, Undecidability) are excluded from CIE-1.<br>
    <b>CIE pattern:</b> 3 questions, each with parts a(4/7) + b(4/8) + c(7/10) = 15; answer any two. 4-mark parts are definitions / proof sketches, 7-10 mark parts require full state transition tables, mathematical proofs, or minimization diagrams.<br>
    <b>Chip colours:</b> <span class="dot c24"></span>SEE 2024 &nbsp;<span class="dot c25"></span>SEE 2025 &nbsp;<span class="dot c26"></span>SEE Jan-26 &nbsp;<span class="dot cie"></span>CIE-1 (2025) &mdash; <b>a topic repeating in the CIE-1 paper is the most predictive.</b>
  </div>
</header>

<div class="bar">
  <input id="q" type="search" placeholder="Search a topic (e.g. Modulo 5, Arden, Pumping Lemma, Table-Filling)&hellip;">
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
    <h4>1. Automata Minimization 4-Step Checklist</h4>
    <ol>
      <li><strong>Step 1:</strong> Eliminate all states unreachable from the start state q0.</li>
      <li><strong>Step 2:</strong> Draw lower triangular grid. Mark (p, q) with &times; if one is in F and the other is not.</li>
      <li><strong>Step 3:</strong> For every unmarked pair (p, q) and symbol a &in; &Sigma;, if (&delta;(p, a), &delta;(q, a)) is marked, mark (p, q). Repeat until a complete pass makes zero new marks.</li>
      <li><strong>Step 4:</strong> Unmarked pairs are equivalent (p ~ q). Merge them into composite states [p, q] to form the minimal DFA.</li>
    </ol>

    <h4>2. Binary Modulo m Recurrence Formula</h4>
    <p>Reading binary bits left-to-right: <code>&delta;(q_r, b) = q_{(2r + b) mod m}</code>. Start state: q0 (val 0). Accept state: {q0}.</p>

    <h4>3. Arden's Theorem Template</h4>
    <p>If equation is <code>R = Q + RP</code> and &epsilon; &notin; P, then solution is strictly <code>R = QP*</code>.</p>

    <h4>4. Pumping Lemma Adversary Game (4 Steps)</h4>
    <ol>
      <li>Assume L is regular with pumping length p.</li>
      <li>Select string w &in; L with |w| &ge; p (e.g. w = 0^p 1^p).</li>
      <li>Constraint check: w = xyz with |y| &ge; 1 and |xy| &le; p &rArr; y consists strictly of 0s.</li>
      <li>Pump with i=2: xy^2z has more 0s than 1s &rArr; xy^2z &notin; L (Contradiction!).</li>
    </ol>
  </div>
</details>
</section>

<section class="card" id="removed" data-tier="med" data-unit="bonus">
<div class="chead">
  <div class="rank">&times;</div>
  <div class="ctitle">
    <h2>Removed (not in CIE-1 portion &mdash; Units 3, 4, 5)</h2>
    <div class="meta"><span class="badge med">For your SEE reference</span></div>
  </div>
</div>
<details class="ans">
  <summary>Show what is preserved in archive for SEE</summary>
  <div class="abody">
    <p>CIE-1 strictly tests Units 1 and 2. The following Units are preserved in <code>TOC_Materials/Notes_and_Slides/Archive/</code> for your Semester End Exam (SEE):</p>
    <ul>
      <li><strong>Unit III:</strong> Context-Free Grammars (CFG), Parse Trees, Ambiguity, Pushdown Automata (PDA), Equivalence of CFG and PDA.</li>
      <li><strong>Unit IV:</strong> Pumping Lemma for Context-Free Languages, Closure properties of CFLs, Introduction to Turing Machines (TM), Multitape and Non-deterministic TMs.</li>
      <li><strong>Unit V:</strong> Decidability, Halting Problem, Post Correspondence Problem (PCP), Chomsky Hierarchy.</li>
    </ul>
  </div>
</details>
</section>

<footer>
  Built from: Hopcroft, Motwani & Ullman (3rd Edition), official 24IS54 lecture notes, CIE-1 2025 question paper, and SEE 2024, 2025, Jan-2026 exam papers. State transition tables, algebraic proofs, and vector SVG diagrams were cross-verified against official VTU answer keys.
</footer>
</div>

<!-- KaTeX CDN & Local Fallback Scripts -->
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="./assets/katex/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script src="./assets/katex/contrib/auto-render.min.js"></script>

<script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
function save(k,v){try{localStorage.setItem('toc_'+k,v)}catch(e){}}
function load(k){try{return localStorage.getItem('toc_'+k)}catch(e){return null}}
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


GATE_SMASHERS_TOC = {'toc-q01': {'title': 'Lec-4: Power of Sigma Σ in TOC | Kleene closure in TOC', 'url': 'https://www.youtube.com/watch?v=4Q2rE6R31GU'}, 'toc-q02': {'title': 'Lec-6: What is DFA in TOC with examples in hindi', 'url': 'https://www.youtube.com/watch?v=CiXJnosT0UE'}, 'toc-q04': {'title': 'Lec-13: DFA for Even a and Even b | TOC', 'url': 'https://www.youtube.com/watch?v=WKPeYsuBpm4'}, 'toc-q06': {'title': 'Lec-17: What is NFA in TOC in Hindi | Non Deterministic Finite Automata', 'url': 'https://www.youtube.com/watch?v=Dli3czfNvlo'}, 'toc-q07': {'title': 'Lec-23: Conversion from Epsilon ε-NFA to DFA with example', 'url': 'https://www.youtube.com/watch?v=h4v7x0IMhtI'}, 'toc-q08': {'title': 'Lec-29: Regular Expressions in TOC with examples | Formal Definition', 'url': 'https://www.youtube.com/watch?v=rjG5LwbqAp4'}, 'toc-q09': {'title': "Lec-29: Regular Expressions to Finite Automata (Thompson's Rules)", 'url': 'https://www.youtube.com/watch?v=rjG5LwbqAp4'}, 'toc-q10': {'title': 'Lec-32: Regular Expressions from DFA (State Elimination)', 'url': 'https://www.youtube.com/watch?v=XrPxNI1qQdY'}, 'toc-q11': {'title': 'Lec-15: Minimization of DFA in Hindi with example | TOC', 'url': 'https://www.youtube.com/watch?v=A7eKj_GXam0'}, 'toc-q12': {'title': 'Lec-33: Pumping lemma for regular languages in TOC with examples', 'url': 'https://www.youtube.com/watch?v=WdmbZnUesRw'}, 'toc-q13': {'title': 'Lec-34: Closure properties of regular languages in TOC', 'url': 'https://www.youtube.com/watch?v=2k8r4HGdxBw'}, 'toc-q14': {'title': 'Lec-66: Important Question on Decidability & Decision Properties | TOC', 'url': 'https://www.youtube.com/watch?v=VcKBVdoumQw'}, 'toc-q15': {'title': 'Lec-16: Limitations and Applications of DFA in TOC in Hindi', 'url': 'https://www.youtube.com/watch?v=kp-QI06n6gM'}, 'toc-q16': {'title': 'Lec-14: Equivalence of DFA & Indistinguishable States', 'url': 'https://www.youtube.com/watch?v=44-dJ0kF2Uk'}, 'toc-q17': {'title': "Arden's Theorem: Regular Expression of Finite Automata | Gate Smashers", 'url': 'https://www.youtube.com/watch?v=rjG5LwbqAp4'}, 'toc-q18': {'title': 'Lec-10: DFA Construction Examples in TOC', 'url': 'https://www.youtube.com/watch?v=gUeh54lmlik'}, 'toc-q19': {'title': 'Lec-13: DFA for Even a and Even b | Parity DFA', 'url': 'https://www.youtube.com/watch?v=WKPeYsuBpm4'}, 'toc-q20': {'title': 'Lec-20: Convert NFA to DFA with example in Hindi | Subset Construction', 'url': 'https://www.youtube.com/watch?v=LEigAZN6RdY'}}

TOC_SLIDE_SPECS = {
    "toc-q11": [
        ("notes/toc/unit2/handwritten/toc-unit2-handwritten.pdf", 15, "Faculty Notes &middot; Unit 2 page 15 &mdash; Minimization of DFA: The Table-Filling Algorithm")
    ],
    "toc-q07": [
        ("notes/toc/unit1/handwritten/toc-unit1-handwritten.pdf", 7, "Faculty Notes &middot; Unit 1 page 7 &mdash; Conversion of &epsilon;-NFA to DFA via Subset Construction")
    ],
    "toc-q08": [
        ("notes/toc/unit2/handwritten/toc-unit2-handwritten.pdf", 2, "Faculty Notes &middot; Unit 2 page 2 &mdash; Regular Expressions: Inductive Definition &amp; Algebraic Laws")
    ],
    "toc-q01": [
        ("notes/toc/unit1/handwritten/toc-unit1-handwritten.pdf", 2, "Faculty Notes &middot; Unit 1 page 2 &mdash; Central Concepts: Alphabets (&Sigma;), Strings, Kleene Star (&Sigma;*)")
    ],
    "toc-q10": [
        ("notes/toc/unit2/handwritten/toc-unit2-handwritten.pdf", 5, "Faculty Notes &middot; Unit 2 page 5 &mdash; Converting FA to Regular Expression: State Elimination Method")
    ],
    "toc-q09": [
        ("notes/toc/unit2/handwritten/toc-unit2-handwritten.pdf", 3, "Faculty Notes &middot; Unit 2 page 3 &mdash; Thompson's Construction: RE to &epsilon;-NFA Base &amp; Inductive Rules")
    ],
    "toc-q04": [
        ("notes/toc/unit1/handwritten/toc-unit1-handwritten.pdf", 3, "Faculty Notes &middot; Unit 1 page 3 &mdash; Worked DFA Designs: Parity DFA for Even a's and Even b's")
    ],
    "toc-q02": [
        ("notes/toc/unit1/handwritten/toc-unit1-handwritten.pdf", 2, "Faculty Notes &middot; Unit 1 page 2 &mdash; Deterministic Finite Automata (DFA) 5-Tuple &amp; Extended &delta;")
    ],
    "toc-q06": [
        ("notes/toc/unit1/handwritten/toc-unit1-handwritten.pdf", 5, "Faculty Notes &middot; Unit 1 page 5 &mdash; Nondeterministic Finite Automata (NFA) 5-Tuple &amp; Subset Mapping")
    ],
    "toc-q12": [
        ("notes/toc/unit2/handwritten/toc-unit2-handwritten.pdf", 9, "Faculty Notes &middot; Unit 2 page 9 &mdash; Pumping Lemma for Regular Languages: Formal Statement &amp; 0^n 1^n Proof")
    ],
    "toc-q13": [
        ("notes/toc/unit2/handwritten/toc-unit2-handwritten.pdf", 12, "Faculty Notes &middot; Unit 2 page 12 &mdash; Closure Properties of Regular Languages: Union, Concat, Star, Complement")
    ],
    "toc-q17": [
        ("notes/toc/unit2/handwritten/toc-unit2-handwritten.pdf", 6, "Faculty Notes &middot; Unit 2 page 6 &mdash; Arden's Theorem: Mathematical Proof &amp; Solving State Equation Systems")
    ],
    "toc-q14": [
        ("notes/toc/unit2/handwritten/toc-unit2-handwritten.pdf", 14, "Faculty Notes &middot; Unit 2 page 14 &mdash; Decision Properties of Regular Languages: Emptiness, Finiteness, Equivalence")
    ]
}

def generate_html(data):
    q_map = {q["id"]: q for q in data.get("questions", [])}

    # Generate Frequency Overview Table rows
    table_rows = []
    for cfg in TOPIC_CONFIGS:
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

    # Generate Cards
    cards_html = []
    for cfg in TOPIC_CONFIGS:
        q_data = q_map.get(cfg["qid"], {})
        raw_ans = q_data.get("answer", "<p>Model answer in progress...</p>")
        citation = q_data.get("source_citation", "Hopcroft, Motwani & Ullman (3e)")
        chips_html = "".join([f'<span class="chip {p["cls"]}">{p["text"]}</span>' for p in cfg["papers"]])
        yt_cfg = GATE_SMASHERS_TOC.get(cfg["qid"])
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
        slide_specs = TOC_SLIDE_SPECS.get(cfg["qid"], [])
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
      <span class="badge {cfg['tier']}">Asked {cfg['times']} &middot; {cfg['tier'].upper()} DO</span>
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

    # Replace placeholders in raw template
    html = RAW_TEMPLATE.replace("###OVERVIEW_TABLE###", overview_table_html)
    html = html.replace("###ALL_CARDS###", all_cards_html)
    return html

def main():
    data = load_data()
    print(f"Loaded {len(data.get('questions', []))} questions from {TOC_JSON}")
    html_content = generate_html(data)
    
    # Write to root# 
    with open(OUT_ROOT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_ROOT} ({len(html_content)} bytes)") (omitted to keep root clean - saved in materials folder)

    # Write to TOC_Materials
    with open(OUT_MAT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_MAT} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
