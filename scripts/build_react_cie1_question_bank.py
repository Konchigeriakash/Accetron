#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_react_cie1_question_bank.py
Builds ReactJS_CIE1_Question_Bank.html with responsive vector exam diagrams,
proper KaTeX math/notation formatting, and question mapping directly aligned with
V SEM BE (23ISAEC594 Frontend Development using React JS, SEE Jan 2026) and CIE-1 midterms.

Generates:
1. C:\\Dev\\SEM5_NOTES-main\\ReactJS_CIE1_Question_Bank.html
2. C:\\Dev\\SEM5_NOTES-main\\ReactJS_Materials\\ReactJS_CIE1_Question_Bank.html
"""

import os
import sys
import json

# Ensure scripts directory is on sys.path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from build_react_diagrams import get_react_exam_diagrams

REACT_JSON = os.path.join(ROOT, "data", "pyq", "reactjs.json")
OUT_ROOT = os.path.join(ROOT, "ReactJS_CIE1_Question_Bank.html")
OUT_MAT = os.path.join(ROOT, "ReactJS_Materials", "ReactJS_CIE1_Question_Bank.html")

def load_data():
    with open(REACT_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

# 20 High-Yield Exam Topics for ReactJS CIE-1 & SEE 23ISAEC594
REACT_TOPICS = [
    {
        "id": "vdom",
        "qid": "react-q09",
        "rank": 1,
        "title": "Virtual DOM & Reconciliation \u2014 Diffing heuristics, element types & keys in O(n) time",
        "short_title": "Virtual DOM & Reconciliation",
        "unit": "Unit 1 &middot; Core Architecture",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q1a (4M)", "text": "SEE Jan-2026 &middot; Q1a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1a (5M)", "text": "CIE-1 &middot; Q1a &middot; 5M"},
            {"cls": "c25", "title": "SEE 2025 Q1a (6M)", "text": "SEE 2025 &middot; Q1a &middot; 6M"}
        ],
        "variants": "What is the Virtual DOM in React? &middot; Explain how the Reconciliation algorithm updates the real DOM efficiently &middot; Discuss heuristic O(n) diffing assumptions.",
        "warn": "State the two core diffing heuristics clearly: (1) Elements of different types generate completely different trees; (2) Keys are used to match children across renders."
    },
    {
        "id": "lifecycle",
        "qid": "react-q10",
        "rank": 2,
        "title": "React Component Lifecycle \u2014 Mounting, Updating, and Unmounting phases with modern Hook equivalents",
        "short_title": "Component Lifecycle Phases",
        "unit": "Unit 1 &middot; Core Architecture",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Part-A Q3/Q4 (2M)", "text": "SEE Jan-2026 &middot; Part-A &middot; 2M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1b (6M)", "text": "CIE-1 &middot; Q1b &middot; 6M"},
            {"cls": "c25", "title": "SEE 2025 Q1b (6M)", "text": "SEE 2025 &middot; Q1b &middot; 6M"}
        ],
        "variants": "Explain the three phases of the React component lifecycle &middot; Compare class lifecycle methods with their modern React Hook equivalents.",
        "warn": "Be sure to contrast componentDidMount (empty dependency array []) with componentDidUpdate ([deps]) and componentWillUnmount (cleanup return function)."
    },
    {
        "id": "controlled",
        "qid": "react-q19",
        "rank": 3,
        "title": "Controlled vs Uncontrolled Components \u2014 Form state binding, SyntheticEvent vs useRef",
        "short_title": "Controlled vs Uncontrolled Forms",
        "unit": "Unit 2 &middot; State & Forms",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Part-A Q6 (1M)", "text": "SEE Jan-2026 &middot; Part-A &middot; 1M"},
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q6a (4M)", "text": "SEE Jan-2026 &middot; Q6a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2b (5M)", "text": "CIE-1 &middot; Q2b &middot; 5M"}
        ],
        "variants": "Differentiate between controlled and uncontrolled components in React &middot; Which component pattern is favored and why?",
        "warn": "Highlight that Controlled inputs bind state to the value prop with onChange handlers, making React the single source of truth."
    },
    {
        "id": "babel",
        "qid": "react-q03",
        "rank": 4,
        "title": "JSX Compilation Internals \u2014 Babel AST transformations into React.createElement calls",
        "short_title": "JSX Compilation & Babel",
        "unit": "Unit 1 &middot; Syntax & Compilation",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q2a (4M)", "text": "SEE Jan-2026 &middot; Q2a &middot; 4M"},
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Part-A Q2 (1M)", "text": "SEE Jan-2026 &middot; Part-A &middot; 1M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1a (4M)", "text": "CIE-1 &middot; Q1a &middot; 4M"}
        ],
        "variants": "Explain how JSX is compiled internally with Babel transformations &middot; What does React.createElement() take as arguments?",
        "warn": "Remember signature: React.createElement(type, props, ...children). Show how nested tags expand into nested calls."
    },
    {
        "id": "rules",
        "qid": "react-q17",
        "rank": 5,
        "title": "Two Rules of Hooks \u2014 Top-level calls, order preservation & Fiber linked-list internals",
        "short_title": "Two Rules of Hooks",
        "unit": "Unit 2 &middot; Hooks & Internals",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q10a (4M)", "text": "SEE Jan-2026 &middot; Q10a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2a (6M)", "text": "CIE-1 &middot; Q2a &middot; 6M"},
            {"cls": "c25", "title": "SEE 2025 Q2a (5M)", "text": "SEE 2025 &middot; Q2a &middot; 5M"}
        ],
        "variants": "State the two Rules of Hooks in React and explain why these rules must be strictly followed.",
        "warn": "Explain the Fiber linked-list mechanism: React relies on the exact invocation order of hooks across re-renders to match up states."
    },
    {
        "id": "stateflow",
        "qid": "react-q08",
        "rank": 6,
        "title": "Unidirectional Data Flow \u2014 Top-down props streaming, callback lifting & state predictability",
        "short_title": "Unidirectional Data Flow",
        "unit": "Unit 1 &middot; Architecture",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q4b (4M)", "text": "SEE Jan-2026 &middot; Q4b &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1b (5M)", "text": "CIE-1 &middot; Q1b &middot; 5M"},
            {"cls": "c25", "title": "SEE 2025 Q2b (6M)", "text": "SEE 2025 &middot; Q2b &middot; 6M"}
        ],
        "variants": "Explain how state flows inside a React application with an example &middot; Why is unidirectional flow beneficial?",
        "warn": "Draw data flowing DOWN as props, and events/messages flowing UP via callback functions. Siblings never mutate each other directly."
    },
    {
        "id": "usestate",
        "qid": "react-q15",
        "rank": 7,
        "title": "useState Hook with Objects & Arrays \u2014 Immutability, spread operator & reference equality",
        "short_title": "useState with Objects & Arrays",
        "unit": "Unit 2 &middot; State Management",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q10a (4M)", "text": "SEE Jan-2026 &middot; Q10a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2a (5M)", "text": "CIE-1 &middot; Q2a &middot; 5M"},
            {"cls": "c26", "title": "Faculty PPT Chapter 2 Slide 11", "text": "Faculty Core &middot; 4M"}
        ],
        "variants": "Explain useState with an example of updating state objects and arrays &middot; Why does in-place mutation fail to trigger re-renders?",
        "warn": "In-place mutation (e.g. obj.name = 'x' or arr.push(y)) maintains the same object reference pointer; Object.is() evaluates to true and React skips re-rendering."
    },
    {
        "id": "lift",
        "qid": "react-q14",
        "rank": 8,
        "title": "Lifting State Up \u2014 Synchronizing sibling components through common ancestor state",
        "short_title": "Lifting State Up",
        "unit": "Unit 2 &middot; State Architecture",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q6b (4M)", "text": "SEE Jan-2026 &middot; Q6b &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2b (6M)", "text": "CIE-1 &middot; Q2b &middot; 6M"},
            {"cls": "c25", "title": "SEE 2025 Q3b (6M)", "text": "SEE 2025 &middot; Q3b &middot; 6M"}
        ],
        "variants": "Why is lifting state up required? Provide a real-time example &middot; Temperature conversion or synchronized counter inputs.",
        "warn": "State must be lifted to the closest common ancestor of the components that need it, avoiding duplicated state."
    },
    {
        "id": "useeffect",
        "qid": "react-q16",
        "rank": 9,
        "title": "useEffect Hook & Timers \u2014 Digital clock, interval lifecycle & cleanup function to avoid leaks",
        "short_title": "useEffect & Timer Cleanup",
        "unit": "Unit 2 &middot; Hooks & Lifecycle",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q10b (4M)", "text": "SEE Jan-2026 &middot; Q10b &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2b (5M)", "text": "CIE-1 &middot; Q2b &middot; 5M"},
            {"cls": "c25", "title": "SEE 2025 Q4a (5M)", "text": "SEE 2025 &middot; Q4a &middot; 5M"}
        ],
        "variants": "Create a component that shows current time and updates every second using useEffect &middot; How does useEffect handle cleanup?",
        "warn": "Always return a cleanup function () => clearInterval(timerId) to prevent memory leaks and zombie interval callbacks after unmounting."
    },
    {
        "id": "bubbling",
        "qid": "react-q11",
        "rank": 10,
        "title": "SyntheticEvent System & Event Bubbling \u2014 Delegation on #root & e.stopPropagation()",
        "short_title": "SyntheticEvent & Bubbling",
        "unit": "Unit 2 &middot; Event Handling",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q5a (4M)", "text": "SEE Jan-2026 &middot; Q5a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2a (4M)", "text": "CIE-1 &middot; Q2a &middot; 4M"},
            {"cls": "c25", "title": "SEE 2025 Q3a (6M)", "text": "SEE 2025 &middot; Q3a &middot; 6M"}
        ],
        "variants": "Describe event bubbling in React with an example &middot; How does SyntheticEvent differ from native browser events?",
        "warn": "In React 18, events are delegated to the root container (#root) rather than the document node, preserving cross-app isolation."
    },
    {
        "id": "propsvsstate",
        "qid": "react-q06",
        "rank": 11,
        "title": "props.children vs Named Props \u2014 Component composition, open slot pattern & card layouts",
        "short_title": "props.children vs Normal Props",
        "unit": "Unit 1 &middot; Components & Props",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q3b (4M)", "text": "SEE Jan-2026 &middot; Q3b &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1b (4M)", "text": "CIE-1 &middot; Q1b &middot; 4M"},
            {"cls": "c26", "title": "Faculty PPT Chapter 1 Slide 85", "text": "Core Concept &middot; 4M"}
        ],
        "variants": "Write differences between props.children and normal props with an example &middot; Explain component composition.",
        "warn": "props.children allows generic wrapper/container components to pass arbitrary nested JSX without knowing what is inside ahead of time."
    },
    {
        "id": "declarative",
        "qid": "react-q02",
        "rank": 12,
        "title": "Declarative vs Imperative UI \u2014 State mapping paradigm vs manual DOM manipulation",
        "short_title": "Declarative vs Imperative UI",
        "unit": "Unit 1 &middot; Core Philosophy",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q1b (4M)", "text": "SEE Jan-2026 &middot; Q1b &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1a (4M)", "text": "CIE-1 &middot; Q1a &middot; 4M"},
            {"cls": "c25", "title": "SEE 2025 Q1b (5M)", "text": "SEE 2025 &middot; Q1b &middot; 5M"}
        ],
        "variants": "Discuss declarative and imperative programming with examples &middot; Why is declarative programming superior for dynamic UIs?",
        "warn": "State the equation: UI = f(State). In imperative UI you write HOW to mutate step-by-step; in declarative you declare WHAT the UI looks like for a state."
    },
    {
        "id": "syntax",
        "qid": "react-q04",
        "rank": 13,
        "title": "JSX Syntax Rules & HTML Differences \u2014 Fragments, tag closures, camelCase & JS expressions",
        "short_title": "JSX Syntax Rules",
        "unit": "Unit 1 &middot; Syntax & Rules",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q2b (4M)", "text": "SEE Jan-2026 &middot; Q2b &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1a (5M)", "text": "CIE-1 &middot; Q1a &middot; 5M"},
            {"cls": "c26", "title": "Faculty PPT Chapter 1 Slide 42", "text": "Core Exam Focus &middot; 4M"}
        ],
        "variants": "Discuss JSX syntax rules with suitable examples &middot; Explain why class becomes className and for becomes htmlFor.",
        "warn": "Emphasize: 1. Single parent wrapper (Fragment); 2. All tags must close; 3. camelCase attributes; 4. JavaScript expressions wrapped in {}."
    },
    {
        "id": "inputs",
        "qid": "react-q13",
        "rank": 14,
        "title": "Handling Multi-Input Forms \u2014 Checkbox, textarea, select & dynamic [name] handlers",
        "short_title": "Handling Multi-Input Forms",
        "unit": "Unit 2 &middot; Form Controls",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q6a (4M)", "text": "SEE Jan-2026 &middot; Q6a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2b (5M)", "text": "CIE-1 &middot; Q2b &middot; 5M"},
            {"cls": "c26", "title": "Lab Exercise Form Handling", "text": "Lab Exam Focus &middot; 4M"}
        ],
        "variants": "Discuss handling inputs like checkbox and textarea with examples &middot; How do you manage multiple inputs with a single handler?",
        "warn": "For checkbox, read e.target.checked rather than e.target.value, and compute the property key with [name]: val."
    },
    {
        "id": "reactdom",
        "qid": "react-q01",
        "rank": 15,
        "title": "Role of ReactDOM \u2014 createRoot, mounting container & reconciling VDOM with browser DOM",
        "short_title": "Role of ReactDOM & createRoot",
        "unit": "Unit 1 &middot; DOM Rendering",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q1a (4M)", "text": "SEE Jan-2026 &middot; Q1a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1a (4M)", "text": "CIE-1 &middot; Q1a &middot; 4M"}
        ],
        "variants": "Explain the role of ReactDOM in connecting React components with the browser DOM &middot; Contrast ReactDOM.createRoot with legacy ReactDOM.render.",
        "warn": "ReactDOM separates React's core platform-independent logic (component modeling, hooks) from the browser-specific DOM implementation."
    },
    {
        "id": "parentchild",
        "qid": "react-q07",
        "rank": 16,
        "title": "Parent-to-Child Props Communication \u2014 Message passing, props validation & immutability",
        "short_title": "Parent-to-Child Message Passing",
        "unit": "Unit 1 &middot; Component Communication",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q4a (4M)", "text": "SEE Jan-2026 &middot; Q4a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1b (4M)", "text": "CIE-1 &middot; Q1b &middot; 4M"}
        ],
        "variants": "Write a Parent and Child component where parent passes a message through props &middot; Why must props remain immutable?",
        "warn": "Props are strictly read-only within child components. Attempting to assign props.msg = 'new' in strict mode will throw a TypeError."
    },
    {
        "id": "propdrill",
        "qid": "react-q18",
        "rank": 17,
        "title": "Prop Drilling Problem & Context API \u2014 Deep component traversal vs createContext / useContext",
        "short_title": "Prop Drilling & Context API",
        "unit": "Unit 1 &middot; State Architecture",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q4b (4M)", "text": "SEE Jan-2026 &middot; Q4b &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2b (6M)", "text": "CIE-1 &middot; Q2b &middot; 6M"}
        ],
        "variants": "What is Prop Drilling? How does the useContext hook solve this problem? &middot; When should Context be avoided?",
        "warn": "Show how intermediate components (Header, Nav) are forced to pass props they do not use, whereas Context Provider allows direct leaf consumption."
    },
    {
        "id": "typing",
        "qid": "react-q12",
        "rank": 18,
        "title": "Live Character Counter Input Component \u2014 Controlled textarea with dynamic length & limits",
        "short_title": "Character Counter Component",
        "unit": "Unit 2 &middot; Implementation",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q5b (4M)", "text": "SEE Jan-2026 &middot; Q5b &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q2a (5M)", "text": "CIE-1 &middot; Q2a &middot; 5M"}
        ],
        "variants": "Build a functional component where users can type into an input box, and the app displays the current character count below it.",
        "warn": "Ensure you calculate length dynamically via text.length and optionally show remaining characters (e.g. 100 - text.length) with a warning color."
    },
    {
        "id": "funcprops",
        "qid": "react-q05",
        "rank": 19,
        "title": "Student Marks & Grade Functional Component \u2014 Props destructuring & conditional badge grading",
        "short_title": "Student Marks & Grade Component",
        "unit": "Unit 1 &middot; Implementation",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "4",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Q3a (4M)", "text": "SEE Jan-2026 &middot; Q3a &middot; 4M"},
            {"cls": "cie", "title": "Ramaiah CIE-1 Oct-2025 Q1b (5M)", "text": "CIE-1 &middot; Q1b &middot; 5M"}
        ],
        "variants": "Write a functional component that accepts props for name and marks and displays grade &middot; Include S, A, B, C, F scale.",
        "warn": "Destructure props cleanly: function StudentGrade({ name, marks }) { ... } and use conditional styling for Pass vs Fail badges."
    },
    {
        "id": "see-mcq",
        "qid": "react-mcq-all",
        "rank": 20,
        "title": "23ISAEC594 SEE Jan-2026 Part-A \u2014 All 10 Diagnostic Objective Questions Solved with Technical Rationales",
        "short_title": "SEE Jan-2026 Part-A (10 Questions)",
        "unit": "Unit 1 &amp; Unit 2 &middot; Objective Diagnostic Bank",
        "unit_short": "Units 1-2",
        "tier": "must",
        "times": "100%",
        "avg_marks": "10",
        "papers": [
            {"cls": "c26", "title": "23ISAEC594 SEE Jan-2026 Part-A Q1-Q10 (10M)", "text": "SEE Jan-2026 &middot; Part-A &middot; 10M"},
            {"cls": "cie", "title": "Faculty Question Bank Objective", "text": "CIE-1 Core Focus &middot; 10M"}
        ],
        "variants": "Complete solved Part-A from the Autonomous / VTU Semester End Examination (Jan 2026) paper for 23ISAEC594 Frontend Development using React JS. Includes complete options, highlighted correct keys, and rigorous technical examiner rationale for each question.",
        "warn": "Pay careful attention to Q3 (APIs are called in componentDidMount, never render or constructor), Q4 (getSnapshotBeforeUpdate belongs strictly to Updating phase), and Q9 (environment variables in React MUST begin with REACT_APP_)."
    }
]

# Detailed Answer for Question 20 (SEE Jan 2026 Part-A 10 Questions)
SEE_MCQ_ANSWER = """
<h3>23ISAEC594 Semester End Examinations (January 2026) &middot; Part-A Complete Solved Key</h3>
<p>In accordance with the official Autonomous / VTU exam format (10 marks total, 1 mark per question), below are the complete questions, verified answer options, and comprehensive technical rationales.</p>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q1. React favors Composition over Inheritance. This means that instead of extending classes, UI parts are built by:</b></p>
  <ul>
    <li><b style="color:var(--green);">&#x2714; (a) Combining reusable components</b></li>
    <li>(b) Using the imperative DOM update style</li>
    <li>(c) Directly manipulating the real DOM</li>
    <li>(d) Writing new &lt;button&gt; elements for every specific case</li>
  </ul>
  <p><i>Technical Rationale:</i> React's architectural philosophy states that components should use props and <code>children</code> to nest and customize components rather than creating inheritance hierarchies (e.g. <code>class SpecialButton extends Button</code>). Composition provides vastly greater modularity and flexibility.</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q2. The process of converting JSX code into calls to React.createElement() is known as the:</b></p>
  <ul>
    <li>(a) Diffing Algorithm</li>
    <li>(b) Change Detection</li>
    <li><b style="color:var(--green);">&#x2714; (c) JSX Transform</b></li>
    <li>(d) Virtual DOM Sync</li>
  </ul>
  <p><i>Technical Rationale:</i> Browsers cannot parse JSX syntax natively. The Babel compiler parses JSX tags into an Abstract Syntax Tree (AST) and transpiles them into <code>React.createElement()</code> function invocations (or the new JSX runtime <code>_jsx()</code>). This step is formally called the <b>JSX Transform</b>.</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q3. Which lifecycle method is used to call APIs?</b></p>
  <ul>
    <li>(a) constructor</li>
    <li>(b) render</li>
    <li><b style="color:var(--green);">&#x2714; (c) componentDidMount</b></li>
    <li>(d) componentWillUnmount</li>
  </ul>
  <p><i>Technical Rationale:</i> <code>componentDidMount()</code> executes exactly once after the component has mounted and rendered its initial HTML into the DOM. Calling asynchronous fetch/AJAX requests here ensures that DOM nodes are present and prevents blocking the initial visual paint. In functional components, this corresponds to <code>useEffect(() =&gt; { ... }, [])</code>.</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q4. getSnapshotBeforeUpdate is used in the:</b></p>
  <ul>
    <li>(a) Mounting phase</li>
    <li><b style="color:var(--green);">&#x2714; (b) Updating phase</b></li>
    <li>(c) Unmounting</li>
    <li>(d) Error handling</li>
  </ul>
  <p><i>Technical Rationale:</i> <code>getSnapshotBeforeUpdate(prevProps, prevState)</code> is called right after the render output is generated but before it is actually committed to the Real DOM. It enables the component to capture information from the DOM (such as user scroll position) before changes occur. Any returned value is passed to <code>componentDidUpdate()</code>.</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q5. Inline event handlers are:</b></p>
  <ul>
    <li>(a) Recommended for reusable logic</li>
    <li><b style="color:var(--green);">&#x2714; (b) Good for small actions</b></li>
    <li>(c) Not allowed</li>
    <li>(d) Replace addEventListener</li>
  </ul>
  <p><i>Technical Rationale:</i> Inline arrow handlers such as <code>onClick={() =&gt; setCount(c + 1)}</code> are concise and ideal for single-line actions. For heavy or reusable handlers, standalone methods (optionally wrapped with <code>useCallback</code>) are preferred to prevent allocating new function references on every render.</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q6. Which of the following is a controlled component?</b></p>
  <ul>
    <li>(a) &lt;input defaultValue="abc" /&gt;</li>
    <li><b style="color:var(--green);">&#x2714; (b) &lt;input value={x} onChange={f} /&gt;</b></li>
    <li>(c) &lt;input type="file" /&gt;</li>
    <li>(d) &lt;textarea&gt;&lt;/textarea&gt;</li>
  </ul>
  <p><i>Technical Rationale:</i> An input element whose displayed value is driven by React component state via the <code>value</code> attribute, and whose updates occur through an <code>onChange</code> listener, is a controlled component. <code>defaultValue</code> creates an uncontrolled component, and <code>type="file"</code> is always uncontrolled in React because its value is read-only.</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q7. useParams returns:</b></p>
  <ul>
    <li><b style="color:var(--green);">&#x2714; (a) URL parameters</b></li>
    <li>(b) Query string</li>
    <li>(c) Location object</li>
    <li>(d) Component props</li>
  </ul>
  <p><i>Technical Rationale:</i> In React Router (v5/v6), <code>useParams()</code> is a standard hook that returns an object containing key/value pairs of dynamic URL route parameters matched by the path pattern (e.g. <code>/users/:id</code> returns <code>{ id: "123" }</code>).</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q8. Link component prevents:</b></p>
  <ul>
    <li>(a) JSX errors</li>
    <li><b style="color:var(--green);">&#x2714; (b) Page reload</b></li>
    <li>(c) DOM mutation</li>
    <li>(d) API calls</li>
  </ul>
  <p><i>Technical Rationale:</i> Unlike traditional HTML anchor tags (<code>&lt;a href="..."&gt;</code>) which trigger a full network request and browser reload, the React Router <code>&lt;Link to="..."&gt;</code> component intercepts clicks, calls <code>event.preventDefault()</code>, and uses the HTML5 History API (<code>pushState</code>) to navigate client-side seamlessly.</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q9. Environment variables in React must start with:</b></p>
  <ul>
    <li>(a) VAR_</li>
    <li>(b) ENV_</li>
    <li><b style="color:var(--green);">&#x2714; (c) REACT_APP_</b></li>
    <li>(d) APP_ENV_</li>
  </ul>
  <p><i>Technical Rationale:</i> In Create React App (CRA) and standard React toolchains, any environment variable declared in a <code>.env</code> file must start with <code>REACT_APP_</code> (e.g. <code>REACT_APP_API_URL</code>). Any variable without this prefix is ignored during the build to prevent accidental exposure of private server credentials on the client machine.</p>
