#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_react_master_summary.py
Generates the comprehensive, exam-grade master revision guide:
ReactJS_Materials/REACTJS_EXAM_MASTER_SUMMARY.md
"""

import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TARGET_PATH = os.path.join(ROOT, "ReactJS_Materials", "REACTJS_EXAM_MASTER_SUMMARY.md")

SUMMARY_CONTENT = r"""# 📖 Frontend Development using React JS (24ISAEC594) — Exam Master Revision Guide & Cheatsheet

> **Department of Information Science & Engineering · Semester V**  
> **Course Code:** `24ISAEC594` | **Credits:** `1:0:0`  
> **Target Examinations:** CIE-1 Midterms & Semester End Examination (SEE)  
> **Authoritative Scope:** Unit 1 (Full) & Unit 2 (Full) — Single Page Applications, Components, JSX, State & Lifecycle

---

## 📑 Table of Contents

1. [Exam Scope, Pattern & Mark Weightage](#1-exam-scope-pattern--mark-weightage)
2. [Master Concept & Hook Reference Matrix](#2-master-concept--hook-reference-matrix)
3. [Unit 1: React Philosophy, Architecture, JSX & Components](#3-unit-1-react-philosophy-architecture-jsx--components)
   - [1.1 React Core Philosophy & Single Page Application (SPA) Architecture](#11-react-core-philosophy--single-page-application-spa-architecture)
   - [1.2 Real DOM vs Virtual DOM & The Reconciliation Diffing Algorithm](#12-real-dom-vs-virtual-dom--the-reconciliation-diffing-algorithm)
   - [1.3 JSX Syntax, Rules & Internal Babel Compilation (React.createElement)](#13-jsx-syntax-rules--internal-babel-compilation-reactcreateelement)
   - [1.4 React Elements vs Components & Function vs Class Components](#14-react-elements-vs-components--function-vs-class-components)
   - [1.5 Props: Immutability, Unidirectional Data Flow, Prop-Drilling & props.children](#15-props-immutability-unidirectional-data-flow-prop-drilling--propschildren)
   - [1.6 Component Composition over Inheritance](#16-component-composition-over-inheritance)
4. [Unit 2: State, Lifecycle, Hooks, Events & Forms](#4-unit-2-state-lifecycle-hooks-events--forms)
   - [2.1 State Management & The useState Hook (Objects & Arrays Immutability)](#21-state-management--the-usestate-hook)
   - [2.2 Lifting State Up (Synchronization Across Sibling Components)](#22-lifting-state-up)
   - [2.3 Component Lifecycle Phases & The useEffect Hook](#23-component-lifecycle-phases--the-useeffect-hook)
   - [2.4 Event Handling & SyntheticEvent System (Event Bubbling & Stop Propagation)](#24-event-handling--syntheticevent-system)
   - [2.5 Controlled vs Uncontrolled Components & Form Handling](#25-controlled-vs-uncontrolled-components--form-handling)
   - [2.6 Conditional Rendering & List Rendering (The Crucial Role of Keys)](#26-conditional-rendering--list-rendering)
   - [2.7 React Fragments & Error Boundaries](#27-react-fragments--error-boundaries)
   - [2.8 The Two Rules of Hooks & Fiber Linked-List Internals](#28-the-two-rules-of-hooks--fiber-linked-list-internals)
5. [Top High-Yield Exam Traps & Examiner Tips](#5-top-high-yield-exam-traps--examiner-tips)

---

# 1. Exam Scope, Pattern & Mark Weightage

### 🎯 Syllabus Boundary (CIE-1 Strict Limits)
- **Included**:
  - **Unit 1**: React background, core philosophy, SPA architecture, Virtual DOM vs Real DOM, React reconciliation, JSX syntax and compilation, `React.createElement`, React elements vs components, Function vs Class components, Pure components, Props, Prop-drilling, `children` prop, Component composition.
  - **Unit 2**: State management, `useState`, State lifting, Component lifecycle phases, `useEffect` dependencies, Event handling, Synthetic events, Controlled vs Uncontrolled forms, Conditional rendering, List keys, React Fragments, Error boundaries.
- **Excluded (Out of Scope for CIE-1)**:
  - Unit 3: React Router v6 (`BrowserRouter`, `Routes`, `Route`, `useNavigate`, `useParams`), Context API (`createContext`, `useContext`), Redux / Redux Toolkit, Custom Hooks, Performance optimization (`useMemo`, `useCallback`).

### 📊 Marks Breakdown by Topic Type
- **Code Implementation Questions (40–45% Marks)**:
  - Writing functional components with props and conditional rendering (e.g. Student name and marks with Pass/Fail badge).
  - Controlled form inputs (handling text input, checkbox, textarea with dynamic handler).
  - Digital clock / timer component using `useEffect` with cleanup (`clearInterval`).
  - State lifting implementation between Parent and sibling Children.
  - Updating state objects and arrays immutably using the spread operator (`...`).
- **Core Architecture & Theory (35–40% Marks)**:
  - Virtual DOM vs Real DOM comparison and Reconciliation diffing heuristics ($O(n)$ complexity).
  - JSX compilation via Babel (`React.createElement(type, props, ...children)`).
  - The 3 phases of component lifecycle (Mounting, Updating, Unmounting) and hook mappings.
  - SyntheticEvent mechanism, event bubbling, and cross-browser normalization.
  - Controlled vs Uncontrolled components comparison.
- **Conceptual Justifications & Rules (15–20% Marks)**:
  - The Two Rules of Hooks and internal fiber list rationale.
  - Why `key` is required in list rendering and why array indices cause bugs.
  - Why React favors composition over inheritance.
  - Multiple-Choice Questions (MCQs: Babel compilation, lifecycle methods, hooks rules).

---

# 2. Master Concept & Hook Reference Matrix

| Feature / Concept | Description / Syntax | When to Use / Mechanism | Exam Gotcha / Trap |
|---|---|---|---|
| **Virtual DOM** | Lightweight in-memory JavaScript representation of the actual DOM | Renders in memory; batches updates; performs diffing before touching real DOM | VDOM is not a browser API; it is a JS object tree managed by React |
| **Reconciliation** | Diffing algorithm comparing previous and next VDOM trees | Linear $O(n)$ heuristic: different element types replace whole tree; keys preserve state | Never use random numbers or array indices as keys when list reorders! |
| **`React.createElement`** | `React.createElement(type, props, ...children)` | Output of Babel compiler when compiling JSX elements | JSX is NOT HTML; it is syntactic sugar for `React.createElement` calls |
| **Props** | Read-only input data passed from parent to child | Passing configuration, data, and callback functions down the hierarchy | **Props are strictly immutable!** Child components must never mutate props |
| **`useState` Hook** | `const [state, setState] = useState(initial)` | Local component state; triggers re-render upon update | Updates are asynchronous/batched; use functional updater `prev => prev + 1` |
| **`useEffect` (No Deps)** | `useEffect(() => { ... })` | Runs after **every** render (mount and every update) | Can easily cause infinite loops if `setState` is called inside! |
| **`useEffect` (`[]`)** | `useEffect(() => { ... }, [])` | Runs **only once** after initial mount | Equivalent to `componentDidMount`; ideal for initial API fetch / timers |
| **`useEffect` (`[dep]`)** | `useEffect(() => { ... }, [a, b])` | Runs on mount and whenever `a` or `b` change | Equivalent to `componentDidUpdate` with conditional check |
| **`useEffect` Cleanup** | `return () => { clearInterval(id); }` | Runs before component unmounts and before effect re-runs | Prevents memory leaks, dangling intervals, and ghost event listeners |
| **SyntheticEvent** | React wrapper around native browser DOM events | Provides consistent cross-browser API; pooling / bubbling support | Use `e.preventDefault()` to stop form submit, `e.stopPropagation()` to stop bubble |
| **Controlled Input** | `<input value={val} onChange={e => setVal(e.target.value)} />` | Single source of truth in React state; enables instant validation | Missing `onChange` with `value` makes input read-only! |
| **Uncontrolled Input** | `<input defaultValue="Hi" ref={inputRef} />` | State managed by DOM; read via `ref.current.value` on submit | Use for simple forms, file uploads (`<input type="file" />`) |
| **React Fragment** | `<React.Fragment key={id}>` or `<> ... </>` | Groups multiple children without adding extra `<div>` to DOM | Short `<>` syntax cannot accept attributes or `key` props! |

---

# 3. Unit 1: React Philosophy, Architecture, JSX & Components

## 1.1 React Core Philosophy & Single Page Application (SPA) Architecture

```text
    TRADITIONAL MULTI-PAGE APPLICATION (MPA)        SINGLE PAGE APPLICATION (SPA) - REACT
    [Browser] -------- Request Page 1 -------->    [Browser] -------- Request App.html/bundle --->
    [Browser] <------- Full HTML Document ------   [Browser] <------- HTML shell + JS Bundle -----
    (Browser drops page, blank white flash, loads) (Browser runs React in memory)
    [Browser] -------- Request Page 2 -------->    [Browser] -------- Fetch JSON Data ----------->
    [Browser] <------- Full HTML Document ------   [Browser] <------- JSON Data ------------------
    (Full browser page reload every click)         (React updates DOM in-place; zero page reload!)
```

### Core Tenets of React:
1. **Component-Based Architecture**: UI is broken down into small, isolated, reusable building blocks called components.
2. **Declarative UI**: Developers describe *what* the UI should look like for a given state (`UI = f(State)`), rather than imperatively writing DOM mutation instructions (`appendChild`, `removeChild`).
3. **Unidirectional Data Flow**: Data flows strictly downwards (from parent to child via props). State updates flow upwards via event callbacks.
4. **Single Page Application (SPA)**: The browser loads a single HTML shell (`index.html`). Subsequent navigation renders new views on the client side without requesting new HTML documents from the server.

---

## 1.2 Real DOM vs Virtual DOM & The Reconciliation Diffing Algorithm

```text
  State Change (setState)
            |
            v
   [ New Virtual DOM Tree ]  <--- (Diffing Algorithm: O(n) Heuristics) --->  [ Previous Virtual DOM Tree ]
            |
            v
   [ Compute Minimal Batched Diffs ]
            |
            v
   [ Update ONLY Changed Nodes in Real DOM ]  (Minimal Reflow & Repaint!)
```

### Real DOM vs Virtual DOM Comparison:

| Metric | Real DOM (Browser) | Virtual DOM (React) |
|---|---|---|
| **Nature** | Actual browser C++ tree representing HTML nodes | Lightweight plain JavaScript object in memory |
| **Update Mechanism** | Direct mutation (`document.getElementById`) | Generates new JS tree, diffs with previous tree |
| **Performance Impact** | Expensive: triggers browser **Reflow** (layout) and **Repaint** on every change | Cheap: lightweight JS object operations; batches real DOM updates |
| **Memory Footprint** | Heavy (attached to layout engine, styles, events) | Ultra-lightweight (pure data properties) |

### The Reconciliation Diffing Heuristics ($O(n)$):
Finding the absolute minimum edit distance between two arbitrary trees is an $\mathcal{O}(n^3)$ algorithm (for 1000 nodes, 1 billion operations!). React achieves an **$\mathcal{O}(n)$ linear algorithm** based on two practical heuristics:
1. **Different Element Types**: Two elements of different types will produce different trees. If `<div>` changes to `<span>`, React destroys the old subtree completely, unmounts all children, and builds the new tree from scratch.
2. **Keys on Child Lists**: When rendering lists of children, React uses the **`key`** prop to match children in the original tree with children in the subsequent tree, allowing efficient insertions, deletions, and moves without re-rendering untouched items.

---

## 1.3 JSX Syntax, Rules & Internal Babel Compilation

**JSX (JavaScript XML)** is a syntax extension for JavaScript that looks like HTML. Browsers cannot execute JSX directly. The **Babel compiler** transpiles JSX into standard `React.createElement()` calls:

```javascript
// JSX Written by Developer:
const element = (
  <div className="card">
    <h1 title="Header">Hello {name}</h1>
    <p>Welcome to React</p>
  </div>
);

// Transpiled JavaScript Code (Babel Output):
const element = React.createElement(
  "div",
  { className: "card" },
  React.createElement("h1", { title: "Header" }, "Hello ", name),
  React.createElement("p", null, "Welcome to React")
);
```

### Signature of `React.createElement`:
$$\mathbf{\text{React.createElement(type, [props], [...children])}}$$
- `type`: HTML tag name string (`"div"`, `"h1"`) or a React Component identifier (`MyComponent`).
- `props`: Object containing element attributes (`{ className: "btn", onClick: handleClick }`).
- `children`: Zero, one, or more child elements or strings.

### The 5 Strict Rules of JSX:
1. **Must Return a Single Root Element**: Wrap multiple adjacent tags in a single parent tag or a Fragment (`<> ... </>`).
2. **All Tags Must Be Explicitly Closed**: Self-closing tags must end with a slash: `<img />`, `<br />`, `<input />`.
3. **camelCase HTML Attributes**: Use `className` instead of `class`, `htmlFor` instead of `for`, `onClick` instead of `onclick`, `tabIndex` instead of `tabindex`.
4. **Embedding JS Expressions in Curly Braces `{}`**: Any valid JavaScript expression (variables, function calls, ternary operators) can be placed inside `{}`. (Statements like `if/else` or `for` loops cannot be placed directly inside `{}`).
5. **Inline Styles Use Objects**: `style={{ color: 'red', fontSize: '16px' }}` (outer braces for JSX, inner braces for JavaScript object).

---

## 1.4 React Elements vs Components & Function vs Class Components

- **React Element**: An immutable plain JavaScript object describing what you want to see on the screen:
  `{ type: 'h1', props: { children: 'Hello' } }`. Elements are created via JSX or `React.createElement`.
- **React Component**: A blueprint, function, or class that accepts inputs (`props`) and returns a React element tree.

```javascript
// 1. Functional Component (Modern Standard):
function Welcome(props) {
  return <h1>Hello, {props.name}!</h1>;
}

// 2. Class Component (Legacy / Error Boundaries):
class Welcome extends React.Component {
  render() {
    return <h1>Hello, {this.props.name}!</h1>;
  }
}
```

---

## 1.5 Props: Immutability, Unidirectional Data Flow, Prop-Drilling & props.children

### Core Properties of Props:
1. **Read-Only / Pure**: A component must never modify its own props!
2. **Unidirectional (Top-Down)**: Props flow strictly from Parent to Child.
3. **`props.children`**: Represents any nested content passed between the opening and closing tags of a component:

```javascript
// Container Component using props.children
function Card({ children, title }) {
  return (
    <div className="card-box">
      <h2>{title}</h2>
      <div className="card-content">{children}</div>
    </div>
  );
}

// Usage:
<Card title="Student Profile">
  <p>Name: Akshay</p>
  <p>Department: ISE</p>
</Card>
```

### Prop Drilling:
- Passing data through many levels of intermediary components that do not need the data themselves, merely to reach a deeply nested child component.
- *Solution*: Context API (`createContext`, `useContext`) or Component Composition.

---

## 1.6 Component Composition over Inheritance

React documentation explicitly advises: **Favor Composition over Inheritance**.
- Instead of creating class inheritance hierarchies (`class Button extends Component`, `class DangerButton extends Button`), use composition by passing props and child elements.
- **Containment**: Using `props.children` to render arbitrary children inside generic containers (dialogs, sidebars).
- **Specialization**: Creating specific components by configuring generic ones (e.g., `Dialog` configured with `title="Warning"` renders a `WarningDialog`).

---

# 4. Unit 2: State, Lifecycle, Hooks, Events & Forms

## 2.1 State Management & The `useState` Hook

State is private data maintained internally by a component that can change over time.

```javascript
const [state, setState] = useState(initialValue);
```

### Immutable State Updates for Objects and Arrays:
React checks state changes via **shallow reference equality** (`Object.is`). Mutating an existing object in-place (`state.count++` or `array.push(x)`) does not change the memory reference, causing React to skip the re-render!

```javascript
// A. Updating State Object Immutably:
const [user, setUser] = useState({ name: 'Akshay', score: 85 });
const updateScore = (newScore) => {
  setUser(prev => ({
    ...prev,          // Copy existing properties
    score: newScore   // Override score
  }));
};

// B. Updating State Array Immutably:
const [items, setItems] = useState(['Item 1', 'Item 2']);
const addItem = (newItem) => {
  setItems(prev => [...prev, newItem]); // Spread into new array
};
const removeItem = (indexToRemove) => {
  setItems(prev => prev.filter((_, idx) => idx !== indexToRemove));
};
```

---

## 2.2 Lifting State Up

When multiple sibling components need to reflect the same changing data, **lift the shared state up to their closest common ancestor**:

```text
                     +----------------------------+
                     |      PARENT COMPONENT      |
                     |  - Holds state: value      |
                     |  - Holds handler: onChange |
                     +----------------------------+
                                /              \
          Passes value & handler /                \ Passes value only
                                v                  v
                     +------------------+  +------------------+
                     | CHILD A (INPUT)  |  | CHILD B (DISPLAY)|
                     +------------------+  +------------------+
```

```javascript
function TemperatureCalculator() {
  const [temperature, setTemperature] = useState('');

  return (
    <div>
      <TemperatureInput scale="Celsius" value={temperature} onChange={setTemperature} />
      <TemperatureDisplay value={temperature} />
    </div>
  );
}
```

---

## 2.3 Component Lifecycle Phases & The `useEffect` Hook

Every React component goes through three main phases:
1. **Mounting**: Component is created and inserted into the DOM.
2. **Updating**: Component re-renders due to changes in props or state.
3. **Unmounting**: Component is removed from the DOM.

```text
       CLASS LIFECYCLE                         HOOK EQUIVALENT (useEffect)
  Mounting:
    constructor()                              Function body execution
    render()                                   Return JSX
    componentDidMount() ---------------------> useEffect(() => { ... }, [])

  Updating:
    shouldComponentUpdate()                    React.memo
    render()                                   Re-execution of function body
    componentDidUpdate() --------------------> useEffect(() => { ... }, [dependencies])

  Unmounting:
    componentWillUnmount() ------------------> useEffect(() => { return () => { cleanup(); } }, [])
```

### The Three Dependency Variations of `useEffect`:
```javascript
// 1. No dependency array: Runs on MOUNT and EVERY UPDATE
useEffect(() => {
  console.log("Rendered!");
});

// 2. Empty dependency array []: Runs ONCE on MOUNT
useEffect(() => {
  console.log("Mounted once!");
  return () => console.log("Unmounted!"); // Cleanup on UNMOUNT
}, []);

// 3. Dependencies specified [a, b]: Runs on MOUNT and when 'a' or 'b' change
useEffect(() => {
  console.log("Dependency changed!");
}, [a, b]);
```

### Exam Code: Real-Time Digital Clock Component
```javascript
import React, { useState, useEffect } from 'react';

function DigitalClock() {
  const [time, setTime] = useState(new Date().toLocaleTimeString());

  useEffect(() => {
    const timerId = setInterval(() => {
      setTime(new Date().toLocaleTimeString());
    }, 1000);

    // CRITICAL: Cleanup function to clear timer on unmount
    return () => {
      clearInterval(timerId);
    };
  }, []); // Empty array ensures interval is set only once

  return (
    <div className="clock-card">
      <h2>Digital Clock</h2>
      <p>{time}</p>
    </div>
  );
}

export default DigitalClock;
```

---

## 2.4 Event Handling & SyntheticEvent System

React handles events via **SyntheticEvent**, a cross-browser wrapper around the browser's native event:
1. **Cross-Browser Compatibility**: Provides uniform API across Chrome, Safari, Firefox, and Edge.
2. **Event Delegation**: React attaches a single event listener at the root container instead of adding listeners to individual DOM elements.
3. **Event Bubbling**: Events bubble up the virtual component tree. Stopped via `e.stopPropagation()`. Default browser action (form submission reload) stopped via `e.preventDefault()`.

---

## 2.5 Controlled vs Uncontrolled Components & Form Handling

| Criterion | Controlled Component | Uncontrolled Component |
|---|---|---|
| **Data Source** | Managed by **React State** | Managed by the **Browser DOM** directly |
| **Binding** | `<input value={state} onChange={...} />` | `<input defaultValue="X" ref={inputRef} />` |
| **Instant Validation** | **Yes** (state changes on every keystroke) | **No** (data accessed only upon form submit) |
| **Predictability** | High (single source of truth in React) | Moderate (DOM can drift from application state) |
| **Use Cases** | Dynamic forms, conditional inputs, instant validation | Legacy code migration, simple non-interactive inputs, File inputs |

### Dynamic Multi-Input Form Handler:
```javascript
function MultiForm() {
  const [formData, setFormData] = useState({ username: '', bio: '', agreed: false });

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value // Computed property name
    }));
  };

  return (
    <form>
      <input name="username" value={formData.username} onChange={handleChange} />
      <textarea name="bio" value={formData.bio} onChange={handleChange} />
      <input type="checkbox" name="agreed" checked={formData.agreed} onChange={handleChange} />
    </form>
  );
}
```

---

## 2.6 Conditional Rendering & List Rendering (The Role of Keys)

### Conditional Rendering:
1. **Ternary Operator**: `{isLoggedIn ? <UserGreeting /> : <GuestGreeting />}`
2. **Logical AND (`&&`)**: `{unreadMessages.length > 0 && <h2>You have unread mail</h2>}`
   *(Trap: `{count && <List />}` where `count = 0` renders `0` on screen! Always use boolean: `{count > 0 && <List />}`).*
3. **Early Return**: Returning `null` or alternate JSX before the main render.

### List Rendering & The `key` Prop:
```javascript
const todoItems = todos.map(todo => (
  <li key={todo.id}>{todo.text}</li>
));
```
- **Why Keys are Mandatory**: Keys tell React which items have changed, been added, or been removed. They enable React to match elements during reconciliation.
- **Why Array Index is Hazardous as Key**: If an item is inserted, deleted, or reordered, array indices shift. React will associate existing component state and uncontrolled inputs with the wrong items!

---

## 2.7 React Fragments & Error Boundaries

### React Fragments (`<React.Fragment>` or `<> ... </>`):
- Lets you group a list of children without adding extra parent `<div>` nodes to the DOM.
- Useful when rendering table cells (`<td>`) inside child components where extra `<div>` breaks HTML table semantics.

### Error Boundaries:
- A class component that catches JavaScript errors anywhere in its child component tree, logs the errors, and displays a fallback UI.
- Implements either or both:
  1. `static getDerivedStateFromError(error)`: Updates state to display fallback UI on next render.
  2. `componentDidCatch(error, errorInfo)`: Logs error telemetry.
- *What they do NOT catch*: Errors inside event handlers (use `try/catch` instead), asynchronous callbacks (`setTimeout`), server-side rendering.

---

## 2.8 The Two Rules of Hooks & Fiber Internals

1. **Rule 1: Only Call Hooks at the Top Level**:
   - Do **NOT** call hooks inside loops, conditions, or nested functions.
   - Always call hooks at the top of your React component before any early returns.
2. **Rule 2: Only Call Hooks from React Functions**:
   - Call hooks from React functional components or Custom Hooks (functions starting with `use...`).

### Why do these rules exist? (Fiber Linked-List Architecture)
Under the hood, React does not track hooks by name. React maintains an internal **singly linked list of hook nodes** on each component's Fiber instance:
```text
  Fiber.memoizedState -> [Hook 1: useState] -> [Hook 2: useEffect] -> [Hook 3: useState] -> null
```
React relies on the **exact, consistent order of hook calls** on every single render to match each hook with its corresponding state node! If a hook is placed inside an `if` statement, a condition evaluating to false will skip the hook call, shifting the index and corrupting all subsequent hook states!

---

# 5. Top High-Yield Exam Traps & Examiner Tips

1. ⚠️ **JSX Transpilation Signature**:
   - In Babel questions, write `React.createElement("div", { className: "box" }, "Hello")`.
   - Never write `React.createElement("div", { class: "box" })`! In JS, `class` is a reserved keyword; JSX uses `className`.

2. ⚠️ **`useState` Immutability Trap**:
   - When asked to add an item to a state array, **never** write `items.push(newItem); setItems(items);`.
   - You **must write**: `setItems(prev => [...prev, newItem]);`.

3. ⚠️ **Timer Memory Leak in `useEffect`**:
   - When creating a `setInterval` or event listener inside `useEffect`, always include the return cleanup function `return () => clearInterval(id);`. Failing to do so causes memory leaks upon unmount.

4. ⚠️ **Controlled vs Uncontrolled Definition**:
   - Controlled = value controlled by **React state** via `value` and `onChange`.
   - Uncontrolled = value controlled by the **DOM** via `useRef` and `defaultValue`.

5. ⚠️ **Array Index as Key Trap**:
   - State clearly: Using array indices as keys is only acceptable if the list is static (never filtered, sorted, or reordered). For dynamic lists, always use stable, unique IDs!
"""

def generate():
    with open(TARGET_PATH, "w", encoding="utf-8") as f:
        f.write(SUMMARY_CONTENT)
    print(f"Generated master summary at {TARGET_PATH} ({len(SUMMARY_CONTENT)} bytes)")

if __name__ == "__main__":
    generate()
