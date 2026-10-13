#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_react_diagrams.py
Defines and returns clean, responsive EXAM DIAGRAMS (drawings meant for exams)
for all 20 questions in the ReactJS CIE-1 Question Bank.
"""

def wrap_diag(svg_code, subtitle):
    return f"""<div class="exam-diag">
  <div class="diag-header">
    <span class="diag-tag">EXAM DIAGRAM &middot; DRAW IN EXAM</span>
    <span class="diag-sub">{subtitle}</span>
  </div>
  <div class="diag-canvas">
    {svg_code}
  </div>
</div>"""

def get_react_exam_diagrams():
    diagrams = {}

    # 1. react-q09: Virtual DOM & Reconciliation
    diagrams["react-q09"] = wrap_diag("""
<svg viewBox="0 0 760 260" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-react" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#10b981"/>
    </marker>
  </defs>

  <!-- Left: Previous Virtual DOM -->
  <g transform="translate(15, 20)">
    <rect width="210" height="220" rx="10" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>
    <text x="105" y="25" text-anchor="middle" fill="#94a3b8" font-size="12" font-weight="700">PREVIOUS VIRTUAL DOM</text>
    <!-- Tree nodes -->
    <circle cx="105" cy="55" r="16" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
    <text x="105" y="59" text-anchor="middle" fill="#f8fafc" font-size="10" font-weight="700">&lt;div&gt;</text>
    
    <line x1="95" y1="70" x2="60" y2="105" stroke="#475569" stroke-width="1.5"/>
    <line x1="115" y1="70" x2="150" y2="105" stroke="#475569" stroke-width="1.5"/>
    
    <circle cx="60" cy="115" r="15" fill="#1e293b" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="60" y="119" text-anchor="middle" fill="#f8fafc" font-size="10">&lt;h1&gt;</text>
    <circle cx="150" cy="115" r="15" fill="#1e293b" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="150" y="119" text-anchor="middle" fill="#f8fafc" font-size="10">&lt;p&gt;</text>
    
    <line x1="60" y1="130" x2="60" y2="165" stroke="#475569" stroke-width="1.5"/>
    <circle cx="60" cy="175" r="14" fill="#334155" stroke="#64748b" stroke-width="1"/>
    <text x="60" y="179" text-anchor="middle" fill="#94a3b8" font-size="9">"Score: 5"</text>
    
    <text x="105" y="210" text-anchor="middle" fill="#64748b" font-size="10">Snapshot at time t0</text>
  </g>

  <!-- Center: Diffing Engine Box -->
  <g transform="translate(245, 20)">
    <rect width="250" height="220" rx="10" fill="#1e293b" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4,2"/>
    <text x="125" y="25" text-anchor="middle" fill="#38bdf8" font-size="12" font-weight="700">RECONCILIATION &middot; O(n) DIFF</text>
    
    <rect x="15" y="42" width="220" height="36" rx="6" fill="#0f172a" stroke="#475569" stroke-width="1"/>
    <text x="25" y="57" fill="#f8fafc" font-size="10" font-weight="700">1. Different Type Heuristic:</text>
    <text x="25" y="70" fill="#94a3b8" font-size="9">Tears down old tree, rebuilds new</text>

    <rect x="15" y="86" width="220" height="36" rx="6" fill="#0f172a" stroke="#475569" stroke-width="1"/>
    <text x="25" y="101" fill="#f8fafc" font-size="10" font-weight="700">2. Same Type Heuristic:</text>
    <text x="25" y="114" fill="#94a3b8" font-size="9">Retains node, only patches changed attrs</text>

    <rect x="15" y="130" width="220" height="36" rx="6" fill="#0f172a" stroke="#475569" stroke-width="1"/>
    <text x="25" y="145" fill="#f8fafc" font-size="10" font-weight="700">3. Keyed Children Heuristic:</text>
    <text x="25" y="158" fill="#94a3b8" font-size="9">Matches keys across renders (reorders)</text>

    <rect x="25" y="178" width="200" height="28" rx="6" fill="#0369a1" stroke="#38bdf8" stroke-width="1"/>
    <text x="125" y="196" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">Generates Minimal Mutation Set</text>
  </g>

  <!-- Right: Real DOM Patch -->
  <g transform="translate(515, 20)">
    <rect width="230" height="220" rx="10" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="115" y="25" text-anchor="middle" fill="#10b981" font-size="12" font-weight="700">ACTUAL BROWSER DOM</text>
    
    <!-- Real DOM nodes -->
    <circle cx="115" cy="55" r="16" fill="#1e293b" stroke="#64748b" stroke-width="1.5"/>
    <text x="115" y="59" text-anchor="middle" fill="#94a3b8" font-size="10">&lt;div&gt;</text>
    
    <line x1="105" y1="70" x2="70" y2="105" stroke="#334155" stroke-width="1.5"/>
    <line x1="125" y1="70" x2="160" y2="105" stroke="#334155" stroke-width="1.5"/>
    
    <circle cx="70" cy="115" r="15" fill="#1e293b" stroke="#10b981" stroke-width="2"/>
    <text x="70" y="119" text-anchor="middle" fill="#10b981" font-size="10" font-weight="700">&lt;h1&gt;*</text>
    <circle cx="160" cy="115" r="15" fill="#1e293b" stroke="#64748b" stroke-width="1"/>
    <text x="160" y="119" text-anchor="middle" fill="#64748b" font-size="10">&lt;p&gt;</text>
    
    <line x1="70" y1="130" x2="70" y2="165" stroke="#10b981" stroke-width="1.5"/>
    <rect x="25" y="165" width="90" height="24" rx="4" fill="#065f46" stroke="#10b981" stroke-width="1"/>
    <text x="70" y="181" text-anchor="middle" fill="#a7f3d0" font-size="9" font-weight="700">"Score: 6" (Patched!)</text>

    <text x="115" y="210" text-anchor="middle" fill="#10b981" font-size="10">Zero Full Page Repaints</text>
  </g>

  <!-- Connective Arrows -->
  <line x1="225" y1="130" x2="245" y2="130" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-react)"/>
  <line x1="495" y1="130" x2="515" y2="130" stroke="#10b981" stroke-width="2" marker-end="url(#arr-green)"/>
</svg>
""", "Draw the two virtual trees compared by the O(n) heuristic diffing algorithm to output batched Real DOM patches.")

    # 2. react-q10: React Component Lifecycle (Mounting, Updating, Unmounting)
    diagrams["react-q10"] = wrap_diag("""
<svg viewBox="0 0 760 270" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <!-- Columns: 3 phases -->
  <!-- Phase 1: Mounting -->
  <g transform="translate(15, 15)">
    <rect width="230" height="240" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <rect width="230" height="34" rx="8" fill="#0284c7"/>
    <text x="115" y="22" text-anchor="middle" fill="#ffffff" font-size="12" font-weight="700">1. MOUNTING (Birth)</text>
    
    <rect x="15" y="46" width="200" height="28" rx="5" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="115" y="64" text-anchor="middle" fill="#f8fafc" font-size="10">constructor(props)</text>

    <line x1="115" y1="74" x2="115" y2="86" stroke="#38bdf8" stroke-width="1.5"/>

    <rect x="15" y="86" width="200" height="28" rx="5" fill="#1e293b" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="115" y="104" text-anchor="middle" fill="#38bdf8" font-size="10" font-weight="700">render() &middot; Returns JSX</text>

    <line x1="115" y1="114" x2="115" y2="126" stroke="#38bdf8" stroke-width="1.5"/>

    <rect x="15" y="126" width="200" height="28" rx="5" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="115" y="144" text-anchor="middle" fill="#f8fafc" font-size="10">React Updates DOM &amp; Refs</text>

    <line x1="115" y1="154" x2="115" y2="166" stroke="#38bdf8" stroke-width="1.5"/>

    <rect x="15" y="166" width="200" height="32" rx="5" fill="#065f46" stroke="#10b981" stroke-width="1.5"/>
    <text x="115" y="181" text-anchor="middle" fill="#a7f3d0" font-size="10" font-weight="700">componentDidMount()</text>
    <text x="115" y="193" text-anchor="middle" fill="#34d399" font-size="8">API Calls &middot; Subscriptions</text>

    <rect x="15" y="206" width="200" height="24" rx="4" fill="#1e293b" stroke="#64748b" stroke-width="1"/>
    <text x="115" y="222" text-anchor="middle" fill="#f59e0b" font-size="9" font-weight="700">Hook: useEffect(..., [])</text>
  </g>

  <!-- Phase 2: Updating -->
  <g transform="translate(265, 15)">
    <rect width="230" height="240" rx="8" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>
    <rect width="230" height="34" rx="8" fill="#d97706"/>
    <text x="115" y="22" text-anchor="middle" fill="#ffffff" font-size="12" font-weight="700">2. UPDATING (Growth)</text>
    
    <rect x="15" y="46" width="200" height="28" rx="5" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="115" y="64" text-anchor="middle" fill="#f8fafc" font-size="10">New Props or setState()</text>

    <line x1="115" y1="74" x2="115" y2="86" stroke="#f59e0b" stroke-width="1.5"/>

    <rect x="15" y="86" width="200" height="28" rx="5" fill="#1e293b" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="115" y="104" text-anchor="middle" fill="#fbbf24" font-size="10" font-weight="700">render() &middot; Re-evaluates</text>

    <line x1="115" y1="114" x2="115" y2="126" stroke="#f59e0b" stroke-width="1.5"/>

    <rect x="15" y="126" width="200" height="28" rx="5" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="115" y="144" text-anchor="middle" fill="#f8fafc" font-size="10">getSnapshotBeforeUpdate()</text>

    <line x1="115" y1="154" x2="115" y2="166" stroke="#f59e0b" stroke-width="1.5"/>

    <rect x="15" y="166" width="200" height="32" rx="5" fill="#78350f" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="115" y="181" text-anchor="middle" fill="#fde68a" font-size="10" font-weight="700">componentDidUpdate()</text>
    <text x="115" y="193" text-anchor="middle" fill="#fcd34d" font-size="8">DOM side-effects after re-render</text>

    <rect x="15" y="206" width="200" height="24" rx="4" fill="#1e293b" stroke="#64748b" stroke-width="1"/>
    <text x="115" y="222" text-anchor="middle" fill="#f59e0b" font-size="9" font-weight="700">Hook: useEffect(..., [deps])</text>
  </g>

  <!-- Phase 3: Unmounting -->
  <g transform="translate(515, 15)">
    <rect width="230" height="240" rx="8" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <rect width="230" height="34" rx="8" fill="#dc2626"/>
    <text x="115" y="22" text-anchor="middle" fill="#ffffff" font-size="12" font-weight="700">3. UNMOUNTING (Death)</text>
    
    <rect x="15" y="60" width="200" height="36" rx="5" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="115" y="78" text-anchor="middle" fill="#f8fafc" font-size="10">Component Removed</text>
    <text x="115" y="90" text-anchor="middle" fill="#94a3b8" font-size="8">Removed from Real DOM tree</text>

    <line x1="115" y1="96" x2="115" y2="120" stroke="#ef4444" stroke-width="1.5"/>

    <rect x="15" y="120" width="200" height="50" rx="5" fill="#7f1d1d" stroke="#ef4444" stroke-width="1.5"/>
    <text x="115" y="140" text-anchor="middle" fill="#fecaca" font-size="10" font-weight="700">componentWillUnmount()</text>
    <text x="115" y="155" text-anchor="middle" fill="#fca5a5" font-size="9">clearInterval &middot; removeListener</text>

    <line x1="115" y1="170" x2="115" y2="206" stroke="#ef4444" stroke-width="1.5"/>

    <rect x="15" y="206" width="200" height="24" rx="4" fill="#1e293b" stroke="#64748b" stroke-width="1"/>
    <text x="115" y="222" text-anchor="middle" fill="#ef4444" font-size="9" font-weight="700">Hook: return () =&gt; cleanup()</text>
  </g>