</div>

<div class="mcq-block" style="background:var(--surface-alt);border:1px solid var(--border);border-radius:8px;padding:14px;margin:12px 0;">
  <p><b>Q10. Which step generates optimized JavaScript/CSS files?</b></p>
  <ul>
    <li>(a) Development mode</li>
    <li><b style="color:var(--green);">&#x2714; (b) Production build</b></li>
    <li>(c) Testing mode</li>
    <li>(d) Node server</li>
  </ul>
  <p><i>Technical Rationale:</i> Running <code>npm run build</code> invokes the production bundler (Webpack / Rollup / Vite), which strips development warnings, dead code (tree-shaking), minifies and mangles JavaScript/CSS, and outputs hashed asset bundles optimized for high-performance browser caching.</p>
</div>
"""

RAW_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Frontend Development using React JS (23ISAEC594) — CIE-1 Question Bank</title>
<link rel="stylesheet" href="assets/katex/katex.min.css">
<script defer src="assets/katex/katex.min.js"></script>
<script defer src="assets/katex/contrib/auto-render.min.js"></script>
<style>
:root {
  --bg: #090d16;
  --surface: #111827;
  --surface-alt: #0f172a;
  --border: #1e293b;
  --brand: #38bdf8;
  --brand-dim: #0c4a6e;
  --green: #10b981;
  --orange: #f59e0b;
  --red: #ef4444;
  --indigo: #6366f1;
  --text: #f1f5f9;
  --text-muted: #94a3b8;
  --code-bg: #1e293b;
  --code-text: #38bdf8;
  --tag-must: #dc2626;
  --tag-high: #ea580c;
  --tag-med: #16a34a;
  --c26: #d97706;
  --c25: #0d9488;
  --cie: #dc2626;

  /* Complete Design & SVG Tokens (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc;
  --kw:#60a5fa;--str:#34d399;--num:#fbbf24;--com:#64748b;--label:#94a3b8;--tag:#94a3b8;

}

@media (prefers-color-scheme: light) {
  :root {
    --bg: #f8fafc;
    --surface: #ffffff;
    --surface-alt: #f1f5f9;
    --border: #cbd5e1;
    --brand: #0284c7;
    --brand-dim: #e0f2fe;
    --green: #059669;
    --orange: #d97706;
    --red: #dc2626;
    --indigo: #4f46e5;
    --text: #0f172a;
    --text-muted: #64748b;
    --code-bg: #f8fafc;
    --code-text: #0369a1;
  
  /* Complete Design & SVG Tokens (Light) */
  --surface:#ffffff;--surface-alt:#f1f5f9;--bg-card:#ffffff;--bg-primary:#ffffff;--bg-secondary:#f8fafc;--bg-soft:#f1f5f9;--bg-tertiary:#e2e8f0;
  --border:#cbd5e1;--border-color:#cbd5e1;--border-strong:#94a3b8;--border-subtle:#e2e8f0;--stroke:#64748b;
  --text:#0f172a;--text-main:#0f172a;--text-primary:#0f172a;--text-secondary:#475569;--text-muted:#64748b;--ink-muted:#64748b;
  --green:#16a34a;--green-ink:#15803d;--green-tint:#dcfce7;--green-tint-ink:#166534;--success:#16a34a;
  --brand-tint:#e0f2fe;--warning:#b45309;--callout-warning-label:#b45309;--danger:#dc2626;
  --orange:#ea580c;--purple:#7c3aed;--code:#f1f5f9;--code-bg:#f1f5f9;--code-text:#0f172a;--codebg:#f1f5f9;--codeink:#0f172a;
  --kw:#2563eb;--str:#059669;--num:#d97706;--com:#94a3b8;--label:#475569;--tag:#475569;

  }
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 80px; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font: 16px/1.6 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
}
.wrap {
  max-width: 1080px;
  margin: 0 auto;
  padding: 0 16px 80px;
}
header.hero {
  padding: 34px 0 12px;
}
header.hero h1 {
  margin: 0 0 6px;
  font-size: 2rem;
  line-height: 1.2;
  color: var(--brand);
}
header.hero p {
  margin: 4px 0;
  color: var(--text-muted);
}
.scope-box {
  background: var(--surface-alt);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 14px 18px;
  margin: 16px 0;
  font-size: 0.95rem;
}
.scope-box b { color: var(--brand); }

/* Sticky controls */
.bar {
  position: sticky;
  top: 0;
  z-index: 30;
  background: color-mix(in srgb, var(--bg) 92%, transparent);
  backdrop-filter: blur(8px);
  padding: 10px 0;
  margin-bottom: 20px;
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  align-items: center;
  border-bottom: 1px solid var(--border);
}
.search-input {
  flex: 1 1 240px;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text);
  padding: 8px 14px;
  border-radius: 8px;
  font-size: 0.95rem;
  outline: none;
}
.search-input:focus { border-color: var(--brand); }
.filters { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
.btn {
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text);
  padding: 6px 12px;
  border-radius: 8px;
  font-size: 0.85rem;
  cursor: pointer;
  transition: all 0.2s;
}
.btn:hover, .btn.active {
  background: var(--brand);
  color: #fff;
  border-color: var(--brand);
}
.counter {
  font-size: 0.85rem;
  color: var(--text-muted);
  margin-left: auto;
}

/* Frequency table */
.freq-table-wrap {
  overflow-x: auto;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  margin-bottom: 30px;
}
table.freq-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.92rem;
  text-align: left;
}
table.freq-table th, table.freq-table td {
  padding: 10px 14px;
  border-bottom: 1px solid var(--border);
}
table.freq-table th {
  background: var(--surface-alt);
  color: var(--brand);
  font-weight: 700;
  white-space: nowrap;
}
table.freq-table tr:hover { background: color-mix(in srgb, var(--brand) 8%, transparent); }
table.freq-table a { color: var(--text); text-decoration: none; font-weight: 600; }
table.freq-table a:hover { color: var(--brand); text-decoration: underline; }
.badge {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 6px;
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
}
.badge.must { background: rgba(220, 38, 38, 0.2); color: #f87171; border: 1px solid #ef4444; }
.badge.high { background: rgba(234, 88, 12, 0.2); color: #fb923c; border: 1px solid #f97316; }
.badge.med { background: rgba(22, 163, 74, 0.2); color: #4ade80; border: 1px solid #22c55e; }

.dot {
  display: inline-block;
  width: 9px;
  height: 9px;
  border-radius: 50%;
  margin-right: 4px;
}
.dot.c26 { background: var(--c26); }
.dot.c25 { background: var(--c25); }
.dot.cie { background: var(--cie); }

/* Question Cards */
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  margin-bottom: 22px;
  overflow: hidden;
  transition: border-color 0.2s;
}
.card:hover { border-color: color-mix(in srgb, var(--brand) 50%, var(--border)); }
.chead {
  display: flex;
  align-items: flex-start;
  gap: 14px;
  padding: 16px 20px;
  background: var(--surface-alt);
  border-bottom: 1px solid var(--border);
}
.chead .rank {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--brand);
  color: #fff;
  font-weight: 800;
  font-size: 0.95rem;
  flex-shrink: 0;
}
.chead .ctitle { flex: 1; }
.chead h2 {
  margin: 0 0 6px;
  font-size: 1.15rem;
  line-height: 1.35;
  color: var(--text);
}
.chead .meta {
  display: flex;
  gap: 10px;
  align-items: center;
  flex-wrap: wrap;
  font-size: 0.85rem;
}
.chead .meta .unit { color: var(--text-muted); }
.chead .chips {
  margin-top: 6px;
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}
.chip {
  padding: 2px 7px;
  border-radius: 4px;
  font-size: 0.75rem;
  font-weight: 600;
  background: var(--border);
  color: var(--text);
}
.chip.c26 { background: rgba(217, 119, 6, 0.2); color: #fde68a; border: 1px solid #d97706; }
.chip.c25 { background: rgba(13, 148, 136, 0.2); color: #99f6e4; border: 1px solid #0d9488; }
.chip.cie { background: rgba(220, 38, 38, 0.2); color: #fecaca; border: 1px solid #dc2626; }

.done-label {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 0.82rem;
  color: var(--text-muted);
  cursor: pointer;
  margin-left: auto;
}
details.ans {
  padding: 0;
}
details.ans summary {
  padding: 10px 20px;
  font-weight: 700;
  cursor: pointer;
  background: color-mix(in srgb, var(--surface) 95%, var(--border));
  color: var(--brand);
  border-bottom: 1px solid var(--border);
}
.abody {
  padding: 18px 20px 22px;
  font-size: 0.96rem;
}
.qv {
  background: color-mix(in srgb, var(--brand) 10%, transparent);
  border-left: 3px solid var(--brand);
  padding: 8px 14px;
  border-radius: 0 6px 6px 0;
  margin-bottom: 16px;
  font-size: 0.9rem;
}
.warn {
  background: color-mix(in srgb, var(--orange) 12%, transparent);
  border-left: 3px solid var(--orange);
  padding: 8px 14px;
  border-radius: 0 6px 6px 0;
  margin-top: 16px;
  font-size: 0.88rem;
}
.src {
  font-size: 0.8rem;
  color: var(--text-muted);
  margin-top: 8px;
}

/* EXAM DIAGRAM CONTAINER */
.exam-diag {
  margin: 18px 0 22px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--surface-alt);
  overflow: hidden;
}
.exam-diag .diag-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 14px;
  background: color-mix(in srgb, var(--surface) 80%, var(--border));
  border-bottom: 1px solid var(--border);
  font-size: 0.8rem;
}
.exam-diag .diag-tag {
  font-weight: 800;
  letter-spacing: 0.05em;
  color: var(--brand);
  text-transform: uppercase;
}
.exam-diag .diag-sub {
  color: var(--text-muted);
  font-style: italic;
}
.exam-diag .diag-canvas {
  padding: 16px;
  display: flex;
  justify-content: center;
  align-items: center;
  overflow-x: auto;
}
.exam-diag svg {
  max-width: 100%;
  height: auto;
  display: block;
}

/* Code and Table formatting */
pre {
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 14px;
  overflow-x: auto;
  font-size: 0.9rem;
  line-height: 1.5;
  color: var(--text);
}
code {
  background: var(--code-bg);
  color: var(--code-text);
  padding: 2px 6px;
  border-radius: 4px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.9em;
}
pre code {
  background: transparent;
  padding: 0;
  color: inherit;
}
table.data-table {
  width: 100%;
  border-collapse: collapse;
  margin: 14px 0;
  font-size: 0.9rem;
}
table.data-table th, table.data-table td {
  border: 1px solid var(--border);
  padding: 8px 12px;
}
table.data-table th { background: var(--surface-alt); color: var(--brand); }
</style>
</head>
<body>
<div class="wrap">
<header class="hero">
  <h1>Frontend Development using React JS (23ISAEC594) — CIE-1 Question Bank</h1>
  <p>Merged from <b>23ISAEC594 Semester End Examinations (Jan 2026)</b>, <b>Ramaiah CIE-1 Midterms (2025/2026)</b>, and faculty lecture syllabi. Ranked by historical frequency with verified solutions, code implementations, and hand-drawable exam diagrams.</p>
  <div class="scope-box">
    <b>Scope Included:</b> Unit 1 (SPA Philosophy, Virtual DOM vs Real DOM, Reconciliation, JSX Compilation & Babel, Components & Props, props.children, Unidirectional Data Flow, Declarative UI) and Unit 2 (State Management, useState with Objects/Arrays, Lifting State Up, Component Lifecycle & useEffect, Event Bubbling & SyntheticEvents, Controlled vs Uncontrolled Forms, Rules of Hooks).<br>
    <b>Exam Pattern:</b> 50 Marks total (SEE) / 15-20 Marks (CIE-1). Part-A 10 Objective/MCQ items (1M each), Part-B Descriptive/Coding questions (4M each).
  </div>
</header>

<div class="bar">
  <input type="text" id="searchBox" class="search-input" placeholder="Search topics (e.g. Virtual DOM, useEffect, useState, Babel)...">
  <div class="filters">
    <button class="btn active" data-filter="all">All</button>
    <button class="btn" data-filter="must">Must do (High Freq)</button>
    <button class="btn" data-filter="high">High</button>
    <button class="btn" data-filter="expand">Expand all</button>
    <button class="btn" data-filter="collapse">Collapse all</button>
  </div>
  <div class="counter"><span id="doneCount">0</span> / 20 topics done</div>
</div>

<h2>Frequency overview</h2>
<div class="freq-table-wrap">
<table class="freq-table">
  <thead>
    <tr>
      <th>#</th>
      <th>Topic</th>
      <th>Unit</th>
      <th>Times asked</th>
      <th>Exam appearances</th>
      <th>Avg marks</th>
    </tr>
  </thead>
  <tbody>
###OVERVIEW_TABLE###
  </tbody>
</table>
</div>

<div class="cards-wrap">
###ALL_CARDS###
</div>
</div>

<script>
document.addEventListener("DOMContentLoaded", function() {
  if (window.renderMathInElement) {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "$", right: "$", display: false},
        {left: "\\(", right: "\\)", display: false},
        {left: "\\[", right: "\\]", display: true}
      ],
      throwOnError: false,
      ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code", "svg"]
    });
  }

  // Interactive Search
  const searchBox = document.getElementById("searchBox");
  const cards = document.querySelectorAll(".card");
  const rows = document.querySelectorAll("table.freq-table tbody tr");

  searchBox.addEventListener("input", function() {
    const q = this.value.toLowerCase().trim();
    cards.forEach(c => {
      const match = c.innerText.toLowerCase().includes(q);
      c.style.display = match ? "" : "none";
    });
    rows.forEach(r => {
      const match = r.innerText.toLowerCase().includes(q);
      r.style.display = match ? "" : "none";
    });
  });

  // Filter Buttons
  const buttons = document.querySelectorAll(".btn[data-filter]");
  buttons.forEach(btn => {
    btn.addEventListener("click", function() {
      const f = this.dataset.filter;
      if (f === "expand") {
        document.querySelectorAll("details.ans").forEach(d => d.open = true);
        return;
      }
      if (f === "collapse") {
        document.querySelectorAll("details.ans").forEach(d => d.open = false);
        return;
      }
      buttons.forEach(b => b.classList.remove("active"));
      this.classList.add("active");

      cards.forEach(c => {
        if (f === "all" || c.dataset.tier === f) {
          c.style.display = "";
        } else {
          c.style.display = "none";
        }
      });
      rows.forEach(r => {
        if (f === "all" || r.dataset.tier === f) {
          r.style.display = "";
        } else {
          r.style.display = "none";
        }
      });
    });
  });

  // Done Checkboxes
  const checks = document.querySelectorAll("input[type=checkbox][data-k]");
  const doneCount = document.getElementById("doneCount");

  function updateDone() {
    let count = 0;
    checks.forEach(ch => {
      const k = "react_q_" + ch.dataset.k;
      if (ch.checked) count++;
      localStorage.setItem(k, ch.checked ? "1" : "0");
    });
    doneCount.textContent = count;
  }

  checks.forEach(ch => {
    const k = "react_q_" + ch.dataset.k;
    if (localStorage.getItem(k) === "1") {
      ch.checked = true;
    }
    ch.addEventListener("change", updateDone);
  });
  updateDone();
});
</script>
</body>
</html>"""

