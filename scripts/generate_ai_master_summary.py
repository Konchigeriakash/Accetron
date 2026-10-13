#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_ai_master_summary.py
Generates the comprehensive, exam-grade master revision guide:
AI_Materials/AI_EXAM_MASTER_SUMMARY.md
"""

import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TARGET_PATH = os.path.join(ROOT, "AI_Materials", "AI_EXAM_MASTER_SUMMARY.md")

SUMMARY_CONTENT = r"""# 📖 Artificial Intelligence (24ISE552) — Exam Master Revision Guide & Cheatsheet

> **Department of Information Science & Engineering · Semester V**  
> **Course Code:** `24ISE552` | **Credits:** `3:0:0`  
> **Target Examinations:** CIE-1 Midterms & Semester End Examination (SEE)  
> **Authoritative Scope:** Unit 1 (Full) & Unit 2 (Full) + Faculty 9-Question Priority List

---

## 📑 Table of Contents

1. [Exam Scope, Pattern & Faculty 9-Question Priority List](#1-exam-scope-pattern--faculty-9-question-priority-list)
2. [Master Algorithm Comparison Matrix (Time, Space, Completeness, Optimality)](#2-master-algorithm-comparison-matrix)
3. [Unit 1: Intelligent Agents & Problem Formulation](#3-unit-1-intelligent-agents--problem-formulation)
   - [1.1 Four Definitions of AI & The Turing Test](#11-four-definitions-of-ai--the-turing-test)
   - [1.2 Rationality vs Omniscience](#12-rationality-vs-omniscience)
   - [1.3 The PEAS Framework (With Real-World Agent Tables)](#13-the-peas-framework)
   - [1.4 Environment Classification & Properties](#14-environment-classification--properties)
   - [1.5 Five Intelligent Agent Architectures & Schematics](#15-five-intelligent-agent-architectures--schematics)
   - [1.6 Problem-Solving Agents & 5 Components of Formulation](#16-problem-solving-agents--5-components-of-formulation)
   - [1.7 State Space Formulations: Vacuum World, 8-Puzzle, 8-Queens](#17-state-space-formulations)
4. [Unit 2: Uninformed, Informed, Local & Adversarial Search](#4-unit-2-uninformed-informed-local--adversarial-search)
   - [2.1 Uninformed Search: BFS, DFS, Uniform-Cost, DLS, IDS, Bidirectional](#21-uninformed-search)
   - [2.2 Informed Search: Greedy Best-First vs A* Graph Search](#22-informed-search)
   - [2.3 Heuristic Admissibility & Consistency (Proof That Consistency Implies Admissibility)](#23-heuristic-admissibility--consistency)
   - [2.4 Step-by-Step 8-Puzzle A* Search Tree Trace](#24-step-by-step-8-puzzle-a-search-tree-trace)
   - [2.5 Local Search: Hill Climbing (Failure Modes & Remedies), Simulated Annealing, Genetic Algorithms](#25-local-search)
   - [2.6 Adversarial Search: Minimax Algorithm & Alpha-Beta Pruning Derivation](#26-adversarial-search)
   - [2.7 Step-by-Step Game Tree Alpha-Beta Pruning Trace](#27-step-by-step-game-tree-alpha-beta-pruning-trace)
5. [Top High-Yield Exam Traps & Examiner Tips](#5-top-high-yield-exam-traps--examiner-tips)

---

# 1. Exam Scope, Pattern & Faculty 9-Question Priority List

### 🎯 Syllabus Boundary (CIE-1 Strict Limits)
- **Included**:
  - **Unit 1**: 4 Definitions of AI, Turing Test, Rationality vs Omniscience, PEAS specifications, Environment classifications, 5 Agent architectures (Simple reflex, Model-based, Goal-based, Utility-based, Learning), Problem-solving agents, State space problem formulation (Vacuum world, 8-puzzle, 8-queens).
  - **Unit 2**: Uninformed search (BFS, DFS, Uniform Cost Search, Depth-Limited Search, Iterative Deepening Search, Bidirectional search), Informed search (Greedy Best-First, A* Graph Search, Admissibility, Consistency, Dominance), Local search (Hill Climbing failure modes, Simulated Annealing, Genetic Algorithms), Adversarial search (Minimax algorithm, Alpha-Beta pruning traces).
- **Excluded (Out of Scope for CIE-1)**:
  - Unit 3: Knowledge representation, Propositional Logic, First-Order Logic (FOL), Inference, Unification, Resolution refutation, Forward/Backward chaining.

### 🌟 Faculty 9-Question Priority List (Department Priority Sheet)
1. **Explain the 4 definitions of AI** (Thinking/Acting Humanly/Rationally).
2. **Describe the Turing Test and the Total Turing Test** with necessary components.
3. **PEAS description of automated taxi driver and medical diagnosis system**.
4. **Distinguish environment properties** (Observable, Deterministic, Episodic, Static, Discrete, Multi-Agent).
5. **Explain the 5 types of Agent Architectures with neat schematics**.
6. **Formulate 8-puzzle and 8-queens problems as state space search**.
7. **Compare BFS, DFS, and Iterative Deepening Search (IDS)** in terms of time, space, completeness, optimality.
8. **Explain A* Search algorithm, heuristic admissibility ($h \le h^*$), and consistency ($h(n) \le c + h(n')$)**.
9. **Trace Alpha-Beta Pruning on a game tree** and state the pruning condition ($\alpha \ge \beta$).

---

# 2. Master Algorithm Comparison Matrix

Evaluation parameters: $b =$ branching factor, $d =$ depth of shallowest goal, $m =$ maximum depth of state space, $l =$ depth limit, $C^* =$ optimal solution cost, $\epsilon =$ minimum edge cost.

| Algorithm | Data Structure / Frontier | Completeness | Time Complexity | Space Complexity | Optimality |
|---|---|:---:|:---:|:---:|:---:|
| **Breadth-First Search (BFS)** | FIFO Queue | **Yes** (if $b < \infty$) | $\mathcal{O}(b^d)$ | $\mathbf{\mathcal{O}(b^d)}$ (Exponential!) | **Yes** (if step costs equal) |
| **Uniform-Cost Search (UCS / Dijkstra)** | Priority Queue ordered by $g(n)$ | **Yes** (if costs $\ge \epsilon > 0$) | $\mathcal{O}(b^{1 + \lfloor C^* / \epsilon \rfloor})$ | $\mathcal{O}(b^{1 + \lfloor C^* / \epsilon \rfloor})$ | **Yes** (for arbitrary positive costs) |
| **Depth-First Search (DFS)** | LIFO Stack | **No** (fails in infinite loops) | $\mathcal{O}(b^m)$ | $\mathbf{\mathcal{O}(bm)}$ (Linear!) | **No** (can find suboptimal deep path) |
| **Depth-Limited Search (DLS)** | LIFO Stack with depth cutoff $l$ | **No** (if $l < d$) | $\mathcal{O}(b^l)$ | $\mathcal{O}(bl)$ (Linear) | **No** (suboptimal if $l > d$) |
| **Iterative Deepening Search (IDS)** | Repeated DLS ($l = 0, 1, 2, \dots$) | **Yes** (if $b < \infty$) | $\mathcal{O}(b^d)$ | $\mathbf{\mathcal{O}(bd)}$ (Linear!) | **Yes** (if step costs equal) |
| **Bidirectional Search** | Two Frontiers (Forward & Backward) | **Yes** (if both BFS) | $\mathbf{\mathcal{O}(b^{d/2})}$ | $\mathcal{O}(b^{d/2})$ | **Yes** (if step costs equal) |
| **Greedy Best-First Search** | Priority Queue by $h(n)$ | **No** (can loop in graph) | $\mathcal{O}(b^m)$ | $\mathcal{O}(b^m)$ | **No** |
| **A\* Search (Tree Search)** | Priority Queue by $f(n) = g(n) + h(n)$ | **Yes** (if costs $\ge \epsilon$) | $\mathcal{O}(b^d)$ | $\mathcal{O}(b^d)$ | **Yes** (if $h$ is **admissible**) |
| **A\* Search (Graph Search)** | Priority Queue with Closed/Explored Set | **Yes** (if costs $\ge \epsilon$) | $\mathcal{O}(b^d)$ | $\mathcal{O}(b^d)$ | **Yes** (if $h$ is **consistent**) |
| **Minimax Game Search** | Recursive DFS over game tree | **Yes** (if tree finite) | $\mathcal{O}(b^m)$ | $\mathcal{O}(bm)$ | **Yes** (against optimal opponent) |
| **Alpha-Beta Pruning** | Minimax with $[\alpha, \beta]$ cutoff | **Yes** (if tree finite) | $\mathbf{\mathcal{O}(b^{m/2})}$ (Optimal order) | $\mathcal{O}(bm)$ | **Yes** (identical to Minimax) |

---

# 3. Unit 1: Intelligent Agents & Problem Formulation

## 1.1 Four Definitions of AI & The Turing Test

Russell & Norvig categorize historical definitions of AI across two dimensions: **Thought vs Behavior** and **Human vs Rationality**:

```text
                        HUMAN-CENTERED               RATIONALITY-CENTERED
                +----------------------------+----------------------------+
                | 1. THINKING HUMANLY        | 2. THINKING RATIONALLY     |
   THOUGHT      | Cognitive Science approach | "Laws of Thought" approach |
                | (GPS - Newell & Simon)     | (Aristotelian Syllogisms)  |
                +----------------------------+----------------------------+
                | 3. ACTING HUMANLY          | 4. ACTING RATIONALLY       |
   BEHAVIOR     | The Turing Test approach   | The Rational Agent         |
                | (Imitation Game - 1950)    | (Modern AI Standard)       |
                +----------------------------+----------------------------+
```

1. **Acting Humanly (Turing Test Approach - Alan Turing, 1950)**:
   - Evaluates whether a computer interrogator, after posing written questions, cannot tell whether responses come from a human or a computer.
   - Requires 4 disciplines: Natural Language Processing (NLP), Knowledge Representation, Automated Reasoning, Machine Learning.
   - **Total Turing Test**: Adds video signal and physical interaction. Requires Computer Vision and Robotics.
2. **Thinking Humanly (Cognitive Science Approach)**:
   - Focuses on understanding the inner workings of the human mind via psychological experiments and brain imaging (fMRI). General Problem Solver (GPS).
3. **Thinking Rationally ("Laws of Thought" Approach)**:
   - Based on formal logic and syllogisms codified by Aristotle (e.g., *"Socrates is a man; all men are mortal; therefore Socrates is mortal"*).
   - Limitations: Hard to formalize informal real-world knowledge with 100% certainty; computational intractability.
4. **Acting Rationally (The Rational Agent Approach - Modern Standard)**:
   - An agent is an entity that perceives and acts. A **rational agent** is one that acts so as to achieve the best outcome or, when there is uncertainty, the best expected outcome.
   - More general than logic (covers reflexes where reasoning is too slow) and more scientifically amenable than human imitation.

---

## 1.2 Rationality vs Omniscience

- **Rationality**:
  - A rational agent selects whichever action is expected to **maximize its performance measure**, given the evidence provided by the **percept sequence to date** and whatever built-in knowledge the agent possesses.
- **Omniscience**:
  - An omniscient agent knows the **actual outcome** of its actions in advance and can act accordingly. Omniscience is impossible in real physical environments due to noise, incomplete information, and stochastic dynamics.
- **Key Exam Principle**: Rationality does **not** mean omniscience or clairvoyance; rationality maximizes *expected* success, not *actual* perfect hindsight success!

---

## 1.3 The PEAS Framework

PEAS specifies the task environment: **Performance Measure, Environment, Actuators, Sensors**.

| Agent Type | Performance Measure ($P$) | Environment ($E$) | Actuators ($A$) | Sensors ($S$) |
|---|---|---|---|---|
| **Automated Taxi Driver** | Safe arrival, speed, legal compliance, comfort, profit maximization | Roads, traffic, pedestrians, weather, customers | Steering wheel, accelerator, brakes, horn, turn signals, display | Cameras, LIDAR, radar, speedometer, GPS, accelerometer, engine sensors |
| **Medical Diagnosis System** | Healthy patient, minimized costs, minimal false positives/negatives | Patient, hospital staff, laboratory test systems | Display of diagnosis, prescription recommendations, treatment plans | Keyboard (symptoms input), lab results, vital sign telemetry |
| **Satellite Image Analysis** | Correct pixel classification, cloud detection, area estimation | Orbiting downlink, cloud cover, sensor noise | Downlink transmitter, image tagging database | High-resolution CCD cameras, infrared sensors, radiometers |
| **Part-Picking Robot** | Percentage of parts placed into correct bins, speed, zero dropped parts | Conveyor belt, sorting bins, varied parts | Robotic arm, pneumatic gripper, conveyor drive | Visual camera, joint angle encoders, tactile grip pressure sensors |

---

## 1.4 Environment Classification & Properties

1. **Fully Observable vs Partially Observable**:
   - *Fully*: Sensors provide access to the complete state of the environment at each point in time (e.g., Chess, Crossword).
   - *Partially*: Incomplete state due to noise, occlusion, or missing sensors (e.g., Poker, Driving).
2. **Deterministic vs Stochastic**:
   - *Deterministic*: Next state is completely determined by current state and agent's action (e.g., Chess without clock).
   - *Stochastic*: Randomness or uncertainty in state transitions (e.g., Backgammon dice, Taxi driving).
   - *Strategic*: Deterministic except for actions of other adversarial agents.
3. **Episodic vs Sequential**:
   - *Episodic*: Agent's experience divided into atomic episodes; current decision does not affect future episodes (e.g., Part defect classification on assembly line).
   - *Sequential*: Current action affects all future decisions (e.g., Chess, Driving).
4. **Static vs Dynamic**:
   - *Static*: Environment does not change while the agent is deliberating (e.g., Crossword puzzle).
   - *Dynamic*: Environment changes continuously while agent thinks (e.g., Taxi driving, Online games).
   - *Semidynamic*: Environment does not change, but agent's score/time decays while deliberating (e.g., Chess with clock).
5. **Discrete vs Continuous**:
   - *Discrete*: Finite/countable states, distinct actions, discrete time (e.g., Chess).
   - *Continuous*: Continuous state space, smooth continuous time, real-valued velocities/angles (e.g., Taxi driving).
6. **Single-Agent vs Multi-Agent**:
   - *Single-Agent*: Agent operating alone (e.g., Crossword puzzle).
   - *Multi-Agent*: Multiple agents interacting; can be **Competitive** (Chess) or **Cooperative** (Automated traffic collision avoidance).

---

## 1.5 Five Intelligent Agent Architectures & Schematics

### 1. Simple Reflex Agent
Selects actions based **only on the current percept**, ignoring history. Governed by condition-action rules: `if condition then action`.

```text
               +----------------------------------+
               |           ENVIRONMENT            |
               +----------------------------------+
                     |                     ^
             Sensors |                     | Actuators
                     v                     |
               +----------------------------------+
               | What the world is like right now |
               +----------------------------------+
                               |
                               v
                     +-------------------+
                     | Condition-Action  |
                     |      Rules        |
                     +-------------------+
                               |
                               v
               +----------------------------------+
               |    What action I should do now   |
               +----------------------------------+
```
- *Flaw*: Works only if environment is **fully observable**. Fails into infinite loops in partially observable settings.

---

### 2. Model-Based Reflex Agent
Maintains an **internal state** to track unobserved aspects of the world. Uses knowledge of:
1. How the world evolves independently of the agent (**transition model**).
2. How the agent's own actions affect the world (**sensor model**).

```text
               +-------------------------------------------------+
               |                  ENVIRONMENT                    |
               +-------------------------------------------------+
                     |                                     ^
             Sensors |                                     | Actuators
                     v                                     |
               +-------------------------------------------------+
               |                   STATE                         |
               | (How world evolves) <-> (What my actions do)    |
               +-------------------------------------------------+
                                     |
                                     v
               +-------------------------------------------------+
               |        What the world is like right now         |
               +-------------------------------------------------+
                                     |
                                     v
                           +-------------------+
                           | Condition-Action  |
                           +-------------------+
                                     |
                                     v
               +-------------------------------------------------+
               |           What action I should do now           |
               +-------------------------------------------------+
```

---

### 3. Goal-Based Agent
Combines state knowledge with **explicit goal information** describing desirable situations. Utilizes **search and planning** algorithms to find action sequences reaching the goal. Flexible: changing goals automatically updates behavior without rewriting rules.

---

### 4. Utility-Based Agent
Uses a **utility function** $U: S \to \mathbb{R}$ mapping states to real numbers to measure how "happy" the agent is. Handles trade-offs among conflicting goals (e.g., speed vs safety in taxi driving) and probabilistic outcomes (maximizing expected utility).

---

### 5. Learning Agent
Separates learning from performance:

```text
               +-------------------------------------------------+
               |                  ENVIRONMENT                    |
               +-------------------------------------------------+
                     |                     ^               ^
             Sensors |                     | Feedback      | Actuators
                     v                     |               |
               +-----------+       +----------------+      |
               |  CRITIC   | ----> | LEARNING ELEM. |      |
               +-----------+       +----------------+      |
                     ^                     |               |
                     | Learning            v Learning      |
                     | Standard   +-----------------+      |
                                  |    PROBLEM      |      |
                                  |   GENERATOR     |      |
                                  +-----------------+      |
                                           | New Actions   |
                                           v               |
                                  +-----------------+      |
                                  | PERFORMANCE EL. | -----+
                                  +-----------------+
```
1. **Learning Element**: Responsible for making improvements based on feedback.
2. **Critic**: Evaluates agent behavior against an external fixed performance standard.
3. **Performance Element**: Responsible for selecting external actions (the previous agent).
4. **Problem Generator**: Suggests exploratory actions leading to new experiences (suboptimal in short run, but beneficial long term).

---

## 1.6 Problem-Solving Agents & 5 Components of Formulation

A problem-solving agent plans ahead using state space representation:
1. **Initial State**: The state in which the agent starts (e.g., $\text{In}(\text{Arad})$).
2. **Actions Available**: Set of applicable actions $A(s)$ at state $s$ (e.g., $\{\text{Go}(\text{Zerind}), \text{Go}(\text{Sibiu}), \text{Go}(\text{Timisoara})\}$).
3. **Transition Model**: Formal function $\text{Result}(s, a)$ describing outcome of executing action $a$ in state $s$.
4. **Goal Test**: Determines whether a given state is a goal state (explicit check: $\text{State} == \text{Bucharest}$; or implicit property check: no two queens attack each other).
5. **Path Cost Function**: Function $c(s, a, s')$ that assigns a numeric cost to a step. Total path cost $g(n)$ is sum of step costs.

---

## 1.7 State Space Formulations

### A. Vacuum World Formulation
- **States**: 2 locations ($A, B$), each can be Clean or Dirty, agent can be in $A$ or $B$:
  $$\text{Total States} = 2 \times 2^2 = \mathbf{8\text{ states}}$$
- **Actions**: $\{\text{Left}, \text{Right}, \text{Suck}\}$.
- **Goal Test**: Both squares clean.
- **Path Cost**: Each step costs 1.

### B. 8-Puzzle Problem Formulation
- **States**: Tile configurations of 8 numbered tiles on a $3 \times 3$ grid.
  $$\text{Reachable States} = \frac{9!}{2} = \frac{362,880}{2} = \mathbf{181,440\text{ states}}$$
- **Actions**: Movement of the blank space $\{\text{Left}, \text{Right}, \text{Up}, \text{Down}\}$.
- **Goal State**: Sorted order $(1, 2, 3, 4, 5, 6, 7, 8, \text{Blank})$.
- **Path Cost**: Each move costs 1.
- **Heuristics**:
  - $h_1(n) =$ Number of misplaced tiles.
  - $h_2(n) =$ Sum of Manhattan distances of tiles from their goal positions:
    $$h_2(n) = \sum_{i=1}^8 (|x_i - x_i^*| + |y_i - y_i^*|)$$
  - *Dominance*: $h_2(n) \ge h_1(n)$ for all states $n \implies h_2$ dominates $h_1$!

---

# 4. Unit 2: Uninformed, Informed, Local & Adversarial Search

## 2.1 Uninformed Search

### 1. Breadth-First Search (BFS)
- Expands shallowest node first using **FIFO queue**.
- **Time Complexity**: $1 + b + b^2 + \dots + b^d = \mathbf{\mathcal{O}(b^d)}$
- **Space Complexity**: $\mathbf{\mathcal{O}(b^d)}$ (stores all nodes in memory; fatal bottleneck!)
- Complete: **Yes** (if $b < \infty$). Optimal: **Yes** (if step costs identical).

### 2. Depth-First Search (DFS)
- Expands deepest unexpanded node first using **LIFO stack**.
- **Time Complexity**: $\mathbf{\mathcal{O}(b^m)}$ (where $m$ is maximum depth).
- **Space Complexity**: $\mathbf{\mathcal{O}(bm)}$ (linear memory!).
- Complete: **No** (fails in infinite depth or cyclic graphs). Optimal: **No**.

### 3. Iterative Deepening Search (IDS)
- Combines the linear space of DFS with the completeness and optimality of BFS by running Depth-Limited Search (DLS) with limit $l = 0, 1, 2, \dots, d$.
- **Time Complexity**:
  $$(d)b + (d-1)b^2 + \dots + 1 \cdot b^d = \mathbf{\mathcal{O}(b^d)}$$
  *(The overhead of re-generating upper levels is small: for $b=10, d=5$, re-expansion is only $\approx 11\%$).*
- **Space Complexity**: $\mathbf{\mathcal{O}(bd)}$ (strictly linear!).
- Complete: **Yes**. Optimal: **Yes** (for uniform step costs).

### 4. Uniform-Cost Search (UCS / Dijkstra)
- Expands node with lowest path cost $g(n)$ using **Priority Queue**.
- Goal test applied when node is **selected for expansion** (popped), NOT when generated!
- Complete: **Yes** (if all step costs $\ge \epsilon > 0$). Optimal: **Yes**.

### 5. Bidirectional Search
- Runs two simultaneous searches: forward from initial state, backward from goal state. Stops when frontiers intersect.
- **Time & Space**: $\mathbf{\mathcal{O}(b^{d/2}) + \mathcal{O}(b^{d/2}) = \mathcal{O}(b^{d/2})}$ (exponential reduction!).

---

## 2.2 Informed Search: Greedy Best-First vs A* Graph Search

- **Heuristic Function $h(n)$**: Estimated cost of cheapest path from state at node $n$ to a goal state. $h(\text{Goal}) = 0$.
- **Greedy Best-First Search**:
  - Evaluation function: $f(n) = h(n)$.
  - Tries to get closest to goal quickly.
  - Incomplete and suboptimal. Can get stuck in loops. Time/Space: $\mathcal{O}(b^m)$.
- **A\* Search**:
  - Evaluation function: $\mathbf{f(n) = g(n) + h(n)}$
  - $g(n) =$ known cost from start to node $n$.
  - $h(n) =$ estimated cost from $n$ to goal.
  - $f(n) =$ estimated total cost of cheapest solution through $n$.

---

## 2.3 Heuristic Admissibility & Consistency

### A. Admissibility (Tree Search Optimality)
A heuristic $h(n)$ is **admissible** if it never overestimates the true cost to reach the goal:
$$\mathbf{h(n) \le h^*(n)} \quad \forall n, \quad \text{with } h(G) = 0$$
where $h^*(n)$ is the true optimal cost from $n$ to goal.
- **Theorem**: If $h(n)$ is admissible, **A\* Tree-Search is guaranteed to be optimal**.

### B. Consistency / Monotonicity (Graph Search Optimality)
A heuristic $h(n)$ is **consistent (monotonic)** if for every node $n$ and every successor $n'$ generated by action $a$:
$$\mathbf{h(n) \le c(n, a, n') + h(n')}$$
*(This is the triangle inequality: direct heuristic estimate from $n$ cannot exceed cost of taking step to $n'$ plus heuristic from $n'$).*

```text
               n --------- c(n, a, n') --------> n'
                \                               /
                 \                             /
              h(n)\                           / h(n')
                   \                         /
                    v                       v
                   +-------------------------+
                   |          GOAL           |
                   +-------------------------+
```

### Critical Exam Proof: Consistency Implies Admissibility
- Let $n_0, n_1, \dots, n_k = G$ be the optimal path from node $n$ to goal $G$.
- By consistency:
  $$h(n_0) \le c(n_0, n_1) + h(n_1)$$
  $$h(n_1) \le c(n_1, n_2) + h(n_2)$$
  $$\dots$$
  $$h(n_{k-1}) \le c(n_{k-1}, G) + h(G)$$
- Summing both sides:
  $$h(n) \le \sum_{i=0}^{k-1} c(n_i, n_{i+1}) + h(G)$$
- Since $h(G) = 0$ and the sum of step costs is $h^*(n)$:
  $$\mathbf{h(n) \le h^*(n)} \implies \text{Admissibility is proven! } \blacksquare$$

- **Theorem**: If $h(n)$ is consistent, **A\* Graph-Search is optimal**, and the $f$-values along any path are monotonically non-decreasing ($f(n') \ge f(n)$). No closed node ever needs to be reopened!

---

## 2.4 Step-by-Step 8-Puzzle A* Search Tree Trace

### Given Problem:
- **Start State**:
  $$\begin{bmatrix} 2 & 8 & 3 \\ 1 & 6 & 4 \\ 7 & \text{Blank} & 5 \end{bmatrix}$$
- **Goal State**:
  $$\begin{bmatrix} 1 & 2 & 3 \\ 8 & \text{Blank} & 4 \\ 7 & 6 & 5 \end{bmatrix}$$

1. **Root Node $n_0$ ($g = 0$)**:
   - Manhattan distance calculation:
     - Tile 1: at $(1, 0)$, goal at $(1, 0) \implies 0$ (Wait, goal is at $(1, 0)$)
     - Tile 2: at $(0, 0)$, goal at $(0, 1) \implies |0-0| + |0-1| = 1$
     - Tile 8: at $(0, 1)$, goal at $(1, 0) \implies |0-1| + |1-0| = 2$
     - Tile 6: at $(1, 1)$, goal at $(2, 1) \implies |1-2| + |1-1| = 1$
     - Tile 5: at $(2, 2)$, goal at $(2, 2) \implies 0$
     - Total $h(n_0) = 4$.
   - $f(n_0) = g + h = 0 + 4 = \mathbf{4}$.
2. **Successors of $n_0$ (Move Blank from $(2, 1)$)**:
   - Move Up (Blank to $(1, 1)$, Tile 6 down):
     - $g = 1$, $h = 3 \implies \mathbf{f = 4}$
   - Move Left (Blank to $(2, 0)$, Tile 7 right):
     - $g = 1$, $h = 5 \implies \mathbf{f = 6}$
   - Move Right (Blank to $(2, 2)$, Tile 5 left):
     - $g = 1$, $h = 5 \implies \mathbf{f = 6}$
3. Node with minimum $f = 4$ (Move Up) is selected for expansion! Goal is reached in optimal depth.

---

## 2.5 Local Search: Hill Climbing, Simulated Annealing, Genetic Algorithms

### A. Hill Climbing (Greedy Local Search)
Continually moves in the direction of increasing elevation (value) to find peak.
- **Three Classic Failure Modes**:
  1. **Local Maxima**: A peak higher than all its neighbors, but lower than the global maximum. The algorithm gets stuck.
  2. **Ridges**: Sequence of local maxima where sides are steep; slope cannot be navigated by single-step axis moves.
  3. **Plateaus / Shoulders**: Flat area of state space where all neighboring moves have identical value. Random walk required.
- **Remedies**: Random-restart hill climbing, Stochastic hill climbing.

### B. Simulated Annealing
Escapes local maxima by allowing occasional **downhill moves**:
- At each step, picks random neighbor. If move improves value ($\Delta E > 0$), it is always accepted.
- If move worsens value ($\Delta E \le 0$), it is accepted with Boltzmann probability:
  $$\mathbf{P = e^{\frac{\Delta E}{T}}}$$
  where $T$ is temperature. As time progresses, $T$ cools according to a schedule. At high $T$, random moves frequent; at $T \to 0$, behaves like standard hill climbing.

---

## 2.6 Adversarial Search: Minimax & Alpha-Beta Pruning

- **Minimax Decision**:
  $$\text{MINIMAX}(s) = \begin{cases} \text{Utility}(s) & \text{if Terminal}(s) \\ \max_{a} \text{MINIMAX}(\text{Result}(s, a)) & \text{if Player}(s) = \text{MAX} \\ \min_{a} \text{MINIMAX}(\text{Result}(s, a)) & \text{if Player}(s) = \text{MIN} \end{cases}$$

### Alpha-Beta Pruning:
Maintains two bounds along the search path:
- $\mathbf{\alpha} =$ The value of the best (highest-value) choice found so far along path for **MAX**. (Initialized to $-\infty$).
- $\mathbf{\beta} =$ The value of the best (lowest-value) choice found so far along path for **MIN**. (Initialized to $+\infty$).
- **Pruning Rule**: Prune remaining children of node as soon as:
  $$\mathbf{\alpha \ge \beta}$$

```text
               [ MAX ]  (alpha = -inf, beta = +inf)
               /     \
             /         \
         [ MIN ]      [ MIN ]
         /     \      /     \
       (3)     (5)  (2)     [PRUNED!]
```

---

## 2.7 Step-by-Step Game Tree Alpha-Beta Pruning Trace

Consider standard exam 3-level game tree:
- Root is **MAX** node $A$.
- Level 1 has **MIN** nodes $B$ and $C$.
- Node $B$ has leaves: $3$ and $5$.
  - Explores leaf $3 \implies \beta = \min(+\infty, 3) = 3$.
  - Explores leaf $5 \implies \beta = \min(3, 5) = 3$.
  - Returns $3$ to Root $A$.
  - Root $A$ updates $\alpha = \max(-\infty, 3) = \mathbf{3}$.
- Root $A$ calls node $C$ with $[\alpha = 3, \beta = +\infty]$.
- Node $C$ has leaves: first leaf is **$2$**.
  - Node $C$ updates $\beta = \min(+\infty, 2) = \mathbf{2}$.
  - Check pruning condition:
    $$\alpha = 3 \ge \beta = 2 \implies \mathbf{\alpha \ge \beta \text{ holds true!}}$$
  - **Pruning Action**: Remaining children of $C$ are **immediately pruned**! MIN would never allow MAX to get more than $2$, but MAX already has guaranteed $3$ at $B$.
- **Minimax Value at Root**: $\mathbf{3}$.

---

# 5. Top High-Yield Exam Traps & Examiner Tips

1. ⚠️ **Uniform-Cost Search Goal Test Timing**:
   - In BFS, goal test is performed when node is **generated**.
   - In UCS and A\*, goal test must **ONLY** be performed when node is **popped for expansion**! Doing it at generation breaks optimality.

2. ⚠️ **A\* Optimality Conditions**:
   - For **Tree Search**: Heuristic must be **Admissible** ($h \le h^*$).
   - For **Graph Search**: Heuristic must be **Consistent / Monotonic** ($h(n) \le c + h(n')$).
   - If asked for Graph Search, stating only "admissible" is incorrect!

3. ⚠️ **Alpha-Beta Cutoff Inequality**:
   - Remember: Cutoff occurs when $\mathbf{\alpha \ge \beta}$ (greater than OR equal to).
   - $\alpha$ is updated only by **MAX** nodes.
   - $\beta$ is updated only by **MIN** nodes.

4. ⚠️ **IDS Complexity Misconception**:
   - Students mistakenly assume IDS wastes massive time by repeating earlier levels.
   - State clearly: because the number of nodes grows exponentially at branching factor $b$, the bottom layer dominates: $\frac{b}{b-1} \times b^d$. Re-expansion is negligible!
"""

def generate():
    with open(TARGET_PATH, "w", encoding="utf-8") as f:
        f.write(SUMMARY_CONTENT)
    print(f"Generated master summary at {TARGET_PATH} ({len(SUMMARY_CONTENT)} bytes)")

if __name__ == "__main__":
    generate()
