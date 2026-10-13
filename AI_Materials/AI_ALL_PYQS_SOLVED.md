# 📘 Artificial Intelligence (24ISE552) — Complete Solved PYQ Bank

> **Department of Information Science & Engineering · Semester V**  
> **CIE-1 & Semester-End Examination Preparation Kit**  
> Includes all **22 in-scope exam questions** categorized across Unit 1 and Unit 2 with verified step-by-step model answers, search tree traces, and textbook citations.

---

## 📑 Question Navigation Index

| Q# | Unit | Marks | Priority | Exam Occurrences | Question Summary |
|---|:---:|:---:|:---:|---|---|
| [1](#ai-q01) | Unit 1 | 5M | **High** | CIE-1 2025, SEE JAN 2026, SEE 2025, Faculty Priority Photo (Q1) | What is Artificial Intelligence? Explain the four major dimension... |
| [2](#ai-q02) | Unit 1 | 5M | **High** | Faculty Priority Photo (Q2), CIE-1 2025 | What are the types of AI? Explain both classification schemes (by... |
| [3](#ai-q03) | Unit 1 | 5M | **High** | Faculty Priority Photo (Q3), SEE JAN 2026 | What is the difference between AI, Machine Learning (ML), and Dee... |
| [4](#ai-q04) | Unit 1 | 4M | **High** | Faculty Priority Photo (Q4) | Discuss major real-world applications of Artificial Intelligence. |
| [5](#ai-q05) | Unit 1 | 5M | **High** | Faculty Priority Photo (Q5), SEE JAN 2026, SEE 2025 | What is an intelligent agent? Describe the structure of a simple ... |
| [6](#ai-q06) | Unit 1 | 4M | **High** | Faculty Priority Photo (Q6) | What are sensors and actuators? Give examples across robotic, sof... |
| [7](#ai-q07) | Unit 1 | 5M | **High** | Faculty Priority Photo (Q7), SEE 2025 | What is a rational agent? Explain the four factors that determine... |
| [8](#ai-q08) | Unit 1 | 8M | **High** | Faculty Priority Photo (Q8), CIE-1 2025, SEE JAN 2026 | Discuss the different types of intelligent agent architectures (S... |
| [9](#ai-q09) | Unit 1 | 5M | **High** | Faculty Priority Photo (Q9) | What is the difference between supervised and unsupervised learni... |
| [10](#ai-q10) | Unit 1 | 6M | **High** | CIE-1 2025, SEE JAN 2026 | Formulate the PEAS (Performance Measure, Environment, Actuators, ... |
| [11](#ai-q11) | Unit 1 | 6M | **High** | CIE-1 2025, SEE 2025 | Illustrate with a schematic diagram the working principle of a Si... |
| [12](#ai-q12) | Unit 2 | 6M | **High** | CIE-1 2025, SEE JAN 2026 | Explain how Bidirectional Search is efficient compared to BFS and... |
| [13](#ai-q13) | Unit 2 | 6M | **High** | CIE-1 2025, SEE 2025, SEE JAN 2026 | Solve the 8-puzzle problem using A* search algorithm. Given Start... |
| [14](#ai-q14) | Unit 2 | 6M | **High** | CIE-1 2025, SEE JAN 2026, SEE 2025 | Apply Minimax algorithm on the following game tree to compute the... |
| [15](#ai-q15) | Unit 2 | 6M | **High** | CIE-1 2025 | Explain Alpha-Beta Pruning. Define the terms alpha and beta, stat... |
| [16](#ai-q16) | Unit 2 | 6M | **High** | CIE-1 2025 | Why is uninformed search known as blind search? Explain Uniform C... |
| [17](#ai-q17) | Unit 2 | 6M | **High** | SEE JAN 2026 | Compare Breadth-First Search (BFS), Depth-First Search (DFS), and... |
| [18](#ai-q18) | Unit 2 | 6M | **High** | SEE 2024, SEE 2025 | What is an admissible heuristic? What is a consistent (monotonic)... |
| [19](#ai-q19) | Unit 2 | 6M | **Medium** | SEE 2024 | Explain the Hill-Climbing search algorithm and discuss the three ... |
| [20](#ai-q20) | Unit 2 | 5M | **Medium** | SEE 2025 | Describe the Genetic Algorithm (GA) approach to local search. Exp... |
| [21](#ai-q21) | Unit 1 | 5M | **Medium** | SEE JAN 2026 | An online chess-playing system competes against human grandmaster... |
| [22](#ai-q22) | Unit 2 | 5M | **Medium** | SEE 2025 | How can Artificial Intelligence solve the Tic-Tac-Toe problem? Ex... |

---


# 🏛️ Unit 1: Introduction to AI, Intelligent Agents, PEAS Framework & Problem Formulation

---

### <a id="ai-q01"></a>Question 1 [AI-Q01]: What is Artificial Intelligence? Explain the four major dimensions/approaches used to define AI systems (Acting Humanly, Thinking Humanly, Thinking Rationally, Acting Rationally).

- **Unit:** Unit 1 | **Marks:** 5 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE JAN 2026, SEE 2025, Faculty Priority Photo (Q1)
- **Textbook Citation:** *Russell & Norvig, AIMA 4th ed., Chapter 1.1, pp. 1–5*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definition of Artificial Intelligence

**Artificial Intelligence (AI)** is the branch of computer science dedicated to creating software systems or hardware machines capable of performing tasks that typically require human intelligence, such as visual perception, speech recognition, reasoning, decision-making, and general problem-solving.

#### 2. Four Approaches to AI (Russell & Norvig 2x2 Matrix)

| Dimension | Human-Centered (Empirical Science) | Rationality-Centered (Ideal Standard) |
| --- | --- | --- |
| **Thinking** | **Thinking Humanly (Cognitive Science):**Determining how the human mind thinks through psychological experiments and brain neuroimaging, then replicating that cognition in computer programs. | **Thinking Rationally ("Laws of Thought"):**Codifying right thinking through formal deductive logic (Aristotelian syllogisms). If premises are true, conclusions must be true. |
| **Acting** | **Acting Humanly (The Turing Test):**Creating machines that perform behaviors that would be considered intelligent if done by humans (Turing, 1950). Requires NLP, knowledge representation, automated reasoning, and machine learning. | **Acting Rationally (Rational Agents):**Designing computational agents that act to achieve the best outcome (or best expected outcome when uncertain). Modern AI focuses primarily on this approach! |

---

### <a id="ai-q02"></a>Question 2 [AI-Q02]: What are the types of AI? Explain both classification schemes (by capability and by functionality).

- **Unit:** Unit 1 | **Marks:** 5 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty Priority Photo (Q2), CIE-1 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 1; Faculty Slide Deck AI-Intelligent_Agents.pdf*

#### 💡 Model Answer & Technical Analysis:

#### 1. Classification by Capability

- **Narrow / Weak AI (ANI):** AI trained and specialized for a single dedicated task. It excels in its domain but cannot generalize outside it.
*Examples:* Apple Siri, Google Translate, AlphaGo, Tesla Autopilot. (All existing AI today is Narrow AI).
- **General / Strong AI (AGI):** Hypothetical AI possessing human-level cognitive capabilities across any intellectual task, capable of reasoning, abstract thinking, and transfer learning across domains.
- **Super AI (ASI):** Theoretical future AI surpassing human intelligence across all disciplines, including scientific creativity, emotional intelligence, and social skills.

#### 2. Classification by Functionality (Hintze's Classification)

- **Type 1: Reactive Machines:** Purely reactive; no memory or past experience used for decisions (e.g. IBM Deep Blue).
- **Type 2: Limited Memory:** Can look into the past for short intervals to make current decisions (e.g. self-driving cars monitoring recent vehicle velocities).
- **Type 3: Theory of Mind:** (Under research) AI that understands that humans and other entities have thoughts, emotions, and beliefs affecting their behavior.
- **Type 4: Self-Aware AI:** (Hypothetical) AI possessing conscious awareness of self and internal states.

---

### <a id="ai-q03"></a>Question 3 [AI-Q03]: What is the difference between AI, Machine Learning (ML), and Deep Learning (DL)?

- **Unit:** Unit 1 | **Marks:** 5 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty Priority Photo (Q3), SEE JAN 2026
- **Textbook Citation:** *Russell & Norvig, Chapter 1; Goodfellow et al., Deep Learning (MIT Press)*

#### 💡 Model Answer & Technical Analysis:

#### 1. Hierarchical Relationship (Concentric Circles)

Deep Learning is a subset of Machine Learning, which in turn is a subset of the broader field of Artificial Intelligence.

#### 2. Comparison Table

| Parameter | Artificial Intelligence (AI) | Machine Learning (ML) | Deep Learning (DL) |
| --- | --- | --- | --- |
| **Scope** | Broad umbrella concept of machines performing tasks requiring human intelligence. | Subfield of AI focusing on algorithms that learn patterns from data without explicit rule programming. | Subfield of ML based on multi-layered Artificial Neural Networks (ANNs). |
| **Data Dependency** | Works on rule engines, logic trees, or statistical models. | Performs well on structured/tabular medium datasets. | Requires massive volumes of data (millions of samples) to avoid overfitting. |
| **Feature Engineering** | Manually programmed rules and heuristics. | Requires manual feature extraction by domain experts. | Performs automated feature representation learning from raw data. |
| **Hardware Needs** | Standard CPUs. | CPUs / mid-range GPUs. | High-performance multi-GPU clusters and TPUs. |
| **Examples** | Expert systems, A* search, Minimax. | Random Forests, SVM, Logistic Regression, Linear Regression. | CNNs (computer vision), Transformers (LLMs, GPT-4), RNNs/LSTMs. |

---

### <a id="ai-q04"></a>Question 4 [AI-Q04]: Discuss major real-world applications of Artificial Intelligence.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty Priority Photo (Q4)
- **Textbook Citation:** *Russell & Norvig, Chapter 1.3, pp. 25–28*

#### 💡 Model Answer & Technical Analysis:

#### Key Application Domains of AI

- **Healthcare & Medical Diagnosis:** Automated detection of tumors from MRI/CT scans (e.g. deep CNNs matching radiologist accuracy), predictive analytics for ICU patient deterioration, genomic drug discovery.
- **Autonomous Systems & Transportation:** Self-driving vehicles (Tesla, Waymo) utilizing computer vision, LiDAR sensor fusion, and reinforcement learning for trajectory planning; automated drone pesticide spraying in precision agriculture.
- **Natural Language Processing (NLP) & Assistants:** Large Language Models (ChatGPT, Claude), real-time multilingual translation (Google Translate), intelligent customer service agents.
- **Finance & Banking:** High-frequency algorithmic trading, automated credit scoring, real-time credit card fraud detection via anomaly detection algorithms.
- **Gaming & Robotics:** Superhuman game-playing agents (DeepMind AlphaZero, AlphaGo), automated warehouse logistics robots (Amazon Kiva robotic fulfillment).

---

### <a id="ai-q05"></a>Question 5 [AI-Q05]: What is an intelligent agent? Describe the structure of a simple intelligent agent interacting with its environment with a neat diagram.

- **Unit:** Unit 1 | **Marks:** 5 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty Priority Photo (Q5), SEE JAN 2026, SEE 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 2.1, pp. 36–39*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definition of an Agent

An **agent** is anything that can be viewed as perceiving its **environment** through **sensors** and acting upon that environment through **actuators**. Mathematically, an agent's behavior is described by an agent function $f: P^* \rightarrow A$, mapping any sequence of percepts $P^*$ to an action $A$.

> 📊 **[Visual Architecture Diagram: Agent-Environment Interaction Model]**  
> *SVG diagram illustrating an agent receiving percepts from the environment through sensors and applying actions through actuators* (Rendered in SVG format in `AI_EXAM_REVISION_KIT.html`)

#### 2. Agent-Environment Interaction Architecture

- **Percept:** The agent's perceptual inputs at any given instant.
- **Percept Sequence ($P^*$):** The complete history of everything the agent has ever perceived.

---

### <a id="ai-q06"></a>Question 6 [AI-Q06]: What are sensors and actuators? Give examples across robotic, software, and human agents.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty Priority Photo (Q6)
- **Textbook Citation:** *Russell & Norvig, Chapter 2.1, p. 37*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definitions

- **Sensors:** The physical devices or software interfaces through which an agent perceives the state of its environment and receives data/signals.
- **Actuators:** The mechanical mechanisms, hardware components, or software outputs through which an agent performs actions to effect changes upon its environment.

#### 2. Comparative Examples Across Agent Types

| Agent Type | Sensors (Perception) | Actuators (Action) |
| --- | --- | --- |
| **Human Agent** | Eyes, ears, nose, tongue, skin receptors (touch, temperature). | Hands, legs, vocal cords, facial expressions. |
| **Robotic Agent (e.g. Autonomous Car)** | Cameras, LiDAR, RADAR, sonar, GPS, speedometer, odometer, gyroscopes. | Steering wheel motor, throttle/accelerator, brakes, display screen, turn signals. |
| **Software Agent (e.g. Web Bot / Filter)** | Keystrokes, received network packets, file contents, API requests. | Writing files, sending HTTP packets, displaying UI alerts, database queries. |

---

### <a id="ai-q07"></a>Question 7 [AI-Q07]: What is a rational agent? Explain the four factors that determine rationality and differentiate rationality from omniscience.

- **Unit:** Unit 1 | **Marks:** 5 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty Priority Photo (Q7), SEE 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 2.2, pp. 39–42*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definition of Rationality

A **rational agent** is one that does the right thing. Specifically, for each possible percept sequence, a rational agent selects an action expected to maximize its performance measure, based on the evidence provided by the percept sequence and whatever built-in knowledge the agent possesses.

#### 2. Four Factors Determining Rationality

- **Performance Measure:** Defines the criterion of success for evaluating the sequence of environment states.
- **Prior Knowledge:** The agent's initial background knowledge about its operational environment.
- **Percept Sequence:** The historical sequence of observations received up to the current moment ($P^*$).
- **Action Set:** The set of physical or logical actions that the agent is capable of executing.

#### 3. Rationality $\neq$ Omniscience

- An **omniscient agent** knows the actual outcome of its actions and can act accordingly; but omniscience is impossible in reality.
- **Rationality** is about maximizing *expected* performance given the information available, whereas **omniscience** maximizes *actual* outcome. Rationality does not require clairvoyance!

---

### <a id="ai-q08"></a>Question 8 [AI-Q08]: Discuss the different types of intelligent agent architectures (Simple Reflex, Model-Based, Goal-Based, Utility-Based, and Learning Agents) with schematic diagrams.

- **Unit:** Unit 1 | **Marks:** 8 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty Priority Photo (Q8), CIE-1 2025, SEE JAN 2026
- **Textbook Citation:** *Russell & Norvig, Chapter 2.4, pp. 49–58*

#### 💡 Model Answer & Technical Analysis:

#### Five Core Agent Architectures

> 📊 **[Visual Architecture Diagram: Architecture Diagram]**  
> ** (Rendered in SVG format in `AI_EXAM_REVISION_KIT.html`)

- **Simple Reflex Agent:** Selects actions based solely on the current percept, ignoring history, using Condition-Action Rules (`IF car-in-front-braking THEN brake`). Fails in partially observable environments.
*Pseudocode:* `function SimpleReflex(percept): state = Interpret(percept); rule = RuleMatch(state, rules); return rule.Action`.
- **Model-Based Reflex Agent:** Maintains an internal state tracking aspects of the environment that cannot be seen currently (updates internal model: 'How the world evolves' and 'How my actions affect the world'). Can handle partial observability.
- **Goal-Based Agent:** Combines internal state information with a **goal** description to select actions that achieve desired future states. Uses search and planning.
- **Utility-Based Agent:** Uses a **utility function** ($U: S \rightarrow \mathbb{R}$) mapping states to a real number expressing the degree of happiness or desirability. Enables trade-offs between conflicting goals under uncertainty.
- **Learning Agent:** Divided into four conceptual components:
<li>*Learning Element:* Responsible for making improvements.
- *Performance Element:* Responsible for selecting external actions (equivalent to entire agent previously).
- *Critic:* Evaluates agent behavior against an external performance standard.
- *Problem Generator:* Suggests exploratory actions leading to new experiences.

</li>

---

### <a id="ai-q09"></a>Question 9 [AI-Q09]: What is the difference between supervised and unsupervised learning?

- **Unit:** Unit 1 | **Marks:** 5 Marks | **Priority:** `High`
- **Exam Appearances:** Faculty Priority Photo (Q9)
- **Textbook Citation:** *Russell & Norvig, Chapter 18.1; Mitchell, Machine Learning*

#### 💡 Model Answer & Technical Analysis:

#### Comparison: Supervised vs Unsupervised Learning

| Parameter | Supervised Learning | Unsupervised Learning |
| --- | --- | --- |
| **Training Data** | Trained on **labeled data** (pairs of input $X$ and ground-truth target $Y$). | Trained on **unlabeled data** (only input features $X$, zero ground-truth labels). |
| **Objective** | Learn a mapping function $f(X) \rightarrow Y$ to accurately predict labels on unseen data. | Discover underlying hidden patterns, intrinsic groupings, or probability density of $X$. |
| **Feedback Mechanism** | Direct external supervisory error signal (loss = difference between prediction and actual label). | No external error feedback; model optimizes internal criteria (compactness, variance). |
| **Major Sub-tasks** | Classification (discrete labels) and Regression (continuous values). | Clustering, Dimensionality Reduction, Association Rule Mining, Density Estimation. |
| **Algorithms** | Linear Regression, Logistic Regression, Decision Trees, SVM, Neural Networks. | K-Means Clustering, Hierarchical Clustering, PCA, Autoencoders, Apriori. |

---

### <a id="ai-q10"></a>Question 10 [AI-Q10]: Formulate the PEAS (Performance Measure, Environment, Actuators, Sensors) description for: (i) Smart agricultural drone, (ii) Smart traffic control system, (iii) Intelligent medical diagnosis system.

- **Unit:** Unit 1 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE JAN 2026
- **Textbook Citation:** *Russell & Norvig, Chapter 2.3, pp. 42–46*

#### 💡 Model Answer & Technical Analysis:

#### PEAS Task Environment Specifications

| System | Performance Measure | Environment | Actuators | Sensors |
| --- | --- | --- | --- | --- |
| **(i) Smart Agricultural Drone** | Crop yield maximization, pesticide volume minimization, battery efficiency, zero collisions, flight safety. | Open farmland, crop rows, variable weather (wind, rain), trees, power lines. | Rotors/propellers, steering servos, pesticide spray nozzles, camera gimbal. | Multispectral RGB cameras, thermal sensors, LiDAR, GPS, altimeter, battery monitor. |
| **(ii) Smart Traffic Control System** | Vehicle throughput maximization, average wait time minimization, reduction in pedestrian delay, zero accidents. | City road intersection, multi-lane roads, vehicles, pedestrians, emergency vehicles. | Traffic light signals (Red/Yellow/Green timings), pedestrian crossing indicators, digital signage. | Inductive loop sensors, CCTV traffic cameras, radar vehicle detectors, pedestrian push buttons. |
| **(iii) Medical Diagnosis System** | Diagnostic accuracy, patient recovery rate, cost minimization, adverse reaction prevention. | Hospital, clinic, patient population, medical staff. | Display diagnostic report, treatment recommendations, prescription generation, referral alerts. | Keyboard input (symptoms, lab tests), medical imaging data feeds, electronic health records (EHR). |

---

### <a id="ai-q11"></a>Question 11 [AI-Q11]: Illustrate with a schematic diagram the working principle of a Simple Reflex Agent considering a two-state vacuum-cleaner environment.

- **Unit:** Unit 1 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 2.4, pp. 49–51*

#### 💡 Model Answer & Technical Analysis:

#### 1. Two-State Vacuum-Cleaner Environment

Environment consists of two locations: Square $A$ and Square $B$. Each square can be either `Clean` or `Dirty`. The agent can perceive its location and cleanliness: $[A, \text{Dirty}]$, $[A, \text{Clean}]$, $[B, \text{Dirty}]$, $[B, \text{Clean}]$.

> 📊 **[Visual Architecture Diagram: Simple Reflex Agent Internal Schematic]**  
> *Architecture showing interaction between Agent and Environment: Sensors, What the world is like now, Condition-Action rules, and Actuators.* (Rendered in SVG format in `AI_EXAM_REVISION_KIT.html`)

#### 2. Reflex Agent Action Rules

```text
<code>function VacuumReflexAgent([location, status]):
    if status == 'Dirty':
        return 'Suck'
    else if location == 'A':
        return 'Right'
    else if location == 'B':
        return 'Left'</code>
```#### 3. Working Principle & Limitations

- **Direct Condition-Action:** The agent acts directly on the current percept without storing any memory of previous squares visited.
- **Limitation:** If the environment is partially observable (e.g. cleanliness sensor is disabled), the simple reflex agent cannot avoid infinite loops or determine whether cleaning was already completed.

---


# 🏛️ Unit 2: Uninformed, Informed (Heuristic), Local & Adversarial Search (Minimax & Alpha-Beta)

---

### <a id="ai-q12"></a>Question 12 [AI-Q12]: Explain how Bidirectional Search is efficient compared to BFS and DFS methods. Show the BFS and DFS traversal for the following graph to reach goal state G: Root A with children B, C; B has children D, E; C has child F; F has child G.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE JAN 2026
- **Textbook Citation:** *Russell & Norvig, Chapter 3.4.6, pp. 94–96*

#### 💡 Model Answer & Technical Analysis:

#### 1. Efficiency of Bidirectional Search

- Standard BFS searches forward from initial state to depth $d$ with branching factor $b$, requiring time and space $O(b^d)$.
- **Bidirectional Search** runs two simultaneous searches: one forward from the initial state, and one backward from the goal, stopping when the two search frontiers meet in the middle!
- Complexity becomes $O(b^{d/2} + b^{d/2}) = O(2 b^{d/2})$, which is an exponential reduction! E.g. for $b = 10, d = 6$, $b^d = 1,000,000$ nodes vs $2 b^{d/2} = 2 \times 10^3 = 2,000$ nodes (a 500-fold reduction).

#### 2. Traversal on Given Graph

Tree structure: $A \rightarrow \{B, C\}$, $B \rightarrow \{D, E\}$, $C \rightarrow \{F\}$, $F \rightarrow \{G\}$. Goal is $G$.

> 📊 **[Visual Architecture Diagram: A* Search Tree Expansion with Node Costs]**  
> *A* tree expansion showing evaluation function f(n) = g(n) + h(n), open list sorting, and optimal path selection to Goal state.* (Rendered in SVG format in `AI_EXAM_REVISION_KIT.html`)

- **BFS (Breadth-First Traversal - Level by Level, FIFO Queue):**
1. Visit Level 0: `A`
2. Visit Level 1: `B, C`
3. Visit Level 2: `D, E, F`
4. Visit Level 3: `G` (Goal reached!)
• **Order of visited nodes:** `A &rarr; B &rarr; C &rarr; D &rarr; E &rarr; F &rarr; G`.
- **DFS (Depth-First Traversal - Deepest Node First, LIFO Stack):**
Assuming left-to-right branch exploration:
1. Explore left subtree: `A &rarr; B &rarr; D` (dead end, backtrack to B)
2. Explore next branch: `E` (dead end, backtrack to A)
3. Explore right subtree: `C &rarr; F &rarr; G` (Goal reached!)
• **Order of visited nodes:** `A &rarr; B &rarr; D &rarr; E &rarr; C &rarr; F &rarr; G`.

---

### <a id="ai-q13"></a>Question 13 [AI-Q13]: Solve the 8-puzzle problem using A* search algorithm. Given Start State [1, _, 3 / 4, 2, 6 / 7, 5, 8] and Goal State [1, 2, 3 / 4, 5, 6 / 7, 8, _]. Find the most cost-effective path (consider g(n) = depth and h(n) = number of misplaced tiles).

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE 2025, SEE JAN 2026
- **Textbook Citation:** *Russell & Norvig, Chapter 3.5.2, pp. 102–106*

#### 💡 Model Answer & Technical Analysis:

#### 1. Evaluation Function

$$f(n) = g(n) + h(n)$$
- $g(n)$: Path cost from root (depth level).
- $h(n)$: Number of misplaced tiles compared to Goal State $[1, 2, 3 / 4, 5, 6 / 7, 8, \text{blank}]$. (Blank tile is not counted).

#### 2. Step-by-Step Search Tree Trace

#### Step 0: Start State ($n_0$)

```text
<code>[ 1   _   3 ]
[ 4   2   6 ]
[ 7   5   8 ]</code>
```
- Compare with Goal $[1, 2, 3 / 4, 5, 6 / 7, 8, \_]$: Tiles 2, 5, 8 are in wrong positions $\implies h(n_0) = 3$.
- $g(n_0) = 0 \implies f(n_0) = 0 + 3 = \mathbf{3}$.

#### Step 1: Expand Start Node (Valid moves for blank at top-middle: Left, Right, Down)

- **Move Left (Tile 1 moves Right):** $[\_, 1, 3 / 4, 2, 6 / 7, 5, 8]$. Misplaced: 1, 2, 5, 8 ($h = 4$). $g = 1 \implies f = 1 + 4 = 5$.
- **Move Right (Tile 3 moves Left):** $[1, 3, \_ / 4, 2, 6 / 7, 5, 8]$. Misplaced: 3, 2, 5, 8 ($h = 4$). $g = 1 \implies f = 1 + 4 = 5$.
<li>**Move Down (Tile 2 moves Up):**```text
<code>[ 1   2   3 ]
[ 4   _   6 ]
[ 7   5   8 ]</code>
```Misplaced tiles: 5, 8 are wrong ($h = 2$). $g = 1 \implies f(n_1) = 1 + 2 = \mathbf{3}$ &larr; *MINIMUM $f(n)$!*</li>
#### Step 2: Expand Node $n_1$ (Blank at center: Up, Left, Right, Down)

- Moving Up returns to parent (pruned).
- Move Left: $[1, 2, 3 / \_, 4, 6 / 7, 5, 8]$. Misplaced: 4, 5, 8 ($h = 3$). $f = 2 + 3 = 5$.
- Move Right: $[1, 2, 3 / 4, 6, \_ / 7, 5, 8]$. Misplaced: 6, 5, 8 ($h = 3$). $f = 2 + 3 = 5$.
<li>**Move Down (Tile 5 moves Up):**```text
<code>[ 1   2   3 ]
[ 4   5   6 ]
[ 7   _   8 ]</code>
```Misplaced tiles: 8 is wrong ($h = 1$). $g = 2 \implies f(n_2) = 2 + 1 = \mathbf{3}$ &larr; *MINIMUM $f(n)$!*</li>
#### Step 3: Expand Node $n_2$ (Blank at bottom-middle: Move Right / Tile 8 moves Left)

```text
<code>[ 1   2   3 ]
[ 4   5   6 ]
[ 7   8   _ ]  <-- GOAL STATE REACHED!</code>
```
- All tiles in correct place: $h = 0$. $g = 3 \implies f = 3 + 0 = \mathbf{3}$.

**Optimal Solution Path:** $\text{Start} \xrightarrow{\text{Down}} n_1 \xrightarrow{\text{Down}} n_2 \xrightarrow{\text{Right}} \text{Goal State}$. Total Path Cost $= 3$ steps.

---

### <a id="ai-q14"></a>Question 14 [AI-Q14]: Apply Minimax algorithm on the following game tree to compute the minimax value at each node: Max root A with Min children B and C. B has Max children D, E; C has Max children F, G. Leaf values: D has (3, 5); E has (6, 9); F has (1, 2); G has (9, -1).

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE JAN 2026, SEE 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 5.2, pp. 163–166*

#### 💡 Model Answer & Technical Analysis:

#### 1. Minimax Algorithm Principle

> 📊 **[Visual Architecture Diagram: Minimax Game Tree Bottom-Up Evaluation]**  
> *4-level game tree evaluating Root MAX A with MIN children B and C, MAX grandchildren D, E, F, G and leaf values. Optimal choice highlighted in green.* (Rendered in SVG format in `AI_EXAM_REVISION_KIT.html`)

- **MAX node:** Chooses the maximum of its children: $V = \max(child_1, child_2)$.
- **MIN node:** Chooses the minimum of its children: $V = \min(child_1, child_2)$.

#### 2. Bottom-Up Node Value Computation

#### Level 3 (Leaf Nodes):

- Children of D: $3, 5$
- Children of E: $6, 9$
- Children of F: $1, 2$
- Children of G: $9, -1$

#### Level 2 (MAX Nodes D, E, F, G):

- Node D (MAX): $\max(3, 5) = \mathbf{5}$
- Node E (MAX): $\max(6, 9) = \mathbf{9}$
- Node F (MAX): $\max(1, 2) = \mathbf{2}$
- Node G (MAX): $\max(9, -1) = \mathbf{9}$

#### Level 1 (MIN Nodes B, C):

- Node B (MIN): $\min(D, E) = \min(5, 9) = \mathbf{5}$
- Node C (MIN): $\min(F, G) = \min(2, 9) = \mathbf{2}$

#### Level 0 (Root MAX Node A):

- Node A (MAX): $\max(B, C) = \max(5, 2) = \mathbf{5}$

Optimal Move:Root A selects Left Branch (Node B) with Minimax Value = 5.

---

### <a id="ai-q15"></a>Question 15 [AI-Q15]: Explain Alpha-Beta Pruning. Define the terms alpha and beta, state their roles, and explain how alpha-beta pruning improves efficiency over standard minimax.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 5.3, pp. 167–172*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definition of Alpha and Beta

- **$\alpha$ (Alpha):** The value of the best (highest-value) choice found so far at any choice point along the path for **MAX**. Initialized to $-\infty$.
- **$\beta$ (Beta):** The value of the best (lowest-value) choice found so far at any choice point along the path for **MIN**. Initialized to $+\infty$.

#### 2. Pruning Condition (Alpha-Beta Cutoff)

At any node, if $\alpha \ge \beta$, the remaining children of that node do not need to be evaluated and are pruned (cut off). Because the parent already has a guaranteed outcome that is better than whatever this sub-branch could yield.

#### 3. Efficiency Improvement over Standard Minimax

- Standard Minimax examines every leaf node in a tree with branching factor $b$ and depth $m$: Time complexity $O(b^m)$.
- With **perfect move ordering** in Alpha-Beta pruning, the effective branching factor is reduced to $\sqrt{b}$. The time complexity drops to:$$O(b^{m/2})$$
- This means Alpha-Beta pruning can search **twice as deep** in the same amount of CPU time as standard Minimax!

---

### <a id="ai-q16"></a>Question 16 [AI-Q16]: Why is uninformed search known as blind search? Explain Uniform Cost Search (UCS) with a suitable example.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 3.4.2, pp. 83–86*

#### 💡 Model Answer & Technical Analysis:

#### 1. Why Uninformed Search is 'Blind Search'

Uninformed search algorithms (BFS, DFS, Uniform Cost Search) have **no domain-specific knowledge** about how close a given state is to the goal. They can only generate successors and distinguish a goal state from a non-goal state; they have no clue whether one non-goal node is more promising than another.

#### 2. Uniform Cost Search (UCS / Dijkstra's Algorithm)

- Instead of expanding the shallowest node (BFS), UCS expands the unvisited node with the **lowest path cost $g(n)$** from the root.
- Implemented using a **priority queue** ordered by cumulative path cost $g(n)$.
- **Completeness & Optimality:** Guaranteed to find the optimal path if every step cost exceeds a positive constant $\epsilon > 0$.

#### 3. Example: Route from S to G

Edges: $S \rightarrow A$ (cost 1), $S \rightarrow B$ (cost 5), $A \rightarrow G$ (cost 10), $B \rightarrow G$ (cost 2).

- Init: Frontier $= \{[S, g=0]\}$.
- Expand S: Add $A$ ($g=1$), $B$ ($g=5$). Frontier $= \{[A, 1], [B, 5]\}$.
- Expand A (min cost $g=1$): Add $G$ ($g=1+10=11$). Frontier $= \{[B, 5], [G, 11]\}$.
- Expand B (min cost $g=5$): Add $G$ ($g=5+2=7$). Shorter path to G found! Frontier $= \{[G, 7]\}$.
- Expand G ($g=7$): Goal reached! Optimal path is $S \rightarrow B \rightarrow G$ with cost 7.

---

### <a id="ai-q17"></a>Question 17 [AI-Q17]: Compare Breadth-First Search (BFS), Depth-First Search (DFS), and Iterative Deepening Search (IDS) on Time Complexity, Space Complexity, Completeness, and Optimality.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Textbook Citation:** *Russell & Norvig, Chapter 3.4, pp. 81–91*

#### 💡 Model Answer & Technical Analysis:

#### Comparison Matrix of Uninformed Search Strategies

| Criterion | Breadth-First Search (BFS) | Depth-First Search (DFS) | Iterative Deepening Search (IDS) |
| --- | --- | --- | --- |
| **Completeness** | Yes (if branching factor $b$ is finite). | No in infinite-depth spaces or with loops. | Yes (if $b$ is finite). |
| **Time Complexity** | $O(b^d)$ | $O(b^m)$ (where $m$ is maximum depth; poor if $m \gg d$). | $O(b^d)$ (negligible overhead for repeating top levels). |
| **Space Complexity** | $O(b^d)$ (stores entire tree frontier; severe memory bottleneck!). | $O(b \cdot m)$ (linear space; highly memory efficient!). | $O(b \cdot d)$ (linear memory combined with BFS optimality!). |
| **Optimality** | Yes (for uniform step costs $g=1$). | No (can find long path first). | Yes (for uniform step costs). |
**Takeaway:** Iterative Deepening Search (IDS) is the preferred uninformed search method when the search space is large and the depth of the solution is unknown, as it combines the optimality and completeness of BFS with the linear memory efficiency of DFS.

---

### <a id="ai-q18"></a>Question 18 [AI-Q18]: What is an admissible heuristic? What is a consistent (monotonic) heuristic? Prove that A* tree search is optimal if h(n) is admissible.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** SEE 2024, SEE 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 3.5.2, pp. 102–106*

#### 💡 Model Answer & Technical Analysis:

#### 1. Admissible Heuristic

A heuristic function $h(n)$ is **admissible** if it never overestimates the true cost to reach the nearest goal state from node $n$:

$$0 \le h(n) \le h^*(n) \quad \forall n$$where $h^*(n)$ is the true optimal path cost from $n$ to goal. (E.g., Straight-line Euclidean distance is admissible for road navigation).

#### 2. Consistent (Monotonic) Heuristic

A heuristic $h(n)$ is **consistent** if for every node $n$ and every successor $n'$ generated by action $a$ with step cost $c(n, a, n')$:

$$h(n) \le c(n, a, n') + h(n')$$(Satisfies the triangle inequality. Every consistent heuristic is also admissible).

#### 3. Proof Sketch: A* is Optimal with Admissible Heuristic

- Suppose suboptimal goal $G_2$ is in the queue with $f(G_2) = g(G_2) > C^*$ (where $C^*$ is optimal cost).
- Let $n$ be an unexpanded node on the optimal path to true optimal goal $G_1$.
- Since $h$ is admissible: $f(n) = g(n) + h(n) \le g(n) + h^*(n) = C^*$.
- Therefore: $f(n) \le C^* < f(G_2)$.
- Since A* always expands the node with minimum $f$ in the priority queue, node $n$ will always be selected before $G_2$. Hence $G_2$ can never be selected for expansion, guaranteeing A* returns the optimal goal!

---

### <a id="ai-q19"></a>Question 19 [AI-Q19]: Explain the Hill-Climbing search algorithm and discuss the three major problems that cause it to fail (Local Maxima, Ridges, and Plateaux).

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE 2024
- **Textbook Citation:** *Russell & Norvig, Chapter 4.1.1, pp. 122–126*

#### 💡 Model Answer & Technical Analysis:

#### 1. Hill-Climbing Search Principle

Hill-climbing (Greedy Local Search) is an iterative optimization algorithm that continuously moves in the direction of increasing elevation (value) to find the peak of a state landscape. It maintains only the current state and looks at its immediate neighbors.

#### 2. Three Major Failure Modes

- **Local Maxima:** A peak that is higher than each of its neighboring states, but lower than the global maximum. Since all neighboring moves look worse, the algorithm terminates prematurely.
- **Ridges:** A sequence of local maxima connected together. The slope orientation causes navigation steps that zigzag without progressing toward the summit because single-direction orthogonal steps drop off on either side.
- **Plateaux (Flat Local Maxima / Shoulders):** A flat area of the state space where all neighboring states have identical heuristic evaluation values. The search wanders aimlessly without guidance.

#### 3. Remedial Variants

- *Random-restart hill climbing:* Conducts multiple hill-climbing runs starting from randomly chosen initial states.
- *Simulated Annealing:* Escapes local maxima by allowing occasional downhill moves with a probability that decreases over time (temperature cooling schedule).

---

### <a id="ai-q20"></a>Question 20 [AI-Q20]: Describe the Genetic Algorithm (GA) approach to local search. Explain its four core operators.

- **Unit:** Unit 2 | **Marks:** 5 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 4.1.4, pp. 130–133*

#### 💡 Model Answer & Technical Analysis:

#### 1. Genetic Algorithm (GA) Workflow

Genetic algorithms are stochastic local search algorithms inspired by biological natural selection. A population of candidate solutions (encoded as strings over a finite alphabet, e.g. binary chromosomes) evolves over generations toward higher fitness.

#### 2. Four Core Operators

- **Initial Population:** A collection of randomly generated individual states.
- **Fitness Function:** Evaluates each individual state and returns a numerical fitness score (e.g. number of non-attacking queen pairs in 8-queens). Higher fitness means higher probability of selection.
- **Selection & Crossover:** Pairs of individuals are selected for reproduction based on fitness (roulette wheel or tournament selection). A crossover point is chosen randomly, and substrings are swapped to produce offspring.
- **Mutation:** Each gene (character) in the offspring is flipped or modified with a small independent probability (mutation rate $\approx 0.01$), introducing diversity and preventing premature convergence.

---


# 🏛️ Unit 1: Introduction to AI, Intelligent Agents, PEAS Framework & Problem Formulation

---

### <a id="ai-q21"></a>Question 21 [AI-Q21]: An online chess-playing system competes against human grandmasters. Analyze its task environment properties across the 7 standard environment dimensions.

- **Unit:** Unit 1 | **Marks:** 5 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE JAN 2026
- **Textbook Citation:** *Russell & Norvig, Chapter 2.3.2, pp. 44–47*

#### 💡 Model Answer & Technical Analysis:

#### Task Environment Characterization for Chess AI

- **Fully Observable vs Partially Observable:** **Fully Observable**. The complete board state and all piece positions are known to the agent at every turn.
- **Single-Agent vs Multi-Agent:** **Multi-Agent (Competitive)**. The agent plays against an opponent whose objective directly opposes the agent's objective.
- **Deterministic vs Stochastic:** **Deterministic**. There is no randomness or dice; moving a piece to square $X$ results with certainty in that piece occupying $X$.
- **Episodic vs Sequential:** **Sequential**. Current moves fundamentally alter the future board position; actions have long-term consequences.
- **Static vs Dynamic:** **Semi-Dynamic**. The physical board does not change while the agent thinks, but there is a time clock ticking down.
- **Discrete vs Continuous:** **Discrete**. There are a finite number of distinct squares, distinct pieces, and legal turns.
- **Known vs Unknown:** **Known**. The rules of chess are completely known and programmed into the game engine.

---


# 🏛️ Unit 2: Uninformed, Informed (Heuristic), Local & Adversarial Search (Minimax & Alpha-Beta)

---

### <a id="ai-q22"></a>Question 22 [AI-Q22]: How can Artificial Intelligence solve the Tic-Tac-Toe problem? Explain with the help of a game tree representation.

- **Unit:** Unit 2 | **Marks:** 5 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE 2025
- **Textbook Citation:** *Russell & Norvig, Chapter 5.1, pp. 161–164*

#### 💡 Model Answer & Technical Analysis:

#### 1. Game Tree for Tic-Tac-Toe

Tic-Tac-Toe is a 2-player, zero-sum, perfect-information, discrete, deterministic game played on a $3 \times 3$ grid.

- **Root:** Initial empty $3 \times 3$ board ($9$ possible moves for Player MAX / 'X').
- **Level 1:** 9 possible board states. Player MIN ('O') can choose from remaining 8 empty squares.
- **Terminal States:** A board where a player has 3 in a row (Utility: $+1$ if MAX wins, $-1$ if MIN wins, $0$ if Draw), or all 9 squares are full.

#### 2. Minimax Solution & Optimal Play

- Total state space is small: at most $9! = 362,880$ leaf nodes (reduced to $26,830$ legal states via symmetry).
- Minimax searches the complete game tree to the terminal leaves and backs up optimal values.
- With optimal Minimax play, every game of Tic-Tac-Toe guarantees a **Draw (Utility = 0)**; MAX can never be beaten!

---


## 🚫 Out-of-Scope Questions Log (Preserved for SEE / Full Syllabus Reference)

| Q# | Paper | Question Summary | Exclusion Reason |
|---|---|---|---|
| `ai-out-01` | SEE JAN 2026 Q5a | Write and interpret the propositional logic to represent knowledg... | Propositional logic and Wumpus world belong to Unit 3 (Knowledge Representation), out of CIE-1 scope. |
| `ai-out-02` | SEE JAN 2026 Q8a, SEE 2025 Q5a, CIE-2 2025 Q3b | Explain the process of Unification in First-Order Logic (FOL) wit... | First-Order Logic unification belongs to Unit 3/4. |
| `ai-out-03` | SEE JAN 2026 Q8b | Discuss the process of Knowledge Engineering in FOL. How can real... | Knowledge Engineering in FOL belongs to Unit 4. |
| `ai-out-04` | SEE JAN 2026 Q9b, Q10a | Discuss the PDDL description of The simple spare tire problem and... | Planning and PDDL domain definition belongs to Unit 5. |
| `ai-out-05` | SEE JAN 2026 Q9a, Q10c, CIE-2 2025 Q1c | Can machines really think? Justify with 'Chinese Room' and 'Consc... | Philosophy and Ethics of AI belongs to Unit 5. |
| `ai-out-06` | SEE 2025 Q5b, Q6a, CIE-2 2025 Q1b | Differentiate forward chaining and backward chaining in First-Ord... | Inference chaining belongs to Unit 3. |
| `ai-out-07` | SEE 2025 Q6c, CIE-2 2025 Q2b | Explain the process that converts any first-order sentence into C... | CNF conversion and resolution belong to Unit 3/4. |
| `ai-out-08` | SEE 2025 Q7a | Given full joint probability distribution for toothache/cavity/ca... | Probabilistic reasoning and joint distributions belong to Unit 4. |
| `ai-out-09` | SEE 2025 Q5c | Describe the properties of planning graphs which are monotonicall... | Planning graphs belong to Unit 5. |
| `ai-out-10` | CIE-2 2025 Q3c | Write PDDL description to solve the 'Blocks world problem'.... | Blocks world PDDL belongs to Unit 5. |