</svg>
""", "Draw the 3-column chronological lifecycle matrix: Mounting, Updating, and Unmounting with Class methods vs Hook equivalents.")

    # 3. react-q19: Controlled vs Uncontrolled Components
    diagrams["react-q19"] = wrap_diag("""
<svg viewBox="0 0 760 240" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-c" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#10b981"/>
    </marker>
    <marker id="arr-u" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#f59e0b"/>
    </marker>
  </defs>

  <!-- Left Box: Controlled Component -->
  <g transform="translate(15, 20)">
    <rect width="350" height="200" rx="10" fill="#0f172a" stroke="#10b981" stroke-width="2"/>
    <text x="175" y="25" text-anchor="middle" fill="#10b981" font-size="13" font-weight="700">CONTROLLED COMPONENT (React Governed)</text>
    
    <!-- State Box -->
    <rect x="30" y="50" width="120" height="40" rx="6" fill="#065f46" stroke="#10b981" stroke-width="1.5"/>
    <text x="90" y="68" text-anchor="middle" fill="#a7f3d0" font-size="10" font-weight="700">React State</text>
    <text x="90" y="82" text-anchor="middle" fill="#d1fae5" font-size="8">useState("")</text>

    <!-- DOM Input Box -->
    <rect x="200" y="50" width="120" height="40" rx="6" fill="#1e293b" stroke="#64748b" stroke-width="1.5"/>
    <text x="260" y="68" text-anchor="middle" fill="#f8fafc" font-size="10" font-weight="700">&lt;input /&gt;</text>
    <text x="260" y="82" text-anchor="middle" fill="#94a3b8" font-size="8">DOM Element</text>

    <!-- Arrows: Value down, onChange up -->
    <path d="M 150 62 L 200 62" stroke="#10b981" stroke-width="2" marker-end="url(#arr-c)"/>
    <text x="175" y="55" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">value={val}</text>

    <path d="M 260 90 L 260 130 L 90 130 L 90 90" fill="none" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-c)"/>
    <text x="175" y="145" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">onChange={e =&gt; setVal(e.target.value)}</text>

    <rect x="25" y="160" width="300" height="26" rx="4" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="175" y="177" text-anchor="middle" fill="#94a3b8" font-size="9">&check; Single Source of Truth &middot; Instant Validation &middot; Push UI</text>
  </g>

  <!-- Right Box: Uncontrolled Component -->
  <g transform="translate(395, 20)">
    <rect width="350" height="200" rx="10" fill="#0f172a" stroke="#f59e0b" stroke-width="2"/>
    <text x="175" y="25" text-anchor="middle" fill="#f59e0b" font-size="13" font-weight="700">UNCONTROLLED COMPONENT (DOM Governed)</text>
    
    <!-- DOM Input Box -->
    <rect x="30" y="50" width="130" height="40" rx="6" fill="#1e293b" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="95" y="68" text-anchor="middle" fill="#f8fafc" font-size="10" font-weight="700">&lt;input /&gt;</text>
    <text x="95" y="82" text-anchor="middle" fill="#fcd34d" font-size="8">Stores state internally</text>

    <!-- Ref Box -->
    <rect x="200" y="50" width="120" height="40" rx="6" fill="#78350f" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="260" y="68" text-anchor="middle" fill="#fef3c7" font-size="10" font-weight="700">useRef()</text>
    <text x="260" y="82" text-anchor="middle" fill="#fde68a" font-size="8">ref={inputRef}</text>

    <path d="M 160 70 L 200 70" stroke="#f59e0b" stroke-width="2" marker-end="url(#arr-u)"/>
    <text x="180" y="63" text-anchor="middle" fill="#f59e0b" font-size="8">ref link</text>

    <!-- On submit arrow -->
    <rect x="30" y="115" width="290" height="32" rx="5" fill="#1e293b" stroke="#475569" stroke-width="1"/>
    <text x="175" y="132" text-anchor="middle" fill="#f8fafc" font-size="9" font-weight="700">On Submit: const val = inputRef.current.value</text>
    <text x="175" y="143" text-anchor="middle" fill="#94a3b8" font-size="8">Pull data on demand &middot; defaultValue="abc"</text>

    <rect x="25" y="160" width="300" height="26" rx="4" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="175" y="177" text-anchor="middle" fill="#94a3b8" font-size="9">&check; Legacy code &middot; Non-React library integration &middot; File inputs</text>
  </g>
</svg>
""", "Draw the two flowcharts side-by-side: Controlled (State binds value + onChange) vs Uncontrolled (DOM holds state + useRef reads on demand).")

    # 4. react-q03: JSX Compilation Internals & Babel
    diagrams["react-q03"] = wrap_diag("""
<svg viewBox="0 0 760 220" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-b" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Step 1: JSX Source -->
  <g transform="translate(15, 20)">
    <rect width="210" height="180" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <rect width="210" height="28" rx="8" fill="#0284c7"/>
    <text x="105" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">STAGE 1: JSX SOURCE</text>
    
    <rect x="15" y="42" width="180" height="110" rx="6" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="25" y="65" fill="#f43f5e" font-size="10" font-family="monospace">&lt;div <tspan fill="#38bdf8">className</tspan>=<tspan fill="#f59e0b">"card"</tspan>&gt;</text>
    <text x="40" y="85" fill="#f43f5e" font-size="10" font-family="monospace">&lt;h1&gt;<tspan fill="#f8fafc">CIE Exam</tspan>&lt;/h1&gt;</text>
    <text x="40" y="105" fill="#f43f5e" font-size="10" font-family="monospace">&lt;p&gt;<tspan fill="#f8fafc">React JS</tspan>&lt;/p&gt;</text>
    <text x="25" y="125" fill="#f43f5e" font-size="10" font-family="monospace">&lt;/div&gt;</text>

    <text x="105" y="170" text-anchor="middle" fill="#94a3b8" font-size="9">Syntactic sugar for developer</text>
  </g>

  <!-- Step 2: Babel Transpiler -->
  <g transform="translate(265, 20)">
    <rect width="230" height="180" rx="8" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>
    <rect width="230" height="28" rx="8" fill="#d97706"/>
    <text x="115" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">STAGE 2: BABEL TRANSFORM</text>
    
    <rect x="15" y="42" width="200" height="110" rx="6" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="22" y="62" fill="#38bdf8" font-size="9" font-family="monospace">React.createElement(</text>
    <text x="32" y="77" fill="#f59e0b" font-size="9" font-family="monospace">"div",</text>
    <text x="32" y="92" fill="#a7f3d0" font-size="9" font-family="monospace">{ className: "card" },</text>
    <text x="32" y="107" fill="#38bdf8" font-size="9" font-family="monospace">React.createElement("h1"...),</text>
    <text x="32" y="122" fill="#38bdf8" font-size="9" font-family="monospace">React.createElement("p"...)</text>
    <text x="22" y="137" fill="#38bdf8" font-size="9" font-family="monospace">)</text>

    <text x="115" y="170" text-anchor="middle" fill="#94a3b8" font-size="9">Pure Vanilla JS executable</text>
  </g>

  <!-- Step 3: Virtual Object Output -->
  <g transform="translate(535, 20)">
    <rect width="210" height="180" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <rect width="210" height="28" rx="8" fill="#059669"/>
    <text x="105" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">STAGE 3: REACT ELEMENT</text>
    
    <rect x="15" y="42" width="180" height="110" rx="6" fill="#1e293b" stroke="#334155" stroke-width="1"/>
    <text x="25" y="60" fill="#a7f3d0" font-size="9" font-family="monospace">{</text>
    <text x="35" y="75" fill="#f8fafc" font-size="9" font-family="monospace">$$typeof: Symbol(...),</text>
    <text x="35" y="90" fill="#38bdf8" font-size="9" font-family="monospace">type: "div",</text>
    <text x="35" y="105" fill="#f59e0b" font-size="9" font-family="monospace">props: {</text>
    <text x="45" y="120" fill="#cbd5e1" font-size="8" font-family="monospace">className: "card",</text>
    <text x="45" y="133" fill="#cbd5e1" font-size="8" font-family="monospace">children: [...]</text>
    <text x="35" y="146" fill="#f59e0b" font-size="9" font-family="monospace">}</text>
    <text x="25" y="149" fill="#a7f3d0" font-size="9" font-family="monospace">}</text>

    <text x="105" y="170" text-anchor="middle" fill="#10b981" font-size="9">Lightweight VDOM JS Object</text>
  </g>

  <!-- Connecting Arrows -->
  <line x1="225" y1="110" x2="265" y2="110" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-b)"/>
  <line x1="495" y1="110" x2="535" y2="110" stroke="#f59e0b" stroke-width="2" marker-end="url(#arr-b)"/>
