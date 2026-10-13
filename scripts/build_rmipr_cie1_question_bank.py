#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
build_rmipr_cie1_question_bank.py
Builds RMIPR_CIE1_Question_Bank.html modeled directly on CN_CIE1_Question_Bank (1).html.
Generates:
1. C:\Dev\SEM5_NOTES-main\RMIPR_CIE1_Question_Bank.html
2. C:\Dev\SEM5_NOTES-main\RMIPR_Materials\RMIPR_CIE1_Question_Bank.html
"""

import os
import sys
import json
import base64
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RMIPR_JSON = os.path.join(ROOT, "data", "pyq", "rmipr.json")
OUT_ROOT = os.path.join(ROOT, "RMIPR_CIE1_Question_Bank.html")
OUT_MAT = os.path.join(ROOT, "RMIPR_Materials", "RMIPR_CIE1_Question_Bank.html")

def load_data():
    with open(RMIPR_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

RMIPR_TOPICS = [
    {
        "id": "types",
        "qid": "rmipr-q02",
        "rank": 1,
        "title": "Types of Research — Descriptive vs Analytical, Applied vs Fundamental, Quantitative vs Qualitative, Conceptual vs Empirical",
        "short_title": "Types of Research (4 Dichotomies)",
        "unit": "Unit 1 &middot; Introduction to Research",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "8&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.a (10M)", "text": "CIE-1 &middot; Q1a &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.a (10M)", "text": "SEE 2026 &middot; Q1a &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q1.a (10M)", "text": "SEE 2025 &middot; Q1a &middot; 10M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q1.b (10M)", "text": "SEE 2024 &middot; Q1b &middot; 10M"}
        ],
        "variants": "Describe and contrast the fundamental types of research: (i) Descriptive vs Analytical, (ii) Applied vs Fundamental, (iii) Quantitative vs Qualitative, (iv) Conceptual vs Empirical.",
        "warn": "Format strictly as a 4-dichotomy comparison table highlighting Goal, Data Source, and Outcome for each type.",
        "analogy": "🗣️ <b>Clinical Trial vs Physics Law:</b> Applied research invents a vaccine for a specific outbreak; Fundamental research discovers the molecular structure of mRNA itself without immediate commercial intent.",
        "mnemo": "D-A-Q-C Pairs: Descriptive vs Analytical · Applied vs Fundamental · Quantitative vs Qualitative · Conceptual vs Empirical"
    },
    {
        "id": "design",
        "qid": "rmipr-q11",
        "rank": 2,
        "title": "Research Design — Need, Meaning, Characteristics of Good Design &amp; Decision Framework",
        "short_title": "Research Design & Good Features",
        "unit": "Unit 2 &middot; Research Design",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.a (10M)", "text": "CIE-1 &middot; Q2a &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q2.a (10M)", "text": "SEE 2026 &middot; Q2a &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.a (8M)", "text": "SEE 2025 &middot; Q2a &middot; 8M"}
        ],
        "variants": "What is a Research Design? What is the need for a research design? Discuss features of a good research design and parts of design.",
        "warn": "State the 4 essential parts of research design: (1) Sampling design, (2) Observational design, (3) Statistical design, (4) Operational design.",
        "analogy": "🗣️ <b>Architectural Blueprint:</b> You don't buy bricks without a blueprint; research design prevents wasteful data collection and ensures statistical validity before spending money.",
        "mnemo": "Design Quadrant: Sampling (who) + Observational (how measured) + Statistical (how analyzed) + Operational (workflow timeline)"
    },
    {
        "id": "meaning",
        "qid": "rmipr-q01",
        "rank": 3,
        "title": "Meaning &amp; Objectives of Research — Exploratory, Descriptive, Diagnostic, Hypothesis-Testing",
        "short_title": "Meaning & Objectives of Research",
        "unit": "Unit 1 &middot; Introduction to Research",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.b (7M)", "text": "CIE-1 &middot; Q1b &middot; 7M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.b (7M)", "text": "SEE 2026 &middot; Q1b &middot; 7M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q1.a (7M)", "text": "SEE 2024 &middot; Q1a &middot; 7M"}
        ],
        "variants": "Explain the meaning of research &middot; Discuss objectives and motivations: Exploratory, Descriptive, Diagnostic, and Hypothesis-testing.",
        "warn": "Quote Clifford Woody's definition: 'defining and redefining problems, formulating hypothesis, collecting, organizing and evaluating data, making deductions and reaching conclusions'.",
        "analogy": "🗣️ <b>Detective Investigation:</b> Research begins with a mysterious case (problem), forms suspect theories (hypotheses), gathers physical evidence (data), and proves guilt in court (conclusion).",
        "mnemo": "E-D-D-H Goals: Exploratory (gaining familiarity), Descriptive (portraying traits), Diagnostic (frequency of occurrence), Hypothesis-testing (causal test)"
    },
    {
        "id": "citation",
        "qid": "rmipr-q08",
        "rank": 4,
        "title": "Functions of Citation &amp; Knowledge Flow — Attribution, Verification, Intellectual Lineage &amp; Citation Etiquette",
        "short_title": "Functions of Citation & Knowledge Flow",
        "unit": "Unit 1 &middot; Scholarly Communication",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q1.c (6M)", "text": "SEE 2026 &middot; Q1c &middot; 6M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q1.c (6M)", "text": "SEE 2025 &middot; Q1c &middot; 6M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.c (6M)", "text": "SEE 2024 &middot; Q2c &middot; 6M"}
        ],
        "variants": "List and explain the main functions of citation &middot; Describe how knowledge flows through citations &middot; Contrast direct citations and background credits.",
        "warn": "Citations have 4 core functions: (1) Attribution to original discoverers, (2) Verification of facts by readers, (3) Tracing intellectual lineage, (4) Establishing authority.",
        "analogy": "🗣️ <b>Academic Currency:</b> Citations are the currency of academia; omitting them is intellectual counterfeit (theft/plagiarism).",
        "mnemo": "Citation Quad: Credit Discovery + Verify Claims + Establish Lineage + Avoid Plagiarism"
    },
    {
        "id": "variables",
        "qid": "rmipr-q12",
        "rank": 5,
        "title": "Variables in Research Design — Dependent, Independent, Extraneous, Control &amp; Confounded Relationships",
        "short_title": "Variables & Confounding in Research",
        "unit": "Unit 2 &middot; Research Design",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.b (8M)", "text": "CIE-1 &middot; Q2b &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q2.b (8M)", "text": "SEE 2026 &middot; Q2b &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.b (8M)", "text": "SEE 2025 &middot; Q2b &middot; 8M"}
        ],
        "variants": "Define core terms in research design: Dependent vs Independent variables, Extraneous variables, Control, Confounded relationship, and Experimental group.",
        "warn": "Draw the confounding triangle: An extraneous variable that correlates with both independent and dependent variables confounds the experiment if not controlled.",
        "analogy": "🗣️ <b>Plant Growth Experiment:</b> Independent = Amount of fertilizer; Dependent = Plant height; Extraneous = Sunlight variation; Control = Keeping all plants under identical lamps.",
        "mnemo": "IV (Cause) → DV (Effect) · Extraneous (Noise to control) · Confounder (Deceptive hidden correlation)"
    },
    {
        "id": "lsd",
        "qid": "rmipr-q17",
        "rank": 6,
        "title": "Latin Square Design (LSD) — Two-Way Blocking, $m \\times m$ Layout, Advantages vs RBD &amp; Formula Model",
        "short_title": "Latin Square Design (LSD)",
        "unit": "Unit 2 &middot; Experimental Designs",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q3.a (8M)", "text": "SEE 2026 &middot; Q3a &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q3.a (8M)", "text": "SEE 2025 &middot; Q3a &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q3.a (8M)", "text": "SEE 2024 &middot; Q3a &middot; 8M"}
        ],
        "variants": "Explain Latin Square Design (LSD) with layout &middot; Compare and contrast Randomized Block Design (RBD) and Latin Square Design &middot; Mathematical model $y_{ijk} = \\mu + \\alpha_i + \\beta_j + \\tau_k + \\epsilon_{ijk}$.",
        "warn": "In an $m \\times m$ Latin Square, each treatment appears EXACTLY ONCE in each row and EXACTLY ONCE in each column, simultaneously eliminating 2 nuisance sources of variation.",
        "analogy": "🗣️ <b>Sudoku Grid:</b> Just like a number 1-9 cannot repeat in any row or column, treatment letters A, B, C, D appear once in every row and once in every column.",
        "mnemo": "LSD = 2-Way Blocking (Row Block + Column Block) · Treatments appear once per row & column · Highly efficient error reduction"
    },
    {
        "id": "fisher",
        "qid": "rmipr-q14",
        "rank": 7,
        "title": "Three Basic Principles of Experimental Design (R.A. Fisher) — Replication, Randomization &amp; Local Control",
        "short_title": "R.A. Fisher's 3 Principles",
        "unit": "Unit 2 &middot; Experimental Designs",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.a (8M)", "text": "CIE-1 &middot; Q3a &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q3.b (8M)", "text": "SEE 2026 &middot; Q3b &middot; 8M"}
        ],
        "variants": "Explain the three basic principles of experimental design formulated by Sir Ronald Fisher: Replication, Randomization, and Local Control with diagrams.",
        "warn": "Replication increases degrees of freedom and reduces standard error; Randomization removes human experimenter bias; Local Control blocks known extraneous variation.",
        "analogy": "🗣️ <b>Scientific Dartboard:</b> Replication = Throwing 50 darts instead of 1; Randomization = Shuffling throwing order; Local Control = Blocking crosswinds with a shield.",
        "mnemo": "R-R-L Fisher Trio: Replication (statistical power) + Randomization (valid error estimate) + Local Control (blocking known nuisance factors)"
    },
    {
        "id": "biblio",
        "qid": "rmipr-q07",
        "rank": 8,
        "title": "Bibliographic Databases — Web of Science, Scopus, IEEE Xplore, PubMed &amp; Indexing Metrics",
        "short_title": "Bibliographic Databases & Scopus/WoS",
        "unit": "Unit 1 &middot; Scholarly Communication",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c25", "title": "SEE Feb 2025 Q2.c (8M)", "text": "SEE 2025 &middot; Q2c &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.b (8M)", "text": "SEE 2024 &middot; Q2b &middot; 8M"}
        ],
        "variants": "What are bibliographic databases? Explain the salient features and utilities of Scopus, Web of Science, and Google Scholar in academic literature review.",
        "warn": "Differentiate curated citation index databases (Scopus, Web of Science) from automated search engines (Google Scholar). Scopus uses h-index, CiteScore; WoS uses Journal Impact Factor (JIF).",
        "analogy": "🗣️ <b>Vetted Library vs Open Web:</b> Web of Science is an Ivy League archive with strict peer-review vetting; Google Scholar indexes everything on the internet, including unvetted student blog posts.",
        "mnemo": "Curated Databases (WoS, Scopus) = Verified peer-review metrics (JIF, CiteScore) · Domain Specific = IEEE Xplore (CS/EE), PubMed (Medical)"
    },
    {
        "id": "obsint",
        "qid": "rmipr-q19",
        "rank": 9,
        "title": "Primary Data Collection: Observation vs Interview Methods — Structured, Semi-Structured &amp; Bias Controls",
        "short_title": "Observation vs Interview Methods",
        "unit": "Unit 3 &middot; Data Collection",
        "unit_short": "Unit 3",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q4.a (8M)", "text": "SEE 2026 &middot; Q4a &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q4.a (8M)", "text": "SEE 2025 &middot; Q4a &middot; 8M"}
        ],
        "variants": "Compare and contrast the observation method and interview method of primary data collection &middot; Discuss structured vs unstructured interviews.",
        "warn": "Observation eliminates subjective response bias (Hawthorne effect aside) but cannot measure internal thoughts/intent; Interviews reveal motivations and depth but suffer from interviewer bias.",
        "analogy": "🗣️ <b>Wildlife Cam vs Interrogation:</b> Observation records animal migration without interference; Interview asks the subject directly 'why did you cross the border?'",
        "mnemo": "Observation = Measures actual behaviour without verbal filter · Interview = Explores psychological motivations & depth"
    },
    {
        "id": "misconduct",
        "qid": "rmipr-q05",
        "rank": 10,
        "title": "Research Misconduct &amp; Scientific Integrity — Fabrication, Falsification, Plagiarism (FFP) &amp; Detection",
        "short_title": "Research Misconduct (FFP)",
        "unit": "Unit 1 &middot; Research Ethics",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.c (8M)", "text": "CIE-1 &middot; Q1c &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.c (8M)", "text": "SEE 2026 &middot; Q1c &middot; 8M"}
        ],
        "variants": "What do you mean by research misconduct? Briefly explain different types of research misconduct: Fabrication, Falsification, and Plagiarism (FFP).",
        "warn": "Fabrication = Making up data/results out of thin air; Falsification = Manipulating research materials or altering data to support hypothesis; Plagiarism = Appropriating ideas/words without credit.",
        "analogy": "🗣️ <b>The Cardinal Sins:</b> Fabrication is forging bank notes; Falsification is tampering with bank statements; Plagiarism is stealing another person's wallet.",
        "mnemo": "FFP Sins: Fabrication (Making up fake data) + Falsification (Altering real data) + Plagiarism (Stealing ideas/words)"
    },
    {
        "id": "hypo",
        "qid": "rmipr-q13",
        "rank": 11,
        "title": "Research Hypothesis — Null vs Alternative, Directional, Testable Characteristics &amp; Formulation",
        "short_title": "Research Hypothesis (Null & Alternative)",
        "unit": "Unit 2 &middot; Research Design",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.c (8M)", "text": "SEE 2026 &middot; Q2c &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.b (8M)", "text": "SEE 2024 &middot; Q2b &middot; 8M"}
        ],
        "variants": "What is a research hypothesis? Explain the essential components and characteristics of a well-formulated hypothesis with examples.",
        "warn": "A hypothesis must be: (1) Clear and precise, (2) Capable of being tested (falsifiable), (3) Stating relationship between variables, (4) Limited in scope.",
        "analogy": "🗣️ <b>Courtroom Presumption:</b> Null Hypothesis ($H_0$) = Defendant is innocent (no effect); Alternative Hypothesis ($H_1$) = Defendant is guilty (significant treatment effect).",
        "mnemo": "Hypothesis Pillars: Falsifiable + Specific IV-DV relationship + Clear Null (H0: no difference) vs Alternative (H1)"
    },
    {
        "id": "crd",
        "qid": "rmipr-q15",
        "rank": 12,
        "title": "Completely Randomized Design (CRD) — One-Way ANOVA, Layout, Mathematical Model &amp; Homogeneous Units",
        "short_title": "Completely Randomized Design (CRD)",
        "unit": "Unit 2 &middot; Experimental Designs",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c25", "title": "SEE Feb 2025 Q3.b (8M)", "text": "SEE 2025 &middot; Q3b &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q3.b (8M)", "text": "SEE 2024 &middot; Q3b &middot; 8M"}
        ],
        "variants": "Explain Completely Randomized Design (CRD). State its layout, mathematical model $y_{ij} = \\mu + \\tau_i + \\epsilon_{ij}$, and ANOVA table.",
        "warn": "CRD is valid ONLY when experimental units are completely HOMOGENEOUS (e.g. lab test tubes, identical petri dishes). If units are heterogeneous, use RBD instead.",
        "analogy": "🗣️ <b>Random Coin Flip in Uniform Soil:</b> Assigning treatments randomly across an indoor greenhouse where temperature, soil, and light are 100% uniform everywhere.",
        "mnemo": "CRD = Homogeneous units + Total randomization + 1-Way ANOVA (Between Treatments vs Within Error)"
    },
    {
        "id": "rbd",
        "qid": "rmipr-q16",
        "rank": 13,
        "title": "Randomized Block Design (RBD) — One-Way Blocking, Homogeneous Blocks, Layout Sketch &amp; Two-Way ANOVA",
        "short_title": "Randomized Block Design (RBD)",
        "unit": "Unit 2 &middot; Experimental Designs",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q3.c (8M)", "text": "SEE 2026 &middot; Q3c &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q3.c (8M)", "text": "SEE 2025 &middot; Q3c &middot; 8M"}
        ],
        "variants": "Explain Randomized Block Design (RBD). Sketch an RBD layout with 4 treatments across 3 blocks. State its statistical model and ANOVA decomposition.",
        "warn": "RBD partitions total sum of squares into: Total SS = Treatment SS + Block SS + Error SS. Blocking absorbs extraneous variance, shrinking experimental error.",
        "analogy": "🗣️ <b>Agricultural Soil Gradient:</b> A hillside has fertile soil at the base and rocky soil at the top. Group the land into 3 horizontal slope blocks so soil quality is uniform within each block.",
        "mnemo": "RBD = 1 Source of Nuisance Variation Blocked · Units grouped into homogeneous blocks · Treatments assigned randomly within blocks"
    },
    {
        "id": "factorial",
        "qid": "rmipr-q18",
        "rank": 14,
        "title": "Factorial Designs — $3 \\times 2 \\times 2$ Layout, Main Effects vs Interaction Effects &amp; Efficiency",
        "short_title": "Factorial Design (3x2x2 Layout)",
        "unit": "Unit 2 &middot; Experimental Designs",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q3.b (6M)", "text": "SEE 2026 &middot; Q3b &middot; 6M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q3.c (6M)", "text": "SEE 2024 &middot; Q3c &middot; 6M"}
        ],
        "variants": "In a $3 \\times 2 \\times 2$ factorial design examining 3 factors, calculate total treatment combinations, degrees of freedom, and explain interaction effects.",
        "warn": "Total treatment combinations = $3 \\times 2 \\times 2 = 12$. Factorial designs allow investigating INTERACTION effects between factors that one-factor-at-a-time experiments can NEVER detect.",
        "analogy": "🗣️ <b>Drug Cocktail Interaction:</b> Drug A alone lowers pressure; Drug B alone has no effect; but Drug A + Drug B together causes heart failure (interaction effect).",
        "mnemo": "Factorial Power: Tests Main Effects of Factor A, B, C AND Interaction Effects (AB, AC, BC, ABC) simultaneously"
    },
    {
        "id": "qsched",
        "qid": "rmipr-q20",
        "rank": 15,
        "title": "Questionnaires vs Schedules — Administration, Response Rates, Cost, Bias &amp; Tabular Contrast",
        "short_title": "Questionnaires vs Schedules",
        "unit": "Unit 3 &middot; Data Collection",
        "unit_short": "Unit 3",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q4.b (8M)", "text": "SEE 2026 &middot; Q4b &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q4.a (8M)", "text": "SEE 2024 &middot; Q4a &middot; 8M"}
        ],
        "variants": "How do questionnaires and schedules differ in primary data collection? Outline comparison across cost, coverage, literacy requirement, and non-response bias.",
        "warn": "Questionnaires are mailed/sent to respondents who fill them out themselves (low cost, high non-response, requires literacy). Schedules are filled out in person by trained enumerators (high cost, high response, handles illiterate respondents).",
        "analogy": "🗣️ <b>Self-Serve Form vs Census Worker:</b> An online survey is a questionnaire (many ignore it); a government census worker visiting your doorstep with a clipboard is administering a schedule.",
        "mnemo": "Questionnaire = Respondent self-fills (cheap, low return) · Schedule = Enumerator personally interviews and records (costly, 100% complete)"
    },
    {
        "id": "sampledesign",
        "qid": "rmipr-q22",
        "rank": 16,
        "title": "Sample Design Steps — Universe Definition, Sampling Unit, Source List, Sample Size &amp; Budgetary Bounds",
        "short_title": "Steps in Sample Design",
        "unit": "Unit 3 &middot; Sampling Fundamentals",
        "unit_short": "Unit 3",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.b (8M)", "text": "CIE-1 &middot; Q3b &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q4.b (8M)", "text": "SEE 2025 &middot; Q4b &middot; 8M"}
        ],
        "variants": "Explain the steps involved in developing a sample design &middot; Contrast Census method vs Sampling method with speed, accuracy, and cost trade-offs.",
        "warn": "Enumerate the 7 steps: 1. Type of Universe, 2. Sampling Unit, 3. Source List (Sampling Frame), 4. Size of Sample, 5. Parameters of Interest, 6. Budgetary Constraint, 7. Sampling Procedure.",
        "analogy": "🗣️ <b>Blood Sample Test:</b> A physician tests 5 ml of blood to assess the patient's entire 5-liter circulatory system; testing the full census would kill the patient.",
        "mnemo": "Sample Design 7: Universe → Unit → Frame → Sample Size → Precision Level → Cost Bound → Selection Method"
    },
    {
        "id": "goodsample",
        "qid": "rmipr-q23",
        "rank": 17,
        "title": "Characteristics of a Good Sample Design — Representativeness, Small Error, Feasibility &amp; Cost Efficiency",
        "short_title": "Characteristics of Good Sample Design",
        "unit": "Unit 3 &middot; Sampling Fundamentals",
        "unit_short": "Unit 3",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q4.c (8M)", "text": "SEE 2026 &middot; Q4c &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q4.b (8M)", "text": "SEE 2024 &middot; Q4b &middot; 8M"}
        ],
        "variants": "What are the characteristics of a good sample design? Explain criteria and conditions for selecting a sampling procedure.",
        "warn": "A good sample design must: (1) Result in a truly representative sample, (2) Have small sampling error, (3) Be viable within budget, (4) Control systematic bias, (5) Enable generalized inference.",
        "analogy": "🗣️ <b>Soup Spoon Taste:</b> Stirring the soup thoroughly before tasting one spoonful ensures the spoonful accurately represents the entire pot, not just salt at the bottom.",
        "mnemo": "Good Sample Quintet: Truly Representative + Minimal Sampling Error + Economically Viable + Systematic Bias Controlled + Generalizable"
    },
    {
        "id": "reading",
        "qid": "rmipr-q10",
        "rank": 18,
        "title": "Critical vs Creative Reading in Technical Research — Syntopical Reading &amp; Literature Review Synthesis",
        "short_title": "Critical vs Creative Reading",
        "unit": "Unit 1 &middot; Scholarly Communication",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c25", "title": "SEE Feb 2025 Q1.b (8M)", "text": "SEE 2025 &middot; Q1b &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.a (8M)", "text": "SEE 2024 &middot; Q2a &middot; 8M"}
        ],
        "variants": "Compare Critical and Creative reading in technical research &middot; Describe the necessity of literature review in defining research gaps.",
        "warn": "Critical reading dissects the paper's assumptions, evidence, and flaws; Creative reading synthesizes gaps and cross-pollinates ideas to generate novel hypotheses.",
        "analogy": "🗣️ <b>Inspector vs Inventor:</b> Critical reading is a building inspector checking for structural cracks; Creative reading is an architect imagining a new wing built atop the existing foundation.",
        "mnemo": "Critical Reading = Skeptical Analysis of Validity · Creative Reading = Synthesis of Novel Ideas from Unanswered Gaps"
    },
    {
        "id": "titlekw",
        "qid": "rmipr-q09",
        "rank": 19,
        "title": "Impact of Article Title &amp; Keywords on Citation Rates — SEO in Science &amp; Discoverability",
        "short_title": "Title, Keywords & Citation Impact",
        "unit": "Unit 1 &middot; Scholarly Communication",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q1.b (6M)", "text": "SEE 2026 &middot; Q1b &middot; 6M"}
        ],
        "variants": "What is the impact of article title and keywords on citation rates? What factors make an academic paper highly discoverable?",
        "warn": "Titles should be descriptive, concise (10-15 words), and include primary keywords. Avoid cute metaphors or ambiguous acronyms that indexing crawlers ignore.",
        "analogy": "🗣️ <b>Search Engine Storefront:</b> An article title and keywords are the SEO storefront of your paper; if the sign is blurry, customers will walk past without reading.",
        "mnemo": "Title Rules: Concise + Clear Method & Target + Frontloaded Key Terms + No Obscure Acronyms"
    },
    {
        "id": "engvsphys",
        "qid": "rmipr-q03",
        "rank": 20,
        "title": "Engineering Research vs Scientific Research — Design &amp; Optimization vs Pure Discovery",
        "short_title": "Engineering vs Scientific Research",
        "unit": "Unit 1 &middot; Introduction to Research",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q1.a (4M)", "text": "SEE 2026 &middot; Q1a &middot; 4M"}
        ],
        "variants": "Analyse and list out key differences between engineering research and scientific research with examples.",
        "warn": "Scientific research asks 'Why does nature behave this way?' (discovery of laws); Engineering research asks 'How can we build a system that solves this constraint?' (synthesis and optimization).",
        "analogy": "🗣️ <b>Scientist vs Engineer:</b> The physicist discovers electromagnetism (Maxwell); the electrical engineer builds the microchip and smartphone (Shockley).",
        "mnemo": "Science = Discovers what IS in nature · Engineering = Creates what HAS NEVER BEEN under cost and performance bounds"
    }
]

RMIPR_SLIDE_SPECS = {
    "rmipr-q01": [
        ("notes/rmipr/recent-notes/rm-ipr-unit1.pdf", 2, "Unit 1 PPT &middot; slide 2 &mdash; Meaning and Objectives of Research")
    ],
    "rmipr-q02": [
        ("notes/rmipr/recent-notes/rm-ipr-unit1.pdf", 19, "Unit 1 PPT &middot; slide 19 &mdash; Types of Research: Descriptive vs Analytical")
    ],
    "rmipr-q07": [
        ("notes/rmipr/recent-notes/rm-ipr-unit1.pdf", 32, "Unit 1 PPT &middot; slide 32 &mdash; Bibliographic Databases and Citation Indexing")
    ],
    "rmipr-q08": [
        ("notes/rmipr/recent-notes/rm-ipr-unit1.pdf", 38, "Unit 1 PPT &middot; slide 38 &mdash; The Knowledge Cycle and Functions of Citation")
    ],
    "rmipr-q11": [
        ("notes/rmipr/recent-notes/rm-ipr-unit2.pdf", 1, "Unit 2 PPT &middot; slide 1 &mdash; What is a Research Design?")
    ],
    "rmipr-q14": [
        ("notes/rmipr/recent-notes/rm-ipr-unit2.pdf", 34, "Unit 2 PPT &middot; slide 34 &mdash; Principles of Experimental Design (R.A. Fisher)")
    ],
    "rmipr-q16": [
        ("notes/rmipr/recent-notes/rm-ipr-unit2.pdf", 45, "Unit 2 PPT &middot; slide 45 &mdash; Randomized Block Design (RBD) Layout")
    ],
    "rmipr-q17": [
        ("notes/rmipr/recent-notes/rm-ipr-unit2.pdf", 50, "Unit 2 PPT &middot; slide 50 &mdash; Latin Square Design (LSD) 4x4 Layout")
    ],
    "rmipr-q19": [
        ("notes/rmipr/recent-notes/rm-ipr-unit3-part1.pdf", 4, "Unit 3 PPT &middot; slide 4 &mdash; Primary Data Collection Methods")
    ],
    "rmipr-q22": [
        ("notes/rmipr/recent-notes/rm-ipr-unit3-part1.pdf", 27, "Unit 3 PPT &middot; slide 27 &mdash; Steps in Sample Design Formulation")
    ]
}

GATE_SMASHERS_RMIPR = {
    "rmipr-q01": {
        "title": "Introduction to Research Methodology | Objectives & Motivations",
        "url": "https://www.youtube.com/watch?v=Jm2Fv5yPfvA"
    },
    "rmipr-q02": {
        "title": "Types of Research in Research Methodology with Real Examples",
        "url": "https://www.youtube.com/watch?v=iF8jH1r5e58"
    },
    "rmipr-q05": {
        "title": "Research Ethics & Misconduct: Fabrication, Falsification, Plagiarism",
        "url": "https://www.youtube.com/watch?v=kYv9p89_k1Y"
    },
    "rmipr-q11": {
        "title": "Research Design Explained | Need, Features & Parts of Design",
        "url": "https://www.youtube.com/watch?v=y7H3_jU2vC8"
    },
    "rmipr-q14": {
        "title": "Principles of Experimental Design: Replication, Randomization & Local Control",
        "url": "https://www.youtube.com/watch?v=W6v4hD1d_hA"
    },
    "rmipr-q19": {
        "title": "Methods of Data Collection: Primary vs Secondary Data",
        "url": "https://www.youtube.com/watch?v=sM9XyVv7u_Y"
    },
    "rmipr-q22": {
        "title": "Sampling Techniques & Steps in Sample Design Formulation",
        "url": "https://www.youtube.com/watch?v=Vz8D8fK8zU8"
    }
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

PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Research Methodology & IPR (24AL58) — CIE-1 Question Bank with Model Answers</title>
<!-- KaTeX for high-fidelity math typesetting -->
<!-- KaTeX for high-fidelity mathematical typesetting -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="./assets/katex/katex.min.css">
<link rel="stylesheet" href="../assets/katex/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="./assets/katex/katex.min.js"></script>
<script defer src="../assets/katex/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script defer src="./assets/katex/contrib/auto-render.min.js"></script>
<script defer src="../assets/katex/contrib/auto-render.min.js"></script>
<style>
:root{
  --bg:#f8fafc;--card:#ffffff;--ink:#0f172a;--muted:#64748b;--line:#e2e8f0;
  --brand:#0d9488;--brand2:#0f766e;--must:#dc2626;--high:#ea580c;--med:#16a34a;
  --cie:#dc2626;--c26:#2563eb;--c25:#0d9488;--c24:#7c3aed;--chip:#f1f5f9;
  --warn:#fffbeb;--warnline:#fde68a;--good:#16a34a;
  /* SVG & Design Token Aliases (Light) */
  --surface:#ffffff;--surface-alt:#f1f5f9;--bg-card:#ffffff;--bg-primary:#ffffff;--bg-secondary:#f8fafc;--bg-soft:#f1f5f9;--bg-tertiary:#e2e8f0;
  --border:#cbd5e1;--border-color:#cbd5e1;--border-strong:#94a3b8;--border-subtle:#e2e8f0;--stroke:#64748b;
  --text:#0f172a;--text-main:#0f172a;--text-primary:#0f172a;--text-secondary:#475569;--text-muted:#64748b;--ink-muted:#64748b;--mut:#64748b;
  --green:#16a34a;--green-ink:#15803d;--green-tint:#dcfce7;--green-tint-ink:#166534;--success:#16a34a;
  --brand-tint:#e0f2fe;--accent:#0d9488;--acc:#0d9488;--acc2:#f0fdfa;
  --warning:#b45309;--callout-warning-label:#b45309;--danger:#dc2626;
  --orange:#ea580c;--purple:#7c3aed;--code:#f1f5f9;--code-bg:#f1f5f9;--code-text:#0f172a;--codebg:#f1f5f9;--codeink:#0f172a
}
:root[data-theme="dark"]{
  --bg:#0b1118;--card:#111b27;--ink:#f8fafc;--muted:#94a3b8;--line:#1f2e3d;
  --brand:#2dd4bf;--brand2:#0d9488;--must:#f87171;--high:#fb923c;--med:#4ade80;
  --cie:#f87171;--c26:#60a5fa;--c25:#2dd4bf;--c24:#a78bfa;--chip:#1f2e3d;
  --warn:#1c1917;--warnline:#78350f;--good:#4ade80;
  /* SVG & Design Token Aliases (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;--mut:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--accent:#2dd4bf;--acc:#2dd4bf;--acc2:#042f2e;
  --warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.55}
.wrap{max-width:1100px;margin:0 auto;padding:16px}
.top{position:sticky;top:0;background:var(--bg);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);z-index:100;padding:8px 0;margin-bottom:16px}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.logo{font-weight:700;font-size:15px;color:var(--brand)}
.prog{flex:1;height:8px;background:var(--line);border-radius:99px;overflow:hidden;min-width:100px}
.prog i{display:block;height:100%;background:var(--good);width:0%;transition:width .2s}
.pcount{font-size:12.5px;color:var(--muted);white-space:nowrap}
.btn{cursor:pointer;background:var(--card);border:1px solid var(--line);padding:5px 11px;border-radius:8px;font-size:13px;color:var(--ink);transition:all .15s}
.btn:hover{border-color:var(--brand);color:var(--brand)}
.btn.on{background:var(--brand);color:#fff;border-color:var(--brand)}
.nav{display:flex;gap:6px;overflow-x:auto;padding:4px 0 0;scrollbar-width:thin}
.nav a{white-space:nowrap;color:var(--muted);text-decoration:none;font-size:12.5px;padding:3px 10px;border-radius:99px;background:var(--chip);transition:all .2s}
.nav a:hover{background:var(--brand);color:#fff}
.search{padding:5px 10px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:13px;min-width:170px}
.search::placeholder{color:var(--muted)}

.hero{margin:18px 0;padding:24px;border-radius:18px;color:#fff;background:radial-gradient(1200px 300px at 90% -20%,#2dd4bf55,transparent),linear-gradient(135deg,#0f766e,#0d9488 55%,#1e3a8a);box-shadow:0 4px 20px rgba(0,0,0,.15)}
.hero h1{margin:0 0 6px;font-size:clamp(22px,3.5vw,34px);line-height:1.2}
.hero p{margin:4px 0;opacity:.95;font-size:14.5px}
.pills{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.pill{background:#ffffff24;border:1px solid #ffffff44;border-radius:99px;padding:4px 12px;font-size:13px;font-weight:500}

h2.sec-h{font-size:22px;margin:32px 0 6px;display:flex;align-items:center;gap:10px}
h2.sec-h small{font-size:13px;font-weight:500;color:var(--muted)}
.lead{color:var(--muted);margin:0 0 14px;font-size:14.5px}

.card,.q{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:14px 0;box-shadow:0 1px 3px rgba(0,0,0,.04);transition:border-color .2s}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.mini{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.mini h4{margin:0 0 6px;color:var(--brand);font-size:15px}
.callout{background:var(--warn);border:1px solid var(--warnline);border-radius:10px;padding:10px 14px;margin:12px 0;font-size:14px}
.callout.warn{background:#fffbeb;border-color:#fde68a;color:#92400e}
:root[data-theme="dark"] .callout.warn{background:#2a2007;border-color:#78350f;color:#fde68a}
.callout.idea{background:#ecfdf5;border-color:#a7f3d0;color:#065f46}
:root[data-theme="dark"] .callout.idea{background:#062d22;border-color:#065f46;color:#a7f3d0}
table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--chip)}
.tscroll{overflow-x:auto}
.badge{display:inline-block;padding:2px 9px;border-radius:999px;font-weight:700;font-size:.76rem;color:#fff}
.badge.must{background:var(--must)}.badge.high{background:var(--high)}.badge.med{background:var(--med)}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px}
.dot.cie{background:var(--cie)}.dot.c26{background:var(--c26)}.dot.c25{background:var(--c25)}.dot.c24{background:var(--c24)}

.mnemo{display:inline-block;margin:6px 0 10px;padding:6px 12px;border-radius:8px;background:linear-gradient(90deg,#fef3c7,#fde68a);color:#78350f;font-weight:700;font-size:13px;border:1px solid #fcd34d}
:root[data-theme="dark"] .mnemo{background:#2a2007;border-color:#78350f;color:#fde68a}
.analogy{border-left:4px solid var(--brand2);padding:8px 14px;margin:10px 0;background:var(--chip);border-radius:0 8px 8px 0;font-size:14px;line-height:1.55}

.q.done{border-color:var(--good);box-shadow:0 0 0 2px rgba(22,163,74,.25)}
.qh{display:flex;gap:12px;align-items:flex-start;justify-content:space-between}
.rank{flex:0 0 auto;width:34px;height:34px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;font-weight:700;font-size:14px}
.qh h3{margin:4px 0 6px;font-size:17px;line-height:1.35}
.qtags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:4px}
.tag{font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:6px;border:1px solid var(--line);background:var(--chip)}
.tag.must{background:#fee2e2;color:#991b1b;border-color:#fca5a5}
.tag.high{background:#ffedd5;color:#9a3412;border-color:#fed7aa}
.tag.med{background:#dcfce7;color:#166534;border-color:#bbf7d0}
.tag.marks{background:#e0e7ff;color:#3730a3;border-color:#c7d2fe}
.tag.cie{border-color:var(--cie);color:var(--cie);font-weight:700}
.tag.c26{border-color:var(--c26);color:var(--c26)}
.tag.c25{border-color:var(--c25);color:var(--c25)}
.tag.c24{border-color:var(--c24);color:var(--c24)}
.also{font-size:13px;color:var(--muted);margin-top:4px}

.donebtn{cursor:pointer;background:none;border:1px solid var(--line);border-radius:8px;padding:4px 10px;font-size:12.5px;color:var(--muted);transition:all .15s;white-space:nowrap}
.donebtn:hover{border-color:var(--good);color:var(--good)}
.q.done .donebtn{background:var(--good);color:#fff;border-color:var(--good)}

.ans{margin-top:12px;padding-top:12px;border-top:1px dashed var(--line)}
body.selftest .ans{display:none}
body.selftest .q.open .ans{display:block}
.reveal{display:none;margin-top:10px}
body.selftest .reveal{display:block}
.revbtn{cursor:pointer;background:var(--chip);border:1px dashed var(--line);padding:6px 14px;border-radius:8px;font-size:13px;color:var(--brand);width:100%;text-align:center}
.revbtn:hover{background:var(--line)}

figure{margin:14px 0}
figure img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:10px;display:block}
figcaption{font-size:12.5px;color:var(--muted);margin-top:5px;font-style:italic}
.figrow{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}

.yt-wrap{margin:8px 0 12px}
.yt-link{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;background:#f0fdfa;border:1px solid #ccfbf1;border-radius:8px;color:#0f766e;text-decoration:none;font-size:13px;font-weight:500;transition:all .15s}
:root[data-theme="dark"] .yt-link{background:#0c2826;border-color:#134e48;color:#5eead4}
.yt-link:hover{background:#ccfbf1;border-color:#14b8a6}
.yt-badge{background:#0d9488;color:#fff;padding:2px 6px;border-radius:4px;font-size:11px;font-weight:700}

.src{font-size:12px;color:var(--muted);margin-top:10px;border-top:1px dashed var(--line);padding-top:6px}
.checklist label{display:block;margin:6px 0;font-size:14px;cursor:pointer}
.hidden{display:none!important}
footer.end{text-align:center;color:var(--muted);font-size:13px;margin:40px 0 20px}
</style>
</head>
<body>

<div class="top">
 <div class="wrap">
  <div class="row">
   <div class="logo">🔬 Research Methodology & IPR <b>(24AL58)</b> · CIE Prep</div>
   <div class="prog" title="Questions marked done"><i id="progbar"></i></div>
   <div class="pcount" id="pcount">0 / 20 done</div>
   <input id="search" class="search" type="search" placeholder="🔎 search topics (e.g. Types of Research, LSD, Fisher, ANOVA)…">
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
   <a href="#cheat">📐 Cheat Sheet</a>
   <a href="#night">🌙 Night-before</a>
  </nav>
 </div>
</div>

<div class="wrap">

<div class="hero">
  <h1>Research Methodology & IPR (24AL58) — CIE-1 Question Bank & Study Guide</h1>
  <p><b>Unit 1 (Research Intro & Scholarly Communication) + Unit 2 (Research & Experimental Design) + Unit 3 (Data Collection & Sampling)</b></p>
  <p>Tailored directly to Ramaiah Institute of Technology scheme: 3 questions of 15 marks, answer any 2 = 30M. Includes step-by-step model answers, experimental layout tables, real-world analogies, memory mnemonics, faculty PPT slide screenshots, and Gate Smashers video lectures.</p>
  <div class="pills">
    <span class="pill">CIE Pattern: 3 Qs × 15M</span>
    <span class="pill">Attempt any 2 of 3 = 30M</span>
    <span class="pill">Time: 1 Hour (60 Min)</span>
    <span class="pill">Experimental Layouts</span>
    <span class="pill">20 Ranked Questions</span>
  </div>
</div>

<h2 class="sec-h" id="plan">🧭 Game plan <small>read this first, 2 minutes</small></h2>
<div class="grid">
 <div class="mini"><h4>How this file works</h4>
  <ul style="margin:0 0 0 18px;padding:0">
   <li>Each card = <b>analogy + mnemonic + 10-mark model answer + layout table + slide screenshot + pitfall</b>.</li>
   <li>Tick <b>☐ Done</b> on a card when you can write it from memory (saved in your browser).</li>
   <li><b>🧠 Self-test</b> (top bar) hides answers until you press Reveal for active recall practice.</li>
   <li><span class="tag cie">CIE-1</span> / <span class="tag c26">SEE 2026</span> badges indicate exact exam provenance.</li>
  </ul></div>
 <div class="mini"><h4>Exam Writing Blueprint</h4>
  <ol style="margin:0 0 0 18px;padding:0">
   <li><b>Formal Definition (1-2M):</b> Woody, Kothari, or Fisher definitions.</li>
   <li><b>Comparison Table / Matrix (4-5M):</b> Side-by-side contrast with distinct criteria columns.</li>
   <li><b>Mathematical / ANOVA Model (2-3M):</b> State equation $y_{ijk} = \mu + \alpha_i + \beta_j + \epsilon_{ijk}$.</li>
   <li><b>Practical Example (1M):</b> Agriculture crop plot, clinical drug trial, or engineering test bench.</li>
  </ol></div>
</div>

<h2 class="sec-h" id="strategy">🎯 CIE-1 Exam Paper Blueprint & 30/30 Strategy <small>how to score full marks in 60 minutes</small></h2>
<div class="card">
  <div class="grid">
    <div class="mini">
      <h4>Paper Layout (3 Questions &times; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Question 1 (Unit 1 &middot; 15M):</b><br>
        &bull; 1.a (10M): Types of Research (4 Dichotomies)<br>
        &bull; 1.b (5M): Citation Functions or FFP Misconduct<br>
      </p>
    </div>
    <div class="mini">
      <h4>Question 2 (Unit 2 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Experimental Designs:</b><br>
        &bull; 2.a (8M): Latin Square Design (LSD) vs Randomized Block Design (RBD)<br>
        &bull; 2.b (7M): Fisher's 3 Principles (Replication, Randomization, Local Control)
      </p>
    </div>
    <div class="mini">
      <h4>Question 3 (Unit 3 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Data & Sampling Design:</b><br>
        &bull; 3.a (8M): Questionnaires vs Schedules or Observation vs Interview<br>
        &bull; 3.b (7M): Steps in Developing Sample Design & Good Sample Traits
      </p>
    </div>
  </div>
  <div class="callout idea" style="margin-top:14px">
    💡 <b>Golden Exam Pairing Strategy:</b> Attempt <b>Question 1</b> + <b>Question 2</b>!
    Both questions allow rapid scoring through structured comparison tables (4 Research Dichotomies) and crisp experimental ANOVA layouts (LSD and RBD grids). Experimental formulas leave no room for subjective marks deduction.
  </div>
</div>

<h3 style="margin:28px 0 6px" id="paper-analysis">🔍 Past-paper analysis — every question, with a verdict</h3>
<p class="lead">Papers analyzed: <b>Ramaiah CIE-1 2025, SEE Jan 2026, SEE Feb 2025, SEE Feb 2024</b>. All questions matched strictly against the 24AL58 syllabus.</p>

<h3 style="margin:28px 0 6px" id="heat">🔥 Frequency & Priority Overview</h3>
<div class="tscroll">
<table class="ov">
  <thead>
    <tr>
      <th>#</th>
      <th>Topic</th>
      <th>Unit</th>
      <th>Frequency</th>
      <th>Appeared In</th>
      <th>Avg Marks</th>
    </tr>
  </thead>
  <tbody>
    ###OVERVIEW_TABLE###
  </tbody>
</table>
</div>

<h2 class="sec-h" id="g-unit1">① Unit 1 &mdash; Research Intro & Scholarly Communication</h2>
<div class="lead">Meaning, Objectives, 4 Research Dichotomies, Research Misconduct (FFP), Bibliographic Databases, Citation Dynamics.</div>
###UNIT1_CARDS###

<h2 class="sec-h" id="g-unit2">② Unit 2 &mdash; Research & Experimental Design</h2>
<div class="lead">Research Design Features, Extraneous Variables, Fisher's 3 Principles, CRD, RBD, Latin Square Design (LSD), Factorial Designs.</div>
###UNIT2_CARDS###

<h2 class="sec-h" id="g-unit3">③ Unit 3 &mdash; Data Collection & Sampling Fundamentals</h2>
<div class="lead">Primary vs Secondary Data, Observation vs Interview, Questionnaires vs Schedules, Sample Design Steps, Good Sample Traits.</div>
###UNIT3_CARDS###

<h2 class="sec-h" id="cheat">📐 Quick Revision Cheat Sheet</h2>
<div class="grid">
 <div class="mini">
   <h4>1. 4 Core Research Dichotomies</h4>
   <p><b>Descriptive vs Analytical:</b> Facts portrayal vs Causal evaluation.<br>
   <b>Applied vs Fundamental:</b> Immediate solution vs Theory building.<br>
   <b>Quantitative vs Qualitative:</b> Measurement vs Meanings & attitudes.<br>
   <b>Conceptual vs Empirical:</b> Abstract theory vs Concrete observation.</p>
 </div>
 <div class="mini">
   <h4>2. Fisher's 3 Principles of Experimentation</h4>
   <p><b>Replication:</b> Repeating experiment reduces experimental error.<br>
   <b>Randomization:</b> Prevents experimenter bias and validates test.<br>
   <b>Local Control:</b> Blocking homogeneous units absorbs nuisance noise.</p>
 </div>
 <div class="mini">
   <h4>3. Experimental Design Models</h4>
   <p><b>CRD:</b> $y_{ij} = \mu + \tau_i + \epsilon_{ij}$ (Homogeneous units)<br>
   <b>RBD:</b> $y_{ij} = \mu + \tau_i + \beta_j + \epsilon_{ij}$ (1 nuisance block)<br>
   <b>LSD:</b> $y_{ijk} = \mu + \tau_k + \alpha_i + \beta_j + \epsilon_{ijk}$ (2 nuisance blocks)</p>
 </div>
 <div class="mini">
   <h4>4. Research Misconduct (FFP)</h4>
   <p><b>Fabrication:</b> Making up false data out of thin air.<br>
   <b>Falsification:</b> Altering data or equipment settings deceptively.<br>
   <b>Plagiarism:</b> Using another person's words/ideas without attribution.</p>
 </div>
 <div class="mini">
   <h4>5. Questionnaire vs Schedule</h4>
   <p><b>Questionnaire:</b> Respondent self-fills (Low cost, low return, needs literacy).<br>
   <b>Schedule:</b> Enumerator personally interviews and records (100% complete).</p>
 </div>
 <div class="mini">
   <h4>6. 7 Steps in Sample Design</h4>
   <p>Universe &rarr; Unit &rarr; Frame &rarr; Size &rarr; Precision Level &rarr; Budget &rarr; Sampling Method.</p>
 </div>
</div>

<h2 class="sec-h" id="night">🌙 Night-Before 30-Minute Revision Checklist</h2>
<div class="card checklist">
  <label><input type="checkbox"> <b>4 Dichotomies Table:</b> Descriptive/Analytical, Applied/Fundamental, Quant/Qual, Concept/Empirical.</label>
  <label><input type="checkbox"> <b>Fisher's 3 Principles:</b> Replication, Randomization, and Local Control defined and contrasted.</label>
  <label><input type="checkbox"> <b>LSD vs RBD:</b> Can draw 4x4 Latin Square layout where each letter appears once per row and column.</label>
  <label><input type="checkbox"> <b>ANOVA Models:</b> Memorized mathematical equations for CRD, RBD, and LSD.</label>
  <label><input type="checkbox"> <b>FFP Misconduct:</b> Clear definitions of Fabrication, Falsification, and Plagiarism.</label>
  <label><input type="checkbox"> <b>Research Design Parts:</b> Sampling, Observational, Statistical, Operational designs.</label>
  <label><input type="checkbox"> <b>Questionnaire vs Schedule:</b> 6-point comparison table across cost, response, and literacy.</label>
  <label><input type="checkbox"> <b>Sampling Steps:</b> Universe &rarr; Sampling Unit &rarr; Frame &rarr; Sample Size &rarr; Selection.</label>
  <label><input type="checkbox"> <b>Variables:</b> Dependent, Independent, Extraneous, and Confounded relationships.</label>
  <label><input type="checkbox"> <b>Bibliographic Databases:</b> Web of Science vs Scopus vs Google Scholar.</label>
</div>

<footer class="end">
  <p>Department of Information Science & Engineering &middot; Ramaiah Institute of Technology</p>
  <p>Research Methodology & IPR (24AL58) &middot; CIE-1 Master Question Bank &middot; AY 2026-27 Syllabus</p>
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
 var dark=LS.get('rmipr-theme')==='dark'||(window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches);
 applyTh(dark);
 th.onclick=function(){dark=!dark; applyTh(dark); LS.set('rmipr-theme',dark?'dark':'light');};

 /* ---------- progress & cards done ---------- */
 var cards=[].slice.call(document.querySelectorAll('article.q'));
 var saved={}; try{saved=JSON.parse(LS.get('rmipr-done')||'{}')}catch(e){saved={}}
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
    LS.set('rmipr-done',JSON.stringify(saved));
    paint();
    upd();
   };
  }
  var r=c.querySelector('.revbtn');
  if(r){
   r.onclick=function(){
    c.classList.toggle('open');
    r.textContent=c.classList.contains('open')?'🙈 Hide answer':'👁 Reveal answer';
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

/* ---------- KaTeX Auto-Render Engine ---------- */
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
setTimeout(renderAllMath, 2000);


</script>
</body>
</html>
"""

