# 📘 Frontend Development using React JS (24ISAEC594) — Complete Solved PYQ Bank

> **Department of Information Science & Engineering · Semester V**  
> **CIE-1 & Semester-End Examination Preparation Kit**  
> Includes all **25 in-scope exam questions and MCQs** categorized across Unit 1 and Unit 2 with verified step-by-step model answers, JSX code blocks, and textbook citations.

---

## 📑 Question Navigation Index

| Q# | Unit | Marks | Priority | Exam Occurrences | Question Summary |
|---|:---:|:---:|:---:|---|---|
| [1](#react-q01) | Unit 1 | 4M | **High** | SEE JAN 2026 | Explain the role of ReactDOM in connecting React components with ... |
| [2](#react-q02) | Unit 1 | 4M | **High** | SEE JAN 2026 | Discuss declarative and imperative programming with examples. |
| [3](#react-q03) | Unit 1 | 4M | **High** | SEE JAN 2026 | Explain how JSX is compiled internally with Babel transformations... |
| [4](#react-q04) | Unit 1 | 4M | **High** | SEE JAN 2026 | Discuss JSX syntax rules with suitable examples. |
| [5](#react-q05) | Unit 1 | 4M | **High** | SEE JAN 2026 | Write a functional component that accepts props for name and mark... |
| [6](#react-q06) | Unit 1 | 4M | **High** | SEE JAN 2026 | Write differences between props.children and normal props with an... |
| [7](#react-q07) | Unit 1 | 4M | **High** | SEE JAN 2026 | Write a Parent and Child component where parent passes a message ... |
| [8](#react-q08) | Unit 1 | 4M | **High** | SEE JAN 2026 | Explain how state flows inside a React application with an exampl... |
| [9](#react-q09) | Unit 1 | 5M | **High** | SEE JAN 2026, CIE-1 2025 | What is the Virtual DOM in React? Explain how the Reconciliation ... |
| [10](#react-q10) | Unit 1 | 6M | **High** | SEE JAN 2026, CIE-1 2025 | Explain the three phases of the React Component Lifecycle and com... |
| [11](#react-mcq01) | Unit 1 | 1M | **Medium** | SEE JAN 2026 (Part A Q1) | React favors Composition over Inheritance. This means that instea... |
| [12](#react-mcq02) | Unit 1 | 1M | **Medium** | SEE JAN 2026 (Part A Q2) | The process of converting JSX code into calls to React.createElem... |
| [13](#react-mcq03) | Unit 1 | 1M | **Medium** | SEE JAN 2026 (Part A Q3) | Which lifecycle method is used to call APIs? (a) constructor, (b)... |
| [14](#react-mcq04) | Unit 1 | 1M | **Medium** | SEE JAN 2026 (Part A Q4) | getSnapshotBeforeUpdate is used in the: (a) Mounting phase, (b) U... |
| [15](#react-q11) | Unit 2 | 4M | **High** | SEE JAN 2026 | Describe event bubbling in React with an example. |
| [16](#react-q12) | Unit 2 | 4M | **High** | SEE JAN 2026 | Build a functional component where users can type into an input b... |
| [17](#react-q13) | Unit 2 | 4M | **High** | SEE JAN 2026 | Discuss handling inputs like checkbox, and textarea with examples... |
| [18](#react-q14) | Unit 2 | 4M | **High** | SEE JAN 2026 | Why is lifting state up required? Provide a real-time example. |
| [19](#react-q15) | Unit 2 | 4M | **High** | SEE JAN 2026 | Explain useState with an example of updating state objects and ar... |
| [20](#react-q16) | Unit 2 | 4M | **High** | SEE JAN 2026 | Create a component that shows current time and updates every seco... |
| [21](#react-q17) | Unit 2 | 4M | **High** | CIE-1 2025 | State the two Rules of Hooks in React and explain why these rules... |
| [22](#react-q18) | Unit 2 | 5M | **Medium** | CIE-1 2025 | What is Prop Drilling? How does the useContext hook solve this pr... |
| [23](#react-q19) | Unit 2 | 4M | **Medium** | CIE-1 2025 | Differentiate between Controlled and Uncontrolled Components in R... |
| [24](#react-mcq05) | Unit 2 | 1M | **Medium** | SEE JAN 2026 (Part A Q5) | Inline event handlers are: (a) Recommended for reusable logic, (b... |
| [25](#react-mcq06) | Unit 2 | 1M | **Medium** | SEE JAN 2026 (Part A Q6) | Which of the following is a controlled component? (a) <input defa... |

---


# 🏛️ Unit 1: React Philosophy, SPA, Virtual DOM, JSX Compilation, Props & Components

---

### <a id="react-q01"></a>Question 1 [REACT-Q01]: Explain the role of ReactDOM in connecting React components with the browser DOM.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs; Unit 1 Slides (UNIT-1 ReactJS.pptx, slide 8)*

#### 💡 Model Answer & Technical Code:

#### 1. Role of ReactDOM

**ReactDOM** acts as the bridge or rendering engine between React's declarative component tree (Virtual DOM) and the actual browser Document Object Model (Real DOM).

- **Root Creation and Mounting:** In modern React 18+, `ReactDOM.createRoot(container)` initializes a React root on an existing HTML container node (usually `<div id="root"></div>`).
- **Rendering Virtual Trees:** `root.render(<App />)` takes the top-level React element, evaluates its component tree, and builds the in-memory Virtual DOM representation.
- **DOM Reconciliation & Commit:** When state changes, ReactDOM receives the reconciliation diff from React and efficiently performs the minimum necessary DOM mutations (insertions, updates, deletions) using browser DOM APIs (like `document.createElement`, `appendChild`).
- **Portals Support:** `ReactDOM.createPortal(child, domNode)` allows rendering components into a DOM node outside the parent component's DOM hierarchy (critical for modals, tooltips, dialogs).

```javascript
<code>import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);</code>
```

---

### <a id="react-q02"></a>Question 2 [REACT-Q02]: Discuss declarative and imperative programming with examples.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs; Unit 1 Slides (UNIT-1 ReactJS.pptx, slide 12)*

#### 💡 Model Answer & Technical Code:

#### 1. Declarative vs Imperative Programming

| Parameter | Imperative Programming (Vanilla JS) | Declarative Programming (React) |
| --- | --- | --- |
| **Philosophy** | Describes *HOW* to achieve a result step-by-step. | Describes *WHAT* the UI should look like for a given state. |
| **DOM Handling** | Direct manual DOM manipulation (`getElementById`, `innerHTML`). | Virtual DOM automatically manages mutations based on state. |
| **State Sync** | Error-prone; state and DOM easily desynchronize. | Predictable; UI is a pure function of state: $UI = f(\text{state})$. |
#### 2. Code Examples

**Imperative Approach (Vanilla JS):**

```javascript
<code>// Manual step-by-step DOM manipulation
const btn = document.createElement('button');
btn.innerText = 'Count: 0';
let count = 0;
btn.addEventListener('click', () => {
  count++;
  btn.innerText = 'Count: ' + count;
});
document.body.appendChild(btn);</code>
```**Declarative Approach (React):**

```javascript
<code>// Developer declares what the UI looks like for count state
function Counter() {
  const [count, setCount] = React.useState(0);
  return <button onClick={() => setCount(count + 1)}>Count: {count}</button>;
}</code>
```

---

### <a id="react-q03"></a>Question 3 [REACT-Q03]: Explain how JSX is compiled internally with Babel transformations.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs; Unit 1 Slides (UNIT-1 ReactJS.pptx, slide 18)*

#### 💡 Model Answer & Technical Code:

#### 1. JSX Compilation Process

Browsers cannot understand JSX directly because it is not standard ECMAScript. During the build process, a JavaScript compiler such as **Babel** transforms JSX into plain JavaScript function calls.

#### 2. Classic Runtime: `React.createElement`

Each JSX tag compiles into a call to `React.createElement(type, props, ...children)`:

- **Type:** A string for HTML tags (`'div'`, `'h1'`) or a function/class reference for custom components (`App`).
- **Props:** An object containing all attributes and event handlers (or `null` if none).
- **Children:** Any nested JSX elements, text strings, or expressions passed as rest parameters.

#### 3. Transformation Example:

**Input JSX:**

```javascript
<code>const element = (
  <div className="card">
    <h1>Welcome</h1>
    <p>Hello Aki</p>
  </div>
);</code>
```**Babel Transpiled Output:**

```javascript
<code>const element = React.createElement(
  'div',
  { className: 'card' },
  React.createElement('h1', null, 'Welcome'),
  React.createElement('p', null, 'Hello Aki')
);</code>
```This produces a lightweight Virtual DOM JavaScript object with properties: `{ $$typeof: Symbol(react.element), type: 'div', props: { className: 'card', children: [...] } }`.

---

### <a id="react-q04"></a>Question 4 [REACT-Q04]: Discuss JSX syntax rules with suitable examples.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs; Unit 1 Slides (UNIT-1 ReactJS.pptx, slides 20–24)*

#### 💡 Model Answer & Technical Code:

#### Fundamental Rules of JSX Syntax

<li>**Single Root Element:** Every JSX expression must return a single top-level parent element. Multiple sibling elements must be wrapped in a container tag (e.g. `<div>`) or a React Fragment (`<>...</>`):```javascript
<code>// Correct:
return (
  <>
    <h1>Header</h1>
    <p>Paragraph</p>
  </>
);</code>
```</li><li>**Close All Tags:** All elements must be explicitly closed. Self-closing tags must end with `/>`:```javascript
<code><img src="logo.png" alt="Logo" />
<input type="text" />
<br /></code>
```</li>- **camelCase Property Naming:** Because JSX compiles to JavaScript objects, HTML attribute names that collide with JS reserved words use camelCase:
<li>`class` $\rightarrow$ `className`
- `for` $\rightarrow$ `htmlFor`
- `tabindex` $\rightarrow$ `tabIndex`
- `onclick` $\rightarrow$ `onClick`

</li><li>**JavaScript Expressions in Curly Braces:** Any valid JavaScript variable, function call, or expression can be embedded inside `{ }`:```javascript
<code>const user = 'Aki';
return <h2>Hello, {user.toUpperCase()}!</h2>;</code>
```</li><li>**Inline Style Objects:** Styles are written as JavaScript objects with camelCase keys:```javascript
`<div style={{ backgroundColor: '#1e293b', padding: '10px' }}>Card</div>`
```</li>

---

### <a id="react-q05"></a>Question 5 [REACT-Q05]: Write a functional component that accepts props for name and marks and displays grade.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Components and Props); Unit 1 Slides (UNIT-1 ReactJS.pptx, slide 32)*

#### 💡 Model Answer & Technical Code:

#### 1. Component Implementation

```javascript
<code>import React from 'react';

function StudentReport({ name, marks }) {
  // Calculate letter grade based on marks
  let grade = 'F';
  if (marks >= 90) grade = 'A+';
  else if (marks >= 80) grade = 'A';
  else if (marks >= 70) grade = 'B';
  else if (marks >= 60) grade = 'C';
  else if (marks >= 50) grade = 'D';

  const isPass = marks >= 50;

  return (
    <div style={{
      border: '1px solid #cbd5e1',
      borderRadius: '8px',
      padding: '16px',
      maxWidth: '300px',
      fontFamily: 'sans-serif'
    }}>
      <h3 style={{ margin: '0 0 8px 0', color: '#0f172a' }}>Student Report</h3>
      <p><strong>Name:</strong> {name}</p>
      <p><strong>Marks:</strong> {marks} / 100</p>
      <p>
        <strong>Grade:</strong>{' '}
        <span style={{ color: isPass ? '#16a34a' : '#dc2626', fontWeight: 'bold' }}>
          {grade} ({isPass ? 'Passed' : 'Failed'})
        </span>
      </p>
    </div>
  );
}

// Usage example:
// <StudentReport name="Aki" marks={88} />
export default StudentReport;</code>
```#### 2. Explanation

- The component destructures `name` and `marks` directly from its `props` parameter.
- A clean conditional evaluation assigns letter grades (`A+`, `A`, `B`, `C`, `D`, `F`).
- Conditional inline styling dynamically highlights pass/fail status in green or red.

---

### <a id="react-q06"></a>Question 6 [REACT-Q06]: Write differences between props.children and normal props with an example.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Composition vs Inheritance); Unit 1 Slides (UNIT-1 ReactJS.pptx, slide 38)*

#### 💡 Model Answer & Technical Code:

#### 1. Comparison: Normal Props vs `props.children`

| Feature | Normal Props (Attributes) | `props.children` |
| --- | --- | --- |
| **Syntax** | Passed as named attributes: `<Component title="Hello" />` | Passed as nested elements between open/closing tags: `<Card><p>Body</p></Card>` |
| **Access** | Accessed via property name: `props.title` | Accessed via special reserved property: `props.children` |
| **Content Flexibility** | Typically strings, numbers, booleans, objects, or callbacks. | Accepts arbitrary nested JSX structures, text, or multiple components (component composition). |
| **Primary Use Case** | Configuration and parameterized data. | Layout wrappers, modals, containers, and card shells. |
#### 2. Code Example: Wrapper Component

```javascript
<code>// Container component using props.children and normal title prop
function ModalDialog({ title, isOpen, children }) {
  if (!isOpen) return null;
  return (
    <div className="modal-backdrop">
      <div className="modal-box">
        <h2>{title}</h2> {/* Normal Prop */}
        <div className="modal-content">
          {children}    {/* props.children: arbitrary content */}
        </div>
      </div>
    </div>
  );
}

// Usage:
function App() {
  return (
    <ModalDialog title="Confirm Action" isOpen={true}>
      <p>Are you sure you want to submit your CIE-1 paper?</p>
      <button>Yes, Submit</button>
    </ModalDialog>
  );
}</code>
```

---

### <a id="react-q07"></a>Question 7 [REACT-Q07]: Write a Parent and Child component where parent passes a message through props.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Passing Props to a Component); Unit 1 Slides (UNIT-1 ReactJS.pptx, slide 35)*

#### 💡 Model Answer & Technical Code:

#### 1. Implementation Code

```javascript
<code>import React from 'react';

// Child Component: receives message via props and displays it
function MessageBanner({ message, sender }) {
  return (
    <div style={{
      padding: '12px',
      backgroundColor: '#f0fdf4',
      border: '1px solid #86efac',
      borderRadius: '6px',
      margin: '8px 0'
    }}>
      <h4 style={{ margin: '0 0 4px 0', color: '#166534' }}>From: {sender}</h4>
      <p style={{ margin: 0, color: '#14532d' }}>{message}</p>
    </div>
  );
}

// Parent Component: defines state/data and passes to child
function Dashboard() {
  const welcomeMsg = 'Welcome to Semester V CIE-1 Preparation Portal!';
  const faculty = 'ISE Department';

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif' }}>
      <h2>Parent Dashboard</h2>
      {/* Passing data down to Child via props */}
      <MessageBanner message={welcomeMsg} sender={faculty} />
    </div>
  );
}

export default Dashboard;</code>
```#### 2. Explanation

- In React, data flows unidirectionally from parent to child (Top-Down data flow).
- The parent `Dashboard` passes `message` and `sender` as attributes.
- The child `MessageBanner` receives them as immutable arguments (`props`) and renders them.

---

### <a id="react-q08"></a>Question 8 [REACT-Q08]: Explain how state flows inside a React application with an example.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (State: A Component's Memory); Unit 1 Slides (UNIT-1 ReactJS.pptx, slide 42)*

#### 💡 Model Answer & Technical Code:

#### 1. One-Way Data Flow (Unidirectional Flow)

In React, state follows a strict **top-down (unidirectional) data flow**:

> 📊 **[Visual Architecture Diagram: React Unidirectional Data Flow]**  
> *Component tree showing Props flowing down from Parent to Child and Events flowing up via callbacks.* (Rendered in SVG format in `REACTJS_EXAM_REVISION_KIT.html`)

- **Single Source of Truth:** State is owned and maintained by a specific component.
- **Downward Flow:** State is passed down to child components exclusively via **props**. Child components cannot directly alter parent state.
- **Upward Communication via Callbacks:** If a child needs to trigger a state change, the parent passes down a callback function via props. The child invokes the callback with updated values, allowing the parent to update its own state, triggering a clean re-render cycle.

#### 2. Illustrative Example

```javascript
<code>import React, { useState } from 'react';

// Child component receives value and update handler
function ToggleButton({ isOn, onToggle }) {
  return (
    <button onClick={onToggle}>
      Status: {isOn ? 'ACTIVE' : 'INACTIVE'}
    </button>
  );
}

// Parent holds state and passes it down
function App() {
  const [isActive, setIsActive] = useState(false);

  const handleToggle = () => {
    setIsActive(prev => !prev); // Parent updates state
  };

  return (
    <div>
      <h3>Parent State: {isActive ? 'Running' : 'Stopped'}</h3>
      <ToggleButton isOn={isActive} onToggle={handleToggle} />
    </div>
  );
}</code>
```

---

### <a id="react-q09"></a>Question 9 [REACT-Q09]: What is the Virtual DOM in React? Explain how the Reconciliation Diffing algorithm optimizes UI performance.

- **Unit:** Unit 1 | **Marks:** 5 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026, CIE-1 2025
- **Reference Citation:** *React Official Docs (Reconciliation); Unit 1 Slides (UNIT-1 ReactJS.pptx, slides 14–17)*

#### 💡 Model Answer & Technical Code:

#### 1. Definition of Virtual DOM

The **Virtual DOM (VDOM)** is a lightweight, in-memory JavaScript object representation of the real browser DOM. Directly manipulating the real DOM is slow and expensive because each mutation triggers layout recalculation, style recalculation, and page re-rendering (reflow and repaint).

> 📊 **[Visual Architecture Diagram: Virtual DOM Reconciliation Architecture]**  
> ** (Rendered in SVG format in `REACTJS_EXAM_REVISION_KIT.html`)

#### 2. The Reconciliation Diffing Algorithm ($O(n)$)

When component state changes, React creates a new Virtual DOM snapshot and compares it with the previous snapshot. React achieves an $O(n)$ heuristic comparison based on two key assumptions:

- **Different Element Types Produce Different Trees:** If a root element changes type (e.g. from `<div>` to `<span>`), React unmounts the entire old tree and mounts a new tree from scratch without attempting to diff children.
- **Keys Identify Stable Children:** When list items change, React uses unique `key` props to match children across renders, determining whether an item was inserted, deleted, or reordered without tearing down all nodes.

#### 3. Batching & Patching

React calculates the minimal set of changes (the "diff") and applies them in a single batched update to the real DOM, ensuring 60 FPS UI responsiveness.

---

### <a id="react-q10"></a>Question 10 [REACT-Q10]: Explain the three phases of the React Component Lifecycle and compare Class Lifecycle methods with their modern React Hook equivalents.

- **Unit:** Unit 1 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026, CIE-1 2025
- **Reference Citation:** *React Official Docs; Unit 1 Slides (UNIT-1 ReactJS.pptx, slides 45–50)*

#### 💡 Model Answer & Technical Code:

#### 1. Three Lifecycle Phases

> 📊 **[Visual Architecture Diagram: React Component Lifecycle Phases]**  
> *Three major lifecycle phases: Mounting, Updating, and Unmounting, mapped to class lifecycle methods and modern React hooks.* (Rendered in SVG format in `REACTJS_EXAM_REVISION_KIT.html`)

- **Mounting:** When a component instance is being created and inserted into the DOM.
- **Updating:** When a component re-renders due to changes in `props` or `state`.
- **Unmounting:** When a component is removed from the DOM and destroyed.

#### 2. Comparison: Class Methods vs Functional Hooks

| Lifecycle Phase | Class Component Method | Functional Component Hook Equivalent | Typical Purpose |
| --- | --- | --- | --- |
| **Mounting** | `componentDidMount()` | `useEffect(() => { ... }, [])` (empty dependency array) | API network calls, setting up WebSocket listeners, DOM measurements. |
| **Updating** | `componentDidUpdate(prevProps, prevState)` | `useEffect(() => { ... }, [dep1, dep2])` | Responding to prop/state updates (e.g. re-fetching data on user ID change). |
| **Unmounting** | `componentWillUnmount()` | `useEffect(() => { return () => { cleanup(); } }, [])` | Clearing interval timers, canceling pending network requests, removing event listeners. |

---

### <a id="react-mcq01"></a>Question 11 [REACT-MCQ01]: React favors Composition over Inheritance. This means that instead of extending classes, UI parts are built by: (a) Combining reusable components, (b) Using imperative DOM updates, (c) Directly manipulating real DOM, (d) Writing new button elements.

- **Unit:** Unit 1 | **Marks:** 1 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE JAN 2026 (Part A Q1)
- **Reference Citation:** *React Official Docs (Composition vs Inheritance); JAN 2026 Q1*

#### 💡 Model Answer & Technical Code:

**Correct Answer:** `(a) Combining reusable components`

**Justification:** React recommends using composition (nesting components and passing components as props/children) to reuse code and behavior between components rather than class inheritance hierarchies.

---

### <a id="react-mcq02"></a>Question 12 [REACT-MCQ02]: The process of converting JSX code into calls to React.createElement() is known as the: (a) Diffing Algorithm, (b) Change Detection, (c) JSX Transform, (d) Virtual DOM Sync.

- **Unit:** Unit 1 | **Marks:** 1 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE JAN 2026 (Part A Q2)
- **Reference Citation:** *React Official Docs (Introducing JSX); JAN 2026 Q2*

#### 💡 Model Answer & Technical Code:

**Correct Answer:** `(c) JSX Transform`

**Justification:** Compilers like Babel perform the JSX Transform to convert JSX syntax into standard JavaScript function invocations.

---

### <a id="react-mcq03"></a>Question 13 [REACT-MCQ03]: Which lifecycle method is used to call APIs? (a) constructor, (b) render, (c) componentDidMount, (d) componentWillUnmount.

- **Unit:** Unit 1 | **Marks:** 1 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE JAN 2026 (Part A Q3)
- **Reference Citation:** *React Official Docs (State and Lifecycle); JAN 2026 Q3*

#### 💡 Model Answer & Technical Code:

**Correct Answer:** `(c) componentDidMount`

**Justification:** Side-effects such as remote data fetching must occur after the component has mounted to the DOM so state updates can safely trigger re-renders.

---

### <a id="react-mcq04"></a>Question 14 [REACT-MCQ04]: getSnapshotBeforeUpdate is used in the: (a) Mounting phase, (b) Updating phase, (c) Unmounting, (d) Error handling.

- **Unit:** Unit 1 | **Marks:** 1 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE JAN 2026 (Part A Q4)
- **Reference Citation:** *React Official Docs (Component Specs); JAN 2026 Q4*

#### 💡 Model Answer & Technical Code:

**Correct Answer:** `(b) Updating phase`

**Justification:** `getSnapshotBeforeUpdate` is invoked right before the most recently rendered output is committed to the DOM in the updating phase (e.g. to capture scroll position).

---


# 🏛️ Unit 2: State Management (useState), Lifecycle (useEffect), Synthetic Events & Controlled Forms

---

### <a id="react-q11"></a>Question 15 [REACT-Q11]: Describe event bubbling in React with an example.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Responding to Events); Unit 2 Slides (Unit-2.pdf, page 14)*

#### 💡 Model Answer & Technical Code:

#### 1. Event Bubbling in React & SyntheticEvent

In standard DOM event propagation, an event triggered on a deeply nested element bubbles up through its ancestors in the DOM tree. React implements a cross-browser wrapper called **SyntheticEvent** and attaches top-level event listeners to the root container.

- When an event fires on a child (e.g. button click), the event bubbles upwards through React's Virtual DOM hierarchy.
- Parent handlers on the path are invoked unless explicitly stopped via `e.stopPropagation()`.

#### 2. Code Example

```javascript
<code>import React from 'react';

function BubblingDemo() {
  const handleParentClick = () => {
    alert('Parent DIV clicked (Bubbled up)!');
  };

  const handleChildClick = (e) => {
    alert('Child BUTTON clicked!');
    // Uncomment line below to prevent event from bubbling to parent:
    // e.stopPropagation();
  };

  return (
    <div onClick={handleParentClick} style={{ padding: '20px', background: '#e2e8f0' }}>
      <p>Parent Container</p>
      <button onClick={handleChildClick}>Click Me</button>
    </div>
  );
}</code>
```Clicking the button triggers *"Child BUTTON clicked!"* first, followed by *"Parent DIV clicked (Bubbled up)!"*.

---

### <a id="react-q12"></a>Question 16 [REACT-Q12]: Build a functional component where users can type into an input box, and the app displays the current character count below it.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Sharing State Between Components); Unit 2 Slides (Unit-2.pdf, page 22)*

#### 💡 Model Answer & Technical Code:

#### 1. Component Implementation

```javascript
<code>import React, { useState } from 'react';

function CharacterCounter() {
  const [text, setText] = useState('');
  const maxLimit = 100;

  const handleChange = (e) => {
    setText(e.target.value);
  };

  const charCount = text.length;
  const isOverLimit = charCount > maxLimit;

  return (
    <div style={{ maxWidth: '400px', padding: '16px', fontFamily: 'sans-serif' }}>
      <label htmlFor="user-input" style={{ fontWeight: 'bold', display: 'block', marginBottom: '6px' }}>
        Enter your text:
      </label>
      <input
        id="user-input"
        type="text"
        value={text}
        onChange={handleChange}
        placeholder="Type something..."
        style={{
          width: '100%',
          padding: '8px 12px',
          borderRadius: '6px',
          border: `1px solid ${isOverLimit ? '#ef4444' : '#cbd5e1'}`,
          boxSizing: 'border-box'
        }}
      />
      <div style={{
        marginTop: '8px',
        fontSize: '0.88rem',
        color: isOverLimit ? '#ef4444' : '#64748b',
        display: 'flex',
        justifyContent: 'space-between'
      }}>
        <span>Characters: <strong>{charCount}</strong></span>
        <span>Remaining: <strong>{maxLimit - charCount}</strong></span>
      </div>
    </div>
  );
}

export default CharacterCounter;</code>
```#### 2. Key Mechanics

- The `text` state is bound directly to the input's `value` (Controlled Input).
- The `onChange` listener extracts `e.target.value` and updates state on every keystroke.
- The character count is derived reactively via `text.length` without needing duplicate state.

---

### <a id="react-q13"></a>Question 17 [REACT-Q13]: Discuss handling inputs like checkbox, and textarea with examples.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Forms); Unit 2 Slides (Unit-2.pdf, pages 25–28)*

#### 💡 Model Answer & Technical Code:

#### 1. Handling Diverse Form Inputs in React

In React, all form inputs become **controlled components** when their display value is tied to React state and updated via an `onChange` handler.

- **Textarea:** In HTML, `<textarea>` takes text between tags. In React, it uses a `value` prop identically to single-line text inputs.
- **Checkbox:** Controlled using the `checked` boolean attribute (not `value`) and checked state is accessed via `e.target.checked`.

#### 2. Multi-Input Form Code Example

```javascript
<code>import React, { useState } from 'react';

function FeedbackForm() {
  const [formData, setFormData] = useState({
    feedback: '',
    subscribe: false
  });

  const handleChange = (e) => {
    const { name, type, checked, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
  };

  return (
    <form onSubmit={e => e.preventDefault()}>
      <label>Your Comments:</label>
      <textarea
        name="feedback"
        value={formData.feedback}
        onChange={handleChange}
        rows="3"
      />

      <label style={{ display: 'flex', alignItems: 'center', gap: '8px', marginTop: '8px' }}>
        <input
          type="checkbox"
          name="subscribe"
          checked={formData.subscribe}
          onChange={handleChange}
        />
        Receive exam notifications by email
      </label>
    </form>
  );
}</code>
```

---

### <a id="react-q14"></a>Question 18 [REACT-Q14]: Why is lifting state up required? Provide a real-time example.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Lifting State Up); Unit 2 Slides (Unit-2.pdf, pages 30–34)*

#### 💡 Model Answer & Technical Code:

#### 1. Why Lifting State Up is Required

Often, two or more sibling components need to share or react to the same changing data. In React's unidirectional data flow, sibling components cannot pass state directly sideways to each other. To keep data synchronized, developers **lift state up** to their closest common ancestor component.

#### 2. Real-Time Example: Temperature Converter (Celsius & Fahrenheit)

```javascript
<code>import React, { useState } from 'react';

// Child Component: Reusable Temperature Input
function TemperatureInput({ scale, temperature, onTemperatureChange }) {
  return (
    <fieldset style={{ margin: '8px 0' }}>
      <legend>Enter temperature in {scale === 'c' ? 'Celsius' : 'Fahrenheit'}:</legend>
      <input
        value={temperature}
        onChange={e => onTemperatureChange(e.target.value)}
        type="number"
      />
    </fieldset>
  );
}

// Common Parent: Holds shared state and performs synchronization
function Calculator() {
  const [temperature, setTemperature] = useState('');
  const [scale, setScale] = useState('c');

  const handleCelsiusChange = (val) => {
    setScale('c');
    setTemperature(val);
  };

  const handleFahrenheitChange = (val) => {
    setScale('f');
    setTemperature(val);
  };

  const celsius = scale === 'f' && temperature !== ''
    ? ((parseFloat(temperature) - 32) * 5 / 9).toFixed(1)
    : temperature;
  const fahrenheit = scale === 'c' && temperature !== ''
    ? ((parseFloat(temperature) * 9 / 5) + 32).toFixed(1)
    : temperature;

  return (
    <div>
      <h3>Lifting State Up Calculator</h3>
      <TemperatureInput scale="c" temperature={celsius} onTemperatureChange={handleCelsiusChange} />
      <TemperatureInput scale="f" temperature={fahrenheit} onTemperatureChange={handleFahrenheitChange} />
    </div>
  );
}</code>
```

---

### <a id="react-q15"></a>Question 19 [REACT-Q15]: Explain useState with an example of updating state objects and arrays.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Updating Objects and Arrays in State); Unit 2 Slides (Unit-2.pdf, pages 8–11)*

#### 💡 Model Answer & Technical Code:

#### 1. The `useState` Hook & Immutability

The `useState` hook lets functional components declare state variables. In React, **state must be treated as immutable**. Mutating an object or array in place (e.g. `arr.push()` or `obj.name = 'X'`) does not change the object's reference memory address, causing React to miss the update and fail to re-render.

#### 2. Correct Immutable Update Patterns

```javascript
<code>import React, { useState } from 'react';

function ProfileEditor() {
  // 1. Object State
  const [user, setUser] = useState({ name: 'Aki', sem: 5, college: 'MSRIT' });

  // 2. Array State
  const [courses, setCourses] = useState(['CN', 'ReactJS', 'AI']);

  // Updating Object: Use Object Spread (...)
  const updateCollege = () => {
    setUser(prev => ({
      ...prev,           // Copy existing properties
      college: 'Ramaiah Institute of Technology'
    }));
  };

  // Updating Array: Use Array Spread (...) or filter/map
  const addCourse = () => {
    setCourses(prev => [...prev, 'SE']); // Append without mutating original
  };

  const removeCourse = (courseToRemove) => {
    setCourses(prev => prev.filter(c => c !== courseToRemove)); // Return new array
  };

  return (
    <div>
      <h4>User: {user.name} ({user.college})</h4>
      <button onClick={updateCollege}>Update College</button>
      <h5>Courses:</h5>
      <ul>{courses.map(c => <li key={c}>{c}</li>)}</ul>
      <button onClick={addCourse}>Add SE</button>
    </div>
  );
}</code>
```

---

### <a id="react-q16"></a>Question 20 [REACT-Q16]: Create a component that shows current time and updates every second using useEffect.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2026
- **Reference Citation:** *React Official Docs (Synchronizing with Effects); Unit 2 Slides (Unit-2.pdf, pages 16–18)*

#### 💡 Model Answer & Technical Code:

#### 1. Implementation Code: Live Clock with Interval Cleanup

```javascript
<code>import React, { useState, useEffect } from 'react';

function DigitalClock() {
  const [time, setTime] = useState(new Date().toLocaleTimeString());

  useEffect(() => {
    // Setup: start 1-second interval timer when component mounts
    const timerId = setInterval(() => {
      setTime(new Date().toLocaleTimeString());
    }, 1000);

    // Cleanup: clear timer when component unmounts to prevent memory leak
    return () => {
      clearInterval(timerId);
    };
  }, []); // Empty dependency array [] = run effect once on mount

  return (
    <div style={{
      display: 'inline-block',
      padding: '16px 24px',
      backgroundColor: '#0f172a',
      color: '#38bdf8',
      borderRadius: '8px',
      fontFamily: 'monospace',
      fontSize: '1.5rem',
      boxShadow: '0 4px 6px rgba(0,0,0,0.1)'
    }}>
      <div style={{ fontSize: '0.8rem', color: '#94a3b8', textTransform: 'uppercase' }}>
        Live Time
      </div>
      <div>{time}</div>
    </div>
  );
}

export default DigitalClock;</code>
```#### 2. Explanation

- **Dependency Array `[]`:** Guarantees the interval timer starts exactly once on mount.
- **Cleanup Function:** The returned function `() => clearInterval(timerId)` is invoked automatically by React when the component unmounts, preventing memory leaks and zombie intervals.

---

### <a id="react-q17"></a>Question 21 [REACT-Q17]: State the two Rules of Hooks in React and explain why these rules must be strictly followed.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025
- **Reference Citation:** *React Official Docs (Rules of Hooks); Unit 2 Slides (Unit-2.pdf, page 5)*

#### 💡 Model Answer & Technical Code:

#### 1. The Two Golden Rules of Hooks

- **Only Call Hooks at the Top Level:** Do not call hooks inside loops, conditions, or nested functions. Always use Hooks at the top level of your React function component before any early returns.
- **Only Call Hooks from React Functions:** Only call Hooks from React function components or from custom Hooks. Do not call Hooks from regular JavaScript functions.

#### 2. Rationale: Hook Call Order Preservation

- React does not rely on variable names to identify state. Instead, React maintains an **internal linked-list / array of hook state cells** for each component instance.
- React relies on the exact **order** in which Hooks are called on every single render to match each Hook call with its corresponding internal state slot.
- If a Hook is placed inside an `if` condition that evaluates to false on a subsequent render, the Hook call order is shifted, destroying state synchronization and causing runtime crashes.

---

### <a id="react-q18"></a>Question 22 [REACT-Q18]: What is Prop Drilling? How does the useContext hook solve this problem?

- **Unit:** Unit 2 | **Marks:** 5 Marks | **Priority:** `Medium`
- **Exam Appearances:** CIE-1 2025
- **Reference Citation:** *React Official Docs (Passing Data Deeply with Context); Unit 2 Slides (Unit-2.pdf, pages 19–21)*

#### 💡 Model Answer & Technical Code:

#### 1. Prop Drilling Problem

**Prop drilling** occurs when data must be passed from a high-level parent component to a deeply nested child component through multiple intermediate components that do not actually need the data themselves, acting solely as pass-through conduits.

#### 2. Solution: React Context & `useContext`

Context provides a way to pass data through the component tree without having to pass props down manually at every level.

```javascript
<code>import React, { createContext, useContext, useState } from 'react';

// 1. Create Context
const ThemeContext = createContext('light');

// 2. Provider Component
function App() {
  const [theme, setTheme] = useState('dark');
  return (
    <ThemeContext.Provider value={theme}>
      <PageLayout /> {/* Intermediate component does not pass theme */}
    </ThemeContext.Provider>
  );
}

// 3. Deep Consumer Component
function ThemedButton() {
  // Access theme directly without prop drilling!
  const theme = useContext(ThemeContext);
  return <button className={`btn-${theme}`}>Current Theme: {theme}</button>;
}</code>
```

---

### <a id="react-q19"></a>Question 23 [REACT-Q19]: Differentiate between Controlled and Uncontrolled Components in React.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `Medium`
- **Exam Appearances:** CIE-1 2025
- **Reference Citation:** *React Official Docs (Uncontrolled Components); Unit 2 Slides (Unit-2.pdf, pages 23–24)*

#### 💡 Model Answer & Technical Code:

#### Comparison: Controlled vs Uncontrolled Components

| Parameter | Controlled Components (Recommended) | Uncontrolled Components |
| --- | --- | --- |
| **State Source** | Managed directly by React state (`useState`). | Managed by the DOM itself (internal DOM state). |
| **Value Access** | Values accessed via React state variables. | Values accessed via `useRef()` DOM reference. |
| **Form Validation** | Instant real-time validation on every keystroke. | Validation typically performed only at form submission. |
| **Example Syntax** | `<input value={val} onChange={e => setVal(e.target.value)} />` | `<input type="text" ref={inputRef} defaultValue="Initial" />` |

---

### <a id="react-mcq05"></a>Question 24 [REACT-MCQ05]: Inline event handlers are: (a) Recommended for reusable logic, (b) Good for small actions, (c) Not allowed, (d) Replace addEventListener.

- **Unit:** Unit 2 | **Marks:** 1 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE JAN 2026 (Part A Q5)
- **Reference Citation:** *React Official Docs (Responding to Events); JAN 2026 Q5*

#### 💡 Model Answer & Technical Code:

**Correct Answer:** `(b) Good for small actions`

**Justification:** Arrow function inline handlers like `onClick={() => setCount(c + 1)}` are concise and ideal for quick single-line state mutations.

---

### <a id="react-mcq06"></a>Question 25 [REACT-MCQ06]: Which of the following is a controlled component? (a) <input defaultValue="abc" />, (b) <input value={x} onChange={f} />, (c) <input type="file" />, (d) <textarea></textarea>.

- **Unit:** Unit 2 | **Marks:** 1 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE JAN 2026 (Part A Q6)
- **Reference Citation:** *React Official Docs (Controlled Components); JAN 2026 Q6*

#### 💡 Model Answer & Technical Code:

**Correct Answer:** `(b) <input value={x} onChange={f} />`

**Justification:** In a controlled component, the input value is bound to a state variable `x` and modified via an event handler `f`.

---


## 🚫 Out-of-Scope Questions Log (Preserved for SEE / Full Syllabus Reference)

| Q# | Paper | Question Summary | Exclusion Reason |
|---|---|---|---|
| `react-out-01` | SEE JAN 2026 Part A Q7 | useParams returns: (a) URL parameters, (b) Query string, (c) Loca... | useParams is part of React Router (Unit 4 / Unit 3 in older scheme), out of CIE-1 scope. |
| `react-out-02` | SEE JAN 2026 Part A Q8 | Link component prevents: (a) JSX errors, (b) Page reload, (c) DOM... | React Router <Link> is out of CIE-1 scope. |
| `react-out-03` | SEE JAN 2026 Part A Q9 | Environment variables in React must start with: (a) VAR_, (b) ENV... | Production build and deployment configuration belongs to Unit 5. |
| `react-out-04` | SEE JAN 2026 Part A Q10 | Which step generates optimized JavaScript/CSS files? (a) Developm... | Webpack / Vite production build optimization is part of Unit 5. |
| `react-out-05` | SEE JAN 2026 Q7a | Discuss performance optimization using React DevTools Profiler.... | React DevTools Profiler belongs to Unit 4. |
| `react-out-06` | SEE JAN 2026 Q7b | Create a multi-page app with Home, Services, Contact pages using ... | Multi-page client-side routing with react-router-dom belongs to Unit 4. |
| `react-out-07` | SEE JAN 2026 Q8a | Create a navigation bar that highlights the active page using Nav... | NavLink active styles belong to React Router in Unit 4. |
| `react-out-08` | SEE JAN 2026 Q8b | Explain how dynamic routing works using :id parameters.... | Dynamic route parameters belong to React Router in Unit 4. |
| `react-out-09` | SEE JAN 2026 Q9a | Explain the purpose of .env file and how environment variables ar... | .env configuration belongs to Unit 5. |
| `react-out-10` | SEE JAN 2026 Q9b | Create a card layout where top-level styles are global but compon... | CSS Modules and styling architecture belongs to Unit 5. |