</svg>
""", "Draw the 3-stage compilation pipeline: JSX tag &rarr; Babel React.createElement call &rarr; React Element virtual DOM object.")

    # 5. react-q17: Rules of Hooks & Fiber Linked-List
    diagrams["react-q17"] = wrap_diag("""
<svg viewBox="0 0 760 220" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-hook" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Title Banner -->
  <rect x="15" y="10" width="730" height="30" rx="6" fill="#1e293b" stroke="#38bdf8" stroke-width="1"/>
  <text x="380" y="29" text-anchor="middle" fill="#38bdf8" font-size="11" font-weight="700">RULE OF HOOKS INTERNALS: FIBER LINKED-LIST EXECUTION ORDER</text>

  <!-- Fiber Node Box -->
  <g transform="translate(15, 55)">
    <rect width="120" height="145" rx="8" fill="#0f172a" stroke="#64748b" stroke-width="1.5"/>
    <text x="60" y="25" text-anchor="middle" fill="#f8fafc" font-size="11" font-weight="700">Fiber Node</text>
    <rect x="15" y="45" width="90" height="40" rx="4" fill="#1e293b" stroke="#38bdf8" stroke-width="1"/>
    <text x="60" y="62" text-anchor="middle" fill="#94a3b8" font-size="8">pointer to:</text>
    <text x="60" y="76" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">memoizedState</text>
    <text x="60" y="115" text-anchor="middle" fill="#64748b" font-size="8">Maintains hook chain</text>
    <text x="60" y="130" text-anchor="middle" fill="#64748b" font-size="8">per component</text>
  </g>

  <path d="M 135 110 L 165 110" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-hook)"/>

  <!-- Hook Node 1 -->
  <g transform="translate(165, 55)">
    <rect width="160" height="145" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="2"/>
    <rect width="160" height="24" rx="8" fill="#065f46"/>
    <text x="80" y="16" text-anchor="middle" fill="#a7f3d0" font-size="10" font-weight="700">HOOK 1 (Index 0)</text>
    <text x="80" y="45" text-anchor="middle" fill="#f8fafc" font-size="10" font-family="monospace">useState(0)</text>
    <rect x="15" y="58" width="130" height="35" rx="4" fill="#1e293b"/>
    <text x="80" y="74" text-anchor="middle" fill="#94a3b8" font-size="8">memoizedState: 0</text>
    <text x="80" y="86" text-anchor="middle" fill="#10b981" font-size="8">queue: UpdateQueue</text>
    <text x="80" y="115" text-anchor="middle" fill="#38bdf8" font-size="9">.next &rarr;</text>
    <text x="80" y="135" text-anchor="middle" fill="#64748b" font-size="8">Guaranteed Call 1</text>
  </g>

  <path d="M 325 110 L 355 110" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-hook)"/>

  <!-- Hook Node 2 -->
  <g transform="translate(355, 55)">
    <rect width="160" height="145" rx="8" fill="#0f172a" stroke="#f59e0b" stroke-width="2"/>
    <rect width="160" height="24" rx="8" fill="#92400e"/>
    <text x="80" y="16" text-anchor="middle" fill="#fde68a" font-size="10" font-weight="700">HOOK 2 (Index 1)</text>
    <text x="80" y="45" text-anchor="middle" fill="#f8fafc" font-size="10" font-family="monospace">useEffect(fn)</text>
    <rect x="15" y="58" width="130" height="35" rx="4" fill="#1e293b"/>
    <text x="80" y="74" text-anchor="middle" fill="#94a3b8" font-size="8">memoizedState: Effect</text>
    <text x="80" y="86" text-anchor="middle" fill="#f59e0b" font-size="8">deps: []</text>
    <text x="80" y="115" text-anchor="middle" fill="#38bdf8" font-size="9">.next &rarr;</text>
    <text x="80" y="135" text-anchor="middle" fill="#64748b" font-size="8">Guaranteed Call 2</text>
  </g>

  <path d="M 515 110 L 545 110" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-hook)"/>

  <!-- Hook Node 3 (Violation Trap) -->
  <g transform="translate(545, 55)">
    <rect width="190" height="145" rx="8" fill="#0f172a" stroke="#ef4444" stroke-width="2"/>
    <rect width="190" height="24" rx="8" fill="#991b1b"/>
    <text x="95" y="16" text-anchor="middle" fill="#fecaca" font-size="10" font-weight="700">VIOLATION: if (condition)</text>
    <text x="95" y="45" text-anchor="middle" fill="#ef4444" font-size="10" font-weight="700">&times; Skipped in render 2</text>
    <rect x="15" y="58" width="160" height="42" rx="4" fill="#1e293b" stroke="#ef4444" stroke-width="1"/>
    <text x="95" y="74" text-anchor="middle" fill="#fca5a5" font-size="8">Index 2 shifted to 1!</text>
    <text x="95" y="88" text-anchor="middle" fill="#ef4444" font-size="8" font-weight="700">Reads WRONG state node!</text>
    <text x="95" y="120" text-anchor="middle" fill="#fecaca" font-size="8">&rarr; Inconsistent Render Crash</text>
    <text x="95" y="135" text-anchor="middle" fill="#94a3b8" font-size="8">Must remain at Top Level!</text>
  </g>
</svg>
""", "Draw the Fiber Linked-List chain of hooks and show why calling a hook inside an if-statement breaks index pointer alignment.")

    # 6. react-q08: Unidirectional Data Flow
    diagrams["react-q08"] = wrap_diag("""
<svg viewBox="0 0 760 240" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-down" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#10b981"/>
    </marker>
    <marker id="arr-up" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Parent Component -->
  <g transform="translate(230, 15)">
    <rect width="300" height="70" rx="10" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
    <text x="150" y="25" text-anchor="middle" fill="#38bdf8" font-size="13" font-weight="700">PARENT COMPONENT (&lt;Dashboard&gt;)</text>
    <text x="150" y="44" text-anchor="middle" fill="#f8fafc" font-size="10">Owns State: const [score, setScore] = useState(0)</text>
    <text x="150" y="58" text-anchor="middle" fill="#94a3b8" font-size="9">Callback: handleIncrement = () =&gt; setScore(s =&gt; s + 1)</text>
  </g>

  <!-- Left Downward Path: Props Flow Down -->
  <path d="M 290 85 L 180 145" stroke="#10b981" stroke-width="2.5" marker-end="url(#arr-down)"/>
  <rect x="150" y="98" width="120" height="22" rx="4" fill="#065f46"/>
  <text x="210" y="112" text-anchor="middle" fill="#a7f3d0" font-size="9" font-weight="700">&darr; Props (score={score})</text>

  <!-- Right Upward Path: Events Bubble Up -->
  <path d="M 580 145 L 470 85" stroke="#38bdf8" stroke-width="2.5" stroke-dasharray="4,3" marker-end="url(#arr-up)"/>
  <rect x="490" y="98" width="130" height="22" rx="4" fill="#0369a1"/>
  <text x="555" y="112" text-anchor="middle" fill="#e0f2fe" font-size="9" font-weight="700">&uarr; onIncrement() event</text>

  <!-- Child A: Display -->
  <g transform="translate(70, 150)">
    <rect width="250" height="70" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="125" y="25" text-anchor="middle" fill="#10b981" font-size="11" font-weight="700">CHILD A: &lt;ScoreCard&gt;</text>
    <text x="125" y="44" text-anchor="middle" fill="#f8fafc" font-size="10">Receives: props.score (Read-only)</text>
    <text x="125" y="58" text-anchor="middle" fill="#64748b" font-size="9">Cannot mutate props directly!</text>
  </g>

  <!-- Child B: Control -->
  <g transform="translate(440, 150)">
    <rect width="250" height="70" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="125" y="25" text-anchor="middle" fill="#38bdf8" font-size="11" font-weight="700">CHILD B: &lt;ActionButton&gt;</text>
    <text x="125" y="44" text-anchor="middle" fill="#f8fafc" font-size="10">Receives: props.onIncrement callback</text>
    <text x="125" y="58" text-anchor="middle" fill="#64748b" font-size="9">Triggers event upwards on user click</text>
  </g>