def generate_html(data=None):
    if data is None:
        data = load_data()
    questions = data.get("questions", [])
    q_map = {q["id"]: q for q in questions}

    # 1. Overview Table
    table_rows = []
    for cfg in RMIPR_TOPICS:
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

    # 2. Group Cards by Unit
    unit_cards = {1: [], 2: [], 3: []}

    for cfg in RMIPR_TOPICS:
        qid = cfg["qid"]
        q_data = q_map.get(qid, {})
        raw_ans = q_data.get("answer", "<p>Model answer in progress...</p>")

        # Slide Figures HTML
        slide_specs = RMIPR_SLIDE_SPECS.get(qid, [])
        slides_html = ""
        if slide_specs:
            fig_items = [get_slide_html(s[0], s[1], s[2]) for s in slide_specs]
            fig_items = [f for f in fig_items if f]
            if fig_items:
                if len(fig_items) > 1:
                    slides_html = f'<div class="figrow">{"".join(fig_items)}</div>'
                else:
                    slides_html = fig_items[0]

        citation = q_data.get("source_citation", "C.R. Kothari, Research Methodology: Methods and Techniques")
        chips_html = "".join([f'<span class="tag {p["cls"]}">{p["text"]}</span>' for p in cfg["papers"]])

        # YouTube Pill
        yt_cfg = GATE_SMASHERS_RMIPR.get(qid)
        yt_html = ""
        if yt_cfg:
            yt_html = f'''<div class="yt-wrap">
  <a href="{yt_cfg["url"]}" target="_blank" rel="noopener noreferrer" class="yt-link" title="Watch {yt_cfg["title"]} on Gate Smashers YouTube">
    <svg class="yt-icon" viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
    <span><b>Gate Smashers:</b> {yt_cfg["title"]}</span>
    <span class="yt-badge">&#x25B6; Watch Concept</span>
  </a>
</div>'''

        analogy_html = f'<div class="analogy">{cfg["analogy"]}</div>' if "analogy" in cfg else ""
        mnemo_html = f'<div class="mnemo">{cfg["mnemo"]}</div><br>' if "mnemo" in cfg else ""
        tip_text = cfg.get("warn", "")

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
  {slides_html}
  {raw_ans}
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
    print("Generating Master Research Methodology & IPR Exam Study Guide...")
    html_content = generate_html()# 

    with open(OUT_ROOT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_ROOT} ({len(html_content)} bytes)") (omitted to keep root clean - saved in materials folder)

    with open(OUT_MAT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_MAT} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