def generate_html(data):
    q_map = {q["id"]: q for q in data.get("questions", [])}
    # Insert special Q20
    q_map["react-mcq-all"] = {
        "id": "react-mcq-all",
        "question": "SEE Jan-2026 (23ISAEC594) Part-A 10 Diagnostic Objective Questions",
        "answer": SEE_MCQ_ANSWER,
        "source_citation": "Autonomous / VTU 23ISAEC594 Semester End Examinations (January 2026) Paper"
    }

    table_rows = []
    for cfg in REACT_TOPICS:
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

    exam_diagrams = get_react_exam_diagrams()
    cards_html = []
    for cfg in REACT_TOPICS:
        q_data = q_map.get(cfg["qid"], {})
        raw_ans = q_data.get("answer", "<p>Model answer in progress...</p>")
        citation = q_data.get("source_citation", "Official React Docs / Stoyan Stefanov / 23ISAEC594 Paper")
        chips_html = "".join([f'<span class="chip {p["cls"]}">{p["text"]}</span>' for p in cfg["papers"]])
        exam_diag = exam_diagrams.get(cfg["qid"], "")

        card = f"""<section class="card" id="{cfg['id']}" data-tier="{cfg['tier']}" data-unit="{cfg['unit']}">
<div class="chead">
  <div class="rank">{cfg['rank']}</div>
  <div class="ctitle">
    <h2>{cfg['title']}</h2>
    <div class="meta">
      <span class="badge {cfg['tier']}">Asked {cfg['times']} &middot; {cfg['tier'].upper()} DO</span>
      <span class="unit">{cfg['unit']}</span>
    </div>
    <div class="chips">
      {chips_html}
    </div>
  </div>
  <label class="done-label"><input type="checkbox" data-k="{cfg['id']}"> done</label>
</div>
<details class="ans" open>
  <summary>Answer</summary>
  <div class="abody">
    <p class="qv"><b>Variants asked:</b> {cfg['variants']}</p>
    {exam_diag}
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
    print(f"Loaded {len(data.get('questions', []))} questions from {REACT_JSON}")
    html_content = generate_html(data)# 

    with open(OUT_ROOT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_ROOT} ({len(html_content)} bytes)") (omitted to keep root clean - saved in materials folder)

    with open(OUT_MAT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_MAT} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