</svg>
""", "Draw the unidirectional data loop: Props flow strictly DOWN from parent to children, while events bubble UP via callbacks.")

    # 7. react-q15: useState with Immutable Objects & Arrays
    diagrams["react-q15"] = wrap_diag("""
<svg viewBox="0 0 760 230" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <!-- Left: Mutation Trap -->
  <g transform="translate(15, 15)">
    <rect width="350" height="195" rx="8" fill="#0f172a" stroke="#ef4444" stroke-width="2"/>
    <rect width="350" height="28" rx="8" fill="#991b1b"/>
    <text x="175" y="19" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">&times; MUTATION TRAP (NO RE-RENDER)</text>
    
    <rect x="20" y="42" width="310" height="42" rx="5" fill="#1e293b" stroke="#334155"/>
    <text x="30" y="60" fill="#fca5a5" font-size="10" font-family="monospace">user.name = "Bob";</text>
    <text x="30" y="75" fill="#fca5a5" font-size="10" font-family="monospace">setUser(user); // Direct Mutation!</text>

    <!-- Pointer Memory Box -->
    <rect x="60" y="98" width="230" height="45" rx="6" fill="#1e293b" stroke="#ef4444" stroke-width="1"/>
    <text x="175" y="115" text-anchor="middle" fill="#94a3b8" font-size="9">Heap Address: <tspan fill="#fca5a5" font-weight="700">0x00A4FC</tspan> (Unchanged)</text>
    <text x="175" y="132" text-anchor="middle" fill="#ef4444" font-size="9" font-weight="700">Object.is(oldState, newState) === TRUE</text>

    <rect x="40" y="155" width="270" height="26" rx="4" fill="#7f1d1d"/>
    <text x="175" y="172" text-anchor="middle" fill="#fecaca" font-size="9" font-weight="700">React Bails Out &middot; Virtual DOM Skip &middot; UI Frozen</text>
  </g>

  <!-- Right: Immutability Pattern -->
  <g transform="translate(395, 15)">
    <rect width="350" height="195" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="2"/>
    <rect width="350" height="28" rx="8" fill="#065f46"/>
    <text x="175" y="19" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">&check; IMMUTABLE UPDATE (TRIGGERS RE-RENDER)</text>
    
    <rect x="20" y="42" width="310" height="42" rx="5" fill="#1e293b" stroke="#334155"/>
    <text x="30" y="60" fill="#a7f3d0" font-size="10" font-family="monospace">setUser(prev =&gt; ({ ...prev, name: "Bob" }));</text>
    <text x="30" y="75" fill="#a7f3d0" font-size="10" font-family="monospace">setList(prev =&gt; [...prev, newItem]);</text>

    <!-- Pointer Memory Box -->
    <rect x="60" y="98" width="230" height="45" rx="6" fill="#1e293b" stroke="#10b981" stroke-width="1"/>
    <text x="175" y="115" text-anchor="middle" fill="#94a3b8" font-size="9">New Heap Address: <tspan fill="#a7f3d0" font-weight="700">0x00B89D</tspan> (New Ref)</text>
    <text x="175" y="132" text-anchor="middle" fill="#10b981" font-size="9" font-weight="700">Object.is(oldState, newState) === FALSE</text>

    <rect x="40" y="155" width="270" height="26" rx="4" fill="#065f46"/>
    <text x="175" y="172" text-anchor="middle" fill="#d1fae5" font-size="9" font-weight="700">Triggers Diffing &middot; Reconciliation &middot; UI Updates!</text>
  </g>
</svg>
""", "Draw the memory reference comparison: In-place mutation maintains same pointer (bailout) vs spread operator creates new pointer (re-render).")

    # 8. react-q14: Lifting State Up
    diagrams["react-q14"] = wrap_diag("""
<svg viewBox="0 0 760 230" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-lift" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Parent Box -->
  <g transform="translate(180, 15)">
    <rect width="400" height="75" rx="10" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
    <rect width="400" height="26" rx="10" fill="#0284c7"/>
    <text x="200" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">COMMON ANCESTOR &lt;TemperatureCalculator&gt;</text>
    <text x="200" y="44" text-anchor="middle" fill="#a7f3d0" font-size="10" font-weight="700">LIFTED STATE: const [celsius, setCelsius] = useState(0)</text>
    <text x="200" y="60" text-anchor="middle" fill="#94a3b8" font-size="9">Single Source of Truth coordinating both sibling inputs</text>
  </g>

  <!-- Connectors -->
  <path d="M 280 90 L 170 145" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-lift)"/>
  <rect x="140" y="105" width="110" height="20" rx="3" fill="#1e293b"/>
  <text x="195" y="119" text-anchor="middle" fill="#38bdf8" font-size="8">props: val, onChange</text>

  <path d="M 480 90 L 590 145" stroke="#10b981" stroke-width="2" marker-end="url(#arr-lift)"/>
  <rect x="510" y="105" width="110" height="20" rx="3" fill="#1e293b"/>
  <text x="565" y="119" text-anchor="middle" fill="#10b981" font-size="8">props: val (calculated)</text>

  <!-- Sibling A: Celsius Input -->
  <g transform="translate(45, 150)">
    <rect width="260" height="65" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="130" y="24" text-anchor="middle" fill="#38bdf8" font-size="11" font-weight="700">SIBLING A: &lt;CelsiusInput&gt;</text>
    <text x="130" y="42" text-anchor="middle" fill="#f8fafc" font-size="10">&lt;input value={celsius} onChange={...} /&gt;</text>
    <text x="130" y="55" text-anchor="middle" fill="#94a3b8" font-size="8">Invokes parent callback on change</text>
  </g>

  <!-- Sibling B: Fahrenheit Display -->
  <g transform="translate(455, 150)">
    <rect width="260" height="65" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="130" y="24" text-anchor="middle" fill="#10b981" font-size="11" font-weight="700">SIBLING B: &lt;FahrenheitDisplay&gt;</text>
    <text x="130" y="42" text-anchor="middle" fill="#f8fafc" font-size="10">Display: {(celsius * 9/5) + 32} &deg;F</text>
    <text x="130" y="55" text-anchor="middle" fill="#94a3b8" font-size="8">Automatically updates in sync</text>
  </g>
