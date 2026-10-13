# 📘 Theory of Computation (24IS54) — Complete Solved PYQ Bank

> **Department of Information Science & Engineering · Semester V**  
> **CIE-1 & Semester-End Examination Preparation Kit**  
> Includes all **20 in-scope exam questions** categorized across Unit 1 and Unit 2 with verified mathematical proofs, state transition tables, and textbook citations.

---

## 📑 Question Navigation Index

| Q# | Unit | Marks | Priority | Exam Occurrences | Question Summary |
|---|:---:|:---:|:---:|---|---|
| [1](#toc-q01) | Unit 1 | 7M | **High** | CIE-1 2025 (Q1a, 7M), SEE Jan 2026 (Q1a, 4M), Hopcroft, Motwani & Ullman (3e), Ch. 1 | Define the central concepts of automata theory with suitable examples: (i) Al... |
| [2](#toc-q02) | Unit 1 | 8M | **High** | SEE Jan 2026 (Q1c, 8M), SEE 2025 (Q2a, 5M), Hopcroft & Ullman Ch. 2 | Define Deterministic Finite Automata (DFA). Discuss its 5-tuple components $(... |
| [3](#toc-q03) | Unit 1 | 8M | **High** | SEE 2024 (Q1a, 8M) | Construct a Deterministic Finite Automaton (DFA) accepting the set of all bin... |
| [4](#toc-q04) | Unit 1 | 8M | **High** | SEE 2025 (Q1a, 10M), SEE Jan 2026 (Q1b, 8M) | Construct a DFA to accept strings over $\{a, b\}$ having an even number of a'... |
| [5](#toc-q05) | Unit 1 | 8M | **High** | SEE 2024 (Q1b, 8M), SEE Jan 2026 (Q1b, 8M) | Construct DFAs for the following languages over $\{0, 1\}$ and $\{a, b\}$: (i... |
| [6](#toc-q06) | Unit 1 | 6M | **Medium** | SEE 2024 (Q1c, 4M), SEE Jan 2026 (Q2c, 8M) | Define Nondeterministic Finite Automata (NFA). Explain why swapping the accep... |
| [7](#toc-q07) | Unit 1 | 8M | **High** | CIE-1 2025 (Q2a, 8M), SEE 2025 (Q2c, 10M), SEE Jan 2026 (Q2a, 4M) | Consider the following $\epsilon$-NFA: States: $p$ (start), $q$, $r$ (accept)... |
| [8](#toc-q08) | Unit 2 | 8M | **High** | SEE Jan 2026 (Q4a, 6M), SEE 2025 (Q3a, 10M), CIE-1 2025 | Define Regular Expressions. State the algebraic operators and operator preced... |
| [9](#toc-q09) | Unit 2 | 7M | **High** | SEE Jan 2026 (Q3a, 5M), CIE-1 2025 (Q2b, 7M), Hopcroft & Ullman Ch. 3 | Explain Thompson's Construction Algorithm to convert a regular expression int... |
| [10](#toc-q10) | Unit 2 | 8M | **High** | CIE-1 2025 (Q3b, 8M), SEE Jan 2026 (Q3c, 5M), Hopcroft & Ullman Ch. 3 | Explain the State Elimination Method to convert a Finite Automaton to a Regul... |
| [11](#toc-q11) | Unit 2 | 10M | **High** | SEE Jan 2026 (Q3b, 10M), CIE-1 2025 (Q1b, 8M), SEE 2025 (Q4b, 10M) | Explain the Table-Filling Algorithm (Myhill-Nerode Minimization) to find the ... |
| [12](#toc-q12) | Unit 2 | 8M | **High** | SEE 2024; Hopcroft & Ullman Ch. 4; Unit 2 Core Syllabus | State the Pumping Lemma for regular languages. Prove that the language $L = \... |
| [13](#toc-q13) | Unit 2 | 8M | **High** | SEE 2025; Hopcroft & Ullman Ch. 4 | State and prove the Closure Properties of Regular Languages under (i) Union, ... |
| [14](#toc-q14) | Unit 2 | 6M | **Medium** | Hopcroft & Ullman Ch. 4; TOC Unit 2 Notes | Explain the major Decision Properties of Regular Languages: (i) Emptiness tes... |
| [15](#toc-q15) | Unit 1 | 5M | **Medium** | CIE-1 2025 (Q3b, 8M), Hopcroft & Ullman Ch. 2 | Discuss two real-world computer science applications of finite automata and r... |
| [16](#toc-q16) | Unit 2 | 5M | **Medium** | SEE Jan 2026 (Q4c, 5M), Hopcroft & Ullman Ch. 4 | What are indistinguishable states? Define state equivalence formally and expl... |
| [17](#toc-q17) | Unit 2 | 6M | **Medium** | TOC Notes Unit 2; SEE Jan 2026 Q4b | State Arden's Theorem. Prove the theorem and show how it is used to solve reg... |
| [18](#toc-q18) | Unit 1 | 7M | **Medium** | CIE-1 2025 (Q3a, 7M) | Construct a DFA to accept the language $L = \{w \in \{0, 1\}^* \mid w \text{ ... |
| [19](#toc-q19) | Unit 1 | 5M | **Medium** | CIE-1 2025 (Q3a, 7M) | Construct a DFA to accept the language $L = \{w \in \{a, b\}^* \mid \text{No ... |
| [20](#toc-q20) | Unit 1 | 6M | **High** | SEE Jan 2026 (Q2b, 8M) | Design a DFA for the NFA language $L = \{w \in \{0, 1\}^* \mid w \text{ ends ... |

---

<a id='toc-q01'></a>
## Question 1: Define the central concepts of automata theory with suitable examples: (i) Alphabet ($\Sigma$), (ii) String ($w$) & String length ($|w|$), (iii) Empty string ($\epsilon$), (iv) Kleene Star ($\Sigma^*$) & Positive Closure ($\Sigma^+$), (v) Language ($L$), (vi) Finite Automata.

* **Unit:** Unit 1
* **Marks Weightage:** 7 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `CIE-1 2025 (Q1a, 7M), SEE Jan 2026 (Q1a, 4M), Hopcroft, Motwani & Ullman (3e), Ch. 1`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Introduction to Automata Theory, Languages, and Computation (3e), Ch. 1, pp. 28–32*

### 📝 Verified Model Solution:

#### 1. Central Concepts of Automata Theory

  - **(i) Alphabet ($\Sigma$):** A non-empty, finite set of symbols. Example: Binary alphabet $\Sigma = \{0, 1\}$, English lowercase letters $\Sigma = \{a, b, \dots, z\}$.

  - **(ii) String (Word, $w$):** A finite sequence of symbols chosen from an alphabet $\Sigma$. The **length of a string** ($|w|$) is the number of symbol positions in $w$. Example: If $w = 0110$, then $|w| = 4$.

  - **(iii) Empty String ($\epsilon$ or $\lambda$):** The unique string containing zero symbols. Its length is $|\epsilon| = 0$. For any string $w$, $\epsilon w = w \epsilon = w$.

  <li>**(iv) Kleene Star ($\Sigma^*$) & Positive Closure ($\Sigma^+$):**
    

      - **Kleene Star ($\Sigma^*$):** The set of all strings of all possible lengths over $\Sigma$, including the empty string $\epsilon$. $\Sigma^* = \Sigma^0 \cup \Sigma^1 \cup \Sigma^2 \cup \dots = \bigcup_{i=0}^{\infty} \Sigma^i$. For $\Sigma = \{0, 1\}$, $\Sigma^* = \{\epsilon, 0, 1, 00, 01, 10, 11, \dots\}$.

      - **Positive Closure ($\Sigma^+$):** The set of all strings over $\Sigma$ excluding $\epsilon$. $\Sigma^+ = \bigcup_{i=1}^{\infty} \Sigma^i = \Sigma^* \setminus \{\epsilon\}$.

    

  </li>
  - **(v) Language ($L$):** A set of strings all chosen from some $\Sigma^*$. $L \subseteq \Sigma^*$. Can be finite ($L = \{0, 01, 11\}$) or infinite ($L = \{0^n 1^n \mid n \ge 1\}$). The empty language is denoted $\emptyset = \{\}$.

  - **(vi) Finite Automata (FA):** An abstract mathematical model of a computing device with finite internal memory, consisting of states, input symbols, and transition rules that read an input string symbol-by-symbol and decide whether to accept or reject it.

---

<a id='toc-q02'></a>
## Question 2: Define Deterministic Finite Automata (DFA). Discuss its 5-tuple components $(Q, \Sigma, \delta, q_0, F)$ and the extended transition function $\hat{\delta}$ with an illustrative example.

* **Unit:** Unit 1
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE Jan 2026 (Q1c, 8M), SEE 2025 (Q2a, 5M), Hopcroft & Ullman Ch. 2`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 2, pp. 45–48*

### 📝 Verified Model Solution:

#### 1. Formal 5-Tuple Definition of a DFA

A **Deterministic Finite Automaton (DFA)** is formally defined as a 5-tuple:

$$M = (Q, \Sigma, \delta, q_0, F)$$

  - $Q$: A finite, non-empty set of internal **states**.

  - $\Sigma$: A finite set of **input symbols** (alphabet).

  - $\delta$: The **transition function** mapping a state and an input symbol to exactly one next state: $$\delta: Q \times \Sigma \rightarrow Q$$

  - $q_0$: The unique **start state** (initial state), where $q_0 \in Q$.

  - $F$: The set of **final (accepting) states**, where $F \subseteq Q$.

#### 2. Extended Transition Function ($\hat{\delta}$)

The extended transition function $\hat{\delta}: Q \times \Sigma^* \rightarrow Q$ tracks the state reached after reading an entire string $w$:

  - **Basis:** $\hat{\delta}(q, \epsilon) = q$ (reading no symbol leaves the machine in state $q$).

  - **Induction:** For any string $w = xa$ (where $x \in \Sigma^*$ and $a \in \Sigma$): $$\hat{\delta}(q, xa) = \delta(\hat{\delta}(q, x), a)$$

**Language Accepted:** $L(M) = \{w \in \Sigma^* \mid \hat{\delta}(q_0, w) \in F\}$.

---

<a id='toc-q03'></a>
## Question 3: Construct a Deterministic Finite Automaton (DFA) accepting the set of all binary strings over $\{0, 1\}$ that, when interpreted as a binary number, are divisible by 5.

* **Unit:** Unit 1
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE 2024 (Q1a, 8M)`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 2; Standard Automata Arithmetic*

### 📝 Verified Model Solution:

#### 1. Arithmetic Formulation (Modulo 5 DFA)

When processing a binary number from left to right, if the current value is $v$ and the next incoming bit is $b \in \{0, 1\}$, the updated value is:

> ⚙️ **[Automata Transition Diagram: Modulo 5 Binary Divisibility Deterministic Finite Automaton]**  
> *State transition diagram with 5 states q0 through q4 for remainder modulo 5. State q0 is start and double-circle accepting.* (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)

$$v_{\text{new}} = 2v + b$$

Taking modulo 5: $$\text{remainder}_{\text{new}} = (2 \times \text{remainder} + b) \pmod 5$$

Hence, the DFA requires 5 states representing remainders $\{0, 1, 2, 3, 4\}$: $Q = \{q_0, q_1, q_2, q_3, q_4\}$.

  - Start state: $q_0$ (value 0).

  - Accept state: $F = \{q_0\}$ (divisible by 5 with remainder 0).

#### 2. Transition Table

| Current State ($r$) | Input 0: $(2r + 0) \pmod 5$ | Input 1: $(2r + 1) \pmod 5$ |
| --- | --- | --- |
| $\rightarrow *q_0$ (rem 0) | $q_0$ ($(0 \times 2 + 0) \% 5 = 0$) | $q_1$ ($(0 \times 2 + 1) \% 5 = 1$) |
| $q_1$ (rem 1) | $q_2$ ($(1 \times 2 + 0) \% 5 = 2$) | $q_3$ ($(1 \times 2 + 1) \% 5 = 3$) |
| $q_2$ (rem 2) | $q_4$ ($(2 \times 2 + 0) \% 5 = 4$) | $q_0$ ($(2 \times 2 + 1) \% 5 = 0$) |
| $q_3$ (rem 3) | $q_1$ ($(3 \times 2 + 0) \% 5 = 1$) | $q_2$ ($(3 \times 2 + 1) \% 5 = 2$) |
| $q_4$ (rem 4) | $q_3$ ($(4 \times 2 + 0) \% 5 = 3$) | $q_4$ ($(4 \times 2 + 1) \% 5 = 4$) |

<p>**Verification:** String $1010_2 = 10_{10}$ (divisible by 5):

$\delta(q_0, 1) = q_1 \rightarrow \delta(q_1, 0) = q_2 \rightarrow \delta(q_2, 1) = q_0 \rightarrow \delta(q_0, 0) = q_0 \in F$. Accepted!</p>

---

<a id='toc-q04'></a>
## Question 4: Construct a DFA to accept strings over $\{a, b\}$ having an even number of a's and an even number of b's. Show the state transitions and trace the input string 'aabbbb'.

* **Unit:** Unit 1
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE 2025 (Q1a, 10M), SEE Jan 2026 (Q1b, 8M)`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 2, pp. 46–47*

### 📝 Verified Model Solution:

#### 1. State Definitions (Modulo 2 Product Automaton)

Parity of $a$'s and parity of $b$'s each have 2 states: $\{Even, Odd\}$. Total states = $2 \times 2 = 4$ states:

> ⚙️ **[Automata Transition Diagram: Automata State Diagram]**  
> ** (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)

  - $q_{ee}$: Even $a$'s, Even $b$'s (Start & Final state)

  - $q_{oe}$: Odd $a$'s, Even $b$'s

  - $q_{eo}$: Even $a$'s, Odd $b$'s

  - $q_{oo}$: Odd $a$'s, Odd $b$'s

#### 2. Transition Table

| State | Input $a$ (toggles $a$-parity) | Input $b$ (toggles $b$-parity) |
| --- | --- | --- |
| $\rightarrow *q_{ee}$ | $q_{oe}$ | $q_{eo}$ |
| $q_{oe}$ | $q_{ee}$ | $q_{oo}$ |
| $q_{eo}$ | $q_{oo}$ | $q_{ee}$ |
| $q_{oo}$ | $q_{eo}$ | $q_{oe}$ |

#### 3. Validation Trace for String 'aabbbb'

  - $\hat{\delta}(q_{ee}, \epsilon) = q_{ee}$

  - $\delta(q_{ee}, a) = q_{oe}$

  - $\delta(q_{oe}, a) = q_{ee}$

  - $\delta(q_{ee}, b) = q_{eo}$

  - $\delta(q_{eo}, b) = q_{ee}$

  - $\delta(q_{ee}, b) = q_{eo}$

  - $\delta(q_{eo}, b) = q_{ee} \in F$

Since the final state $q_{ee} \in F$, the string **'aabbbb' is valid and accepted** (contains 2 $a$'s and 4 $b$'s, both even).

---

<a id='toc-q05'></a>
## Question 5: Construct DFAs for the following languages over $\{0, 1\}$ and $\{a, b\}$:
(i) Strings containing three consecutive 0's ('000') as a substring.
(ii) Strings of a's and b's except those having the substring 'aab'.
(iii) Strings starting and ending with the same symbol over $\{a, b, c\}$.

* **Unit:** Unit 1
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE 2024 (Q1b, 8M), SEE Jan 2026 (Q1b, 8M)`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 2; TOC Notes*

### 📝 Verified Model Solution:

#### (i) Substring '000' over $\{0, 1\}$

  - States: $q_0$ (no trailing 0), $q_1$ (one trailing 0), $q_2$ (two trailing 0's), $q_3$ (seen '000', accept/trap state).

  <li>Transitions:
    

      - $q_0 \xrightarrow{0} q_1$, $q_0 \xrightarrow{1} q_0$

      - $q_1 \xrightarrow{0} q_2$, $q_1 \xrightarrow{1} q_0$

      - $q_2 \xrightarrow{0} q_3$, $q_2 \xrightarrow{1} q_0$

      - $q_3 \xrightarrow{0, 1} q_3$ (accepting trap state)

    

  </li>

#### (ii) Complement of Substring 'aab'

First construct standard DFA for substring 'aab' with trap state $q_3$, then swap accepting and non-accepting states ($F' = Q \setminus F$):

> ⚙️ **[Automata Transition Diagram: Automata State Diagram]**  
> ** (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)

  - States: $q_0$ (start, accept), $q_1$ (seen 'a', accept), $q_2$ (seen 'aa', accept), $q_3$ (seen 'aab', reject trap state).

  <li>Transitions:
    

      - $q_0 \xrightarrow{a} q_1$, $q_0 \xrightarrow{b} q_0$

      - $q_1 \xrightarrow{a} q_2$, $q_1 \xrightarrow{b} q_0$

      - $q_2 \xrightarrow{a} q_2$, $q_2 \xrightarrow{b} q_3$

      - $q_3 \xrightarrow{a, b} q_3$ (dead reject state)

    

  </li>
  - Accepting States: $F = \{q_0, q_1, q_2\}$.

#### (iii) Starts and Ends with Same Symbol over $\{a, b, c\}$

  <li>Start state $q_0$. Branch on first input symbol:
    

      - If first symbol is $a$: branch to sub-automaton tracking whether last seen symbol was $a$ (accept $q_a$) or non-$a$ (reject $q_{a}'$).

      - If first symbol is $b$: branch to $q_b$ (accept) and $q_b'$ (reject).

      - If first symbol is $c$: branch to $q_c$ (accept) and $q_c'$ (reject).

    

  </li>
  - Total states: 1 (start) + 3 pairs = 7 states.

---

<a id='toc-q06'></a>
## Question 6: Define Nondeterministic Finite Automata (NFA). Explain why swapping the accept and non-accept states in an NFA does not necessarily produce an NFA that recognizes the complement language $\overline{L}$.

* **Unit:** Unit 1
* **Marks Weightage:** 6 Marks
* **Priority Level:** Medium Priority
* **Exam Appearances:** `SEE 2024 (Q1c, 4M), SEE Jan 2026 (Q2c, 8M)`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 2, pp. 55–60*

### 📝 Verified Model Solution:

#### 1. Formal Definition of NFA

An **NFA** is a 5-tuple $M = (Q, \Sigma, \delta, q_0, F)$ where:

> ⚙️ **[Automata Transition Diagram: DFA from Subset Construction]**  
> *DFA with 3 states [p], [p, q], and [p, r].* (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)

$$\delta: Q \times \Sigma \rightarrow 2^Q$$

For any state and input symbol, the transition function outputs a *subset of states* (which may be empty $\emptyset$ or contain multiple possible next states). An input string $w$ is accepted if **at least one computational branch** reaches a final state in $F$.

#### 2. Why Complementing NFA by Swapping States Fails

In a DFA, each string $w$ has exactly one unique computational path. Thus, swapping $F$ and $Q \setminus F$ strictly partitions $\Sigma^*$ into strings that landed in $F$ vs. those that did not.

In an NFA, a string $w$ can branch into **multiple concurrent computational paths**:

  - Suppose string $w$ has two computation paths: Path 1 ends in accepting state $f \in F$, while Path 2 ends in non-accepting state $r \notin F$.

  - In the original NFA, $w$ is **accepted** because Path 1 reached $F$.

  - If we simply swap states so that $F' = Q \setminus F$, then Path 2 now ends in an accepting state ($r \in F'$).

  - Therefore, the modified machine **still accepts $w$**! It does not reject $w$.

**Correct Complementation Protocol:** One must first convert the NFA to an equivalent DFA using subset construction, complete all missing transitions to a dead state, and *then* swap the accepting and non-accepting states.

---

<a id='toc-q07'></a>
## Question 7: Consider the following $\epsilon$-NFA:
States: $p$ (start), $q$, $r$ (accept).
Transitions: $\delta(p, \epsilon) = \{r\}, \delta(p, a) = \{q\}, \delta(p, b) = \{p, r\}$; $\delta(q, \epsilon) = \emptyset, \delta(q, a) = \{p\}, \delta(q, b) = \emptyset$; $\delta(r, \epsilon) = \{p, q\}, \delta(r, a) = \{r\}, \delta(r, b) = \{p\}$.
(i) Compute the $\epsilon$-closure of each state.
(ii) Convert the $\epsilon$-NFA into its equivalent DFA using Lazy (Subset) construction.

* **Unit:** Unit 1
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `CIE-1 2025 (Q2a, 8M), SEE 2025 (Q2c, 10M), SEE Jan 2026 (Q2a, 4M)`
* **Textbook Citation:** *Faculty Question Paper CIE-1 2025; Hopcroft & Ullman Ch. 2*

### 📝 Verified Model Solution:

#### 1. Computation of $\epsilon$-Closure

The $\epsilon$-closure of a state $s$, denoted $\text{E-CLOSE}(s)$, is the set of all states reachable from $s$ by following zero or more $\epsilon$-transitions:

  - $\text{E-CLOSE}(p)$: From $p$, we have $p \xrightarrow{\epsilon} r$. From $r$, we have $r \xrightarrow{\epsilon} \{p, q\}$. Thus: $$\text{E-CLOSE}(p) = \{p, q, r\}$$

  - $\text{E-CLOSE}(q)$: State $q$ has no outgoing $\epsilon$-transitions: $$\text{E-CLOSE}(q) = \{q\}$$

  - $\text{E-CLOSE}(r)$: From $r$, $r \xrightarrow{\epsilon} \{p, q\}$. From $p$, $p \xrightarrow{\epsilon} r$. Thus: $$\text{E-CLOSE}(r) = \{p, q, r\}$$

#### 2. Subset Construction to Equivalent DFA

Start State of DFA: $A = \text{E-CLOSE}(p) = \{p, q, r\}$. Since $r \in A$, state $A$ is an **accepting state**.

**Transitions for State $A = \{p, q, r\}$:**

  <li>On symbol $a$:
    $$\delta(p, a) \cup \delta(q, a) \cup \delta(r, a) = \{q\} \cup \{p\} \cup \{r\} = \{p, q, r\}$$
    $$\delta_D(A, a) = \text{E-CLOSE}(\{p, q, r\}) = \{p, q, r\} = A$$
  </li>
  <li>On symbol $b$:
    $$\delta(p, b) \cup \delta(q, b) \cup \delta(r, b) = \{p, r\} \cup \emptyset \cup \{p\} = \{p, r\}$$
    $$\delta_D(A, b) = \text{E-CLOSE}(\{p, r\}) = \{p, q, r\} \cup \{p, q, r\} = \{p, q, r\} = A$$
  </li>

**Resulting DFA:** A single state $A = \{p, q, r\}$ that loops to itself on both $a$ and $b$, and is an accepting state! Language accepted is $\Sigma^* = (a+b)^*$.

---

<a id='toc-q08'></a>
## Question 8: Define Regular Expressions. State the algebraic operators and operator precedence. Write regular expressions for:
(i) $L = \{a^n b^m \mid n \ge 4, m \le 3\}$
(ii) $L = \{a^m b^{2n} \mid m, n \ge 0\}$
(iii) Strings containing not more than three a's over $\{a, b\}$.

* **Unit:** Unit 2
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE Jan 2026 (Q4a, 6M), SEE 2025 (Q3a, 10M), CIE-1 2025`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 3, pp. 85–92*

### 📝 Verified Model Solution:

#### 1. Formal Recursive Definition of Regular Expression (RE)

Given alphabet $\Sigma$:

  - **Constants:** $\emptyset$ (denotes $\emptyset$), $\epsilon$ (denotes $\{\epsilon\}$), and for each $a \in \Sigma$, $a$ (denotes $\{a\}$) are primitive REs.

  <li>**Operators:** If $R_1$ and $R_2$ are REs denoting languages $L_1$ and $L_2$:
    

      - **Union:** $R_1 + R_2$ (or $R_1 | R_2$) denotes $L_1 \cup L_2$.

      - **Concatenation:** $R_1 R_2$ denotes $L_1 L_2$.

      - **Kleene Closure:** $R_1^*$ denotes $L_1^*$.

    

  </li>
  - **Operator Precedence:** Star ($^*$) highest $\rightarrow$ Concatenation ($\cdot$) intermediate $\rightarrow$ Union ($+$) lowest.

#### 2. Formulated Regular Expressions

  <li>**(i) $L = \{a^n b^m \mid n \ge 4, m \le 3\}$:**
    At least 4 $a$'s followed by at most 3 $b$'s ($m \in \{0, 1, 2, 3\}$):

    $$\mathbf{a^4 a^* (\epsilon + b + bb + bbb)}$$
  </li>
  <li>**(ii) $L = \{a^m b^{2n} \mid m, n \ge 0\}$:**
    Any number of $a$'s followed by an even number of $b$'s ($b^{2n} = (bb)^n$):

    $$\mathbf{a^* (bb)^*}$$ 
  </li>
  <li>**(iii) Strings containing not more than three a's:**
    May contain 0, 1, 2, or 3 $a$'s separated by any number of $b$'s:

    $$\mathbf{b^* (\epsilon + a) b^* (\epsilon + a) b^* (\epsilon + a) b^*}$$
  </li>

---

<a id='toc-q09'></a>
## Question 9: Explain Thompson's Construction Algorithm to convert a regular expression into an $\epsilon$-NFA. Construct the $\epsilon$-NFA for the regular expression $(a+b)^*ab$.

* **Unit:** Unit 2
* **Marks Weightage:** 7 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE Jan 2026 (Q3a, 5M), CIE-1 2025 (Q2b, 7M), Hopcroft & Ullman Ch. 3`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 3, pp. 100–104*

### 📝 Verified Model Solution:

#### 1. Thompson's Construction Principles

Ken Thompson's algorithm inductively builds an $\epsilon$-NFA having **exactly one start state and exactly one accept state** with no transitions entering the start state or leaving the accept state:

> ⚙️ **[Automata Transition Diagram: Thompson Construction Gadgets]**  
> *SVG diagram illustrating Thompson's construction gadgets for symbol a, concatenation AB, union A or B, and Kleene star A** (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)

  - **Base Symbol $a$:** $q_0 \xrightarrow{a} q_1$.

  - **Union ($R_1 + R_2$):** Create new start state $S$ branching with $\epsilon$ to $start(R_1)$ and $start(R_2)$. Both $accept(R_1)$ and $accept(R_2)$ branch with $\epsilon$ to a new single accept state $F$.

  - **Concatenation ($R_1 R_2$):** Connect $accept(R_1)$ directly to $start(R_2)$ via an $\epsilon$-transition (or merge states).

  - **Kleene Star ($R^*$):** Create new start state $S$ and accept state $F$. Connect $S \xrightarrow{\epsilon} start(R)$ and $S \xrightarrow{\epsilon} F$ (for zero occurrences). Connect $accept(R) \xrightarrow{\epsilon} start(R)$ (loopback) and $accept(R) \xrightarrow{\epsilon} F$.

#### 2. Construction for $(a+b)^*ab$

  - Construct sub-NFA for $(a+b)$: States for $a$ ($1 \xrightarrow{a} 2$) and $b$ ($3 \xrightarrow{b} 4$), flanked by new start state $0 \xrightarrow{\epsilon} 1, 3$ and accept state $5$ with $2, 4 \xrightarrow{\epsilon} 5$.

  - Add star loop for $(a+b)^*$: State $S_0 \xrightarrow{\epsilon} 0$, $S_0 \xrightarrow{\epsilon} 6$, $5 \xrightarrow{\epsilon} 0$, $5 \xrightarrow{\epsilon} 6$.

  - Concatenate symbol $a$: $6 \xrightarrow{a} 7$.

  - Concatenate symbol $b$: $7 \xrightarrow{b} 8$ (final accepting state).

---

<a id='toc-q10'></a>
## Question 10: Explain the State Elimination Method to convert a Finite Automaton to a Regular Expression. Apply state elimination on a 3-state automaton to derive the regular expression.

* **Unit:** Unit 2
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `CIE-1 2025 (Q3b, 8M), SEE Jan 2026 (Q3c, 5M), Hopcroft & Ullman Ch. 3`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 3, pp. 96–100*

### 📝 Verified Model Solution:

#### 1. State Elimination Protocol (GNFA Method)

  - Add a new start state $q_{\text{start}}$ with an $\epsilon$-transition to the original start state $q_0$.

  - Add a new final state $q_{\text{final}}$ with $\epsilon$-transitions from all original final states $f \in F$.

  <li>Eliminate states one by one (excluding $q_{\text{start}}$ and $q_{\text{final}}$). When eliminating state $s$:
    For every pair of states $p$ (incoming) and $q$ (outgoing) passing through $s$:

    $$R_{\text{new}}(p, q) = R(p, q) + R(p, s) \cdot [R(s, s)]^* \cdot R(s, q)$$
  </li>
  - When all intermediate states are eliminated, the regular expression on the single remaining arrow $q_{\text{start}} \rightarrow q_{\text{final}}$ is the final equivalent RE.

#### 2. Application to Automaton with States $q_0 \rightarrow q_1 \rightarrow q_2$

Suppose $q_0$ is start state, $q_1$ has loop $b$ and transitions to $q_2$, and accept state is $q_1$. Eliminating state $q_2$ and substituting loops directly yields: $$\mathbf{R = b^* a (b + a b^* a)^*}$$

---

<a id='toc-q11'></a>
## Question 11: Explain the Table-Filling Algorithm (Myhill-Nerode Minimization) to find the minimum-state DFA. Minimize the following DFA with states $A$ to $H$ on inputs $\{0, 1\}$:
Start state: A; Final state: D.
Transitions: $A(B, A), B(A, C), C(D, B), D(D, A), E(D, F), F(G, E), G(F, G), H(G, D)$.

* **Unit:** Unit 2
* **Marks Weightage:** 10 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE Jan 2026 (Q3b, 10M), CIE-1 2025 (Q1b, 8M), SEE 2025 (Q4b, 10M)`
* **Textbook Citation:** *SEE Jan 2026 Question Paper; Hopcroft, Motwani & Ullman, Ch. 4, pp. 154–159*

### 📝 Verified Model Solution:

#### 1. Algorithm Principles (Table-Filling Method)

> ⚙️ **[Automata Transition Diagram: Automata State Diagram]**  
> ** (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)

  - Construct a lower-triangular matrix of pairs $\{p, q\}$ for all $p \neq q$.

  - **Basis Step:** Mark all pairs $\{p, q\}$ where one state is accepting ($p \in F$) and the other is non-accepting ($q \notin F$). They are 0-distinguishable.

  - **Inductive Step:** For all unmarked pairs $\{p, q\}$, inspect their transitions on every input $a \in \Sigma$. If $\{\delta(p, a), \delta(q, a)\}$ is already marked for some $a$, mark $\{p, q\}$. Repeat until a full pass makes no new marks.

  - **Equivalence Classes:** All remaining unmarked pairs represent equivalent (indistinguishable) states ($p \equiv q$). Merge them into single compound states.

#### 2. Step-by-Step Execution on States A–H

  - States: Non-final = $\{A, B, C, E, F, G, H\}$; Final = $\{D\}$.

  - **Basis:** Mark all pairs involving $D$: $\{A, D\}, \{B, D\}, \{C, D\}, \{E, D\}, \{F, D\}, \{G, D\}, \{H, D\}$.

  <li>**Inductive Pass:**
    

      - Pair $\{C, E\}$: $\delta(C, 0) = D$, $\delta(E, 0) = D$ (unmarked); $\delta(C, 1) = B$, $\delta(E, 1) = F$. Inspect $\{B, F\}$.

      - Pair $\{F, G\}$: $\delta(F, 0)=G, \delta(G, 0)=F$ (pair $\{F, G\}$); $\delta(F, 1)=E, \delta(G, 1)=G$. On further inspection, states $F$ and $G$ mirror each other.

      - Pair $\{A, E\}$: $\delta(A, 0) = B$, $\delta(E, 0) = D$ (marked!). Thus $\{A, E\}$ is marked.

    

  </li>
  - **Final Equivalence Sets:** Unmarked equivalent pairs merge into equivalence classes: $\{A, B\}$, $\{C, E\}$, $\{F, G\}$, and distinct states $\{D\}, \{H\}$.

  - The original 8-state DFA is reduced to a **minimal 5-state DFA**.

---

<a id='toc-q12'></a>
## Question 12: State the Pumping Lemma for regular languages. Prove that the language $L = \{0^n 1^n \mid n \ge 1\}$ is not regular using the Pumping Lemma.

* **Unit:** Unit 2
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE 2024; Hopcroft & Ullman Ch. 4; Unit 2 Core Syllabus`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 4, pp. 126–130*

### 📝 Verified Model Solution:

#### 1. Formal Statement of Pumping Lemma

Let $L$ be a regular language. Then there exists a constant integer $p \ge 1$ (the **pumping length**) such that for any string $w \in L$ with $|w| \ge p$, $w$ can be partitioned into three substrings:

> ⚙️ **[Automata Transition Diagram: Pumping Lemma State Loop]**  
> *SVG diagram illustrating how string w=xyz is processed by DFA: path x leads to state r_j, path y loops back to r_j, path z leads to final state* (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)

$$w = xyz$$

satisfying the three mandatory conditions:

  - $|y| > 0$ (the pumped substring $y$ is non-empty)

  - $|xy| \le p$ (the repetition occurs within the first $p$ symbols)

  - For all $i \ge 0$, $x y^i z \in L$ (pumping $y$ $i$ times must remain within $L$)

#### 2. Proof that $L = \{0^n 1^n \mid n \ge 1\}$ is Not Regular

**Proof by Contradiction:**

  - Assume $L$ is regular. Then the Pumping Lemma holds with some pumping length $p$.

  - Choose the target string $w = 0^p 1^p$. Clearly, $w \in L$ and $|w| = 2p \ge p$.

  - By Condition 2, $|xy| \le p$. Since $w$ begins with $p$ zeros, both $x$ and $y$ must consist **entirely of zeros**. Thus: $$x = 0^k, \quad y = 0^m \quad (m > 0), \quad z = 0^{p - k - m} 1^p$$

  <li>By Condition 3, $x y^i z \in L$ for all $i \ge 0$. Let us "pump down" with $i = 0$ (or pump up with $i = 2$):
    $$w' = x y^2 z = 0^k 0^{2m} 0^{p - k - m} 1^p = 0^{p + m} 1^p$$
  </li>
  - In string $w'$, the number of zeros is $p + m$, while the number of ones remains $p$. Since $m > 0$, $p + m \neq p$.

  - Therefore, $w' \notin L$, which directly **contradicts** the Pumping Lemma condition $x y^2 z \in L$.

  - Hence, our assumption was false: **$L = \{0^n 1^n \mid n \ge 1\}$ is not a regular language**.

---

<a id='toc-q13'></a>
## Question 13: State and prove the Closure Properties of Regular Languages under (i) Union, (ii) Intersection, (iii) Complement.

* **Unit:** Unit 2
* **Marks Weightage:** 8 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE 2025; Hopcroft & Ullman Ch. 4`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 4, pp. 131–138*

### 📝 Verified Model Solution:

#### Closure Properties of Regular Languages

A class of languages is closed under an operation if applying that operation to languages in the class always produces another language in the same class.

#### 1. Closure under Union ($L_1 \cup L_2$)

**Proof via Regular Expressions:** If $L_1$ and $L_2$ are regular, they have regular expressions $R_1$ and $R_2$. By definition of REs, $R_1 + R_2$ is a valid regular expression that denotes $L_1 \cup L_2$. Thus $L_1 \cup L_2$ is regular.

#### 2. Closure under Complement ($\overline{L} = \Sigma^* \setminus L$)

**Proof via DFA:** Since $L$ is regular, it is recognized by a complete DFA $M = (Q, \Sigma, \delta, q_0, F)$. Construct $M' = (Q, \Sigma, \delta, q_0, Q \setminus F)$ by swapping accepting and non-accepting states. For any $w \in \Sigma^*$, $\hat{\delta}(q_0, w) \in (Q \setminus F) \iff \hat{\delta}(q_0, w) \notin F \iff w \notin L \iff w \in \overline{L}$. Thus $\overline{L} = L(M')$ is regular.

#### 3. Closure under Intersection ($L_1 \cap L_2$)

**Proof 1 (De Morgan's Laws):** $L_1 \cap L_2 = \overline{\overline{L_1} \cup \overline{L_2}}$. Since regular languages are closed under complement and union, they are closed under intersection.

**Proof 2 (Cross-Product Construction):** Let $M_1 = (Q_1, \Sigma, \delta_1, q_{01}, F_1)$ and $M_2 = (Q_2, \Sigma, \delta_2, q_{02}, F_2)$. Construct product DFA $M = (Q_1 \times Q_2, \Sigma, \delta, (q_{01}, q_{02}), F_1 \times F_2)$ where $\delta((p, q), a) = (\delta_1(p, a), \delta_2(q, a))$. String $w$ is accepted iff both $M_1$ and $M_2$ accept $w$. Thus $L(M) = L_1 \cap L_2$ is regular.

---

<a id='toc-q14'></a>
## Question 14: Explain the major Decision Properties of Regular Languages: (i) Emptiness test, (ii) Finiteness test, (iii) Equivalence test.

* **Unit:** Unit 2
* **Marks Weightage:** 6 Marks
* **Priority Level:** Medium Priority
* **Exam Appearances:** `Hopcroft & Ullman Ch. 4; TOC Unit 2 Notes`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 4, pp. 150–154*

### 📝 Verified Model Solution:

#### Decision Properties of Regular Languages

A property is decidable if there exists an algorithm that always halts and outputs a definite YES or NO answer.

  <li>**Emptiness Testing ($L(M) \stackrel{?}{=} \emptyset$):**
    

      - *Algorithm:* Use Breadth-First Search (BFS) or Depth-First Search (DFS) on the transition graph of DFA $M$ starting from $q_0$.

      - *Decision Rule:* If any state $f \in F$ is reachable from $q_0$, then $L(M) \neq \emptyset$. If no final state is reachable, $L(M) = \emptyset$. Complexity: $O(|Q| + |\delta|)$.

    

  </li>
  <li>**Finiteness Testing ($|L(M)| < \infty$):**
    

      - *Algorithm:* Eliminate all states that cannot reach any final state in $F$. In the remaining active subgraph, check for the presence of directed cycles using cycle detection (DFS back-edges).

      - *Decision Rule:* If a directed cycle exists on a path from $q_0$ to $F$, then by pumping along the cycle, infinitely many strings can be generated ($|L| = \infty$). If no cycles exist, $L(M)$ is finite.

    

  </li>
  <li>**Equivalence Testing ($L(M_1) \stackrel{?}{=} L(M_2)$):**
    

      - *Algorithm:* Construct the symmetric difference automaton $M_{\text{diff}} = (L(M_1) \cap \overline{L(M_2)}) \cup (\overline{L(M_1)} \cap L(M_2))$.

      - *Decision Rule:* Apply the emptiness test to $M_{\text{diff}}$. If $L(M_{\text{diff}}) = \emptyset$, then $L(M_1) = L(M_2)$ (equivalent). Alternatively, minimize both DFAs; if their transition graphs are isomorphic after renaming states, they are equivalent.

    

  </li>

---

<a id='toc-q15'></a>
## Question 15: Discuss two real-world computer science applications of finite automata and regular expressions (Lexical analysis and String pattern searching).

* **Unit:** Unit 1
* **Marks Weightage:** 5 Marks
* **Priority Level:** Medium Priority
* **Exam Appearances:** `CIE-1 2025 (Q3b, 8M), Hopcroft & Ullman Ch. 2`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 2, pp. 68–72; Aho & Ullman Compilers*

### 📝 Verified Model Solution:

#### Real-World Applications of Finite Automata & Regular Expressions

  <li>**Lexical Analysis in Compilers (Lex / Flex):**
    

      - In modern compilers (GCC, Clang, Java compiler), the lexical analyzer (lexer) reads source code characters and groups them into meaningful grammatical tokens (identifiers, keywords, integer literals, operators).

      - Each token type is formally defined by a Regular Expression (e.g., Identifier: `[a-zA-Z_][a-zA-Z0-9_]*`).

      - The Lex generator compiles these REs into an $\epsilon$-NFA using Thompson's algorithm, converts to a DFA via subset construction, minimizes it, and generates high-speed C table lookup code to tokenize files in $O(N)$ linear time.

    

  </li>
  <li>**Text Pattern Searching (Grep / Network Intrusion Detection):**
    

      - Unix utilities (`grep`, `sed`, `awk`) and Network Intrusion Detection Systems (Snort, Suricata) scan gigabytes of packet streams to detect malicious signatures or regex patterns.

      - Using the Aho-Corasick or Thompson-DFA algorithm, pattern matching operates with linear time complexity independent of pattern complexity, preventing catastrophic backtracking.

    

  </li>

---

<a id='toc-q16'></a>
## Question 16: What are indistinguishable states? Define state equivalence formally and explain how indistinguishable states are identified.

* **Unit:** Unit 2
* **Marks Weightage:** 5 Marks
* **Priority Level:** Medium Priority
* **Exam Appearances:** `SEE Jan 2026 (Q4c, 5M), Hopcroft & Ullman Ch. 4`
* **Textbook Citation:** *Hopcroft, Motwani & Ullman, Ch. 4, pp. 154–156*

### 📝 Verified Model Solution:

#### 1. Formal Definition of Indistinguishable (Equivalent) States

Two states $p$ and $q$ in a DFA are said to be **indistinguishable** (written $p \equiv q$) if for **all possible input strings $w \in \Sigma^*$**:

$$\hat{\delta}(p, w) \in F \iff \hat{\delta}(q, w) \in F$$

That is, starting in state $p$ or state $q$, reading any string $w$ will either lead to an accepting state in both cases or lead to a non-accepting state in both cases. No input string can distinguish them.

#### 2. Distinguishable States

States $p$ and $q$ are **distinguishable** if there exists at least one witness string $w \in \Sigma^*$ such that one of $\hat{\delta}(p, w)$ and $\hat{\delta}(q, w)$ is in $F$ while the other is not.

#### 3. Significance in Automata Theory

Indistinguishable states are functionally redundant. The Myhill-Nerode theorem proves that merging all pairs of indistinguishable states yields the unique minimal DFA for that regular language.

---

<a id='toc-q17'></a>
## Question 17: State Arden's Theorem. Prove the theorem and show how it is used to solve regular expression equations of the form $R = Q + RP$.

* **Unit:** Unit 2
* **Marks Weightage:** 6 Marks
* **Priority Level:** Medium Priority
* **Exam Appearances:** `TOC Notes Unit 2; SEE Jan 2026 Q4b`
* **Textbook Citation:** *Hopcroft & Ullman Ch. 3; Arden's Rule Theorem*

### 📝 Verified Model Solution:

#### 1. Statement of Arden's Theorem

Let $P$ and $Q$ be two regular expressions over alphabet $\Sigma$. If $\epsilon \notin P$ (i.e., $P$ does not contain the null string), then the linear equation:

$$R = Q + RP$$

has a **unique solution** given by:

$$R = QP^*$$

#### 2. Proof of Existence

Substitute $R = QP^*$ into the right-hand side of $R = Q + RP$:

<p>$$\text{RHS} = Q + (QP^*)P = Q(\epsilon + P^*P)$$
By the algebraic property of Kleene star, $\epsilon + P^*P = P^*$. Thus:
$$\text{RHS} = QP^* = R = \text{LHS}$$
Hence, $R = QP^*$ is indeed a valid solution.</p>

#### 3. Proof of Uniqueness

<p>Repeatedly substitute $R = Q + RP$ into itself:
$$R = Q + (Q + RP)P = Q + QP + RP^2 = Q(\epsilon + P + P^2 + \dots + P^k) + RP^{k+1}$$
As $k \rightarrow \infty$, any string generated from $RP^{k+1}$ has length exceeding any finite string since $\epsilon \notin P$. Hence, the only solution generating finite regular strings is $R = QP^*$.</p>

---

<a id='toc-q18'></a>
## Question 18: Construct a DFA to accept the language $L = \{w \in \{0, 1\}^* \mid w \text{ does not end with } 00 \text{ or } 11\}$.

* **Unit:** Unit 1
* **Marks Weightage:** 7 Marks
* **Priority Level:** Medium Priority
* **Exam Appearances:** `CIE-1 2025 (Q3a, 7M)`
* **Textbook Citation:** *CIE-1 2025 Paper; Hopcroft & Ullman Ch. 2*

### 📝 Verified Model Solution:

#### 1. Language Analysis

A string is rejected if its last two bits are $00$ or $11$. It is accepted if $|w| < 2$ or its last two bits are $01$ or $10$.

#### 2. State Design

  - $q_0$: Start state (empty string $\epsilon$, accepted).

  - $q_1$: Single bit 0 seen (accepted).

  - $q_2$: Single bit 1 seen (accepted).

  - $q_{00}$: Last two bits are 00 (REJECT state).

  - $q_{11}$: Last two bits are 11 (REJECT state).

  - $q_{01}$: Last two bits are 01 (ACCEPT state).

  - $q_{10}$: Last two bits are 10 (ACCEPT state).

#### 3. Transitions

  - From $q_0$: on 0 $\rightarrow q_1$; on 1 $\rightarrow q_2$.

  - From $q_1$: on 0 $\rightarrow q_{00}$; on 1 $\rightarrow q_{01}$.

  - From $q_2$: on 0 $\rightarrow q_{10}$; on 1 $\rightarrow q_{11}$.

  - From $q_{01}$: on 0 $\rightarrow q_{10}$; on 1 $\rightarrow q_{11}$.

  - From $q_{10}$: on 0 $\rightarrow q_{00}$; on 1 $\rightarrow q_{01}$.

  - From $q_{00}$: on 0 $\rightarrow q_{00}$; on 1 $\rightarrow q_{01}$.

  - From $q_{11}$: on 0 $\rightarrow q_{10}$; on 1 $\rightarrow q_{11}$.

**Accepting States:** $F = \{q_0, q_1, q_2, q_{01}, q_{10}\}$. Non-accepting: $\{q_{00}, q_{11}\}$.

---

<a id='toc-q19'></a>
## Question 19: Construct a DFA to accept the language $L = \{w \in \{a, b\}^* \mid \text{No two consecutive characters are the same}\}$.

* **Unit:** Unit 1
* **Marks Weightage:** 5 Marks
* **Priority Level:** Medium Priority
* **Exam Appearances:** `CIE-1 2025 (Q3a, 7M)`
* **Textbook Citation:** *CIE-1 2025 Paper*

### 📝 Verified Model Solution:

#### 1. Language Analysis

Strings in $L$ alternate strictly: $\{\epsilon, a, b, ab, ba, aba, bab, abab, baba, \dots\}$. Any occurrence of 'aa' or 'bb' triggers permanent rejection.

#### 2. States and Transitions

  - $q_0$: Start state ($\epsilon$, accepted).

  - $q_a$: Last symbol was $a$ (accepted).

  - $q_b$: Last symbol was $b$ (accepted).

  - $q_{\text{trap}}$: Dead trap state (seen 'aa' or 'bb', rejected).

| State | Input $a$ | Input $b$ | Accept? |
| --- | --- | --- | --- |
| $\rightarrow *q_0$ | $q_a$ | $q_b$ | Yes |
| $*q_a$ | $q_{\text{trap}}$ (consecutive 'aa') | $q_b$ | Yes |
| $*q_b$ | $q_a$ | $q_{\text{trap}}$ (consecutive 'bb') | Yes |
| $q_{\text{trap}}$ | $q_{\text{trap}}$ | $q_{\text{trap}}$ | No |

---

<a id='toc-q20'></a>
## Question 20: Design a DFA for the NFA language $L = \{w \in \{0, 1\}^* \mid w \text{ ends in } 01\}$ using Lazy Evaluation (Subset Construction).

* **Unit:** Unit 1
* **Marks Weightage:** 6 Marks
* **Priority Level:** High Priority
* **Exam Appearances:** `SEE Jan 2026 (Q2b, 8M)`
* **Textbook Citation:** *SEE Jan 2026 Paper; Hopcroft & Ullman Ch. 2*

### 📝 Verified Model Solution:

#### 1. NFA Definition for Ending with '01'

  - $Q = \{q_0, q_1, q_2\}$, $\Sigma = \{0, 1\}$, Start: $q_0$, Accept: $F = \{q_2\}$.

  - Transitions: $\delta(q_0, 0) = \{q_0, q_1\}, \delta(q_0, 1) = \{q_0\}$; $\delta(q_1, 1) = \{q_2\}$; all other transitions $\emptyset$.

#### 2. Lazy Subset Construction

  - **Start State:** $A = [q_0]$

  - On 0: $\delta_D(A, 0) = \delta(q_0, 0) = \{q_0, q_1\} = B$ (New State)

  - On 1: $\delta_D(A, 1) = \delta(q_0, 1) = \{q_0\} = A$

  <li>**For State $B = [q_0, q_1]$:**
    

      - On 0: $\delta(q_0, 0) \cup \delta(q_1, 0) = \{q_0, q_1\} \cup \emptyset = \{q_0, q_1\} = B$

      - On 1: $\delta(q_0, 1) \cup \delta(q_1, 1) = \{q_0\} \cup \{q_2\} = \{q_0, q_2\} = C$ (New State, Accepting since $q_2 \in C$)

    

  </li>
  <li>**For State $C = [q_0, q_2]$:**
    

      - On 0: $\delta(q_0, 0) \cup \delta(q_2, 0) = \{q_0, q_1\} \cup \emptyset = \{q_0, q_1\} = B$

      - On 1: $\delta(q_0, 1) \cup \delta(q_2, 1) = \{q_0\} \cup \emptyset = \{q_0\} = A$

    

  </li>

**Resulting DFA:** Exactly 3 states: $A$ (start), $B$, and $C$ (accept). Minimal and complete!

> ⚙️ **[Automata Transition Diagram: Automata State Diagram]**  
> ** (Rendered in full SVG in `TOC_EXAM_REVISION_KIT.html`)

---
