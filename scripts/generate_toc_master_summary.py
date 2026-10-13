"""
generate_toc_master_summary.py
Generates TOC_Materials/TOC_EXAM_MASTER_SUMMARY.md
High-yield, mathematically rigorous exam summary for Theory of Computation (24IS54), CIE-1 (Unit 1 & Unit 2).
"""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOC_MAT = os.path.join(ROOT, "TOC_Materials")
TARGET_FILE = os.path.join(TOC_MAT, "TOC_EXAM_MASTER_SUMMARY.md")

CONTENT = r"""# 🧠 Theory of Computation (24IS54) — Exam Master Revision Summary

> **Course Code:** 24IS54 | **Credits:** 3:0:0 | **Semester:** V (ISE)  
> **CIE-1 Syllabus Coverage:** Unit 1 (Finite Automata) & Unit 2 (Regular Expressions, Properties of Regular Languages & Minimization)  
> **Standard Reference:** Hopcroft, Motwani & Ullman, *Introduction to Automata Theory, Languages, and Computation (3rd Edition)*

---

## 📑 Quick Navigation
1. [Unit 1: Central Concepts of Automata Theory](#1-unit-1-central-concepts-of-automata-theory)
2. [Unit 1: Deterministic Finite Automata (DFA)](#2-unit-1-deterministic-finite-automata-dfa)
3. [Unit 1: DFA Design Blueprints & Modulo Arithmetic](#3-unit-1-dfa-design-blueprints--modulo-arithmetic)
4. [Unit 1: Nondeterministic Finite Automata (NFA)](#4-unit-1-nondeterministic-finite-automata-nfa)
5. [Unit 1: Subset Construction (NFA to DFA Equivalence)](#5-unit-1-subset-construction-nfa-to-dfa-equivalence)
6. [Unit 1: Finite Automata with $\epsilon$-Transitions ($\epsilon$-NFA)](#6-unit-1-finite-automata-with-epsilon-transitions-epsilon-nfa)
7. [Unit 1: Applications of Finite Automata](#7-unit-1-applications-of-finite-automata)
8. [Unit 2: Regular Expressions (RE) & Algebraic Laws](#8-unit-2-regular-expressions-re--algebraic-laws)
9. [Unit 2: RE to Finite Automata (Thompson's Construction)](#9-unit-2-re-to-finite-automata-thompsons-construction)
10. [Unit 2: Finite Automata to RE (State Elimination & Arden's Theorem)](#10-unit-2-finite-automata-to-re-state-elimination--ardens-theorem)
11. [Unit 2: The Pumping Lemma for Regular Languages](#11-unit-2-the-pumping-lemma-for-regular-languages)
12. [Unit 2: Closure Properties of Regular Languages](#12-unit-2-closure-properties-of-regular-languages)
13. [Unit 2: Decision Properties of Regular Languages](#13-unit-2-decision-properties-of-regular-languages)
14. [Unit 2: Equivalence & Minimization of DFA (Table-Filling Algorithm)](#14-unit-2-equivalence--minimization-of-dfa-table-filling-algorithm)
15. [High-Yield Exam Tips & Comparison Matrices](#15-high-yield-exam-tips--comparison-matrices)

---

## 1. Unit 1: Central Concepts of Automata Theory

### 1.1 Core Mathematical Definitions
* **Alphabet ($\Sigma$):** A finite, non-empty set of symbols.
  * Examples: $\Sigma = \{0, 1\}$ (binary alphabet), $\Sigma = \{a, b\}$, $\Sigma = \{a, b, \dots, z\}$.
* **String (Word, $w$):** A finite sequence of symbols chosen from $\Sigma$.
  * **String Length ($|w|$):** Number of symbol positions in $w$. Example: $|01101| = 5$.
* **Empty String ($\epsilon$ or $\lambda$):** The unique string containing zero symbols.
  * Length: $|\epsilon| = 0$.
  * Identity element for string concatenation: $w\epsilon = \epsilon w = w$.
* **Powers of an Alphabet ($\Sigma^k$):** The set of all strings of length exactly $k$ over $\Sigma$.
  * $\Sigma^0 = \{\epsilon\}$.
  * $\Sigma^1 = \Sigma = \{0, 1\}$.
  * $\Sigma^2 = \{00, 01, 10, 11\}$.
* **Kleene Star ($\Sigma^*$):** The set of all strings of all possible finite lengths over $\Sigma$, including $\epsilon$.
  $$\Sigma^* = \bigcup_{i=0}^{\infty} \Sigma^i = \Sigma^0 \cup \Sigma^1 \cup \Sigma^2 \cup \dots$$
  * $\Sigma^*$ is always countably infinite (for non-empty $\Sigma$).
* **Positive Closure ($\Sigma^+$):** The set of all strings over $\Sigma$ excluding the empty string.
  $$\Sigma^+ = \bigcup_{i=1}^{\infty} \Sigma^i = \Sigma^* \setminus \{\epsilon\}$$
  * Note: $\Sigma^* = \Sigma^+ \cup \{\epsilon\}$.
* **Language ($L$):** Any subset of $\Sigma^*$, i.e., $L \subseteq \Sigma^*$.
  * **Finite Language:** $L = \{0, 01, 11\}$.
  * **Infinite Language:** $L = \{0^n 1^n \mid n \ge 1\}$.
  * **Empty Language ($\emptyset$):** Contains zero strings, $|\emptyset| = 0$.
  * **Language containing only empty string ($\{\epsilon\}$):** Contains one string, $|\{\epsilon\}| = 1 \ne 0$.
  * *Critical Exam Distinction:* $\emptyset \ne \{\epsilon\}$, because $|\emptyset| = 0$ while $|\{\epsilon\}| = 1$.

---

## 2. Unit 1: Deterministic Finite Automata (DFA)

### 2.1 Formal 5-Tuple Definition
A **Deterministic Finite Automaton (DFA)** is formally defined as a 5-tuple:
$$M = (Q, \Sigma, \delta, q_0, F)$$

| Component | Meaning | Mathematical Specification |
|---|---|---|
| $Q$ | Finite set of internal states | $Q \ne \emptyset$, $|Q| < \infty$ |
| $\Sigma$ | Finite input alphabet | $\Sigma \ne \emptyset$, $|Q| \cap \Sigma = \emptyset$ |
| $\delta$ | State transition function | $\delta: Q \times \Sigma \to Q$ |
| $q_0$ | Unique start (initial) state | $q_0 \in Q$ |
| $F$ | Set of final (accepting) states | $F \subseteq Q$ |

### 2.2 Determinism Properties
1. For every state $q \in Q$ and symbol $a \in \Sigma$, $\delta(q, a)$ produces **exactly one** next state.
2. No choices or guessing: Given an input string, the computational path is completely predetermined.
3. No $\epsilon$-transitions: Transitions can only occur upon consuming an actual input symbol.
4. Completeness: A valid DFA must specify transitions for every symbol in $\Sigma$ from every state $q \in Q$. Missing transitions must lead to an explicit **Dead State (Trap State)**.

### 2.3 Extended Transition Function ($\hat{\delta}$)
The extended transition function $\hat{\delta}: Q \times \Sigma^* \to Q$ formalizes reading an entire string $w$:
* **Basis:** $\hat{\delta}(q, \epsilon) = q$ (reading no input keeps the machine in state $q$).
* **Inductive Step:** For any string $w = xa$ where $x \in \Sigma^*$ and $a \in \Sigma$:
  $$\hat{\delta}(q, xa) = \delta(\hat{\delta}(q, x), a)$$

### 2.4 Language Acceptance
The language accepted by a DFA $M$ is:
$$L(M) = \{w \in \Sigma^* \mid \hat{\delta}(q_0, w) \in F\}$$
A string $w$ is **rejected** if $\hat{\delta}(q_0, w) \notin F$.

---

## 3. Unit 1: DFA Design Blueprints & Modulo Arithmetic

### 3.1 Blueprint 1: Binary Divisibility / Modulo $m$ Automata
To design a DFA accepting binary numbers divisible by $m$:
* **States:** Exactly $m$ states representing the remainder modulo $m$: $Q = \{q_0, q_1, \dots, q_{m-1}\}$.
* **Start state:** $q_0$ (value 0).
* **Accept state:** $F = \{q_0\}$ (remainder 0).
* **Recurrence relation:** When reading binary from left to right, appending bit $b \in \{0, 1\}$ transforms accumulated integer value $v$ to $2v + b$.
  $$\delta(q_r, b) = q_{(2r + b) \pmod m}$$

#### Divisibility by 5 Example ($m = 5$):
* $Q = \{q_0, q_1, q_2, q_3, q_4\}$, $q_0 \in F$:
  * $\delta(q_0, 0) = q_{(0 \cdot 2 + 0)\%5} = q_0$; $\delta(q_0, 1) = q_{(0 \cdot 2 + 1)\%5} = q_1$
  * $\delta(q_1, 0) = q_{(1 \cdot 2 + 0)\%5} = q_2$; $\delta(q_1, 1) = q_{(1 \cdot 2 + 1)\%5} = q_3$
  * $\delta(q_2, 0) = q_{(2 \cdot 2 + 0)\%5} = q_4$; $\delta(q_2, 1) = q_{(2 \cdot 2 + 1)\%5} = q_0$
  * $\delta(q_3, 0) = q_{(3 \cdot 2 + 0)\%5} = q_1$; $\delta(q_3, 1) = q_{(3 \cdot 2 + 1)\%5} = q_2$
  * $\delta(q_4, 0) = q_{(4 \cdot 2 + 0)\%5} = q_3$; $\delta(q_4, 1) = q_{(4 \cdot 2 + 1)\%5} = q_4$

### 3.2 Blueprint 2: Substring Matching ("Contains $P$")
* For a pattern $P$ of length $k$, minimum states = $k + 1$.
* States track the longest prefix of $P$ matched so far.
* Once the final state (representing matching the full pattern $P$) is reached, it becomes an **absorbing accept state** ($\delta(q_k, a) = q_k$ for all $a$).
* Mismatch transitions fall back to the state representing the longest proper prefix of $P$ that is also a suffix of the string seen so far (KMP pattern fallback).

### 3.3 Blueprint 3: Parity / Product Automaton
* Language: Strings over $\{a, b\}$ with even number of $a$'s AND even number of $b$'s.
* State coordinates: $(count_a \pmod 2, count_b \pmod 2)$.
* $Q = \{q_{ee}, q_{eo}, q_{oe}, q_{oo}\}$ where $q_{ee}$ is start and only accepting state.
* Transitions flip only the corresponding coordinate:
  * Reading $a$ toggles the first index ($e \leftrightarrow o$).
  * Reading $b$ toggles the second index ($e \leftrightarrow o$).

---

## 4. Unit 1: Nondeterministic Finite Automata (NFA)

### 4.1 Formal 5-Tuple Definition
An **NFA** is a 5-tuple:
$$N = (Q, \Sigma, \delta, q_0, F)$$
Where the transition function maps a state and symbol to a **subset of states**:
$$\delta: Q \times \Sigma \to \mathcal{P}(Q) \quad (\text{power set of } Q)$$

### 4.2 Key NFA Characteristics
1. **Multiple Next States:** From state $q$ on input $a$, the machine can transition to $0, 1, \text{or multiple states}$.
2. **Missing Transitions (Dead ends):** If $\delta(q, a) = \emptyset$, that branch of computation dies immediately.
3. **Acceptance Condition:** An NFA accepts string $w$ if **at least one** computation path ends in an accepting state:
   $$L(N) = \{w \in \Sigma^* \mid \hat{\delta}(q_0, w) \cap F \ne \emptyset\}$$

### 4.3 Why Complementing an NFA by Swapping $F$ and $Q \setminus F$ FAILS
> **Crucial Exam Question (6M/8M):**
* In a DFA, swapping accept and non-accept states computes the exact complement $\overline{L(M)} = \Sigma^* \setminus L(M)$ because every input string has exactly one deterministic trajectory.
* In an NFA, an input string $w$ may branch into multiple paths, say path $A$ reaching an accept state and path $B$ reaching a non-accept state.
  * In the original NFA: $w$ is accepted (because path $A$ succeeds).
  * If states are swapped: path $B$ is now in the new accept set, so the swapped machine ALSO accepts $w$!
  * Thus, swapping states does NOT complement an NFA language. An NFA must first be converted to a DFA via subset construction before inverting final states.

---

## 5. Unit 1: Subset Construction (NFA to DFA Equivalence)

### 5.1 Theorem
> **Theorem:** Every NFA has an equivalent DFA that accepts the exact same language: $L(D) = L(N)$.

### 5.2 Algorithm (Powerset Construction)
Given NFA $N = (Q_N, \Sigma, \delta_N, q_0, F_N)$, construct DFA $D = (Q_D, \Sigma, \delta_D, q_D^0, F_D)$:
1. **DFA States ($Q_D$):** Subsets of $Q_N$, i.e., $Q_D \subseteq \mathcal{P}(Q_N)$. Theoretical maximum states = $2^{|Q_N|}$.
2. **DFA Start State ($q_D^0$):** $\{q_0\}$.
3. **DFA Transition Function ($\delta_D$):** For any subset state $S = \{p_1, p_2, \dots, p_k\} \in Q_D$ and symbol $a \in \Sigma$:
   $$\delta_D(S, a) = \bigcup_{p \in S} \delta_N(p, a)$$
4. **DFA Final States ($F_D$):** Any subset containing at least one NFA final state:
   $$F_D = \{S \in Q_D \mid S \cap F_N \ne \emptyset\}$$
5. **Practical Procedure:** Only construct **reachable states** starting from $\{q_0\}$ (lazy evaluation).

---

## 6. Unit 1: Finite Automata with $\epsilon$-Transitions ($\epsilon$-NFA)

### 6.1 Formal Definition
An **$\epsilon$-NFA** allows transitions without reading any input symbol:
$$\delta: Q \times (\Sigma \cup \{\epsilon\}) \to \mathcal{P}(Q)$$

### 6.2 $\epsilon\text{-CLOSURE}$ Definition
For any state $q \in Q$, $\epsilon\text{-CLOSURE}(q)$ is the set of all states reachable from $q$ following zero or more $\epsilon$-transitions:
* **Basis:** $q \in \epsilon\text{-CLOSURE}(q)$.
* **Induction:** If $p \in \epsilon\text{-CLOSURE}(q)$ and $r \in \delta(p, \epsilon)$, then $r \in \epsilon\text{-CLOSURE}(q)$.
* For a set of states $S \subseteq Q$:
  $$\epsilon\text{-CLOSURE}(S) = \bigcup_{q \in S} \epsilon\text{-CLOSURE}(q)$$

### 6.3 Converting $\epsilon$-NFA to DFA
1. **Start State:** $q_D^0 = \epsilon\text{-CLOSURE}(q_0)$.
2. **Transitions:** For each subset state $S$ and input symbol $a \in \Sigma$:
   $$\delta_D(S, a) = \epsilon\text{-CLOSURE}\left( \bigcup_{p \in S} \delta_E(p, a) \right)$$
3. **Final States:** Any subset state containing at least one state from $F_E$.

---

## 7. Unit 1: Applications of Finite Automata

1. **Lexical Analyzers in Compilers (Lex / Flex):**
   * Source code is converted into stream of tokens (identifiers, keywords, numbers, operators).
   * Token definitions are specified via Regular Expressions $\to$ compiled into $\epsilon$-NFA via Thompson's Construction $\to$ converted into DFA via Subset Construction $\to$ minimized into fast lookup tables executing in $O(n)$ time.
2. **Text Search & Pattern Matching (Grep, KMP algorithm):**
   * Searching for target strings in text files. Pattern is converted to DFA where states represent matched prefixes; transitions feed back on mismatch without backtracking the source text.
3. **Communication Protocols & Hardware Verification:**
   * Modeling network handshakes (e.g., TCP state diagram: CLOSED $\to$ SYN\_SENT $\to$ ESTABLISHED) and digital logic finite state machines (Mealy/Moore machines).

---

## 8. Unit 2: Regular Expressions (RE) & Algebraic Laws

### 8.1 Inductive Definition of Regular Expressions
Over alphabet $\Sigma$:
* **Basis:**
  1. $\emptyset$ is an RE denoting $L(\emptyset) = \emptyset$.
  2. $\epsilon$ is an RE denoting $L(\epsilon) = \{\epsilon\}$.
  3. For every $a \in \Sigma$, $a$ is an RE denoting $L(a) = \{a\}$.
* **Induction:** If $R_1$ and $R_2$ are REs denoting languages $L_1$ and $L_2$:
  1. **Union / Alternation:** $R_1 + R_2$ (or $R_1 \mid R_2$) denotes $L_1 \cup L_2$.
  2. **Concatenation:** $R_1 R_2$ denotes $L_1 L_2 = \{xy \mid x \in L_1, y \in L_2\}$.
  3. **Kleene Closure:** $R_1^*$ denotes $L_1^* = \bigcup_{i=0}^{\infty} L_1^i$.

### 8.2 Operator Precedence
$$\text{Parentheses } () \quad > \quad \text{Kleene Star } * \quad > \quad \text{Concatenation } \cdot \quad > \quad \text{Union } +$$

### 8.3 Algebraic Laws & Identities
* **Commutativity of $+:$** $L + M = M + L$ (Note: Concatenation $LM \ne ML$ in general!).
* **Associativity:** $(L + M) + N = L + (M + N)$ and $(LM)N = L(MN)$.
* **Distributivity:**
  * Left: $L(M + N) = LM + LN$
  * Right: $(M + N)L = ML + NL$
* **Identity Elements:**
  * $\emptyset + L = L + \emptyset = L$
  * $\epsilon L = L \epsilon = L$
* **Annihilator Elements:**
  * $\emptyset L = L \emptyset = \emptyset$
* **Idempotence of $+:$** $L + L = L$
* **Kleene Star Identities:**
  * $\emptyset^* = \epsilon$
  * $\epsilon^* = \epsilon$
  * $L^* = (L^*)^* = (\epsilon + L)^* = L^* L^*$
  * $L^+ = L L^* = L^* L$
  * $(L + M)^* = (L^* M^*)^* = (L^* + M^*)^*$

---

## 9. Unit 2: RE to Finite Automata (Thompson's Construction)

### 9.1 Inductive Gadgets
Thompson's algorithm constructs an equivalent $\epsilon$-NFA from an RE having:
* **Exactly one start state** with no incoming edges.
* **Exactly one accept state** with no outgoing edges.

| Expression | Structural Gadget Construction |
|---|---|
| **$\epsilon$** | State $s \xrightarrow{\epsilon} f$ |
| **$a \in \Sigma$** | State $s \xrightarrow{a} f$ |
| **$R_1 + R_2$** | New start state $s$ with $\epsilon$-transitions to $s_1$ and $s_2$. Old final states $f_1, f_2$ have $\epsilon$-transitions to new accept state $f$. |
| **$R_1 R_2$** | Connect $f_1 \xrightarrow{\epsilon} s_2$. Start is $s_1$, accept is $f_2$. |
| **$R_1^*$** | New start $s$ and new accept $f$. Transitions: $s \xrightarrow{\epsilon} s_1$, $f_1 \xrightarrow{\epsilon} f$, loopback $f_1 \xrightarrow{\epsilon} s_1$, bypass $s \xrightarrow{\epsilon} f$. |

---

## 10. Unit 2: Finite Automata to RE (State Elimination & Arden's Theorem)

### 10.1 Method 1: State Elimination
1. Add new initial state $s_{\text{new}} \xrightarrow{\epsilon} q_0$ and new accept state $F_{\text{new}}$ with $\epsilon$-transitions from all original final states.
2. For each intermediate state $s$ to be eliminated:
   * For every predecessor $p$ and successor $q$ of $s$:
     $$R_{pq}^{\text{new}} = R_{pq} + R_{ps} (R_{ss})^* R_{sq}$$
3. Repeat until only $s_{\text{new}}$ and $F_{\text{new}}$ remain. The label on the single edge connecting them is the equivalent Regular Expression.

### 10.2 Method 2: Arden's Theorem
> **Statement:** Let $P$ and $Q$ be two regular expressions over $\Sigma$. If $\epsilon \notin P$, then the equation:
> $$R = Q + RP$$
> has a **unique solution** given by:
> $$R = QP^*$$

#### Proof:
1. **Verification of solution:** Substitute $R = QP^*$ into RHS:
   $$\text{RHS} = Q + (QP^*)P = Q(\epsilon + P^* P) = Q P^* = \text{LHS}$$
   Hence $QP^*$ is indeed a solution.
2. **Uniqueness:** Assume $R = Q + RP$. Iteratively substitute $R$:
   $$R = Q + (Q + RP)P = Q + QP + RP^2$$
   $$R = Q + QP + QP^2 + \dots + QP^k + RP^{k+1} = Q(\epsilon + P + P^2 + \dots + P^k) + RP^{k+1}$$
   As $k \to \infty$, the first term generates $QP^*$. Since $\epsilon \notin P$, any string $w \in R$ with length $|w| \le k$ cannot belong to $RP^{k+1}$ (as strings in $P^{k+1}$ have length $\ge k+1$). Hence $R = QP^*$.

#### State Equation Method:
For each state $q_i$, express its incoming transitions as an algebraic equation:
$$q_i = \sum \text{predecessor} \cdot \text{symbol} \ (+ \epsilon \text{ if } q_i \text{ is start state})$$
Apply Arden's Theorem to eliminate states and solve for final states.

---

## 11. Unit 2: The Pumping Lemma for Regular Languages

### 11.1 The Pumping Lemma Theorem
> **Theorem:** Let $L$ be a regular language. Then there exists a constant $p \ge 1$ (called the **pumping length**) such that for every string $w \in L$ with $|w| \ge p$, $w$ can be decomposed into three substrings:
> $$w = xyz$$
> satisfying the following three conditions:
> 1. $|y| \ge 1$ (the pumped substring $y$ is non-empty, $y \ne \epsilon$)
> 2. $|xy| \le p$ (the pump occurs within the first $p$ symbols)
> 3. $\forall i \ge 0, \quad x y^i z \in L$

### 11.2 The Adversary Game Strategy (Proof by Contradiction)
To prove a language $L$ is **NOT regular**:
1. **Assume** $L$ is regular $\implies$ Pumping Lemma applies with pumping length $p$.
2. **Choose** a clever string $w \in L$ expressed in terms of $p$ such that $|w| \ge p$.
3. **Analyze** all possible decompositions $w = xyz$ constrained by $|xy| \le p$ and $|y| \ge 1$.
4. **Pump:** Pick an integer $i \ge 0$ (typically $i = 0$ for pumping down, or $i = 2$ for pumping up) and show that the resulting pumped string $w' = x y^i z \notin L$, creating a contradiction!
5. **Conclude:** Therefore, $L$ cannot be regular.

### 11.3 Canonical Exam Proof: $L = \{0^n 1^n \mid n \ge 0\}$ is NOT Regular
1. Assume $L$ is regular. Let $p$ be its pumping length.
2. Select $w = 0^p 1^p \in L$. Length $|w| = 2p \ge p$.
3. Condition 2 states $|xy| \le p$. Since the first $p$ symbols of $w$ are all $0$'s, substring $xy$ consists solely of $0$'s.
   * Therefore, $x = 0^k$, $y = 0^m$, $z = 0^{p - k - m} 1^p$, where $m = |y| \ge 1$ and $k + m \le p$.
4. Pump with $i = 2$: $w' = x y^2 z = 0^k 0^{2m} 0^{p - k - m} 1^p = 0^{p + m} 1^p$.
5. Since $m \ge 1$, $p + m \ne p$. The number of $0$'s ($p + m$) does not equal the number of $1$'s ($p$).
   * Thus $w' \notin L$. Contradiction!
6. Hence, $L = \{0^n 1^n \mid n \ge 0\}$ is NOT regular.

---

## 12. Unit 2: Closure Properties of Regular Languages

Regular languages are closed under all major algebraic set operations:

| Operation | Statement | Proof Mechanism |
|---|---|---|
| **Union** | If $L_1, L_2$ regular $\implies L_1 \cup L_2$ regular | RE: $R_1 + R_2$; or Thompson NFA union gadget. |
| **Concatenation** | If $L_1, L_2$ regular $\implies L_1 L_2$ regular | RE: $R_1 R_2$; connect final states of $M_1$ to start of $M_2$. |
| **Kleene Star** | If $L$ regular $\implies L^*$ regular | RE: $R^*$; Thompson feedback loop gadget. |
| **Complement** | If $L$ regular $\implies \overline{L} = \Sigma^* \setminus L$ regular | Convert to DFA $M$, swap accept & non-accept states: $F' = Q \setminus F$. |
| **Intersection** | If $L_1, L_2$ regular $\implies L_1 \cap L_2$ regular | De Morgan's Law: $L_1 \cap L_2 = \overline{\overline{L_1} \cup \overline{L_2}}$; or Product DFA with $F = F_1 \times F_2$. |
| **Difference** | If $L_1, L_2$ regular $\implies L_1 \setminus L_2$ regular | Identity: $L_1 \setminus L_2 = L_1 \cap \overline{L_2}$. |
| **Reversal** | If $L$ regular $\implies L^R = \{w^R \mid w \in L\}$ regular | Reverse all transition arrows in FA, swap start and final states. |
| **Homomorphism** | If $L$ regular $\implies h(L)$ regular | Substitute symbol $a$ with string $h(a)$ in the RE. |
| **Inverse Homomorphism**| If $L$ regular $\implies h^{-1}(L)$ regular | Construct DFA $M'$ with $\delta'(q, a) = \hat{\delta}(q, h(a))$. |

---

## 13. Unit 2: Decision Properties of Regular Languages

Algorithms exist to decide questions about regular languages in finite time:

1. **Emptiness ($L = \emptyset$):**
   * *Algorithm:* Test whether any final state $f \in F$ is reachable from start state $q_0$ using graph search (BFS / DFS).
   * *Time Complexity:* $O(|V| + |E|) = O(|Q| \cdot |\Sigma|)$.
2. **Finiteness ($|L| < \infty$):**
   * *Algorithm:* Remove unreachable and dead states. Check if the transition graph contains any directed cycle along a path from $q_0$ to some $f \in F$. If cycle exists $\implies$ infinite; else finite.
   * *Pumping Lemma criteria:* $L$ is infinite iff $\exists w \in L$ such that $n \le |w| < 2n$ (where $n = |Q|$).
3. **Membership ($w \in L$):**
   * *Algorithm:* Simulate the DFA on input string $w$. Check if $\hat{\delta}(q_0, w) \in F$.
   * *Time Complexity:* $O(|w|)$ time and $O(1)$ space.
4. **Equivalence ($L(M_1) = L(M_2)$):**
   * *Algorithm:* Construct the symmetric difference:
     $$L_{\text{diff}} = (L_1 \cap \overline{L_2}) \cup (\overline{L_1} \cap L_2)$$
     Test if $L_{\text{diff}} = \emptyset$ using the Emptiness algorithm.
   * *Alternative:* Minimize both DFAs using Table-Filling; if minimal DFAs are isomorphic up to state renaming, the languages are identical.

---

## 14. Unit 2: Equivalence & Minimization of DFA (Table-Filling Algorithm)

### 14.1 Indistinguishable vs Distinguishable States
Two states $p, q \in Q$ are **indistinguishable (equivalent, $p \sim q$)** if for all strings $w \in \Sigma^*$:
$$\hat{\delta}(p, w) \in F \iff \hat{\delta}(q, w) \in F$$
If there exists at least one string $w$ such that one state transitions to $F$ and the other transitions to $Q \setminus F$, $w$ is a **distinguishing string**, and states $p$ and $q$ are **distinguishable**.

### 14.2 The Table-Filling Algorithm (Myhill-Nerode Minimization)
1. **Pre-processing:** Eliminate all unreachable states from start state $q_0$.
2. **Table Setup:** Construct a lower-triangular table containing entries $(p, q)$ for all pairs of states with $p \ne q$.
3. **Basis Step:** For every pair $(p, q)$, if one state is accepting ($p \in F$) and the other is non-accepting ($q \notin F$), mark $(p, q)$ with $\times$ (distinguished by string $\epsilon$).
4. **Inductive Step:** Repeatedly examine all unmarked pairs $(p, q)$:
   * For each symbol $a \in \Sigma$, compute $p' = \delta(p, a)$ and $q' = \delta(q, a)$.
   * If pair $(p', q')$ is already marked $\times$, mark pair $(p, q)$ with $\times$.
   * Repeat until an entire pass makes **zero new marks**.
5. **Group Equivalent States:** Any cells remaining unmarked indicate equivalent states ($p \sim q$).
6. **Construct Quotient DFA:** Merge equivalent states into single composite states $[p]$. Update transitions: $\delta([p], a) = [\delta(p, a)]$.

---

## 15. High-Yield Exam Tips & Comparison Matrices

### 15.1 DFA vs NFA vs $\epsilon$-NFA

| Metric | DFA | NFA | $\epsilon$-NFA |
|---|---|---|---|
| **$\delta$ Mapping** | $Q \times \Sigma \to Q$ | $Q \times \Sigma \to \mathcal{P}(Q)$ | $Q \times (\Sigma \cup \{\epsilon\}) \to \mathcal{P}(Q)$ |
| **Number of Next States** | Exactly 1 | 0, 1, or multiple | 0, 1, or multiple |
| **$\epsilon$ transitions allowed?**| Strictly NO | Strictly NO | YES |
| **Expressive Power** | Regular Languages | Regular Languages | Regular Languages |
| **Equivalence** | Identical ($L(DFA) = L(NFA) = L(\epsilon\text{-NFA})$) | | |
| **Complement by swapping $F$**| YES ($F' = Q \setminus F$) | NO (Must convert to DFA first) | NO |
| **Max States in Equivalent DFA**| $N$ | $2^N$ | $2^N$ |

### 15.2 Must-Know Exam Formulas & Blueprints
1. **Modulo $m$ Binary DFA:** $m$ states; $\delta(q_r, b) = q_{(2r + b) \pmod m}$.
2. **Arden's Theorem:** $R = Q + RP \implies R = QP^*$ (valid when $\epsilon \notin P$).
3. **Pumping Lemma Conditions:** $w = xyz$, $|y| \ge 1$, $|xy| \le p$, $xy^i z \in L \ \forall i \ge 0$.
4. **Non-Regular Red Flags:** Languages requiring unbounded memory or counting:
   * $a^n b^n$, $w w^R$, $a^{n^2}$, $a^p$ ($p$ is prime) $\implies$ **NOT regular**.
   * Compare with bounded counting: $a^n b^m$ ($n \le 100$) or $a^n b^m$ ($n, m \ge 0$) $\implies$ **REGULAR**.
"""

def main():
    os.makedirs(TOC_MAT, exist_ok=True)
    with open(TARGET_FILE, "w", encoding="utf-8") as f:
        f.write(CONTENT.strip() + "\n")
    print(f"Generated {TARGET_FILE} ({len(CONTENT)} bytes)")

if __name__ == "__main__":
    main()