</svg>
""", "Draw the state lifting topology: State moves from isolated siblings up to common parent, which passes value down and listens to callbacks.")

    # 9. react-q16: useEffect Digital Clock & Interval Cleanup
    diagrams["react-q16"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-time" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Mount Stage -->
  <g transform="translate(15, 20)">
    <rect width="220" height="170" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <rect width="220" height="28" rx="8" fill="#065f46"/>
    <text x="110" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">1. COMPONENT MOUNT</text>
    
    <text x="110" y="55" text-anchor="middle" fill="#f8fafc" font-size="10">Initial render completes</text>
    <rect x="15" y="68" width="190" height="42" rx="4" fill="#1e293b" stroke="#334155"/>
    <text x="25" y="86" fill="#38bdf8" font-size="9" font-family="monospace">const id = setInterval(() =&gt; {</text>
    <text x="35" y="99" fill="#f8fafc" font-size="9" font-family="monospace">setTime(new Date());</text>
    <text x="25" y="112" fill="#38bdf8" font-size="9" font-family="monospace">}, 1000);</text>

    <text x="110" y="145" text-anchor="middle" fill="#a7f3d0" font-size="9">&check; Timer registered in browser</text>
  </g>

  <!-- Running Interval Cycle -->
  <g transform="translate(270, 20)">
    <rect width="220" height="170" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <rect width="220" height="28" rx="8" fill="#0284c7"/>
    <text x="110" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">2. ACTIVE TICK CYCLE</text>
    
    <!-- Circular tick arrow -->
    <circle cx="110" cy="85" r="32" fill="#1e293b" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5,3"/>
    <text x="110" y="85" text-anchor="middle" fill="#f8fafc" font-size="11" font-weight="700">1000ms</text>
    <text x="110" y="98" text-anchor="middle" fill="#38bdf8" font-size="8">tick</text>

    <text x="110" y="140" text-anchor="middle" fill="#f8fafc" font-size="9">setTime() &rarr; Re-render</text>
    <text x="110" y="155" text-anchor="middle" fill="#94a3b8" font-size="8">DOM displays updated second</text>
  </g>

  <!-- Unmount Cleanup Stage -->
  <g transform="translate(525, 20)">
    <rect width="220" height="170" rx="8" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <rect width="220" height="28" rx="8" fill="#991b1b"/>
    <text x="110" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">3. UNMOUNT CLEANUP</text>
    
    <text x="110" y="55" text-anchor="middle" fill="#f8fafc" font-size="10">Component leaves DOM</text>
    <rect x="15" y="68" width="190" height="42" rx="4" fill="#1e293b" stroke="#ef4444"/>
    <text x="25" y="86" fill="#fca5a5" font-size="9" font-family="monospace">return () =&gt; {</text>
    <text x="35" y="99" fill="#ef4444" font-size="9" font-weight="700" font-family="monospace">clearInterval(id);</text>
    <text x="25" y="112" fill="#fca5a5" font-size="9" font-family="monospace">};</text>

    <text x="110" y="145" text-anchor="middle" fill="#ef4444" font-size="9" font-weight="700">&check; Memory Leak Prevented</text>
  </g>

  <!-- Connecting Arrows -->
  <line x1="235" y1="105" x2="270" y2="105" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-time)"/>
  <line x1="490" y1="105" x2="525" y2="105" stroke="#ef4444" stroke-width="2" marker-end="url(#arr-time)"/>
</svg>
""", "Draw the 3-step timer lifecycle: Mount &rarr; Interval registration &rarr; Unmount execution of clearInterval cleanup function.")

    # 10. react-q11: SyntheticEvent & Event Bubbling
    diagrams["react-q11"] = wrap_diag("""
<svg viewBox="0 0 760 230" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-bubble" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Left: Event Delegation on #root -->
  <g transform="translate(15, 20)">
    <rect width="320" height="190" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="160" y="25" text-anchor="middle" fill="#38bdf8" font-size="12" font-weight="700">REACT 18 EVENT DELEGATION</text>
    
    <rect x="20" y="42" width="280" height="34" rx="4" fill="#1e293b" stroke="#334155"/>
    <text x="160" y="63" text-anchor="middle" fill="#f8fafc" font-size="10">Single native listener attached to <tspan fill="#38bdf8" font-weight="700">#root</tspan></text>

    <rect x="20" y="86" width="280" height="50" rx="4" fill="#0369a1"/>
    <text x="160" y="105" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">SyntheticEvent Wrapper</text>
    <text x="160" y="122" text-anchor="middle" fill="#e0f2fe" font-size="8">Normalizes cross-browser quirks (W3C standard)</text>

    <text x="160" y="160" text-anchor="middle" fill="#94a3b8" font-size="9">Native Event &rarr; SyntheticEvent &rarr; Dispatch Tree</text>
  </g>

  <!-- Right: Bubbling Path in React Tree -->
  <g transform="translate(365, 20)">
    <rect width="380" height="190" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="190" y="25" text-anchor="middle" fill="#10b981" font-size="12" font-weight="700">BUBBLING HIERARCHY &middot; CHILD TO ROOT</text>
    
    <!-- Level 3: App Container -->
    <rect x="30" y="40" width="320" height="30" rx="4" fill="#1e293b" stroke="#64748b"/>
    <text x="190" y="59" text-anchor="middle" fill="#f8fafc" font-size="10">3. &lt;div className="container" onClick={handleContainer}&gt;</text>

    <!-- Arrow up from Card to Container -->
    <path d="M 190 90 L 190 73" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-bubble)"/>

    <!-- Level 2: Card -->
    <rect x="50" y="90" width="280" height="30" rx="4" fill="#1e293b" stroke="#f59e0b"/>
    <text x="190" y="109" text-anchor="middle" fill="#fde68a" font-size="10">2. &lt;div className="card" onClick={handleCard}&gt;</text>

    <!-- Arrow up from Button to Card -->
    <path d="M 190 140 L 190 123" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-bubble)"/>

    <!-- Level 1: Button Target -->
    <rect x="70" y="140" width="240" height="30" rx="4" fill="#065f46" stroke="#10b981"/>
    <text x="190" y="159" text-anchor="middle" fill="#a7f3d0" font-size="10" font-weight="700">1. &lt;button onClick={handleClick}&gt; (Target)</text>

    <!-- Stop propagation badge -->
    <rect x="230" y="112" width="135" height="18" rx="3" fill="#991b1b"/>
    <text x="297" y="124" text-anchor="middle" fill="#fecaca" font-size="8" font-weight="700">e.stopPropagation() halts here!</text>
  </g>
</svg>
""", "Draw the SyntheticEvent delegation model on #root and the upward bubbling path from button to outer container.")

    # 11. react-q06: props.children vs Named Props
    diagrams["react-q06"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <!-- Named Props Container -->
  <g transform="translate(15, 15)">
    <rect width="350" height="180" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <rect width="350" height="26" rx="8" fill="#0284c7"/>
    <text x="175" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">NORMAL NAMED PROPS (Explicit Attributes)</text>
    
    <rect x="20" y="38" width="310" height="42" rx="4" fill="#1e293b"/>
    <text x="30" y="56" fill="#38bdf8" font-size="10" font-family="monospace">&lt;Card <tspan fill="#f59e0b">title</tspan>="Exam" <tspan fill="#10b981">marks</tspan>={95} /&gt;</text>
    <text x="30" y="72" fill="#94a3b8" font-size="8">Passed as named key-value pairs on JSX tag</text>

    <rect x="20" y="90" width="310" height="65" rx="4" fill="#1e293b" stroke="#334155"/>
    <text x="30" y="108" fill="#a7f3d0" font-size="9" font-family="monospace">function Card({ title, marks }) {</text>
    <text x="45" y="124" fill="#cbd5e1" font-size="9" font-family="monospace">return &lt;div&gt;&lt;h2&gt;{title}&lt;/h2&gt;&lt;p&gt;{marks}&lt;/p&gt;&lt;/div&gt;;</text>
    <text x="30" y="140" fill="#a7f3d0" font-size="9" font-family="monospace">}</text>

    <text x="175" y="172" text-anchor="middle" fill="#94a3b8" font-size="8">&check; Rigid &middot; Suitable for primitive data passing</text>
  </g>

  <!-- props.children Container -->
  <g transform="translate(395, 15)">
    <rect width="350" height="180" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <rect width="350" height="26" rx="8" fill="#065f46"/>
    <text x="175" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">PROPS.CHILDREN (Composition Slot)</text>
    
    <rect x="20" y="38" width="310" height="42" rx="4" fill="#1e293b"/>
    <text x="30" y="54" fill="#a7f3d0" font-size="9" font-family="monospace">&lt;Card&gt;</text>
    <text x="45" y="68" fill="#f59e0b" font-size="9" font-family="monospace">&lt;Avatar /&gt; &lt;Bio /&gt; &lt;Badge /&gt; <tspan fill="#94a3b8">&lt;!-- Children --&gt;</tspan></text>
    <text x="30" y="78" fill="#a7f3d0" font-size="9" font-family="monospace">&lt;/Card&gt;</text>

    <rect x="20" y="90" width="310" height="65" rx="4" fill="#1e293b" stroke="#10b981"/>
    <text x="30" y="108" fill="#a7f3d0" font-size="9" font-family="monospace">function Card({ children }) {</text>
    <text x="45" y="124" fill="#10b981" font-size="9" font-weight="700" font-family="monospace">return &lt;div className="card"&gt;{children}&lt;/div&gt;;</text>
    <text x="30" y="140" fill="#a7f3d0" font-size="9" font-family="monospace">}</text>

    <text x="175" y="172" text-anchor="middle" fill="#a7f3d0" font-size="8">&check; Flexible &middot; Open Slot &middot; Component Composition Pattern</text>
  </g>
</svg>
""", "Draw the component architecture comparing named props (attribute pairs) vs props.children (nested JSX injection slot).")

    # 12. react-q02: Declarative vs Imperative UI
    diagrams["react-q02"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-dec" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Left: Imperative Paradigm -->
  <g transform="translate(15, 15)">
    <rect width="350" height="180" rx="8" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>
    <rect width="350" height="26" rx="8" fill="#d97706"/>
    <text x="175" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">IMPERATIVE (Vanilla JS &middot; HOW to do it)</text>
    
    <rect x="20" y="38" width="310" height="100" rx="4" fill="#1e293b" stroke="#334155"/>
    <text x="30" y="58" fill="#94a3b8" font-size="9">// Manual step-by-step DOM mutations</text>
    <text x="30" y="74" fill="#f8fafc" font-size="9" font-family="monospace">1. const btn = document.getElementById('btn');</text>
    <text x="30" y="90" fill="#f8fafc" font-size="9" font-family="monospace">2. btn.className = 'active';</text>
    <text x="30" y="106" fill="#f8fafc" font-size="9" font-family="monospace">3. btn.innerText = 'Submitted';</text>
    <text x="30" y="122" fill="#f8fafc" font-size="9" font-family="monospace">4. document.body.appendChild(btn);</text>

    <text x="175" y="165" text-anchor="middle" fill="#fcd34d" font-size="8">&times; Fragile &middot; Error-prone state sync &middot; Hard to scale</text>
  </g>

  <!-- Right: Declarative Paradigm -->
  <g transform="translate(395, 15)">
    <rect width="350" height="180" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <rect width="350" height="26" rx="8" fill="#059669"/>
    <text x="175" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">DECLARATIVE (React &middot; WHAT it should look like)</text>
    
    <rect x="20" y="38" width="310" height="100" rx="4" fill="#1e293b" stroke="#10b981"/>
    <text x="30" y="56" fill="#a7f3d0" font-size="10" font-weight="700">Formula: UI = f(State)</text>
    <text x="30" y="74" fill="#38bdf8" font-size="9" font-family="monospace">return (</text>
    <text x="45" y="90" fill="#f8fafc" font-size="9" font-family="monospace">&lt;button className={isSent ? 'active' : ''}&gt;</text>
    <text x="60" y="106" fill="#fbbf24" font-size="9" font-family="monospace">{isSent ? 'Submitted' : 'Submit'}</text>
    <text x="45" y="122" fill="#f8fafc" font-size="9" font-family="monospace">&lt;/button&gt;</text>
    <text x="30" y="134" fill="#38bdf8" font-size="9" font-family="monospace">);</text>

    <text x="175" y="165" text-anchor="middle" fill="#a7f3d0" font-size="8">&check; React runtime handles DOM reconciliation automatically</text>
  </g>
</svg>
""", "Draw the paradigm comparison: Imperative (manual step-by-step mutations) vs Declarative (UI = f(State) state mapping).")

    # 13. react-q04: JSX Syntax Rules
    diagrams["react-q04"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <!-- 4 Rules Grid -->
  <!-- Rule 1: Single Root -->
  <g transform="translate(15, 15)">
    <rect width="170" height="180" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <rect width="170" height="26" rx="8" fill="#0284c7"/>
    <text x="85" y="18" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">1. SINGLE ROOT</text>
    <text x="85" y="52" text-anchor="middle" fill="#f8fafc" font-size="9">Adjacent elements</text>
    <text x="85" y="66" text-anchor="middle" fill="#f8fafc" font-size="9">must be wrapped</text>
    <rect x="15" y="78" width="140" height="50" rx="4" fill="#1e293b"/>
    <text x="85" y="98" text-anchor="middle" fill="#38bdf8" font-size="10" font-family="monospace">&lt;&gt; ... &lt;/&gt;</text>
    <text x="85" y="114" text-anchor="middle" fill="#94a3b8" font-size="8">React Fragment</text>
    <text x="85" y="155" text-anchor="middle" fill="#64748b" font-size="8">Avoids extra DOM div</text>
  </g>

  <!-- Rule 2: Tag Closure -->
  <g transform="translate(200, 15)">
    <rect width="170" height="180" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <rect width="170" height="26" rx="8" fill="#065f46"/>
    <text x="85" y="18" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">2. TAG CLOSURE</text>
    <text x="85" y="52" text-anchor="middle" fill="#f8fafc" font-size="9">All void tags must</text>
    <text x="85" y="66" text-anchor="middle" fill="#f8fafc" font-size="9">explicitly close</text>
    <rect x="15" y="78" width="140" height="50" rx="4" fill="#1e293b"/>
    <text x="85" y="96" text-anchor="middle" fill="#10b981" font-size="9" font-family="monospace">&lt;img src="..." /&gt;</text>
    <text x="85" y="112" text-anchor="middle" fill="#10b981" font-size="9" font-family="monospace">&lt;input /&gt; &middot; &lt;br /&gt;</text>
    <text x="85" y="155" text-anchor="middle" fill="#64748b" font-size="8">Strict XML compliance</text>
  </g>

  <!-- Rule 3: CamelCase Properties -->
  <g transform="translate(385, 15)">
    <rect width="170" height="180" rx="8" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>
    <rect width="170" height="26" rx="8" fill="#d97706"/>
    <text x="85" y="18" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">3. CAMELCASE PROPS</text>
    <text x="85" y="52" text-anchor="middle" fill="#f8fafc" font-size="9">JS keywords reserved,</text>
    <text x="85" y="66" text-anchor="middle" fill="#f8fafc" font-size="9">use DOM property names</text>
    <rect x="15" y="78" width="140" height="50" rx="4" fill="#1e293b"/>
    <text x="85" y="96" text-anchor="middle" fill="#f59e0b" font-size="9" font-family="monospace">class &rarr; className</text>
    <text x="85" y="112" text-anchor="middle" fill="#f59e0b" font-size="9" font-family="monospace">for &rarr; htmlFor</text>
    <text x="85" y="155" text-anchor="middle" fill="#64748b" font-size="8">onclick &rarr; onClick</text>
  </g>

  <!-- Rule 4: Curly Braces JS -->
  <g transform="translate(570, 15)">
    <rect width="175" height="180" rx="8" fill="#0f172a" stroke="#ec4899" stroke-width="1.5"/>
    <rect width="175" height="26" rx="8" fill="#db2777"/>
    <text x="87" y="18" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">4. JS EXPRESSIONS</text>
    <text x="87" y="52" text-anchor="middle" fill="#f8fafc" font-size="9">Dynamic variables</text>
    <text x="87" y="66" text-anchor="middle" fill="#f8fafc" font-size="9">wrapped in curly braces</text>
    <rect x="15" y="78" width="145" height="50" rx="4" fill="#1e293b"/>
    <text x="87" y="96" text-anchor="middle" fill="#f472b6" font-size="9" font-family="monospace">{student.name}</text>
    <text x="87" y="112" text-anchor="middle" fill="#f472b6" font-size="9" font-family="monospace">{marks * 2}</text>
    <text x="87" y="155" text-anchor="middle" fill="#64748b" font-size="8">Evaluates in JS scope</text>
  </g>
</svg>
""", "Draw the 4 foundational JSX syntax rules: Single root Fragment, Self-closing tags, camelCase attributes, and curly brace JS embedding.")

    # 14. react-q13: Handling Multi-Input Forms
    diagrams["react-q13"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-form" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Left: Inputs -->
  <g transform="translate(15, 15)">
    <rect width="220" height="180" rx="8" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>
    <text x="110" y="24" text-anchor="middle" fill="#94a3b8" font-size="11" font-weight="700">FORM INPUT ELEMENTS</text>
    
    <rect x="15" y="38" width="190" height="36" rx="4" fill="#1e293b" stroke="#38bdf8"/>
    <text x="25" y="54" fill="#38bdf8" font-size="9" font-family="monospace">&lt;input name="username" /&gt;</text>
    <text x="25" y="66" fill="#64748b" font-size="8">type="text" &middot; value={data.username}</text>

    <rect x="15" y="82" width="190" height="36" rx="4" fill="#1e293b" stroke="#f59e0b"/>
    <text x="25" y="98" fill="#fde68a" font-size="9" font-family="monospace">&lt;textarea name="bio" /&gt;</text>
    <text x="25" y="110" fill="#64748b" font-size="8">value={data.bio}</text>

    <rect x="15" y="126" width="190" height="36" rx="4" fill="#1e293b" stroke="#10b981"/>
    <text x="25" y="142" fill="#a7f3d0" font-size="9" font-family="monospace">&lt;input name="isAdult" /&gt;</text>
    <text x="25" y="154" fill="#64748b" font-size="8">type="checkbox" &middot; checked={data.isAdult}</text>
  </g>

  <path d="M 235 105 L 265 105" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-form)"/>

  <!-- Center: Unified Handler -->
  <g transform="translate(265, 15)">
    <rect width="250" height="180" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
    <text x="125" y="24" text-anchor="middle" fill="#38bdf8" font-size="11" font-weight="700">UNIFIED DYNAMIC HANDLER</text>
    
    <rect x="15" y="38" width="220" height="120" rx="5" fill="#1e293b" stroke="#334155"/>
    <text x="25" y="58" fill="#38bdf8" font-size="9" font-family="monospace">const handleChange = (e) =&gt; {</text>
    <text x="35" y="74" fill="#f8fafc" font-size="9" font-family="monospace">const { name, type, value, checked }</text>
    <text x="50" y="88" fill="#cbd5e1" font-size="8" font-family="monospace">= e.target;</text>
    <text x="35" y="106" fill="#f59e0b" font-size="9" font-family="monospace">const val = type === "checkbox"</text>
    <text x="50" y="120" fill="#f59e0b" font-size="9" font-family="monospace">? checked : value;</text>
    <text x="35" y="136" fill="#10b981" font-size="9" font-family="monospace">setFormData(prev =&gt; ({</text>
    <text x="50" y="148" fill="#10b981" font-size="9" font-family="monospace">...prev, [name]: val</text>
    <text x="35" y="158" fill="#10b981" font-size="9" font-family="monospace">})); };</text>
  </g>

  <path d="M 515 105 L 545 105" stroke="#10b981" stroke-width="2" marker-end="url(#arr-form)"/>

  <!-- Right: State Object -->
  <g transform="translate(545, 15)">
    <rect width="200" height="180" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="100" y="24" text-anchor="middle" fill="#10b981" font-size="11" font-weight="700">SINGLE STATE OBJECT</text>
    
    <rect x="15" y="45" width="170" height="95" rx="5" fill="#1e293b"/>
    <text x="25" y="65" fill="#a7f3d0" font-size="10" font-family="monospace">{</text>
    <text x="35" y="82" fill="#f8fafc" font-size="9" font-family="monospace">username: "Rahul",</text>
    <text x="35" y="100" fill="#f8fafc" font-size="9" font-family="monospace">bio: "CSE Student",</text>
    <text x="35" y="118" fill="#f8fafc" font-size="9" font-family="monospace">isAdult: true</text>
    <text x="25" y="132" fill="#a7f3d0" font-size="10" font-family="monospace">}</text>

    <text x="100" y="165" text-anchor="middle" fill="#94a3b8" font-size="8">&check; Scalable to N form fields</text>
  </g>
</svg>
""", "Draw the generic multi-input handler reading [name]: type === 'checkbox' ? checked : value to update a single state object.")

    # 15. react-q01: Role of ReactDOM & createRoot
    diagrams["react-q01"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-dom" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- React Code Component Tree -->
  <g transform="translate(15, 20)">
    <rect width="210" height="170" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="105" y="25" text-anchor="middle" fill="#38bdf8" font-size="11" font-weight="700">REACT COMPONENT TREE</text>
    
    <rect x="20" y="42" width="170" height="30" rx="4" fill="#1e293b"/>
    <text x="105" y="61" text-anchor="middle" fill="#f8fafc" font-size="10">&lt;App /&gt;</text>
    <line x1="105" y1="72" x2="60" y2="92" stroke="#475569" stroke-width="1.5"/>
    <line x1="105" y1="72" x2="150" y2="92" stroke="#475569" stroke-width="1.5"/>
    <rect x="25" y="92" width="70" height="24" rx="4" fill="#1e293b"/>
    <text x="60" y="108" text-anchor="middle" fill="#94a3b8" font-size="9">&lt;Header /&gt;</text>
    <rect x="115" y="92" width="70" height="24" rx="4" fill="#1e293b"/>
    <text x="150" y="108" text-anchor="middle" fill="#94a3b8" font-size="9">&lt;Main /&gt;</text>

    <text x="105" y="150" text-anchor="middle" fill="#64748b" font-size="8">Virtual declarative hierarchy</text>
  </g>

  <!-- ReactDOM Bridge in Middle -->
  <g transform="translate(265, 20)">
    <rect width="230" height="170" rx="8" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
    <text x="115" y="25" text-anchor="middle" fill="#38bdf8" font-size="12" font-weight="700">REACTDOM BRIDGE</text>
    
    <rect x="15" y="42" width="200" height="40" rx="5" fill="#0f172a" stroke="#38bdf8"/>
    <text x="115" y="58" text-anchor="middle" fill="#a7f3d0" font-size="9" font-family="monospace">ReactDOM.createRoot(el)</text>
    <text x="115" y="72" text-anchor="middle" fill="#94a3b8" font-size="8">Initializes React 18 Concurrent Root</text>

    <rect x="15" y="90" width="200" height="35" rx="5" fill="#0f172a" stroke="#10b981"/>
    <text x="115" y="106" text-anchor="middle" fill="#f8fafc" font-size="9" font-family="monospace">root.render(&lt;App /&gt;)</text>
    <text x="115" y="118" text-anchor="middle" fill="#10b981" font-size="8">Mounts VDOM onto host DOM</text>

    <text x="115" y="150" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">Diffing &middot; Batched Commits</text>
  </g>

  <!-- Browser Host DOM -->
  <g transform="translate(535, 20)">
    <rect width="210" height="170" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <text x="105" y="25" text-anchor="middle" fill="#10b981" font-size="11" font-weight="700">BROWSER REAL DOM</text>
    
    <rect x="20" y="42" width="170" height="36" rx="4" fill="#065f46" stroke="#10b981"/>
    <text x="105" y="60" text-anchor="middle" fill="#ffffff" font-size="9" font-family="monospace">&lt;div id="root"&gt;&lt;/div&gt;</text>
    <text x="105" y="72" text-anchor="middle" fill="#a7f3d0" font-size="8">Container in index.html</text>

    <rect x="20" y="88" width="170" height="45" rx="4" fill="#1e293b"/>
    <text x="105" y="106" text-anchor="middle" fill="#f8fafc" font-size="9">HTMLDocument Nodes</text>
    <text x="105" y="120" text-anchor="middle" fill="#94a3b8" font-size="8">Rendered &amp; styled by Browser</text>

    <text x="105" y="150" text-anchor="middle" fill="#64748b" font-size="8">Paint, Layout, Composite</text>
  </g>

  <!-- Connecting Arrows -->
  <line x1="225" y1="105" x2="265" y2="105" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-dom)"/>
  <line x1="495" y1="105" x2="535" y2="105" stroke="#10b981" stroke-width="2" marker-end="url(#arr-dom)"/>
