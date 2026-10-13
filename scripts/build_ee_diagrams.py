#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_ee_diagrams.py
Generates crisp, responsive, theme-adaptive vector SVGs for Engineering Economics (ISAEC591).
All SVGs strictly use CSS custom properties with fallbacks so they adapt seamlessly
to light and dark mode with zero "black box" visual defects.
"""

def get_ee_exam_diagrams():
    diagrams = {}

    # 1. Break-Even Analysis Chart
    diagrams["bep"] = '''<svg viewBox="0 0 760 440" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:var(--surface,#ffffff);border:1px solid var(--border,#cbd5e1);border-radius:12px;display:block;margin:14px auto;font-family:system-ui,-apple-system,sans-serif">
  <defs>
    <marker id="ee-arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="var(--stroke,#64748b)"/>
    </marker>
    <linearGradient id="profitGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#16a34a" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="#16a34a" stop-opacity="0.35"/>
    </linearGradient>
    <linearGradient id="lossGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#dc2626" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#dc2626" stop-opacity="0.08"/>
    </linearGradient>
  </defs>

  <!-- Title -->
  <text x="380" y="32" text-anchor="middle" font-size="16" font-weight="700" fill="var(--text-primary,#0f172a)">BREAK-EVEN ANALYSIS (BEA) CHART &amp; MARGIN OF SAFETY</text>

  <!-- Axes -->
  <line x1="80" y1="370" x2="710" y2="370" stroke="var(--stroke,#64748b)" stroke-width="2.5" marker-end="url(#ee-arrow)"/>
  <line x1="80" y1="370" x2="80" y2="55" stroke="var(--stroke,#64748b)" stroke-width="2.5" marker-end="url(#ee-arrow)"/>
  <text x="700" y="400" font-size="13" font-weight="600" fill="var(--text-secondary,#475569)">Output / Sales Quantity (Q)</text>
  <text x="25" y="65" font-size="13" font-weight="600" fill="var(--text-secondary,#475569)" transform="rotate(-90 25,65)">Cost &amp; Revenue (₹)</text>

  <!-- Polygons for Loss and Profit Zones -->
  <!-- Origin=(80,370), Fixed=(80,240), BEP=(360,170), End=(660, 90 for TR, 660, 115 for TC) -->
  <!-- Loss zone: (80,240) to (360,170) to (80,370) -->
  <polygon points="80,240 360,170 80,370" fill="url(#lossGrad)"/>
  <!-- Profit zone: (360,170) to (660,75) to (660,125)" -->
  <polygon points="360,170 660,75 660,125" fill="url(#profitGrad)"/>

  <!-- Fixed Cost Line (F = 240 y-level) -->
  <line x1="80" y1="240" x2="680" y2="240" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="6,4"/>
  <text x="685" y="244" font-size="12" font-weight="700" fill="#f59e0b">Fixed Cost (F)</text>
  <text x="35" y="244" font-size="12" font-weight="700" fill="#f59e0b">F (₹)</text>

  <!-- Total Cost Line: from (80,240) through BEP(360,170) to (660,125) -->
  <line x1="80" y1="240" x2="660" y2="125" stroke="#dc2626" stroke-width="3"/>
  <text x="665" y="128" font-size="13" font-weight="700" fill="#dc2626">Total Cost (TC = F + vQ)</text>

  <!-- Total Revenue Line: from (80,370) through BEP(360,170) to (660,75) -->
  <line x1="80" y1="370" x2="660" y2="75" stroke="#2563eb" stroke-width="3"/>
  <text x="665" y="78" font-size="13" font-weight="700" fill="#2563eb">Total Revenue (TR = sQ)</text>

  <!-- BEP Point (360, 170) -->
  <circle cx="360" cy="170" r="6.5" fill="#dc2626" stroke="var(--surface,#ffffff)" stroke-width="2"/>
  <text x="370" y="162" font-size="13" font-weight="800" fill="var(--text-primary,#0f172a)">BEP (Q_BE, S_BE)</text>

  <!-- Projections to axes for BEP -->
  <line x1="360" y1="170" x2="360" y2="370" stroke="var(--stroke,#64748b)" stroke-width="1.5" stroke-dasharray="4,3"/>
  <line x1="80" y1="170" x2="360" y2="170" stroke="var(--stroke,#64748b)" stroke-width="1.5" stroke-dasharray="4,3"/>
  <text x="360" y="388" font-size="12.5" font-weight="700" text-anchor="middle" fill="var(--text-primary,#0f172a)">Q_BE = F / (s - v)</text>
  <text x="25" y="174" font-size="12.5" font-weight="700" fill="var(--text-primary,#0f172a)">S_BE</text>

  <!-- Actual Sales Point (560) -->
  <line x1="560" y1="100" x2="560" y2="370" stroke="#16a34a" stroke-width="1.5" stroke-dasharray="4,3"/>
  <text x="560" y="388" font-size="12.5" font-weight="700" text-anchor="middle" fill="#16a34a">Q_actual</text>

  <!-- Margin of Safety bracket -->
  <line x1="360" y1="350" x2="560" y2="350" stroke="#16a34a" stroke-width="2.5"/>
  <line x1="360" y1="344" x2="360" y2="356" stroke="#16a34a" stroke-width="2.5"/>
  <line x1="560" y1="344" x2="560" y2="356" stroke="#16a34a" stroke-width="2.5"/>
  <text x="460" y="342" font-size="11.5" font-weight="700" text-anchor="middle" fill="#16a34a">Margin of Safety (M/S)</text>

  <!-- Angle of Incidence label -->
  <path d="M 400 162 A 40 40 0 0 0 395 180" fill="none" stroke="#7c3aed" stroke-width="2"/>
  <text x="415" y="176" font-size="12" font-weight="700" fill="#7c3aed">Angle θ</text>

  <!-- Zone Badges -->
  <rect x="180" y="275" width="90" height="26" rx="6" fill="#fee2e2" stroke="#fca5a5"/>
  <text x="225" y="292" font-size="12" font-weight="700" text-anchor="middle" fill="#991b1b">LOSS ZONE</text>

  <rect x="500" y="115" width="96" height="26" rx="6" fill="#dcfce7" stroke="#bbf7d0"/>
  <text x="548" y="132" font-size="12" font-weight="700" text-anchor="middle" fill="#166534">PROFIT ZONE</text>
</svg>'''

    # 2. Circular Flow of Economic Activity
    diagrams["circular_flow"] = '''<svg viewBox="0 0 740 420" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:var(--surface,#ffffff);border:1px solid var(--border,#cbd5e1);border-radius:12px;display:block;margin:14px auto;font-family:system-ui,-apple-system,sans-serif">
  <defs>
    <marker id="cf-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#2563eb"/>
    </marker>
    <marker id="cf-green" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#16a34a"/>
    </marker>
  </defs>

  <text x="370" y="30" text-anchor="middle" font-size="16" font-weight="700" fill="var(--text-primary,#0f172a)">CIRCULAR FLOW OF ECONOMIC ACTIVITY (REAL FLOW vs. MONEY FLOW)</text>

  <!-- Top Market: Factor Market -->
  <rect x="230" y="55" width="280" height="50" rx="10" fill="var(--surface-alt,#f1f5f9)" stroke="var(--border,#cbd5e1)" stroke-width="2"/>
  <text x="370" y="78" text-anchor="middle" font-size="14" font-weight="700" fill="#7c3aed">FACTOR MARKET (Resources)</text>
  <text x="370" y="96" text-anchor="middle" font-size="11.5" fill="var(--text-secondary,#475569)">Land · Labour · Capital · Entrepreneurship</text>

  <!-- Left Entity: Households -->
  <rect x="40" y="170" width="180" height="85" rx="12" fill="var(--surface-alt,#f1f5f9)" stroke="#2563eb" stroke-width="2"/>
  <text x="130" y="202" text-anchor="middle" font-size="15" font-weight="800" fill="#2563eb">HOUSEHOLDS</text>
  <text x="130" y="222" text-anchor="middle" font-size="11.5" fill="var(--text-secondary,#475569)">• Owners of Factors</text>
  <text x="130" y="238" text-anchor="middle" font-size="11.5" fill="var(--text-secondary,#475569)">• Consumers of Goods</text>

  <!-- Right Entity: Business Firms -->
  <rect x="520" y="170" width="180" height="85" rx="12" fill="var(--surface-alt,#f1f5f9)" stroke="#0d9488" stroke-width="2"/>
  <text x="610" y="202" text-anchor="middle" font-size="15" font-weight="800" fill="#0d9488">BUSINESS FIRMS</text>
  <text x="610" y="222" text-anchor="middle" font-size="11.5" fill="var(--text-secondary,#475569)">• Producers of Output</text>
  <text x="610" y="238" text-anchor="middle" font-size="11.5" fill="var(--text-secondary,#475569)">• Hirers of Factors</text>

  <!-- Bottom Market: Product Market -->
  <rect x="230" y="325" width="280" height="50" rx="10" fill="var(--surface-alt,#f1f5f9)" stroke="var(--border,#cbd5e1)" stroke-width="2"/>
  <text x="370" y="348" text-anchor="middle" font-size="14" font-weight="700" fill="#ea580c">PRODUCT MARKET (Goods &amp; Services)</text>
  <text x="370" y="366" text-anchor="middle" font-size="11.5" fill="var(--text-secondary,#475569)">Industrial Goods · Tech Products · Consumer Services</text>

  <!-- OUTER LOOP: REAL / PHYSICAL FLOW (Blue) -->
  <!-- Households -> Factor Market (Up and Right) -->
  <path d="M 130 170 L 130 80 L 220 80" fill="none" stroke="#2563eb" stroke-width="2.5" marker-end="url(#cf-blue)"/>
  <text x="120" y="115" font-size="11" font-weight="700" fill="#2563eb" transform="rotate(-90 120,115)">Factor Services (Labour/Land)</text>

  <!-- Factor Market -> Firms (Right and Down) -->
  <path d="M 520 80 L 610 80 L 610 160" fill="none" stroke="#2563eb" stroke-width="2.5" marker-end="url(#cf-blue)"/>
  <text x="625" y="115" font-size="11" font-weight="700" fill="#2563eb" transform="rotate(90 625,115)">Inputs to Production</text>

  <!-- Firms -> Product Market (Down and Left) -->
  <path d="M 610 260 L 610 350 L 520 350" fill="none" stroke="#2563eb" stroke-width="2.5" marker-end="url(#cf-blue)"/>
  <text x="625" y="315" font-size="11" font-weight="700" fill="#2563eb" transform="rotate(90 625,315)">Finished Goods &amp; Services</text>

  <!-- Product Market -> Households (Left and Up) -->
  <path d="M 220 350 L 130 350 L 130 265" fill="none" stroke="#2563eb" stroke-width="2.5" marker-end="url(#cf-blue)"/>
  <text x="120" y="315" font-size="11" font-weight="700" fill="#2563eb" transform="rotate(-90 120,315)">Goods Delivered to Users</text>

  <!-- INNER LOOP: MONEY / FINANCIAL FLOW (Green) -->
  <!-- Firms -> Households across Factor Payments (Top inner) -->
  <path d="M 520 185 C 430 135 310 135 230 185" fill="none" stroke="#16a34a" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#cf-green)"/>
  <text x="370" y="145" text-anchor="middle" font-size="11.5" font-weight="700" fill="#16a34a">Factor Payments (Wages, Rent, Interest, Profit) ₹</text>

  <!-- Households -> Firms across Consumer Expenditure (Bottom inner) -->
  <path d="M 230 235 C 310 285 430 285 510 235" fill="none" stroke="#16a34a" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#cf-green)"/>
  <text x="370" y="278" text-anchor="middle" font-size="11.5" font-weight="700" fill="#16a34a">Consumer Expenditure (Purchase Price ₹)</text>

  <!-- Legend -->
  <rect x="240" y="390" width="16" height="10" fill="#2563eb" rx="2"/>
  <text x="262" y="400" font-size="11.5" font-weight="600" fill="var(--text-primary,#0f172a)">Real Flow (Physical)</text>
  <line x1="395" y1="395" x2="420" y2="395" stroke="#16a34a" stroke-width="2.5" stroke-dasharray="5,3"/>
  <text x="428" y="400" font-size="11.5" font-weight="600" fill="#16a34a">Money Flow (Monetary Counter-Flow)</text>
</svg>'''

    # 3. Law of Supply and Demand
    diagrams["supply_demand"] = '''<svg viewBox="0 0 680 380" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:var(--surface,#ffffff);border:1px solid var(--border,#cbd5e1);border-radius:12px;display:block;margin:14px auto;font-family:system-ui,-apple-system,sans-serif">
  <defs>
    <marker id="sd-arr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="var(--stroke,#64748b)"/>
    </marker>
  </defs>

  <text x="340" y="30" text-anchor="middle" font-size="16" font-weight="700" fill="var(--text-primary,#0f172a)">LAW OF SUPPLY AND DEMAND &amp; MARKET EQUILIBRIUM</text>

  <!-- Axes -->
  <line x1="70" y1="320" x2="630" y2="320" stroke="var(--stroke,#64748b)" stroke-width="2.5" marker-end="url(#sd-arr)"/>
  <line x1="70" y1="320" x2="70" y2="50" stroke="var(--stroke,#64748b)" stroke-width="2.5" marker-end="url(#sd-arr)"/>
  <text x="620" y="348" font-size="13" font-weight="600" fill="var(--text-secondary,#475569)">Quantity (Q)</text>
  <text x="25" y="60" font-size="13" font-weight="600" fill="var(--text-secondary,#475569)" transform="rotate(-90 25,60)">Price (P)</text>

  <!-- Demand Curve D (Downward sloping) from (120, 80) to (560, 300) -->
  <line x1="120" y1="80" x2="560" y2="300" stroke="#dc2626" stroke-width="3"/>
  <text x="568" y="304" font-size="13" font-weight="700" fill="#dc2626">Demand (D)</text>

  <!-- Supply Curve S (Upward sloping) from (120, 300) to (560, 80) -->
  <line x1="120" y1="300" x2="560" y2="80" stroke="#2563eb" stroke-width="3"/>
  <text x="568" y="84" font-size="13" font-weight="700" fill="#2563eb">Supply (S)</text>

  <!-- Intersection Equilibrium Point (340, 190) -->
  <circle cx="340" cy="190" r="6" fill="#16a34a" stroke="var(--surface,#ffffff)" stroke-width="2"/>
  <text x="352" y="184" font-size="13" font-weight="800" fill="#16a34a">Equilibrium E (Q*, P*)</text>

  <!-- Projections -->
  <line x1="340" y1="190" x2="340" y2="320" stroke="var(--stroke,#64748b)" stroke-width="1.5" stroke-dasharray="4,3"/>
  <line x1="70" y1="190" x2="340" y2="190" stroke="var(--stroke,#64748b)" stroke-width="1.5" stroke-dasharray="4,3"/>
  <text x="340" y="340" font-size="12.5" font-weight="700" text-anchor="middle" fill="var(--text-primary,#0f172a)">Q* (Equilibrium Qty)</text>
  <text x="22" y="195" font-size="12.5" font-weight="700" fill="var(--text-primary,#0f172a)">P*</text>

  <!-- Surplus region at P_high (y = 120) -->
  <line x1="180" y1="120" x2="500" y2="120" stroke="#f59e0b" stroke-width="2" stroke-dasharray="3,3"/>
  <rect x="280" y="105" width="120" height="22" rx="4" fill="#fef3c7" stroke="#fcd34d"/>
  <text x="340" y="120" font-size="11.5" font-weight="700" text-anchor="middle" fill="#92400e">SURPLUS (Qs &gt; Qd)</text>

  <!-- Shortage region at P_low (y = 260) -->
  <line x1="180" y1="260" x2="500" y2="260" stroke="#ea580c" stroke-width="2" stroke-dasharray="3,3"/>
  <rect x="275" y="248" width="130" height="22" rx="4" fill="#ffedd5" stroke="#fed7aa"/>
  <text x="340" y="263" font-size="11.5" font-weight="700" text-anchor="middle" fill="#9a3412">SHORTAGE (Qd &gt; Qs)</text>
</svg>'''

    # 4. Elements of Cost Ladder / Hierarchy
    diagrams["cost_ladder"] = '''<svg viewBox="0 0 740 370" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:var(--surface,#ffffff);border:1px solid var(--border,#cbd5e1);border-radius:12px;display:block;margin:14px auto;font-family:system-ui,-apple-system,sans-serif">
  <text x="370" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="var(--text-primary,#0f172a)">ELEMENTS OF COSTS &amp; SELLING PRICE DERIVATION LADDER</text>

  <!-- Level 1: Direct Costs -> Prime Cost -->
  <rect x="50" y="55" width="640" height="48" rx="8" fill="#e0e7ff" stroke="#a5b4fc" stroke-width="1.5"/>
  <text x="65" y="84" font-size="13" font-weight="700" fill="#3730a3">PRIME COST</text>
  <text x="210" y="84" font-size="12.5" fill="#312e81">= Direct Material + Direct Labour + Direct Expenses</text>

  <!-- Level 2: + Factory Overhead -> Factory Cost -->
  <rect x="50" y="115" width="640" height="48" rx="8" fill="#dbeafe" stroke="#93c5fd" stroke-width="1.5"/>
  <text x="65" y="144" font-size="13" font-weight="700" fill="#1d4ed8">WORKS / FACTORY COST</text>
  <text x="250" y="144" font-size="12.5" fill="#1e3a8a">= Prime Cost + Factory Overheads (Power, Indirect labour, Rent)</text>

  <!-- Level 3: + Admin Overhead -> Office Cost -->
  <rect x="50" y="175" width="640" height="48" rx="8" fill="#ccfbf1" stroke="#5eead4" stroke-width="1.5"/>
  <text x="65" y="204" font-size="13" font-weight="700" fill="#0f766e">COST OF PRODUCTION</text>
  <text x="250" y="204" font-size="12.5" fill="#115e59">= Factory Cost + Administrative Overheads (Salaries, Legal, Audit)</text>

  <!-- Level 4: + Selling Overhead -> Total Cost -->
  <rect x="50" y="235" width="640" height="48" rx="8" fill="#fef3c7" stroke="#fcd34d" stroke-width="1.5"/>
  <text x="65" y="264" font-size="13" font-weight="700" fill="#b45309">TOTAL COST (Cost of Sales)</text>
  <text x="265" y="264" font-size="12.5" fill="#78350f">= Office Cost + Selling &amp; Distribution Overheads (Sales, Freight)</text>

  <!-- Level 5: + Profit -> Selling Price -->
  <rect x="50" y="295" width="640" height="52" rx="10" fill="#dcfce7" stroke="#86efac" stroke-width="2.5"/>
  <text x="65" y="327" font-size="15" font-weight="800" fill="#15803d">SELLING PRICE</text>
  <text x="210" y="327" font-size="13.5" font-weight="700" fill="#166534">= Total Cost of Sales + Desired Profit Margin (or - Loss)</text>
</svg>'''

    # 5. Cash Flow Diagram Conventions
    diagrams["cfd_conventions"] = '''<svg viewBox="0 0 740 380" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:var(--surface,#ffffff);border:1px solid var(--border,#cbd5e1);border-radius:12px;display:block;margin:14px auto;font-family:system-ui,-apple-system,sans-serif">
  <defs>
    <marker id="cfd-up" viewBox="0 0 10 10" refX="5" refY="2" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 10 L 5 0 L 10 10 z" fill="#16a34a"/>
    </marker>
    <marker id="cfd-down" viewBox="0 0 10 10" refX="5" refY="8" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 0 L 5 10 L 10 0 z" fill="#dc2626"/>
    </marker>
  </defs>

  <text x="370" y="30" text-anchor="middle" font-size="16" font-weight="700" fill="var(--text-primary,#0f172a)">CASH FLOW DIAGRAM CONVENTIONS (END-OF-PERIOD TIMELINE)</text>

  <!-- Timeline Axis -->
  <line x1="80" y1="200" x2="660" y2="200" stroke="var(--stroke,#64748b)" stroke-width="3"/>

  <!-- Time points t = 0 to 5 -->
  <!-- 0: 120, 1: 220, 2: 320, 3: 420, 4: 520, 5: 620 -->
  <!-- Tics -->
  <circle cx="120" cy="200" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="220" cy="200" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="320" cy="200" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="420" cy="200" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="520" cy="200" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="620" cy="200" r="4.5" fill="var(--stroke,#64748b)"/>

  <text x="120" y="222" font-size="13" font-weight="700" text-anchor="middle" fill="var(--text-primary,#0f172a)">0 (Now)</text>
  <text x="220" y="222" font-size="13" font-weight="600" text-anchor="middle" fill="var(--text-secondary,#475569)">1</text>
  <text x="320" y="222" font-size="13" font-weight="600" text-anchor="middle" fill="var(--text-secondary,#475569)">2</text>
  <text x="420" y="222" font-size="13" font-weight="600" text-anchor="middle" fill="var(--text-secondary,#475569)">3</text>
  <text x="520" y="222" font-size="13" font-weight="600" text-anchor="middle" fill="var(--text-secondary,#475569)">4</text>
  <text x="620" y="222" font-size="13" font-weight="700" text-anchor="middle" fill="var(--text-primary,#0f172a)">n = 5</text>

  <!-- Initial Capital Outflow at t = 0 (Down Arrow) -->
  <line x1="120" y1="200" x2="120" y2="330" stroke="#dc2626" stroke-width="3.5" marker-end="url(#cfd-down)"/>
  <text x="120" y="352" font-size="12" font-weight="700" text-anchor="middle" fill="#dc2626">-P (Initial Capital Outlay)</text>

  <!-- Annual Revenue Receipts at t = 1, 2, 3, 4, 5 (Up Arrows) -->
  <line x1="220" y1="200" x2="220" y2="100" stroke="#16a34a" stroke-width="2.5" marker-end="url(#cfd-up)"/>
  <line x1="320" y1="200" x2="320" y2="100" stroke="#16a34a" stroke-width="2.5" marker-end="url(#cfd-up)"/>
  <line x1="420" y1="200" x2="420" y2="100" stroke="#16a34a" stroke-width="2.5" marker-end="url(#cfd-up)"/>
  <line x1="520" y1="200" x2="520" y2="100" stroke="#16a34a" stroke-width="2.5" marker-end="url(#cfd-up)"/>
  <line x1="620" y1="200" x2="620" y2="70" stroke="#16a34a" stroke-width="3" marker-end="url(#cfd-up)"/>

  <text x="370" y="80" font-size="13" font-weight="700" text-anchor="middle" fill="#16a34a">+A (Annual Inflows / Net Revenues)</text>
  <text x="620" y="55" font-size="12" font-weight="700" text-anchor="middle" fill="#16a34a">+A + S (Salvage Value)</text>

  <!-- Annual Operating Expense Outflows (Down Arrows t=1..4) -->
  <line x1="220" y1="200" x2="220" y2="280" stroke="#ea580c" stroke-width="2" marker-end="url(#cfd-down)"/>
  <line x1="320" y1="200" x2="320" y2="280" stroke="#ea580c" stroke-width="2" marker-end="url(#cfd-down)"/>
  <line x1="420" y1="200" x2="420" y2="280" stroke="#ea580c" stroke-width="2" marker-end="url(#cfd-down)"/>
  <line x1="520" y1="200" x2="520" y2="280" stroke="#ea580c" stroke-width="2" marker-end="url(#cfd-down)"/>
  <text x="370" y="305" font-size="12" font-weight="600" text-anchor="middle" fill="#ea580c">-C (Annual Operating &amp; Maintenance Costs)</text>
</svg>'''

    # 6. Equal-Payment Series Diagram (Annuity vs Present/Future Worth)
    diagrams["equal_payment"] = '''<svg viewBox="0 0 740 330" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:var(--surface,#ffffff);border:1px solid var(--border,#cbd5e1);border-radius:12px;display:block;margin:14px auto;font-family:system-ui,-apple-system,sans-serif">
  <defs>
    <marker id="eq-up" viewBox="0 0 10 10" refX="5" refY="2" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 10 L 5 0 L 10 10 z" fill="#0d9488"/>
    </marker>
  </defs>

  <text x="370" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="var(--text-primary,#0f172a)">EQUAL-PAYMENT SERIES (ANNUITY A) &amp; EQUIVALENCE</text>

  <line x1="90" y1="180" x2="650" y2="180" stroke="var(--stroke,#64748b)" stroke-width="2.5"/>

  <!-- Ticks: 0, 1, 2, 3, ... n -->
  <circle cx="120" cy="180" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="210" cy="180" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="300" cy="180" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="390" cy="180" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="530" cy="180" r="4.5" fill="var(--stroke,#64748b)"/>
  <circle cx="620" cy="180" r="4.5" fill="var(--stroke,#64748b)"/>

  <text x="120" y="202" font-size="13" font-weight="700" text-anchor="middle" fill="var(--text-primary,#0f172a)">0</text>
  <text x="210" y="202" font-size="13" font-weight="600" text-anchor="middle" fill="var(--text-secondary,#475569)">1</text>
  <text x="300" y="202" font-size="13" font-weight="600" text-anchor="middle" fill="var(--text-secondary,#475569)">2</text>
  <text x="390" y="202" font-size="13" font-weight="600" text-anchor="middle" fill="var(--text-secondary,#475569)">3</text>
  <text x="460" y="175" font-size="15" font-weight="700" text-anchor="middle" fill="var(--text-secondary,#475569)">· · ·</text>
  <text x="530" y="202" font-size="13" font-weight="600" text-anchor="middle" fill="var(--text-secondary,#475569)">n-1</text>
  <text x="620" y="202" font-size="13" font-weight="700" text-anchor="middle" fill="var(--text-primary,#0f172a)">n</text>

  <!-- Uniform Payments A -->
  <line x1="210" y1="180" x2="210" y2="105" stroke="#0d9488" stroke-width="2.5" marker-end="url(#eq-up)"/>
  <line x1="300" y1="180" x2="300" y2="105" stroke="#0d9488" stroke-width="2.5" marker-end="url(#eq-up)"/>
  <line x1="390" y1="180" x2="390" y2="105" stroke="#0d9488" stroke-width="2.5" marker-end="url(#eq-up)"/>
  <line x1="530" y1="180" x2="530" y2="105" stroke="#0d9488" stroke-width="2.5" marker-end="url(#eq-up)"/>
  <line x1="620" y1="180" x2="620" y2="105" stroke="#0d9488" stroke-width="2.5" marker-end="url(#eq-up)"/>

  <text x="390" y="85" font-size="13" font-weight="700" text-anchor="middle" fill="#0d9488">Equal Periodic Payment = A</text>

  <!-- Left: Present Worth Equivalent P -->
  <rect x="50" y="235" width="220" height="70" rx="8" fill="#f1f5f9" stroke="#cbd5e1"/>
  <text x="160" y="258" font-size="12.5" font-weight="700" text-anchor="middle" fill="#2563eb">PRESENT WORTH EQUIVALENT</text>
  <text x="160" y="278" font-size="13" font-weight="700" text-anchor="middle" fill="var(--text-primary,#0f172a)">P = A(P/A, i, n)</text>
  <text x="160" y="295" font-size="11.5" text-anchor="middle" fill="var(--text-secondary,#475569)">Capital Recovery: A = P(A/P, i, n)</text>

  <!-- Right: Future Worth Equivalent F -->
  <rect x="470" y="235" width="220" height="70" rx="8" fill="#f1f5f9" stroke="#cbd5e1"/>
  <text x="580" y="258" font-size="12.5" font-weight="700" text-anchor="middle" fill="#16a34a">FUTURE WORTH EQUIVALENT</text>
  <text x="580" y="278" font-size="13" font-weight="700" text-anchor="middle" fill="var(--text-primary,#0f172a)">F = A(F/A, i, n)</text>
  <text x="580" y="295" font-size="11.5" text-anchor="middle" fill="var(--text-secondary,#475569)">Sinking Fund: A = F(A/F, i, n)</text>
</svg>'''

    # 7. LCM Study Period Comparison
    diagrams["lcm_comparison"] = '''<svg viewBox="0 0 740 320" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" style="background:var(--surface,#ffffff);border:1px solid var(--border,#cbd5e1);border-radius:12px;display:block;margin:14px auto;font-family:system-ui,-apple-system,sans-serif">
  <text x="370" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="var(--text-primary,#0f172a)">LEAST COMMON MULTIPLE (LCM) STUDY PERIOD FOR UNEQUAL LIVES</text>

  <!-- Machine X (Life = 3 years) over 6-year study period -->
  <text x="40" y="75" font-size="14" font-weight="700" fill="#2563eb">Machine X (Life = 3 Years):</text>
  <rect x="230" y="55" width="200" height="35" rx="6" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5"/>
  <text x="330" y="78" font-size="12" font-weight="700" text-anchor="middle" fill="#1e40af">Cycle 1 (Years 0 to 3)</text>

  <rect x="450" y="55" width="200" height="35" rx="6" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5"/>
  <text x="550" y="78" font-size="12" font-weight="700" text-anchor="middle" fill="#1e40af">Cycle 2 (Years 3 to 6)</text>
  <text x="660" y="78" font-size="12" font-weight="600" fill="#2563eb">2 Cycles</text>

  <!-- Machine Y (Life = 6 years) over 6-year study period -->
  <text x="40" y="150" font-size="14" font-weight="700" fill="#0d9488">Machine Y (Life = 6 Years):</text>
  <rect x="230" y="130" width="420" height="35" rx="6" fill="#ccfbf1" stroke="#14b8a6" stroke-width="1.5"/>
  <text x="440" y="153" font-size="12" font-weight="700" text-anchor="middle" fill="#0f766e">Cycle 1 (Single Asset Spans Entire 6 Years)</text>
  <text x="660" y="153" font-size="12" font-weight="600" fill="#0d9488">1 Cycle</text>

  <!-- Common Horizon Indicator -->
  <line x1="230" y1="190" x2="650" y2="190" stroke="#7c3aed" stroke-width="3"/>
  <line x1="230" y1="182" x2="230" y2="198" stroke="#7c3aed" stroke-width="3"/>
  <line x1="440" y1="184" x2="440" y2="196" stroke="#7c3aed" stroke-width="2" stroke-dasharray="3,2"/>
  <line x1="650" y1="182" x2="650" y2="198" stroke="#7c3aed" stroke-width="3"/>

  <text x="230" y="215" font-size="12.5" font-weight="700" text-anchor="middle" fill="#7c3aed">t = 0</text>
  <text x="440" y="215" font-size="12.5" font-weight="700" text-anchor="middle" fill="#7c3aed">t = 3 yrs (Reinvestment)</text>
  <text x="650" y="215" font-size="12.5" font-weight="700" text-anchor="middle" fill="#7c3aed">t = 6 yrs (Horizon)</text>

  <rect x="200" y="240" width="480" height="55" rx="10" fill="#f5f3ff" stroke="#c4b5fd"/>
  <text x="440" y="262" font-size="13" font-weight="700" text-anchor="middle" fill="#6d28d9">Common Analysis Study Period = LCM(3, 6) = 6 Years</text>
  <text x="440" y="282" font-size="12" text-anchor="middle" fill="var(--text-secondary,#475569)">Ensures equal service capacity comparison over identical operating timeline.</text>
</svg>'''

    return diagrams

if __name__ == "__main__":
    d = get_ee_exam_diagrams()
    print(f"Generated {len(d)} EE diagrams successfully.")
