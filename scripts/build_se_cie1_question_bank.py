#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
build_se_cie1_question_bank.py
Builds SE_CIE1_Question_Bank.html modeled directly on CN_CIE1_Question_Bank (1).html.
Generates:
1. C:\Dev\SEM5_NOTES-main\SE_CIE1_Question_Bank.html
2. C:\Dev\SEM5_NOTES-main\SE_Materials\SE_CIE1_Question_Bank.html
"""

import os
import sys
import json
import base64
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SE_JSON = os.path.join(ROOT, "data", "pyq", "se.json")
OUT_ROOT = os.path.join(ROOT, "SE_CIE1_Question_Bank.html")
OUT_MAT = os.path.join(ROOT, "SE_Materials", "SE_CIE1_Question_Bank.html")

def load_data():
    with open(SE_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

# Priority and ranking metadata for SE questions
SE_TOPICS = [
    {
        "id": "rup",
        "qid": "se-q03",
        "rank": 1,
        "title": "Rational Unified Process (RUP) — Inception, Elaboration, Construction, Transition &amp; Core Workflows",
        "short_title": "Rational Unified Process (RUP)",
        "unit": "Unit 1 &middot; Software Processes",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.a (6M)", "text": "CIE-1 &middot; Q3a &middot; 6M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q2.a (8M)", "text": "SEE 2026 &middot; Q2a &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q2.a (6M)", "text": "SEE 2025 &middot; Q2a &middot; 6M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.b (6M)", "text": "SEE 2024 &middot; Q2b &middot; 6M"}
        ],
        "variants": "Describe and elaborate the four distinct phases of the Rational Unified Process (RUP) with a neat diagram &middot; Explain dynamic perspectives and static workflows in RUP.",
        "warn": "Draw the 2D matrix: Horizontal dynamic axis = 4 Phases (Inception, Elaboration, Construction, Transition). Vertical static axis = Core Workflows (Requirements, Analysis & Design, Implementation, Testing, Deployment).",
        "analogy": "🗣️ <b>Architectural Construction:</b> Inception is blue-printing and budget estimation; Elaboration is testing soil and foundation; Construction is laying bricks and plumbing; Transition is handing keys to the resident.",
        "mnemo": "I-E-C-T: Inception (Scope) → Elaboration (Architecture & Risk) → Construction (Build) → Transition (Deployment)"
    },
    {
        "id": "fnfr",
        "qid": "se-q09",
        "rank": 2,
        "title": "Functional vs Non-Functional Requirements — Product, Organizational &amp; External Requirements with Metrics",
        "short_title": "Functional vs Non-Functional Requirements",
        "unit": "Unit 2 &middot; Requirements Engineering",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.b (7M)", "text": "CIE-1 &middot; Q1b &middot; 7M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q3.a (6M)", "text": "SEE 2026 &middot; Q3a &middot; 6M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q3.b (6M)", "text": "SEE 2025 &middot; Q3b &middot; 6M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q3.a (6M)", "text": "SEE 2024 &middot; Q3a &middot; 6M"}
        ],
        "variants": "Differentiate between Functional and Non-Functional Requirements with examples &middot; Explain classification of NFRs into Product, Organizational, and External &middot; Give quantifiable metrics.",
        "warn": "Never write vague NFRs like 'system must be fast'. Evaluators demand quantifiable metrics (e.g. 'search results must return in < 2.0s under 10,000 concurrent users').",
        "analogy": "🗣️ <b>Automobile Analogy:</b> Functional Requirement = The car must accelerate, steer, and brake. Non-Functional Requirement = The car must achieve 25 km/l (efficiency), survive a 50 km/h crash test (safety/reliability), and emit < 90g CO2/km (compliance/external).",
        "mnemo": "Functional = WHAT the system does · Non-Functional = HOW WELL the system performs (Product, Organizational, External)"
    },
    {
        "id": "val",
        "qid": "se-q12",
        "rank": 3,
        "title": "Requirements Validation Process — Validity, Consistency, Completeness, Realism &amp; Verifiability Checks",
        "short_title": "Requirements Validation (5 Checks)",
        "unit": "Unit 2 &middot; Requirements Engineering",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.c (4M)", "text": "CIE-1 &middot; Q3c &middot; 4M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q3.c (7M)", "text": "SEE 2025 &middot; Q3c &middot; 7M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q3.c (6M)", "text": "SEE 2024 &middot; Q3c &middot; 6M"},
            {"cls": "c26", "title": "SEE Jan 2023 Q4.b (5M)", "text": "SEE 2023 &middot; Q4b &middot; 5M"}
        ],
        "variants": "Explain the Requirements Validation process &middot; What are the five checks carried out during validation? &middot; Discuss requirements reviews, prototyping, and test-case generation.",
        "warn": "State all 5 checks by name: (1) Validity, (2) Consistency, (3) Completeness, (4) Realism, (5) Verifiability. Distinguish validation ('building the right system') from verification ('building the system right').",
        "analogy": "🗣️ <b>Prescription Check:</b> Validation is ensuring the doctor prescribed the right medicine for the patient's actual disease, not just checking if the handwriting is legible.",
        "mnemo": "V-C-C-R-V: Validity (real need), Consistency (no contradictions), Completeness (no omissions), Realism (budget/tech fit), Verifiability (testable)"
    },
    {
        "id": "waterfall",
        "qid": "se-q02",
        "rank": 4,
        "title": "Waterfall Process Model — Sequential Phases, Inflexibility, Cascade Feedback &amp; When to Use",
        "short_title": "Waterfall Process Model",
        "unit": "Unit 1 &middot; Software Processes",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.a (8M)", "text": "CIE-1 &middot; Q2a &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.a (8M)", "text": "SEE 2026 &middot; Q1a &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q1.a (8M)", "text": "SEE 2025 &middot; Q1a &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q1.c (8M)", "text": "SEE 2024 &middot; Q1c &middot; 8M"}
        ],
        "variants": "With a neat diagram explain the Waterfall process model &middot; Identify its advantages and limitations &middot; In what situations is Waterfall appropriate?",
        "warn": "Draw the 5 classical cascade steps: Requirements → Design → Implementation → Testing → Maintenance. Emphasize that Waterfall is only suitable when requirements are well understood and stable.",
        "analogy": "🗣️ <b>Pouring Concrete:</b> Once the concrete flows downstream and hardens, you cannot change the blueprint without tearing the entire structure down at immense cost.",
        "mnemo": "Cascade 5: Requirements Analysis → System Design → Implementation & Unit Test → Integration & System Test → Operation & Maintenance"
    },
    {
        "id": "agile",
        "qid": "se-q04",
        "rank": 5,
        "title": "Plan-Driven vs Agile Processes — Agile Manifesto Principles &amp; Hybrid Development Tradeoffs",
        "short_title": "Plan-Driven vs Agile Processes",
        "unit": "Unit 1 &middot; Agile Development",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.b (6M)", "text": "SEE 2026 &middot; Q2b &middot; 6M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q1.b (7M)", "text": "SEE 2025 &middot; Q1b &middot; 7M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.a (8M)", "text": "SEE 2024 &middot; Q2a &middot; 8M"}
        ],
        "variants": "Compare and contrast plan-driven and agile processes with a suitable use case &middot; Explain the 4 values of the Agile Manifesto &middot; How can they be balanced?",
        "warn": "Quote the Agile Manifesto 4 value statements: (1) Individuals and interactions over processes and tools, (2) Working software over comprehensive documentation, (3) Customer collaboration over contract negotiation, (4) Responding to change over following a plan.",
        "analogy": "🗣️ <b>Ocean Liner vs Speedboat:</b> A plan-driven project is a cruise ship requiring a plotted nautical route months in advance; Agile is a agile speedboat that steers around unexpected icebergs in real-time.",
        "mnemo": "Agile Core: Working Software + Customer Collaboration + Fast Sprints + Change Friendly (vs Heavy Upfront Plan)"
    },
    {
        "id": "elicit",
        "qid": "se-q10",
        "rank": 6,
        "title": "Requirements Elicitation Challenges &amp; Mitigation — Scope, Understanding, Volatility &amp; Stakeholder Conflicts",
        "short_title": "Requirements Elicitation Challenges",
        "unit": "Unit 2 &middot; Requirements Engineering",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.b (7M)", "text": "CIE-1 &middot; Q2b &middot; 7M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q3.c (6M)", "text": "SEE 2026 &middot; Q3c &middot; 6M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q4.b (6M)", "text": "SEE 2024 &middot; Q4b &middot; 6M"}
        ],
        "variants": "What are the common challenges faced during requirements elicitation and how can a software engineer mitigate them? &middot; Explain why users cannot articulate what they want.",
        "warn": "List the three universal problems identified by Christel & Kang: (1) Problems of Scope (ill-defined boundaries), (2) Problems of Understanding (tacit knowledge and jargon), (3) Problems of Volatility (changing business needs).",
        "analogy": "🗣️ <b>Doctor-Patient Interview:</b> The patient says 'my stomach hurts' (symptom); the doctor must ask probing diagnostic questions and run tests to find the actual underlying ailment rather than taking the patient's self-diagnosis.",
        "mnemo": "Three Elicitation Pitfalls: Scope Creep + Domain Jargon / Tacit Knowledge + Shifting Business Priorities"
    },
    {
        "id": "ieee830",
        "qid": "se-q15",
        "rank": 7,
        "title": "IEEE 830 SRS Document Structure &amp; Characteristics of a Good Specification",
        "short_title": "IEEE 830 SRS Document Structure",
        "unit": "Unit 2 &middot; Requirements Engineering",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q3.b (8M)", "text": "SEE 2026 &middot; Q3b &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q4.c (7M)", "text": "SEE 2025 &middot; Q4c &middot; 7M"},
            {"cls": "c26", "title": "SEE Jan 2023 Q4.a (10M)", "text": "SEE 2023 &middot; Q4a &middot; 10M"}
        ],
        "variants": "Explain the structure of an SRS document according to IEEE 830 standard &middot; What are the desirable characteristics of an SRS? &middot; Why is ambiguity dangerous?",
        "warn": "Memorize the 3-section outline of IEEE 830: 1. Introduction (Purpose, Scope, Definitions), 2. Overall Description (Product perspective, Functions, Constraints), 3. Specific Requirements (Functional, Non-functional, Interfaces).",
        "analogy": "🗣️ <b>Legal Contract:</b> The SRS is the signed contract between client and builder. If the clause says 'room should be warm', dispute is guaranteed. If it says 'temperature 22°C ± 1°C', both parties are protected.",
        "mnemo": "IEEE 830 Trio: 1. Introduction → 2. Overall Description → 3. Specific Requirements (Testable, Unambiguous, Traceable)"
    },
    {
        "id": "def",
        "qid": "se-q01",
        "rank": 8,
        "title": "Professional Software Development — Definition, Essential Attributes (Maintainability, Dependability, Efficiency, Acceptability)",
        "short_title": "Software Engineering & Essential Attributes",
        "unit": "Unit 1 &middot; Introduction",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.a (8M)", "text": "CIE-1 &middot; Q1a &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.b (6M)", "text": "SEE 2026 &middot; Q1b &middot; 6M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025(O) Q1.a (10M)", "text": "SEE 2025 &middot; Q1a &middot; 10M"}
        ],
        "variants": "Define Software Engineering. How is it more than 'just programming'? &middot; Explain the four essential attributes of good software &middot; Client with vague requirements case study.",
        "warn": "State Somerville's 4 essential attributes of good software: (1) Maintainability, (2) Dependability and Security, (3) Efficiency, (4) Acceptability. Software costs often dominate hardware costs by 3:1.",
        "analogy": "🗣️ <b>Treehouse vs Skyscraper:</b> A hobbyist builds a treehouse with hammer and nails (programming). A civil engineering firm constructs a 50-story skyscraper with blueprints, permits, safety factors, and lifecycle maintenance (Software Engineering).",
        "mnemo": "M-D-E-A Attributes: Maintainable (clean code) + Dependable (secure & reliable) + Efficient (low resource) + Acceptable (user friendly)"
    },
    {
        "id": "xp",
        "qid": "se-q05",
        "rank": 9,
        "title": "Extreme Programming (XP) — Pair Programming, Test-Driven Development (TDD), Refactoring &amp; Iteration Cycle",
        "short_title": "Extreme Programming (XP)",
        "unit": "Unit 1 &middot; Agile Development",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.c (6M)", "text": "SEE 2026 &middot; Q2c &middot; 6M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q2.c (6M)", "text": "SEE 2025 &middot; Q2c &middot; 6M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.c (6M)", "text": "SEE 2024 &middot; Q2c &middot; 6M"}
        ],
        "variants": "What is the need for Extreme Programming (XP)? &middot; Draw and describe the XP release/iteration cycle &middot; Highlight key practices: Pair Programming, TDD, Continuous Integration.",
        "warn": "In Test-Driven Development (TDD), tests are written BEFORE the code is written! Tests are automated and run on every commit.",
        "analogy": "🗣️ <b>Rally Car Driving:</b> Pair programming is a driver (coder) and navigator (reviewer) sitting side by side in the rally car watching the terrain ahead together.",
        "mnemo": "XP Pillars: Test-Driven Dev (Write test first) + Pair Programming + Continuous Integration + Refactoring"
    },
    {
        "id": "ethics",
        "qid": "se-q06",
        "rank": 10,
        "title": "Software Engineering Ethics — ACM/IEEE Code of Ethics 8 Principles &amp; Professional Responsibilities",
        "short_title": "Code of Ethics (ACM/IEEE 8 Principles)",
        "unit": "Unit 1 &middot; Professionalism & Ethics",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q1.c (6M)", "text": "SEE 2026 &middot; Q1c &middot; 6M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q1.c (5M)", "text": "SEE 2025 &middot; Q1c &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan 2023 Q1 (5M)", "text": "SEE 2023 &middot; Q1 &middot; 5M"}
        ],
        "variants": "List out the different ethical responsibilities of the software engineering profession &middot; State the eight principles of the ACM/IEEE Code of Ethics.",
        "warn": "List all 8 Principles in order: 1. PUBLIC, 2. CLIENT AND EMPLOYER, 3. PRODUCT, 4. JUDGMENT, 5. MANAGEMENT, 6. PROFESSION, 7. COLLEAGUES, 8. SELF.",
        "analogy": "🗣️ <b>Hippocratic Oath:</b> Just as medical doctors swear to 'first, do no harm', software engineers must never write malware, compromise safety-critical code, or leak patient confidentiality.",
        "mnemo": "P-C-P-J-M-P-C-S: Public interest first! Client & Employer, Product quality, Judgment independence, Management fairness, Profession integrity, Colleagues respect, Self learning"
    },
    {
        "id": "usecase",
        "qid": "se-q11",
        "rank": 11,
        "title": "Use Case Modeling &amp; Interaction Models — Actors, System Boundary, <<include>> vs <<extend>> in Library/Mentcare",
        "short_title": "Use Case Diagrams & Modeling",
        "unit": "Unit 2 &middot; System Modeling",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.b (5M)", "text": "CIE-1 &middot; Q3b &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q5.a (8M)", "text": "SEE 2026 &middot; Q5a &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q5.b (10M)", "text": "SEE 2024 &middot; Q5b &middot; 10M"}
        ],
        "variants": "Create a Use Case Diagram for a Library Management System or Mental Healthcare System &middot; Differentiate between <<include>> and <<extend>> relationships with diagrams.",
        "warn": "<<include>> is mandatory (base use case cannot complete without it, e.g. Checkout includes Scan Item). <<extend>> is optional under specific conditional triggers (e.g. Checkout extended by Calculate Fine).",
        "analogy": "🗣️ <b>Menu Ordering:</b> Ordering a burger <<includes>> preparing the patty (mandatory); ordering a burger <<extends>> adding extra cheese upon customer request (optional extension).",
        "mnemo": "Actors (Stick Figures) + System Boundary (Box) + Use Cases (Ovals) + <<include>> (Mandatory) vs <<extend>> (Optional hook)"
    },
    {
        "id": "reprocess",
        "qid": "se-q16",
        "rank": 12,
        "title": "Requirements Engineering Process — Spiral Model of Feasibility, Elicitation, Specification &amp; Validation",
        "short_title": "Requirements Engineering Process Spiral",
        "unit": "Unit 2 &middot; Requirements Engineering",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q4.a (10M)", "text": "SEE 2026 &middot; Q4a &middot; 10M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q4.a (6M)", "text": "SEE 2024 &middot; Q4a &middot; 6M"}
        ],
        "variants": "With a neat diagram explain the overall Requirements Engineering (RE) process and its primary activities &middot; Explain why RE is an iterative spiral rather than a linear sequence.",
        "warn": "Draw the 4 spiraling stages: Feasibility Study → Requirements Elicitation & Analysis → Requirements Specification → Requirements Validation. Each round yields an updated SRS document.",
        "analogy": "🗣️ <b>Polishing a Gemstone:</b> Each rotation of the polishing wheel reveals internal fractures (ambiguities), progressively smoothing the gem until it reflects light without distortion (validated SRS).",
        "mnemo": "F-E-S-V Loop: Feasibility (Is it viable?) → Elicitation (Discover) → Specification (Document) → Validation (Verify)"
    },
    {
        "id": "spiral",
        "qid": "se-q07",
        "rank": 13,
        "title": "Boehm's Spiral Model — 4 Quadrants (Objectives, Risk Assessment, Development, Planning) &amp; Risk-Driven Cycles",
        "short_title": "Boehm's Spiral Model",
        "unit": "Unit 1 &middot; Software Processes",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q1.a (8M)", "text": "SEE 2026 &middot; Q1a &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan 2023 Q1 (8M)", "text": "SEE 2023 &middot; Q1 &middot; 8M"}
        ],
        "variants": "With a neat diagram explain Boehm's Spiral Model &middot; Discuss its risk-driven nature, four quadrants, and advantages over Waterfall.",
        "warn": "Draw all 4 quadrants clearly: Q1: Determine objectives & constraints, Q2: Evaluate alternatives & identify/resolve RISKS (prototyping), Q3: Develop & verify next-level product, Q4: Plan next phase.",
        "analogy": "🗣️ <b>Mountaineering Ascent:</b> You don't sprint to Everest's summit in one day; you hike to Base Camp 1, assess storm risks (Q2), verify supplies, and only then plan the push to Base Camp 2.",
        "mnemo": "Quadrant 1: Goals → Quadrant 2: Risk Resolution (Crucial!) → Quadrant 3: Build & Test → Quadrant 4: Review & Plan Next Loop"
    },
    {
        "id": "ethno",
        "qid": "se-q13",
        "rank": 14,
        "title": "Ethnography &amp; Prototyping in Requirements Discovery — Social Context, Tacit Knowledge &amp; Workflow Observation",
        "short_title": "Ethnography & Prototyping",
        "unit": "Unit 2 &middot; Requirements Engineering",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q3.a (7M)", "text": "SEE 2025 &middot; Q3a &middot; 7M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q4.c (8M)", "text": "SEE 2024 &middot; Q4c &middot; 8M"}
        ],
        "variants": "What is Ethnography? Illustrate with a diagram how combining Ethnography and Prototyping helps discover requirements &middot; What is tacit knowledge?",
        "warn": "Ethnography discovers TACIT requirements (how people actually work in practice), whereas traditional interviews only discover what people THINK they do or what management tells them.",
        "analogy": "🗣️ <b>Undercover Anthropologist:</b> An ethnographer embeds with air traffic controllers in the tower observing their hand signals and paper strips rather than asking them to fill out a questionnaire.",
        "mnemo": "Ethnography = Observation of real work in context · Prototyping = Interactive mockups · Combined = Discovers invisible tacit rules"
    },
    {
        "id": "natlang",
        "qid": "se-q14",
        "rank": 15,
        "title": "Natural Language Requirements &amp; Structured Specification Forms — Ambiguity, Overflexibility &amp; Tabular Blueprints",
        "short_title": "Natural Language vs Structured Specs",
        "unit": "Unit 2 &middot; Requirements Engineering",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "c25", "title": "SEE Feb/Mar 2025 Q4.a (7M)", "text": "SEE 2025 &middot; Q4a &middot; 7M"},
            {"cls": "c25", "title": "SEE Feb/Mar 2025(O) Q3.b (6M)", "text": "SEE 2025 &middot; Q3b &middot; 6M"}
        ],
        "variants": "What are the problems with using Natural Language for requirements? &middot; Explain how Structured Natural Language templates resolve ambiguity with insulin pump example.",
        "warn": "Highlight the 3 fatal flaws of pure natural language: (1) Lack of clarity (ambiguous pronouns/words), (2) Requirements confusion (mixing functional with non-functional), (3) Requirements amalgamation.",
        "analogy": "🗣️ <b>Cooking Recipe vs Chef's Babble:</b> A structured specification is an ingredient list with exact grams and oven temperatures (350°F for 20m), not 'bake until it feels nice'.",
        "mnemo": "Structured Spec Form: Function Description → Inputs & Source → Outputs & Destination → Preconditions → Postconditions → Side Effects"
    },
    {
        "id": "statemachine",
        "qid": "se-q20",
        "rank": 16,
        "title": "Behavioral Models: Activity vs State Machine Diagrams — Event-Driven State Transitions &amp; Stimulus Responses",
        "short_title": "Activity vs State Machine Diagrams",
        "unit": "Unit 2 &middot; System Modeling",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "Sommerville 10e Standard Question", "text": "CIE-1 Core Focus &middot; 6M"},
            {"cls": "c26", "title": "SEE 2023 Q5.b (12M)", "text": "SEE 2023 &middot; Q5b &middot; 12M"}
        ],
        "variants": "Differentiate between Data-Driven (Activity) models and Event-Driven (State Machine) models &middot; Provide State Machine diagram for Microwave Oven or MHC-PMS patient session.",
        "warn": "State machine transitions are labeled: Event [Guard Condition] / Action. States are rounded rectangles with names; initial state is a filled circle; final state is a bullseye.",
        "analogy": "🗣️ <b>Turnstile / Traffic Light:</b> A turnstile is in LOCKED state; event 'Coin Inserted' triggers transition to UNLOCKED state; event 'Push' transitions back to LOCKED state.",
        "mnemo": "Activity = Flow of data/control across steps · State Machine = Object lifetime states reacting to external stimulus events"
    },
    {
        "id": "insulin",
        "qid": "se-q08",
        "rank": 17,
        "title": "Safety-Critical Embedded Systems: Insulin Pump Case Study — Fail-Safe Architecture &amp; Activity Model",
        "short_title": "Insulin Pump Safety-Critical System",
        "unit": "Unit 1 &middot; Landmark Case Studies",
        "unit_short": "Unit 1",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c24", "title": "SEE Feb 2024 Q1.a (6M)", "text": "SEE 2024 &middot; Q1a &middot; 6M"}
        ],
        "variants": "With a neat diagram explain the activity model of the Insulin Pump control system &middot; Why is this considered a safety-critical system?",
        "warn": "In safety-critical systems, system failure can lead to death or physical injury. An overdose of insulin causes hypoglycemic coma and death; underdose causes ketoacidosis. Dual redundancy is essential.",
        "analogy": "🗣️ <b>Autopilot Landing:</b> The flight computer must calculate altitude and thrust continuously. If an error occurs, it must fail into a predictable, safe fallback state immediately.",
        "mnemo": "Insulin Pump Loop: Read Sensor → Calculate Dose → Check Safe Limits → Inject Insulin → Log Dose → Wait Interval"
    },
    {
        "id": "traffic",
        "qid": "se-q17",
        "rank": 18,
        "title": "Automated Traffic Signal Control System — Functional &amp; Non-Functional Requirements Specification",
        "short_title": "Traffic Signal Requirements Specification",
        "unit": "Unit 2 &middot; Requirements Engineering",
        "unit_short": "Unit 2",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q4.b (10M)", "text": "SEE 2026 &middot; Q4b &middot; 10M"}
        ],
        "variants": "Consider an Automated Traffic Signal System. Write comprehensive functional and non-functional requirements for this system with fail-safe modes.",
        "warn": "Always include safety fail-safe requirements: If sensor failure or power fluctuation occurs, the controller MUST default to flashing yellow/red in all directions rather than simultaneous green.",
        "analogy": "🗣️ <b>Air Traffic Control:</b> Traffic lights are physical arbiters of conflicting shared resources. When two green lights conflict, lives are lost.",
        "mnemo": "Functional: Vehicle Detection, Dynamic Phase Timing, Emergency Vehicle Priority · NFRs: 99.999% Reliability, 50ms Latency, Hardware Fail-Safe"
    },
    {
        "id": "changemgmt",
        "qid": "se-q18",
        "rank": 19,
        "title": "Requirements Change Management Process &amp; Requirements Traceability Matrix (RTM)",
        "short_title": "Requirements Change Management",
        "unit": "Unit 2 &middot; Requirements Management",
        "unit_short": "Unit 2",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c25", "title": "SEE Feb/Mar 2025(O) Q4.c (6M)", "text": "SEE 2025 &middot; Q4c &middot; 6M"}
        ],
        "variants": "With a diagram explain the principal stages of a Change Management process in Requirements Management &middot; Why is an RTM necessary?",
        "warn": "Change management has 3 stages: (1) Problem analysis and change specification, (2) Change assessment and costing, (3) Change implementation. Never implement change without formal sign-off.",
        "analogy": "🗣️ <b>Architectural Change Order:</b> If the homeowner wants an extra bedroom after construction starts, the builder issues a formal Change Order calculating cost and delay before laying new bricks.",
        "mnemo": "Change Process: Identify Need → Assess Impact & Cost → Approve/Reject → Implement & Update Traceability Matrix (RTM)"
    },
    {
        "id": "sequence",
        "qid": "se-q19",
        "rank": 20,
        "title": "Interaction Models: Sequence Diagrams — Lifelines, Synchronous Messages, Return Values &amp; Activation Boxes",
        "short_title": "UML Sequence Diagrams",
        "unit": "Unit 2 &middot; System Modeling",
        "unit_short": "Unit 2",
        "tier": "med",
        "times": "1&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q5.a (8M)", "text": "SEE 2026 &middot; Q5a &middot; 8M"}
        ],
        "variants": "What is an Interaction Model? Explain how Sequence Diagrams model dynamic interactions with lifelines, messages, and activation bars &middot; Draw Mentcare patient view trace.",
        "warn": "Lifelines are vertical dashed lines; Activation bars are vertical thin rectangles showing active execution; Solid arrow with filled arrowhead is synchronous call; Dashed arrow is return message.",
        "analogy": "🗣️ <b>Musical Score:</b> Each instrument has its own staff line (lifeline); notes played at the exact same vertical time column describe coordinated interaction.",
        "mnemo": "Sequence Notation: Lifeline (Dashed line) + Activation Box (Active execution) + Synchronous Call (Solid arrow) + Return (Dashed arrow)"
    }
]

# Verified Faculty PPT Slide Images
SE_SLIDE_SPECS = {
    "se-q01": [
        ("notes/se/recent-notes/unit-1-1.pdf", 6, "Unit 1 PPT &middot; slide 6 &mdash; Essential Attributes of Good Software")
    ],
    "se-q02": [
        ("notes/se/recent-notes/unit-1-2.pdf", 6, "Unit 1 PPT &middot; slide 6 &mdash; The Waterfall Process Model Cascade")
    ],
    "se-q03": [
        ("notes/se/recent-notes/unit-1-2.pdf", 41, "Unit 1 PPT &middot; slide 41 &mdash; Rational Unified Process (RUP) Phases and Workflows")
    ],
    "se-q04": [
        ("notes/se/recent-notes/unit-1-3.pdf", 7, "Unit 1 PPT &middot; slide 7 &mdash; Plan-Driven and Agile Development Balance")
    ],
    "se-q05": [
        ("notes/se/recent-notes/unit-1-3.pdf", 18, "Unit 1 PPT &middot; slide 18 &mdash; The Extreme Programming Release/Iteration Cycle")
    ],
    "se-q07": [
        ("notes/se/recent-notes/unit-1-2.pdf", 49, "Unit 1 PPT &middot; slide 49 &mdash; Boehm's Spiral Model of the Software Process")
    ],
    "se-q08": [
        ("notes/se/recent-notes/unit-1-1.pdf", 31, "Unit 1 PPT &middot; slide 31 &mdash; Insulin Pump Safety-Critical Architecture")
    ],
    "se-q09": [
        ("notes/se/recent-notes/unit-2-system-modeling.pdf", 1, "Unit 2 PPT &middot; slide 1 &mdash; Functional and Non-Functional Requirements Classification")
    ],
    "se-q11": [
        ("notes/se/recent-notes/unit-2-2.pdf", 15, "Unit 2 PPT &middot; slide 15 &mdash; Use Case Diagram for Mentcare MHC-PMS")
    ],
    "se-q12": [
        ("notes/se/recent-notes/unit-2-system-modeling.pdf", 12, "Unit 2 PPT &middot; slide 12 &mdash; Requirements Validation Process & Five Checks")
    ],
    "se-q15": [
        ("notes/se/recent-notes/unit-2-system-modeling.pdf", 5, "Unit 2 PPT &middot; slide 5 &mdash; Structure of an SRS Document (IEEE 830)")
    ],
    "se-q19": [
        ("notes/se/recent-notes/unit-2-2.pdf", 20, "Unit 2 PPT &middot; slide 20 &mdash; Sequence Diagram for Medical Information Transfer")
    ],
    "se-q20": [
        ("notes/se/recent-notes/unit-2-2.pdf", 38, "Unit 2 PPT &middot; slide 38 &mdash; State Machine Diagram for MHC-PMS Patient Record")
    ]
}

# Verified Gate Smashers YouTube Video Links for Software Engineering
GATE_SMASHERS_SE = {
    "se-q01": {
        "title": "Introduction to Software Engineering | Characteristics & Definition",
        "url": "https://www.youtube.com/watch?v=sB2iQSvfqG0"
    },
    "se-q02": {
        "title": "Waterfall Model in Software Engineering | Advantages & Limitations",
        "url": "https://www.youtube.com/watch?v=GBCdf9eI6pY"
    },
    "se-q03": {
        "title": "Rational Unified Process (RUP) | Software Engineering",
        "url": "https://www.youtube.com/watch?v=2r1o5Cq6D7c"
    },
    "se-q04": {
        "title": "Agile Model in Software Engineering | Agile Methodology",
        "url": "https://www.youtube.com/watch?v=Z9QbM44-hA4"
    },
    "se-q05": {
        "title": "Scrum Framework & Extreme Programming Explained",
        "url": "https://www.youtube.com/watch?v=9TycLR0TqFA"
    },
    "se-q06": {
        "title": "Software Engineering Code of Ethics & Professional Practice",
        "url": "https://www.youtube.com/watch?v=mZJ0-bVlqjA"
    },
    "se-q07": {
        "title": "Spiral Model in Software Engineering with 4 Quadrants",
        "url": "https://www.youtube.com/watch?v=a3pQrnLzB2E"
    },
    "se-q09": {
        "title": "Functional vs Non-Functional Requirements with Examples",
        "url": "https://www.youtube.com/watch?v=kYyY84k8n80"
    },
    "se-q10": {
        "title": "Requirements Elicitation Techniques & Engineering Process",
        "url": "https://www.youtube.com/watch?v=5XmP2Qf0m54"
    },
    "se-q11": {
        "title": "Use Case Diagram with Complete Example & Actor Relationships",
        "url": "https://www.youtube.com/watch?v=4emvyhnmRGE"
    },
    "se-q12": {
        "title": "Requirements Validation & Verification Process",
        "url": "https://www.youtube.com/watch?v=Vl0XJcR2xM8"
    },
    "se-q15": {
        "title": "Software Requirements Specification (SRS) & IEEE 830 Structure",
        "url": "https://www.youtube.com/watch?v=LqUvQWjP8_Y"
    },
    "se-q19": {
        "title": "Sequence Diagram in UML with Complete Step-by-Step Example",
        "url": "https://www.youtube.com/watch?v=pCK6PR9pM4E"
    },
    "se-q20": {
        "title": "State Machine Diagram & Behavioral Modeling in Software Engineering",
        "url": "https://www.youtube.com/watch?v=G_HkWwF9T1g"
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

def format_se_answer(ans):
    if not isinstance(ans, dict):
        return str(ans)
    
    html_parts = []
    
    order = [
        'overview', 'definition', 'definitions', 'why_more_than_programming',
        'four_phases', 'phases', 'core_practices', 'four_quadrants',
        'functional_requirements', 'non_functional_requirements', 'banking_nfrs', 'ecommerce_examples',
        'five_checks', 'validation_techniques', 'ieee_830_structure', 'characteristics_of_good_srs',
        'challenges_and_mitigations', 'diagram_svg', 'use_cases', 'actors', 'relationships',
        'eight_principles', 'professional_responsibilities', 'activity_steps', 'safety_critical_nature',
        'structured_natural_language_solution', 'problems_with_natural_language',
        'sequence_diagram_elements', 'state_machine_elements', 'three_stages',
        'comparison_table', 'comparison', 'advantages', 'limitations', 'recommendation_case'
    ]
    
    handled = set()
    for key in order:
        if key in ans:
            handled.add(key)
            val = ans[key]
            title = key.replace('_', ' ').title()
            
            if key == 'diagram_svg':
                html_parts.append(f'<figure class="exam-diag"><div class="diag-header"><span class="diag-badge">Exam Diagram &middot; Draw in Exam</span></div>{val}</figure>')
            elif isinstance(val, dict):
                html_parts.append(f'<h4>{title}</h4>')
                if 'headers' in val and 'rows' in val:
                    h_tr = "".join([f'<th>{h}</th>' for h in val['headers']])
                    r_trs = "".join([f'<tr>{"".join([f"<td>{c}</td>" for c in row])}</tr>' for row in val['rows']])
                    html_parts.append(f'<div class="tscroll"><table><thead><tr>{h_tr}</tr></thead><tbody>{r_trs}</tbody></table></div>')
                else:
                    for subk, subv in val.items():
                        html_parts.append(f'<p><strong>{subk.replace("_", " ").title()}:</strong> {subv}</p>')
            elif isinstance(val, list):
                html_parts.append(f'<h4>{title}</h4>')
                lis = "".join([f'<li>{item}</li>' for item in val])
                html_parts.append(f'<ul>{lis}</ul>')
            elif isinstance(val, str):
                html_parts.append(f'<h4>{title}</h4><p>{val}</p>')
                
    for key, val in ans.items():
        if key not in handled:
            title = key.replace('_', ' ').title()
            if isinstance(val, dict):
                html_parts.append(f'<h4>{title}</h4>')
                if 'headers' in val and 'rows' in val:
                    h_tr = "".join([f'<th>{h}</th>' for h in val['headers']])
                    r_trs = "".join([f'<tr>{"".join([f"<td>{c}</td>" for c in row])}</tr>' for row in val['rows']])
                    html_parts.append(f'<div class="tscroll"><table><thead><tr>{h_tr}</tr></thead><tbody>{r_trs}</tbody></table></div>')
                else:
                    for subk, subv in val.items():
                        html_parts.append(f'<p><strong>{subk.replace("_", " ").title()}:</strong> {subv}</p>')
            elif isinstance(val, list):
                html_parts.append(f'<h4>{title}</h4>')
                lis = "".join([f'<li>{item}</li>' for item in val])
                html_parts.append(f'<ul>{lis}</ul>')
            elif isinstance(val, str):
                html_parts.append(f'<h4>{title}</h4><p>{val}</p>')
            
    return '\n'.join(html_parts)

PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Software Engineering (24IS52) — CIE-1 Question Bank with Model Answers</title>
<!-- KaTeX for high-fidelity math & notation typesetting -->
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
:root{--bg:#f8fafc;--card:#ffffff;--ink:#0f172a;--muted:#64748b;--line:#e2e8f0;--brand:#0284c7;--brand2:#0369a1;--must:#dc2626;--high:#ea580c;--med:#16a34a;--cie:#dc2626;--c26:#2563eb;--c25:#0d9488;--c24:#7c3aed;--chip:#f1f5f9;--warn:#fffbeb;--warnline:#fde68a;--good:#16a34a;

  /* Complete Design & SVG Tokens (Light) */
  --surface:#ffffff;--surface-alt:#f1f5f9;--bg-card:#ffffff;--bg-primary:#ffffff;--bg-secondary:#f8fafc;--bg-soft:#f1f5f9;--bg-tertiary:#e2e8f0;
  --border:#cbd5e1;--border-color:#cbd5e1;--border-strong:#94a3b8;--border-subtle:#e2e8f0;--stroke:#64748b;
  --text:#0f172a;--text-main:#0f172a;--text-primary:#0f172a;--text-secondary:#475569;--text-muted:#64748b;--ink-muted:#64748b;
  --green:#16a34a;--green-ink:#15803d;--green-tint:#dcfce7;--green-tint-ink:#166534;--success:#16a34a;
  --brand-tint:#e0f2fe;--warning:#b45309;--callout-warning-label:#b45309;--danger:#dc2626;
  --orange:#ea580c;--purple:#7c3aed;--code:#f1f5f9;--code-bg:#f1f5f9;--code-text:#0f172a;--codebg:#f1f5f9;--codeink:#0f172a;
  --kw:#2563eb;--str:#059669;--num:#d97706;--com:#94a3b8;--label:#475569;--tag:#475569;
}
:root[data-theme="dark"]{--bg:#0b0f19;--card:#111827;--ink:#f8fafc;--muted:#94a3b8;--line:#1f2937;--brand:#38bdf8;--brand2:#0284c7;--must:#f87171;--high:#fb923c;--med:#4ade80;--cie:#f87171;--c26:#60a5fa;--c25:#2dd4bf;--c24:#a78bfa;--chip:#1f2937;--warn:#1c1917;--warnline:#78350f;--good:#4ade80;

  /* Complete Design & SVG Tokens (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc;
  --kw:#60a5fa;--str:#34d399;--num:#fbbf24;--com:#64748b;--label:#94a3b8;--tag:#94a3b8;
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

.hero{margin:18px 0;padding:24px;border-radius:18px;color:#fff;background:radial-gradient(1200px 300px at 90% -20%,#38bdf855,transparent),linear-gradient(135deg,#0369a1,#0284c7 55%,#1e3a8a);box-shadow:0 4px 20px rgba(0,0,0,.15)}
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

.exam-diag{margin:14px 0;background:#0d1117;border:1px solid #30363d;border-radius:12px;padding:12px;overflow-x:auto}
.diag-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.diag-badge{background:#238636;color:#fff;font-size:11px;font-weight:700;padding:2px 8px;border-radius:99px;text-transform:uppercase;letter-spacing:.5px}
.exam-diag svg{width:100%;max-width:800px;height:auto;display:block;margin:0 auto}

figure{margin:14px 0}
figure img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:10px;display:block}
figcaption{font-size:12.5px;color:var(--muted);margin-top:5px;font-style:italic}
.figrow{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}

.yt-wrap{margin:8px 0 12px}
.yt-link{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;background:#fef2f2;border:1px solid #fecaca;border-radius:8px;color:#b91c1c;text-decoration:none;font-size:13px;font-weight:500;transition:all .15s}
:root[data-theme="dark"] .yt-link{background:#2b1010;border-color:#5c1d1d;color:#fca5a5}
.yt-link:hover{background:#fee2e2;border-color:#f87171}
.yt-badge{background:#dc2626;color:#fff;padding:2px 6px;border-radius:4px;font-size:11px;font-weight:700}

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
   <div class="logo">⚙️ Software Engineering <b>(24IS52)</b> · CIE Prep</div>
   <div class="prog" title="Questions marked done"><i id="progbar"></i></div>
   <div class="pcount" id="pcount">0 / 20 done</div>
   <input id="search" class="search" type="search" placeholder="🔎 search topics (e.g. Waterfall, RUP, NFR, Use Case)…">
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
   <a href="#cheat">📐 Cheat Sheet</a>
   <a href="#night">🌙 Night-before</a>
  </nav>
 </div>
</div>

<div class="wrap">

<div class="hero">
  <h1>Software Engineering (24IS52) — CIE-1 Question Bank & Study Guide</h1>
  <p><b>Unit 1 (Software Processes & Agile Development) + Unit 2 (Requirements Engineering & System Modeling)</b></p>
  <p>Tailored directly to Ramaiah Institute of Technology scheme: 3 questions of 15 marks, answer any 2 = 30M. Includes step-by-step model answers, vector UML & process diagrams, real-world analogies, memory mnemonics, faculty PPT slide screenshots, and Gate Smashers video lectures.</p>
  <div class="pills">
    <span class="pill">CIE Pattern: 3 Qs × 15M</span>
    <span class="pill">Attempt any 2 of 3 = 30M</span>
    <span class="pill">Time: 1 Hour (60 Min)</span>
    <span class="pill">11 Vector Diagrams</span>
    <span class="pill">20 In-Scope Questions</span>
  </div>
</div>

<h2 class="sec-h" id="plan">🧭 Game plan <small>read this first, 2 minutes</small></h2>
<div class="grid">
 <div class="mini"><h4>How this file works</h4>
  <ul style="margin:0 0 0 18px;padding:0">
   <li>Each card = <b>analogy + mnemonic + 8-mark structured answer + vector diagram + slide screenshot + pitfall</b>.</li>
   <li>Tick <b>☐ Done</b> on a card when you can write it from memory (saved in your browser).</li>
   <li><b>🧠 Self-test</b> (top bar) hides answers until you press Reveal for active recall practice.</li>
   <li><span class="tag cie">CIE-1</span> / <span class="tag c26">SEE 2026</span> badges indicate exact exam provenance.</li>
  </ul></div>
 <div class="mini"><h4>Exam Writing Blueprint</h4>
  <ol style="margin:0 0 0 18px;padding:0">
   <li><b>Definition (1-2M):</b> Precise Sommerville definition with key attributes.</li>
   <li><b>Diagram (3-4M):</b> Clean box-and-arrow or UML diagram with all states/phases labeled.</li>
   <li><b>Phases / Workflows (2-3M):</b> Bulleted walkthrough explaining dynamic inputs/outputs.</li>
   <li><b>Real-World Example (1M):</b> Mention Mentcare MHC-PMS, Insulin Pump, or LMS.</li>
  </ol></div>
</div>

<h2 class="sec-h" id="strategy">🎯 CIE-1 Exam Paper Blueprint & 30/30 Strategy <small>how to score full marks in 60 minutes</small></h2>
<div class="card">
  <div class="grid">
    <div class="mini">
      <h4>Paper Layout (3 Questions &times; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Question 1 (Unit 1 &middot; 15M):</b><br>
        &bull; 1.a (8M): Software Engineering Definition & Essential Attributes<br>
        &bull; 1.b (7M): Waterfall Model or Rational Unified Process (RUP)<br>
      </p>
    </div>
    <div class="mini">
      <h4>Question 2 (Unit 1/2 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Process & Requirements Bridge:</b><br>
        &bull; 2.a (8M): Plan-Driven vs Agile / Extreme Programming (XP)<br>
        &bull; 2.b (7M): Functional vs Non-Functional Requirements (NFRs) with Metrics
      </p>
    </div>
    <div class="mini">
      <h4>Question 3 (Unit 2 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Requirements & Modeling:</b><br>
        &bull; 3.a (8M): Requirements Validation (5 Checks) or IEEE 830 Structure<br>
        &bull; 3.b (7M): Use Case Diagram (Mentcare/Library) or State Machine
      </p>
    </div>
  </div>
  <div class="callout idea" style="margin-top:14px">
    💡 <b>Golden Exam Pairing Strategy:</b> Attempt <b>Question 1</b> + <b>Question 2</b> or <b>Question 2</b> + <b>Question 3</b>!
    Ensure you choose questions with <b>neat vector diagrams</b> (RUP 2D matrix, Waterfall cascade, Use Case diagram, or State Machine). Diagrammatic answers secure full marks without subjective deductions.
  </div>
</div>

<h3 style="margin:28px 0 6px" id="paper-analysis">🔍 Past-paper analysis — every question, with a verdict</h3>
<p class="lead">Papers analyzed: <b>Ramaiah CIE-1 2025, SEE Jan 2026, SEE Feb/Mar 2025, SEE Feb 2024</b>. All 20 questions matched strictly against the 24IS52 syllabus.</p>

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

<h2 class="sec-h" id="g-unit1">① Unit 1 &mdash; Software Processes & Agile Development</h2>
<div class="lead">Professional Software Development, Waterfall, RUP, Boehm's Spiral, Extreme Programming (XP), Scrum, Ethics.</div>
###UNIT1_CARDS###

<h2 class="sec-h" id="g-unit2">② Unit 2 &mdash; Requirements Engineering & System Modeling</h2>
<div class="lead">Functional vs Non-Functional Requirements, IEEE 830, Elicitation, Validation (5 Checks), Use Cases, Sequence & State Diagrams.</div>
###UNIT2_CARDS###

<h2 class="sec-h" id="cheat">📐 Quick Revision Cheat Sheet</h2>
<div class="grid">
 <div class="mini">
   <h4>1. 4 Essential Attributes of Good Software</h4>
   <p><b>Maintainability:</b> Code evolves easily.<br>
   <b>Dependability:</b> Reliability, security & safety.<br>
   <b>Efficiency:</b> Optimized memory & processor time.<br>
   <b>Acceptability:</b> Understandable, usable & compatible.</p>
 </div>
 <div class="mini">
   <h4>2. RUP Dynamic Phases</h4>
   <p><b>Inception:</b> Establish business case & scope.<br>
   <b>Elaboration:</b> Manage risks & structural baseline.<br>
   <b>Construction:</b> Component build & coding.<br>
   <b>Transition:</b> Beta testing & user deployment.</p>
 </div>
 <div class="mini">
   <h4>3. 5 Requirements Validation Checks</h4>
   <p><b>Validity:</b> Does it meet real stakeholder needs?<br>
   <b>Consistency:</b> Are there conflicting constraints?<br>
   <b>Completeness:</b> Are all system functions specified?<br>
   <b>Realism:</b> Can it be built within budget/tech?<br>
   <b>Verifiability:</b> Can it be demonstrably tested?</p>
 </div>
 <div class="mini">
   <h4>4. IEEE 830 SRS Document Outline</h4>
   <p><b>1. Introduction:</b> Purpose, Scope, Definitions.<br>
   <b>2. Overall Description:</b> Product perspective, Constraints.<br>
   <b>3. Specific Requirements:</b> Functional, NFRs, External Interfaces.</p>
 </div>
 <div class="mini">
   <h4>5. Agile Manifesto 4 Values</h4>
   <p>&bull; Individuals & Interactions over Processes & Tools<br>
   &bull; Working Software over Comprehensive Documentation<br>
   &bull; Customer Collaboration over Contract Negotiation<br>
   &bull; Responding to Change over Following a Plan</p>
 </div>
 <div class="mini">
   <h4>6. ACM/IEEE Code of Ethics 8 Principles</h4>
   <p>Public, Client/Employer, Product, Judgment, Management, Profession, Colleagues, Self.</p>
 </div>
</div>

<h2 class="sec-h" id="night">🌙 Night-Before 30-Minute Revision Checklist</h2>
<div class="card checklist">
  <label><input type="checkbox"> <b>Waterfall Cascade:</b> Drawn the 5 steps (Requirements → Design → Code → Test → Maintenance).</label>
  <label><input type="checkbox"> <b>RUP Matrix:</b> Can draw Inception, Elaboration, Construction, Transition vs Core Workflows.</label>
  <label><input type="checkbox"> <b>NFR Classification:</b> Product, Organizational, and External metrics memorized.</label>
  <label><input type="checkbox"> <b>Validation 5 Checks:</b> Validity, Consistency, Completeness, Realism, Verifiability.</label>
  <label><input type="checkbox"> <b>IEEE 830 Structure:</b> Know Sections 1 (Intro), 2 (Overall Description), 3 (Specific Requirements).</label>
  <label><input type="checkbox"> <b>Use Case Diagrams:</b> Actor stick figures, <<include>> (mandatory), <<extend>> (optional).</label>
  <label><input type="checkbox"> <b>Boehm's Spiral:</b> Memorized 4 quadrants with risk assessment in Quadrant 2.</label>
  <label><input type="checkbox"> <b>Extreme Programming:</b> TDD (tests written first), Pair Programming, Continuous Integration.</label>
  <label><input type="checkbox"> <b>State Machine:</b> State boxes, events, guards, initial and terminal bullseye states.</label>
  <label><input type="checkbox"> <b>Insulin Pump:</b> Safety-critical fail-safe architecture and dose limits.</label>
</div>

<footer class="end">
  <p>Department of Information Science & Engineering &middot; Ramaiah Institute of Technology</p>
  <p>Software Engineering (24IS52) &middot; CIE-1 Master Question Bank &middot; AY 2026-27 Syllabus</p>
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
 var dark=LS.get('se-theme')==='dark'||(window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches);
 applyTh(dark);
 th.onclick=function(){dark=!dark; applyTh(dark); LS.set('se-theme',dark?'dark':'light');};

 /* ---------- progress & cards done ---------- */
 var cards=[].slice.call(document.querySelectorAll('article.q'));
 var saved={}; try{saved=JSON.parse(LS.get('se-done')||'{}')}catch(e){saved={}}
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
    LS.set('se-done',JSON.stringify(saved));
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
    in_scope = data.get("in_scope_questions", [])
    q_map = {q["id"]: q for q in in_scope}

    # 1. Overview Table
    table_rows = []
    for cfg in SE_TOPICS:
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
    unit_cards = {1: [], 2: []}

    for cfg in SE_TOPICS:
        qid = cfg["qid"]
        q_data = q_map.get(qid, {})
        raw_ans = q_data.get("answer", "<p>Model answer in progress...</p>")
        formatted_ans = format_se_answer(raw_ans)

        # Slide Figures HTML
        slide_specs = SE_SLIDE_SPECS.get(qid, [])
        slides_html = ""
        if slide_specs:
            fig_items = [get_slide_html(s[0], s[1], s[2]) for s in slide_specs]
            fig_items = [f for f in fig_items if f]
            if fig_items:
                if len(fig_items) > 1:
                    slides_html = f'<div class="figrow">{"".join(fig_items)}</div>'
                else:
                    slides_html = fig_items[0]

        citation = q_data.get("source_citation", "Sommerville 10e, Software Engineering")
        chips_html = "".join([f'<span class="tag {p["cls"]}">{p["text"]}</span>' for p in cfg["papers"]])

        # YouTube Pill
        yt_cfg = GATE_SMASHERS_SE.get(qid)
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
  {formatted_ans}
  <div class="callout warn"><b>⚠️ Heads-up / Exam Writing Tip:</b> {tip_text}</div>
</div>
<div class="src">📎 <span>From: {citation}</span></div>
</article>"""

        unit_num = int(cfg["unit_short"].split()[1])
        unit_cards[unit_num].append(card)

    unit1_html = "\n".join(unit_cards[1])
    unit2_html = "\n".join(unit_cards[2])

    html = PAGE_TEMPLATE.replace("###OVERVIEW_TABLE###", overview_table_html)
    html = html.replace("###UNIT1_CARDS###", unit1_html)
    html = html.replace("###UNIT2_CARDS###", unit2_html)
    return html

def main():
    print("Generating Master Software Engineering Exam Study Guide...")
    html_content = generate_html()# 

    with open(OUT_ROOT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_ROOT} ({len(html_content)} bytes)") (omitted to keep root clean - saved in materials folder)

    with open(OUT_MAT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_MAT} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