</svg>
""", "Draw ReactDOM bridging the declarative React Virtual DOM component tree with the real HTML browser container.")

    # 16. react-q07: Parent-to-Child Props Communication
    diagrams["react-q07"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-p" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <!-- Parent Component -->
  <g transform="translate(30, 20)">
    <rect width="320" height="170" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
    <rect width="320" height="26" rx="8" fill="#0284c7"/>
    <text x="160" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">PARENT: &lt;MessageSender&gt;</text>
    
    <rect x="15" y="38" width="290" height="50" rx="4" fill="#1e293b"/>
    <text x="25" y="56" fill="#38bdf8" font-size="9" font-family="monospace">const msg = "All the best for CIE-1!";</text>
    <text x="25" y="74" fill="#a7f3d0" font-size="9" font-family="monospace">return &lt;MessageReceiver text={msg} /&gt;;</text>

    <text x="160" y="115" text-anchor="middle" fill="#f8fafc" font-size="10" font-weight="700">Props Passing Mechanism</text>
    <text x="160" y="130" text-anchor="middle" fill="#94a3b8" font-size="8">Passes data as attribute on Child tag</text>
    <text x="160" y="148" text-anchor="middle" fill="#64748b" font-size="8">Unidirectional &middot; Read-only</text>
  </g>

  <!-- Arrow -->
  <path d="M 350 105 L 410 105" stroke="#38bdf8" stroke-width="3" marker-end="url(#arr-p)"/>
  <rect x="360" y="75" width="40" height="20" rx="3" fill="#1e293b"/>
  <text x="380" y="89" text-anchor="middle" fill="#38bdf8" font-size="8" font-weight="700">props</text>

  <!-- Child Component -->
  <g transform="translate(410, 20)">
    <rect width="320" height="170" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="2"/>
    <rect width="320" height="26" rx="8" fill="#065f46"/>
    <text x="160" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">CHILD: &lt;MessageReceiver&gt;</text>
    
    <rect x="15" y="38" width="290" height="50" rx="4" fill="#1e293b"/>
    <text x="25" y="56" fill="#a7f3d0" font-size="9" font-family="monospace">function MessageReceiver({ text }) {</text>
    <text x="40" y="74" fill="#cbd5e1" font-size="9" font-family="monospace">return &lt;p className="alert"&gt;{text}&lt;/p&gt;;</text>
    <text x="25" y="82" fill="#a7f3d0" font-size="9" font-family="monospace">}</text>

    <text x="160" y="115" text-anchor="middle" fill="#10b981" font-size="10" font-weight="700">Pure Presentation</text>
    <text x="160" y="130" text-anchor="middle" fill="#a7f3d0" font-size="8">props are strictly read-only and immutable</text>
    <text x="160" y="148" text-anchor="middle" fill="#ef4444" font-size="8">&times; Never modify props inside child!</text>
  </g>
</svg>
""", "Draw the parent-to-child data pipeline showing prop passing and immutability inside the child component.")

    # 17. react-q18: Prop Drilling Problem & Context API
    diagrams["react-q18"] = wrap_diag("""
<svg viewBox="0 0 760 220" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <!-- Left: Prop Drilling Trap -->
  <g transform="translate(15, 15)">
    <rect width="350" height="190" rx="8" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>
    <rect width="350" height="26" rx="8" fill="#991b1b"/>
    <text x="175" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">&times; PROP DRILLING (Unnecessary Threading)</text>
    
    <rect x="25" y="38" width="300" height="26" rx="4" fill="#1e293b" stroke="#38bdf8"/>
    <text x="175" y="55" text-anchor="middle" fill="#f8fafc" font-size="9">&lt;App user={user} /&gt; (Source)</text>
    <text x="175" y="73" text-anchor="middle" fill="#ef4444" font-size="9">&darr; passes prop</text>

    <rect x="45" y="78" width="260" height="24" rx="4" fill="#1e293b" stroke="#64748b"/>
    <text x="175" y="94" text-anchor="middle" fill="#94a3b8" font-size="8">&lt;Header user={user} /&gt; (Doesn't need it)</text>
    <text x="175" y="110" text-anchor="middle" fill="#ef4444" font-size="9">&darr; passes prop</text>

    <rect x="65" y="115" width="220" height="24" rx="4" fill="#1e293b" stroke="#64748b"/>
    <text x="175" y="131" text-anchor="middle" fill="#94a3b8" font-size="8">&lt;Nav user={user} /&gt; (Doesn't need it)</text>
    <text x="175" y="147" text-anchor="middle" fill="#ef4444" font-size="9">&darr; passes prop</text>

    <rect x="85" y="152" width="180" height="24" rx="4" fill="#065f46" stroke="#10b981"/>
    <text x="175" y="168" text-anchor="middle" fill="#a7f3d0" font-size="8">&lt;UserAvatar user={user} /&gt; (Target)</text>
  </g>

  <!-- Right: Context API Solution -->
  <g transform="translate(395, 15)">
    <rect width="350" height="190" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>
    <rect width="350" height="26" rx="8" fill="#065f46"/>
    <text x="175" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">&check; CONTEXT API (Teleportation / Global)</text>
    
    <rect x="25" y="38" width="300" height="34" rx="4" fill="#0369a1" stroke="#38bdf8"/>
    <text x="175" y="55" text-anchor="middle" fill="#ffffff" font-size="9" font-weight="700">&lt;UserContext.Provider value={user}&gt;</text>
    <text x="175" y="66" text-anchor="middle" fill="#e0f2fe" font-size="8">Broadcasts value to entire subtree</text>

    <!-- Intermediate components bypassed -->
    <rect x="45" y="82" width="260" height="45" rx="4" fill="#1e293b" stroke="#475569" stroke-dasharray="4,2"/>
    <text x="175" y="100" text-anchor="middle" fill="#64748b" font-size="8">&lt;Header&gt; &rarr; &lt;Nav&gt; &rarr; &lt;Menu&gt;</text>
    <text x="175" y="116" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">COMPLETELY BYPASSED &middot; NO DRILLING!</text>

    <!-- Leaf Component consumes directly -->
    <rect x="45" y="137" width="260" height="36" rx="4" fill="#065f46" stroke="#10b981"/>
    <text x="175" y="153" text-anchor="middle" fill="#a7f3d0" font-size="9" font-weight="700">const user = useContext(UserContext);</text>
    <text x="175" y="165" text-anchor="middle" fill="#d1fae5" font-size="8">Deep leaf consumes directly in 1 step</text>
  </g>
</svg>
""", "Draw the architecture comparison: Prop drilling threading through intermediate nodes vs Context Provider broadcasting directly to consumer.")

    # 18. react-q12: Live Character Counter Input Component
    diagrams["react-q12"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <!-- Component Wireframe Mockup -->
  <g transform="translate(180, 15)">
    <rect width="400" height="180" rx="10" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
    <rect width="400" height="26" rx="10" fill="#0284c7"/>
    <text x="200" y="18" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">&lt;CharacterCounter maxLength={100} /&gt;</text>
    
    <!-- Input Textarea -->
    <rect x="25" y="38" width="350" height="60" rx="6" fill="#1e293b" stroke="#64748b"/>
    <text x="35" y="58" fill="#f8fafc" font-size="10">Hello Professor, here is my answer for CIE-1...</text>
    <text x="35" y="75" fill="#64748b" font-size="9">[Cursor typing here... onChange triggers setText]</text>

    <!-- Progress Bar -->
    <rect x="25" y="110" width="350" height="8" rx="4" fill="#334155"/>
    <rect x="25" y="110" width="175" height="8" rx="4" fill="#10b981"/>

    <!-- Stats Row below -->
    <rect x="25" y="128" width="165" height="32" rx="4" fill="#1e293b" stroke="#10b981"/>
    <text x="107" y="144" text-anchor="middle" fill="#a7f3d0" font-size="9" font-weight="700">Characters: 50 / 100</text>
    <text x="107" y="154" text-anchor="middle" fill="#94a3b8" font-size="8">text.length</text>

    <rect x="210" y="128" width="165" height="32" rx="4" fill="#1e293b" stroke="#38bdf8"/>
    <text x="292" y="144" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">Remaining: 50</text>
    <text x="292" y="154" text-anchor="middle" fill="#94a3b8" font-size="8">maxLength - text.length</text>
  </g>
</svg>
""", "Draw the interactive character counter component wireframe showing textarea input, dynamic length, and remaining character meter.")

    # 19. react-q05: Student Marks & Grade Functional Component
    diagrams["react-q05"] = wrap_diag("""
<svg viewBox="0 0 760 210" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arr-gr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#10b981"/>
    </marker>
  </defs>

  <!-- Left: Component Props Input -->
  <g transform="translate(15, 20)">
    <rect width="210" height="170" rx="8" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
    <rect width="210" height="26" rx="8" fill="#0284c7"/>
    <text x="105" y="18" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">INPUT PROPS</text>
    
    <rect x="15" y="45" width="180" height="40" rx="4" fill="#1e293b"/>
    <text x="25" y="65" fill="#38bdf8" font-size="9" font-family="monospace">&lt;StudentGrade</text>
    <text x="35" y="78" fill="#f59e0b" font-size="9" font-family="monospace">name="Pooja" marks={88} /&gt;</text>

    <text x="105" y="115" text-anchor="middle" fill="#f8fafc" font-size="9">Props contract:</text>
    <text x="105" y="130" text-anchor="middle" fill="#94a3b8" font-size="8">name: string</text>
    <text x="105" y="142" text-anchor="middle" fill="#94a3b8" font-size="8">marks: number (0-100)</text>
  </g>

  <path d="M 225 105 L 265 105" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr-gr)"/>

  <!-- Center: Logic Decision -->
  <g transform="translate(265, 20)">
    <rect width="230" height="170" rx="8" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>
    <rect width="230" height="26" rx="8" fill="#d97706"/>
    <text x="115" y="18" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">EVALUATION LOGIC</text>
    
    <rect x="15" y="38" width="200" height="110" rx="4" fill="#1e293b"/>
    <text x="25" y="55" fill="#f8fafc" font-size="8" font-family="monospace">&ge; 90 &rarr; S (Outstanding)</text>
    <text x="25" y="72" fill="#10b981" font-size="8" font-weight="700" font-family="monospace">&ge; 80 &rarr; A (Excellent) &larr; (88)</text>
    <text x="25" y="89" fill="#f8fafc" font-size="8" font-family="monospace">&ge; 70 &rarr; B (Very Good)</text>
    <text x="25" y="106" fill="#f8fafc" font-size="8" font-family="monospace">&ge; 50 &rarr; C (Satisfactory)</text>
    <text x="25" y="123" fill="#ef4444" font-size="8" font-family="monospace">&lt; 50 &rarr; F (Fail)</text>

    <text x="115" y="162" text-anchor="middle" fill="#94a3b8" font-size="8">Pure function mapping</text>
  </g>

  <path d="M 495 105 L 535 105" stroke="#10b981" stroke-width="2" marker-end="url(#arr-gr)"/>

  <!-- Right: Rendered UI Card -->
  <g transform="translate(535, 20)">
    <rect width="210" height="170" rx="8" fill="#0f172a" stroke="#10b981" stroke-width="2"/>
    <rect width="210" height="26" rx="8" fill="#059669"/>
    <text x="105" y="18" text-anchor="middle" fill="#ffffff" font-size="10" font-weight="700">RENDERED CARD UI</text>
    
    <text x="105" y="55" text-anchor="middle" fill="#f8fafc" font-size="11" font-weight="700">Student: Pooja</text>
    <text x="105" y="75" text-anchor="middle" fill="#cbd5e1" font-size="10">Marks: 88 / 100</text>
    
    <rect x="55" y="90" width="100" height="30" rx="6" fill="#065f46" stroke="#10b981" stroke-width="1.5"/>
    <text x="105" y="110" text-anchor="middle" fill="#a7f3d0" font-size="12" font-weight="700">GRADE A</text>

    <text x="105" y="150" text-anchor="middle" fill="#10b981" font-size="9" font-weight="700">Status: PASSED</text>
  </g>
</svg>
""", "Draw the component flow from input props {name, marks} through grade calculation branches to the rendered student badge card.")

    # 20. react-mcq-all: SEE Jan-2026 Part-A Diagnostic Objective Map
    diagrams["react-mcq-all"] = wrap_diag("""
<svg viewBox="0 0 760 240" style="width:100%;height:auto;max-width:760px;display:block;margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <rect x="15" y="10" width="730" height="30" rx="6" fill="#1e293b" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="380" y="30" text-anchor="middle" fill="#38bdf8" font-size="11" font-weight="700">23ISAEC594 SEE JANUARY 2026 &middot; 10 CORE OBJECTIVE ARCHITECTURAL CONCEPTS</text>

  <!-- Row 1: 5 Boxes -->
  <g transform="translate(15, 50)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">Q1. COMPOSITION</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">Favored over</text>
    <text x="69" y="50" text-anchor="middle" fill="#f8fafc" font-size="8">Inheritance via</text>
    <text x="69" y="66" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">reusable components</text>
  </g>
  <g transform="translate(163, 50)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">Q2. JSX TRANSFORM</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">Compiles JSX to</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">React.createElement</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">via Babel</text>
  </g>
  <g transform="translate(311, 50)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">Q3. API CALLS</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">Invoked inside</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">componentDidMount</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">(useEffect [] in hooks)</text>
  </g>
  <g transform="translate(459, 50)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">Q4. SNAPSHOT METHOD</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">getSnapshot...</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">Updating Phase</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">Captures scroll pos</text>
  </g>
  <g transform="translate(607, 50)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#38bdf8" font-size="9" font-weight="700">Q5. INLINE HANDLERS</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">Best practice for</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">Small actions</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">() =&gt; setIsOpen(true)</text>
  </g>

  <!-- Row 2: 5 Boxes -->
  <g transform="translate(15, 140)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#f59e0b" font-size="9" font-weight="700">Q6. CONTROLLED</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">Identified by</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">value + onChange</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">State drives DOM</text>
  </g>
  <g transform="translate(163, 140)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#f59e0b" font-size="9" font-weight="700">Q7. USEPARAMS</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">React Router hook</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">URL parameters</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">Extracts :id from path</text>
  </g>
  <g transform="translate(311, 140)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#f59e0b" font-size="9" font-weight="700">Q8. LINK COMPONENT</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">SPA routing link</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">Prevents page reload</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">Client-side navigation</text>
  </g>
  <g transform="translate(459, 140)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#f59e0b" font-size="9" font-weight="700">Q9. .ENV PREFIX</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">CRA required prefix</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">REACT_APP_</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">Security &amp; bundle access</text>
  </g>
  <g transform="translate(607, 140)">
    <rect width="138" height="80" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
    <text x="69" y="20" text-anchor="middle" fill="#f59e0b" font-size="9" font-weight="700">Q10. PROD BUILD</text>
    <text x="69" y="38" text-anchor="middle" fill="#f8fafc" font-size="8">Generates minified</text>
    <text x="69" y="52" text-anchor="middle" fill="#10b981" font-size="8" font-weight="700">Optimized JS/CSS</text>
    <text x="69" y="66" text-anchor="middle" fill="#64748b" font-size="7">Tree-shaking &middot; Bundling</text>
  </g>
</svg>
""", "Draw the 10-concept architectural summary map reflecting the January 2026 SEE Examination paper.")

    return diagrams

if __name__ == "__main__":
    diags = get_react_exam_diagrams()
    print(f"Generated {len(diags)} React exam diagrams successfully!")
