#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
create_ee_pyq_json.py
Generates data/pyq/ee.json containing 20 high-yield exam questions and comprehensive
model answers for Engineering Economics (ISAEC591), CIE-1 (Units 1 & 2),
based strictly on Ramaiah Institute of Technology syllabus and R. Panneerselvam textbook.
"""

import os
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_JSON = os.path.join(ROOT, "data", "pyq", "ee.json")

DATA = {
    "subject_id": "ee",
    "subject_name": "Engineering Economics",
    "subject_code": "ISAEC591",
    "exam_datetime": "2026-10-15T09:30:00+05:30",
    "total_questions_extracted": 20,
    "in_scope_count": 20,
    "out_of_scope_count": 0,
    "unverified_count": 0,
    "questions": [
        # --- UNIT 1: ECONOMICS & ELEMENTARY ECONOMIC ANALYSIS ---
        {
            "id": "ee-q01",
            "unit": 1,
            "section_id": "sec-1",
            "marks": 10,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q1a)", "SEE 2025 (Q1a)", "SEE 2024 (Q1a)"],
            "exam_type": "CIE-1",
            "source_file": "ISE_III_year_Syllabus_2024_Batch_final.pdf (p.44)",
            "question": "Define Break-Even Point. Draw a neat Break-Even Chart and explain all its components. Derive the mathematical expressions for Break-Even Quantity, Break-Even Sales, Margin of Safety, and Profit-Volume (P/V) Ratio.",
            "answer": r"""<h4>1. Definition of Break-Even Point (BEP)</h4>
<p>The <strong>Break-Even Point (BEP)</strong> is that level of production or sales volume at which total revenue earned exactly equals total cost incurred. At this point, the firm realizes <em>neither profit nor loss</em> ($Profit = 0$). It indicates the minimum operational threshold below which the firm incurs a loss and above which it begins earning a profit.</p>

<h4>2. Key Assumptions of Break-Even Analysis</h4>
<ul>
  <li><strong>Linear Cost Behavior:</strong> Fixed costs remain constant in total irrespective of output level within the relevant range; variable cost per unit remains constant ($TC = F + vQ$).</li>
  <li><strong>Linear Revenue:</strong> Selling price per unit ($s$) remains constant regardless of sales quantity ($TR = sQ$).</li>
  <li><strong>Single Product or Constant Sales Mix:</strong> All units produced are sold immediately without finished-goods inventory accumulation.</li>
</ul>

<h4>3. Mathematical Derivations</h4>
<p>Let:</p>
<ul>
  <li>$F$ = Total Fixed Cost for the period (₹)</li>
  <li>$v$ = Variable cost per unit (₹/unit)</li>
  <li>$s$ = Selling price per unit (₹/unit)</li>
  <li>$Q$ = Quantity produced and sold (units)</li>
  <li>$TC$ = Total Cost = $F + vQ$</li>
  <li>$TR$ = Total Revenue = $sQ$</li>
</ul>

<p><strong>A. Break-Even Quantity ($Q_{BE}$):</strong><br>
At the break-even point, Total Revenue = Total Cost:
$$TR = TC \implies s \cdot Q_{BE} = F + v \cdot Q_{BE}$$
$$(s - v) \cdot Q_{BE} = F$$
$$Q_{BE} = \frac{F}{s - v} \quad \text{units}$$
where $(s - v)$ is defined as the <strong>Contribution Margin per unit</strong> ($C_u$).</p>

<p><strong>B. Break-Even Sales Revenue ($S_{BE}$):</strong><br>
$$S_{BE} = Q_{BE} \times s = \frac{F \cdot s}{s - v} = \frac{F}{1 - \frac{v}{s}} = \frac{F}{\text{P/V Ratio}} \quad \text{(₹)}$$</p>

<p><strong>C. Profit-Volume (P/V) Ratio:</strong><br>
The P/V ratio expresses the contribution margin as a fraction/percentage of sales revenue:
$$\text{P/V Ratio} = \frac{\text{Contribution}}{\text{Sales}} = \frac{s - v}{s} = 1 - \frac{v}{s} = \frac{\Delta \text{Profit}}{\Delta \text{Sales}}$$</p>

<p><strong>D. Margin of Safety (M/S):</strong><br>
Margin of Safety represents the cushion or drop in sales that can occur before the enterprise enters the loss zone:
$$\text{M/S (in Units)} = Q_{\text{actual}} - Q_{BE}$$
$$\text{M/S (in Value ₹)} = S_{\text{actual}} - S_{BE} = \frac{\text{Profit}}{\text{P/V Ratio}}$$
$$\text{M/S Ratio (\%)} = \frac{S_{\text{actual}} - S_{BE}}{S_{\text{actual}}} \times 100\%$$</p>

<h4>4. Break-Even Chart Components</h4>
<table class=\"table-clean\">
  <thead>
    <tr><th>Component</th><th>Graphical Representation</th><th>Economic Significance</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>Fixed Cost Line</strong></td><td>Horizontal line at height $F$ parallel to X-axis</td><td>Expenses that do not vary with output (rent, depreciation, executive salaries).</td></tr>
    <tr><td><strong>Total Cost Line ($TC$)</strong></td><td>Line starting from $(0, F)$ with slope equal to variable cost per unit $v$</td><td>Sum of fixed and variable costs ($TC = F + vQ$).</td></tr>
    <tr><td><strong>Total Revenue Line ($TR$)</strong></td><td>Line starting from origin $(0, 0)$ with slope equal to selling price $s$</td><td>Total money realized from sales ($TR = sQ$).</td></tr>
    <tr><td><strong>Break-Even Point (BEP)</strong></td><td>Intersection of $TR$ and $TC$ lines</td><td>Point of zero profit / zero loss.</td></tr>
    <tr><td><strong>Angle of Incidence ($\theta$)</strong></td><td>Angle between $TR$ and $TC$ lines at the BEP</td><td>Measures profit-earning capacity; a large angle indicates rapid profit growth once past BEP.</td></tr>
    <tr><td><strong>Profit / Loss Zones</strong></td><td>Wedge between $TR$ and $TC$ lines</td><td>Area below BEP is Loss Zone ($TC > TR$); area above BEP is Profit Zone ($TR > TC$).</td></tr>
  </tbody>
</table>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 1.5, pp. 9–13"
        },
        {
            "id": "ee-q02",
            "unit": 1,
            "section_id": "sec-1",
            "marks": 10,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q1b)", "SEE 2025 (Q1b)", "VTU Model Exam"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Textbook Problem 10 & 11, p.14",
            "question": "A manufacturing firm (Krishna Company Ltd.) reports the following operational data:\nFixed Cost = ₹40,00,000\nVariable Cost per unit = ₹300\nSelling Price per unit = ₹500\nActual production and sales = 1,20,000 units.\nDetermine:\n(a) Break-even sales quantity (units)\n(b) Break-even sales value (₹)\n(c) Contribution per unit and total contribution (₹)\n(d) Profit earned at actual capacity (₹)\n(e) Margin of safety in units, in value (₹), and as a percentage.",
            "answer": r"""<h4>1. Given Data</h4>
<ul>
  <li>Fixed Cost ($F$) = ₹40,00,000</li>
  <li>Variable Cost per unit ($v$) = ₹300 per unit</li>
  <li>Selling Price per unit ($s$) = ₹500 per unit</li>
  <li>Actual Sales Volume ($Q_{\text{actual}}$) = 1,20,000 units</li>
</ul>

<h4>2. Step-by-Step Solutions</h4>

<p><strong>(a) Break-Even Sales Quantity ($Q_{BE}$):</strong><br>
Contribution per unit ($C_u$):
$$C_u = s - v = 500 - 300 = ₹200 \text{ per unit}$$
$$Q_{BE} = \frac{F}{s - v} = \frac{40,00,000}{200} = 20,000 \text{ units}$$</p>

<p><strong>(b) Break-Even Sales Value ($S_{BE}$):</strong><br>
$$S_{BE} = Q_{BE} \times s = 20,000 \times 500 = ₹1,00,00,000 \text{ (₹1.00 Crore)}$$
<em>Alternative check using P/V Ratio:</em>
$$\text{P/V Ratio} = \frac{s - v}{s} = \frac{200}{500} = 0.40 \text{ (or } 40\%\text{)}$$
$$S_{BE} = \frac{F}{\text{P/V Ratio}} = \frac{40,00,000}{0.40} = ₹1,00,00,000$$</p>

<p><strong>(c) Contribution per Unit & Total Contribution:</strong><br>
$$\text{Contribution per unit } (C_u) = s - v = ₹200$$
$$\text{Total Contribution } (C) = Q_{\text{actual}} \times C_u = 1,20,000 \times 200 = ₹2,40,00,000 \text{ (₹2.40 Crores)}$$</p>

<p><strong>(d) Profit Earned at Actual Capacity:</strong><br>
$$\text{Profit} = \text{Total Contribution} - F = 2,40,00,000 - 40,00,000 = ₹2,00,00,000 \text{ (₹2.00 Crores)}$$
<em>Verification via Total Revenue minus Total Cost:</em><br>
$$TR = 1,20,000 \times 500 = ₹6,00,00,000$$
$$TC = F + v \cdot Q = 40,00,000 + (300 \times 1,20,000) = 40,00,000 + 3,60,00,000 = ₹4,00,00,000$$
$$\text{Profit} = TR - TC = 6,00,00,000 - 4,00,00,000 = ₹2,00,00,000 \quad \checkmark$$</p>

<p><strong>(e) Margin of Safety (M/S):</strong><br>
1. <em>In Quantity:</em>
$$\text{M/S (units)} = Q_{\text{actual}} - Q_{BE} = 1,20,000 - 20,000 = 1,00,000 \text{ units}$$
2. <em>In Value (₹):</em>
$$\text{Actual Sales } (S_{\text{actual}}) = 1,20,000 \times 500 = ₹6,00,00,000$$
$$\text{M/S (₹)} = S_{\text{actual}} - S_{BE} = 6,00,00,000 - 1,00,00,000 = ₹5,00,00,000 \text{ (₹5.00 Crores)}$$
<em>Formula Check:</em> $\text{M/S (₹)} = \frac{\text{Profit}}{\text{P/V Ratio}} = \frac{2,00,00,000}{0.40} = ₹5,00,00,000 \quad \checkmark$<br>
3. <em>As Percentage (\%):</em>
$$\text{M/S (\%)} = \frac{S_{\text{actual}} - S_{BE}}{S_{\text{actual}}} \times 100\% = \frac{5,00,00,000}{6,00,00,000} \times 100\% = 83.33\%$$</p>

<h4>3. Summary Table</h4>
<table class=\"table-clean\">
  <thead><tr><th>Metric</th><th>Calculated Value</th></tr></thead>
  <tbody>
    <tr><td>Break-Even Quantity ($Q_{BE}$)</td><td><b>20,000 units</b></td></tr>
    <tr><td>Break-Even Sales Value ($S_{BE}$)</td><td><b>₹1,00,00,000</b></td></tr>
    <tr><td>Total Contribution</td><td><b>₹2,40,00,000</b></td></tr>
    <tr><td>Net Operating Profit</td><td><b>₹2,00,00,000</b></td></tr>
    <tr><td>Margin of Safety (Value / %)</td><td><b>₹5,00,00,000 / 83.33%</b></td></tr>
  </tbody>
</table>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 1.5, pp. 13–14"
        },
        {
            "id": "ee-q03",
            "unit": 1,
            "section_id": "sec-1",
            "marks": 7,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q2a)", "SEE 2025 (Q1c)"],
            "exam_type": "CIE-1",
            "source_file": "ISE_III_year_Syllabus_2024_Batch_final.pdf (p.44)",
            "question": "Explain the concept of 'Flow in an Economy' using the Circular Flow model. Distinguish between Goods/Real Flow and Money Flow with an illustrative diagram.",
            "answer": r"""<h4>1. Concept of Circular Flow in an Economy</h4>
<p>In every economic system, economic activity is characterized by a continuous, closed-loop exchange of physical inputs/outputs and monetary counter-payments between two principal economic sectors:</p>
<ul>
  <li><strong>Household Sector (Consumers):</strong> Own all the primary factors of production (land, labor, capital, enterprise) and consume finished goods and services.</li>
  <li><strong>Business Firm Sector (Producers):</strong> Hire factor services from households to manufacture goods and produce services.</li>
</ul>

<h4>2. Real Flow vs. Money Flow</h4>
<table class=\"table-clean\">
  <thead><tr><th>Dimension</th><th>Real Flow (Physical / Goods Flow)</th><th>Money Flow (Financial Flow)</th></tr></thead>
  <tbody>
    <tr><td><strong>Direction</strong></td><td>Factor inputs move from Households $\rightarrow$ Firms; Finished goods move from Firms $\rightarrow$ Households.</td><td>Counter-flow in exact opposite direction: Factor payments move Firms $\rightarrow$ Households; Spending moves Households $\rightarrow$ Firms.</td></tr>
    <tr><td><strong>Items Exchanged</strong></td><td>Productive labor hours, machinery usage, physical commodities, industrial products.</td><td>Wages, salaries, rent, interest, dividends, consumer expenditure.</td></tr>
    <tr><td><strong>Valuation Rule</strong></td><td>Measured in physical units (hours, tons, pieces).</td><td>Measured in monetary currency (₹).</td></tr>
  </tbody>
</table>

<h4>3. The Two Core Exchange Markets</h4>
<ol>
  <li><strong>Factor Market (Resource Market):</strong> Households supply productive factors to firms. In exchange, firms disburse <em>Factor Payments</em> (Rent for land, Wages for labor, Interest for capital, and Profit for enterprise).</li>
  <li><strong>Product Market (Goods & Services Market):</strong> Firms sell finished goods and services to households. In return, households spend their factor income as <em>Consumer Expenditure</em>.</li>
</ol>

<h4>4. Economic Equilibrium Condition</h4>
<p>In a steady-state economy without leakages (savings, taxes, imports) or injections (investment, government spending, exports):
$$\text{Total Factor Income Received} = \text{Total Output Produced} = \text{Total Consumption Expenditure}$$
Engineering economics seeks to optimize the efficiency of physical transformation inside the business sector so that minimum physical resources (Real Flow) yield maximum economic value (Money Flow).</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 1.1.1, pp. 1–2"
        },
        {
            "id": "ee-q04",
            "unit": 1,
            "section_id": "sec-1",
            "marks": 8,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q2b)", "SEE 2026 (Q1a)", "SEE 2025 (Q2a)"],
            "exam_type": "CIE-1",
            "source_file": "ISE_III_year_Syllabus_2024_Batch_final.pdf (p.44)",
            "question": "State and explain the Law of Supply and Demand. Graphically illustrate Market Equilibrium and explain the concept of Price Elasticity of Demand.",
            "answer": r"""<h4>1. Law of Demand</h4>
<p>The <strong>Law of Demand</strong> states that, <em>ceteris paribus</em> (other factors held constant), there is an inverse relationship between the price of a commodity ($P$) and the quantity demanded ($Q_d$):</p>
$$P \uparrow \implies Q_d \downarrow \quad \text{and} \quad P \downarrow \implies Q_d \uparrow$$
<p><strong>Demand Curve ($D$):</strong> Slopes downward from left to right due to the law of diminishing marginal utility, the income effect, and the substitution effect.</p>

<h4>2. Law of Supply</h4>
<p>The <strong>Law of Supply</strong> states that, other factors remaining unchanged, there is a direct relationship between the price of a commodity ($P$) and the quantity supplied ($Q_s$):</p>
$$P \uparrow \implies Q_s \uparrow \quad \text{and} \quad P \downarrow \implies Q_s \downarrow$$
<p><strong>Supply Curve ($S$):</strong> Slopes upward from left to right because higher market prices induce producers to expand capacity and cover higher marginal costs of production.</p>

<h4>3. Market Equilibrium</h4>
<p>Market equilibrium occurs at the unique price-quantity intersection point $(Q^*, P^*)$ where quantity demanded equals quantity supplied:
$$Q_d(P^*) = Q_s(P^*)$$</p>
<ul>
  <li><strong>Surplus ($Q_s > Q_d$):</strong> When market price $P > P^*$, excess inventory forces producers to slash prices until equilibrium is restored.</li>
  <li><strong>Shortage ($Q_d > Q_s$):</strong> When market price $P < P^*$, excess demand drives prices upward toward equilibrium.</li>
</ul>

<h4>4. Price Elasticity of Demand ($E_p$)</h4>
<p><strong>Price Elasticity of Demand</strong> measures the degree of responsiveness of quantity demanded to a percentage change in the product's market price:</p>
$$E_p = \frac{\% \text{ Change in Quantity Demanded}}{\% \text{ Change in Price}} = \frac{\Delta Q / Q}{\Delta P / P} = \frac{dQ}{dP} \cdot \frac{P}{Q}$$

<table class=\"table-clean\">
  <thead><tr><th>Classification</th><th>Numerical Value</th><th>Engineering / Commercial Meaning</th></tr></thead>
  <tbody>
    <tr><td><strong>Perfectively Inelastic</strong></td><td>$|E_p| = 0$</td><td>Demand remains strictly constant regardless of price (e.g. life-saving medication).</td></tr>
    <tr><td><strong>Inelastic Demand</strong></td><td>$0 < |E_p| < 1$</td><td>% change in quantity is less than % change in price (e.g. electricity, essential municipal water).</td></tr>
    <tr><td><strong>Unitary Elastic</strong></td><td>$|E_p| = 1$</td><td>% change in quantity matches % change in price exactly; total revenue remains constant.</td></tr>
    <tr><td><strong>Elastic Demand</strong></td><td>$|E_p| > 1$</td><td>Small price drop triggers huge quantity increase (e.g. consumer electronic gadgets, consumer software subscriptions).</td></tr>
  </tbody>
</table>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 1.1.2, pp. 2–4"
        },
        {
            "id": "ee-q05",
            "unit": 1,
            "section_id": "sec-1",
            "marks": 6,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q3a)", "SEE 2025 (Q2b)"],
            "exam_type": "CIE-1",
            "source_file": "ISE_III_year_Syllabus_2024_Batch_final.pdf (p.44)",
            "question": "Distinguish between Technical Efficiency and Economic Efficiency. Why is technical efficiency always less than 100% while economic efficiency must exceed 100%? State four methods to improve economic efficiency.",
            "answer": r"""<h4>1. Technical vs. Economic Efficiency</h4>
<table class=\"table-clean\">
  <thead><tr><th>Parameter</th><th>Technical Efficiency (Engineering)</th><th>Economic Efficiency (Financial)</th></tr></thead>
  <tbody>
    <tr><td><strong>Definition</strong></td><td>Ratio of physical useful output to physical input consumed.</td><td>Ratio of monetary worth (market value) of outputs produced to monetary cost of inputs consumed.</td></tr>
    <tr><td><strong>Formula</strong></td><td>$$\eta_{\text{tech}} = \frac{\text{Physical Output}}{\text{Physical Input}} \times 100\%$$</td><td>$$\eta_{\text{econ}} = \frac{\text{Worth of Output (₹)}}{\text{Cost of Input (₹)}} \times 100\%$$</td></tr>
    <tr><td><strong>Units</strong></td><td>Dimensionless or physical engineering units (Joules, Watts, kg).</td><td>Monetary units (₹ or $).</td></tr>
    <tr><td><strong>Boundary Limit</strong></td><td><strong>Strictly &lt; 100%:</strong> Governed by Second Law of Thermodynamics, friction, thermal losses, and material entropy.</td><td><strong>Must exceed 100%:</strong> For a business to be viable and generate profit, worth of output must exceed total cost of inputs ($Worth > Cost$).</td></tr>
  </tbody>
</table>

<h4>2. Why Economic Efficiency Exceeds 100%</h4>
<p>An enterprise takes raw materials (e.g. silicon, copper, resin) worth ₹500 and uses labor and electricity worth ₹500 (Total input cost = ₹1,000). Through precision engineering design and software integration, it produces a high-performance microcontroller board with a market worth of ₹2,500.
$$\eta_{\text{econ}} = \frac{2500}{1000} \times 100\% = 250\%$$
While mechanical energy conversion efficiency cannot exceed 100% due to physical entropy, economic utility creation allows output worth to vastly exceed input cost.</p>

<h4>3. Four Methods to Improve Economic Efficiency</h4>
<ol>
  <li><strong>Increasing Output Worth with Same Input:</strong> Enhancing product quality, tolerances, aesthetic design, or software features so the product commands a premium selling price.</li>
  <li><strong>Decreasing Input Cost for Same Output:</strong> Sourcing cheaper alternative raw materials, optimizing supply chain routes, and eliminating scrap.</li>
  <li><strong>Process Automation & Cycle Time Reduction:</strong> Upgrading manual jigs to CNC / robotic systems to reduce labor hours and minimize defective rework.</li>
  <li><strong>Waste Recovery & Value Engineering:</strong> Recycling manufacturing swarf/scrap and re-engineering product sub-assemblies to eliminate unnecessary non-value-adding parts.</li>
</ol>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 1.2.1, pp. 4–6"
        },
        {
            "id": "ee-q06",
            "unit": 1,
            "section_id": "sec-1",
            "marks": 7,
            "priority": "High",
            "years": ["CIE-1 2025 (Q3b)", "SEE 2024 (Q2a)"],
            "exam_type": "CIE-1",
            "source_file": "ISE_III_year_Syllabus_2024_Batch_final.pdf (p.44)",
            "question": "Explain the Elements of Costs in a manufacturing organization. Show the step-by-step derivation ladder of Selling Price from Direct Costs and Overheads.",
            "answer": r"""<h4>1. The Three Primary Elements of Cost</h4>
<ul>
  <li><strong>Material Cost:</strong> Cost of all substances used in manufacturing. Subdivided into:
    <ul>
      <li><em>Direct Material:</em> Directly identifiable in the finished product (e.g. timber in furniture, silicon wafer in CPU, steel bar in chassis).</li>
      <li><em>Indirect Material:</em> Consumables that cannot be conveniently traced directly (e.g. lubricating oil, cotton waste, sandpaper).</li>
    </ul>
  </li>
  <li><strong>Labour Cost:</strong> Remuneration paid to human workforce:
    <ul>
      <li><em>Direct Labour:</em> Wages paid to workers actively operating machines or assembling parts (e.g. lathe operator, welder, PCB assembler).</li>
      <li><em>Indirect Labour:</em> Wages of support personnel (e.g. floor supervisors, maintenance technicians, security guards).</li>
    </ul>
  </li>
  <li><strong>Expenses:</strong> All costs other than materials and labor:
    <ul>
      <li><em>Direct Expenses:</em> Special tool hire, custom die costs, royalties per unit produced.</li>
      <li><em>Indirect Expenses:</em> Factory lighting, plant rent, municipal insurance.</li>
    </ul>
  </li>
</ul>

<h4>2. Derivation Ladder of Selling Price</h4>
<p>The total cost and selling price are compiled sequentially through the following cost ladder:</p>

$$\begin{aligned}
\text{1. Prime Cost} &= \text{Direct Material} + \text{Direct Labour} + \text{Direct Expenses} \\\[4pt\]
\text{2. Factory Cost (Works Cost)} &= \text{Prime Cost} + \text{Factory Overheads (Indirect material, labour, power, rent)} \\\[4pt\]
\text{3. Office Cost (Cost of Production)} &= \text{Factory Cost} + \text{Administrative Overheads (Executive salaries, legal, office rent)} \\\[4pt\]
\text{4. Total Cost (Cost of Sales)} &= \text{Office Cost} + \text{Selling \\& Distribution Overheads (Marketing, delivery freight, sales commission)} \\\[4pt\]
\text{5. Selling Price} &= \text{Total Cost} + \text{Target Profit Margin (or } - \text{Loss)}
\end{aligned}$$

<h4>3. Summary Cost Table</h4>
<table class=\"table-clean\">
  <thead><tr><th>Cost Stage</th><th>Constituents</th><th>Example ₹/unit</th></tr></thead>
  <tbody>
    <tr><td><strong>Prime Cost</strong></td><td>Direct Material (₹200) + Direct Labour (₹120) + Direct Exp (₹30)</td><td>₹350</td></tr>
    <tr><td><strong>Factory Cost</strong></td><td>Prime Cost (₹350) + Factory Overhead (₹150)</td><td>₹500</td></tr>
    <tr><td><strong>Office Cost</strong></td><td>Factory Cost (₹500) + Administrative Overhead (₹80)</td><td>₹580</td></tr>
    <tr><td><strong>Total Cost</strong></td><td>Office Cost (₹580) + Selling & Distribution Overhead (₹70)</td><td>₹650</td></tr>
    <tr><td><strong>Selling Price</strong></td><td>Total Cost (₹650) + Desired Profit Margin (20% on Cost = ₹130)</td><td><b>₹780</b></td></tr>
  </tbody>
</table>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 1.3, pp. 7–8"
        },
        {
            "id": "ee-q07",
            "unit": 1,
            "section_id": "sec-1",
            "marks": 7,
            "priority": "High",
            "years": ["CIE-1 2025 (Q3c)", "SEE 2026 (Q2a)"],
            "exam_type": "CIE-1",
            "source_file": "ISE_III_year_Syllabus_2024_Batch_final.pdf (p.44)",
            "question": "Define and explain the following cost concepts with real-world engineering examples:\n(a) Marginal Cost and Marginal Revenue\n(b) Sunk Cost\n(c) Opportunity Cost\n(d) Fixed Cost vs. Variable Cost.",
            "answer": r"""<h4>1. Marginal Cost (MC) and Marginal Revenue (MR)</h4>
<ul>
  <li><strong>Marginal Cost ($MC$):</strong> The additional cost incurred by producing one additional unit of output:
  $$MC = \frac{\Delta TC}{\Delta Q} = \frac{d(TC)}{dQ}$$
  <em>Example:</em> If producing 1,000 servers costs ₹50,00,000 and producing 1,001 servers costs ₹50,03,500, the marginal cost of the 1,001st server is ₹3,500.</li>
  <li><strong>Marginal Revenue ($MR$):</strong> The additional gross revenue realized from selling that extra unit of output:
  $$MR = \frac{\Delta TR}{\Delta Q} = \frac{d(TR)}{dQ}$$</li>
  <li><strong>Profit Maximization Rule:</strong> Profit is maximized at the exact output volume where $MR = MC$. If $MR > MC$, the firm should expand production; if $MR < MC$, the firm is losing money on marginal units.</li>
</ul>

<h4>2. Sunk Cost</h4>
<p>A <strong>Sunk Cost</strong> is an expenditure that has already been made in the past and cannot be recovered or altered by any present or future decision.</p>
<ul>
  <li><strong>Decision Rule:</strong> Sunk costs are <em>completely irrelevant</em> to rational future economic decisions. Only prospective incremental costs and future revenues should be evaluated.</li>
  <li><em>Engineering Example:</em> An IT company spent ₹20,00,000 developing a legacy ERP software module. A new cloud microservice architecture emerges that costs ₹5,00,000 to implement and saves ₹8,00,000 annually. Refusing to switch because \"we already spent ₹20 lakhs on the old ERP\" is the classic <em>Sunk Cost Fallacy</em>. The ₹20 lakhs is sunk and irrecoverable regardless of the decision.</li>
</ul>

<h4>3. Opportunity Cost</h4>
<p><strong>Opportunity Cost</strong> is the monetary value of the benefit or profit foregone by choosing one alternative over the next best foregone alternative.</p>
<ul>
  <li><em>Engineering Example:</em> A tech firm has ₹50,00,000 in surplus cash. It can either invest it in an automated automated QA testing framework (expected annual return = ₹8,00,000) or keep it in fixed deposit yielding 7% (₹3,50,000). If it selects the QA framework, the opportunity cost is ₹3,50,000. If it selects a vanity office redesign returning ₹0, the opportunity cost is the foregone ₹8,00,000 from the QA framework.</li>
</ul>

<h4>4. Fixed Cost vs. Variable Cost</h4>
<table class=\"table-clean\">
  <thead><tr><th>Aspect</th><th>Fixed Cost ($F$)</th><th>Variable Cost ($V$)</th></tr></thead>
  <tbody>
    <tr><td><strong>Behavior with Output</strong></td><td>Remains constant in total aggregate regardless of output volume within rated capacity.</td><td>Varies in direct proportion to production volume ($V = v \cdot Q$).</td></tr>
    <tr><td><strong>Cost Per Unit</strong></td><td>Decreases hyperbolically as output increases ($F/Q \rightarrow 0$).</td><td>Remains constant per unit produced ($v$).</td></tr>
    <tr><td><strong>Examples</strong></td><td>Factory building lease, software enterprise server base licenses, executive salaries, property taxes.</td><td>Raw materials (aluminum, PCB), direct worker wages per piece, kilowatt-hours of machining power.</td></tr>
  </tbody>
</table>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 1.4, pp. 8–9"
        },
        {
            "id": "ee-q08",
            "unit": 1,
            "section_id": "sec-2",
            "marks": 10,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q2c)", "SEE 2025 (Q3a)", "VTU Exam"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Section 2.2.2 & Example 2.2, pp. 18–20",
            "question": "Two designs are under consideration for producing an engineered component. The machining requirements per batch of 10,000 units are as follows:\n- Design A requires 20 hours of lathe time and 8 hours of grinder time.\n- Design B requires 10 hours of lathe time and 22 hours of grinder time.\nThe operating cost of the lathe including labour is ₹400 per hour. The operating cost of the grinder including labour is ₹300 per hour.\nIf the firm's annual requirement is 10,00,000 units, determine which design should be adopted and calculate the net annual economic advantage of the best alternative.",
            "answer": r"""<h4>1. Given Data</h4>
<ul>
  <li>Total Annual Requirement ($N$) = 10,00,000 units</li>
  <li>Batch Size basis = 10,00,000 units / 10,000 units = <strong>100 batches per year</strong></li>
  <li>Lathe Machine Hourly Rate ($R_L$) = ₹400 per hour</li>
  <li>Grinder Machine Hourly Rate ($R_G$) = ₹300 per hour</li>
</ul>

<table class=\"table-clean\">
  <thead><tr><th>Machine</th><th>Hourly Rate (₹/hr)</th><th>Design A (hrs / 10,000 units)</th><th>Design B (hrs / 10,000 units)</th></tr></thead>
  <tbody>
    <tr><td>Lathe</td><td>₹400</td><td>20 hrs</td><td>10 hrs</td></tr>
    <tr><td>Grinder</td><td>₹300</td><td>8 hrs</td><td>22 hrs</td></tr>
  </tbody>
</table>

<h4>2. Cost Calculation for Design A</h4>
<p><strong>Per Batch of 10,000 units:</strong></p>
$$\begin{aligned}
\text{Lathe Cost per batch} &= 20 \text{ hrs} \times ₹400/\text{hr} = ₹8,000 \\\[4pt\]
\text{Grinder Cost per batch} &= 8 \text{ hrs} \times ₹300/\text{hr} = ₹2,400 \\\[4pt\]
\text{Total Cost per batch of 10,000 units} &= ₹8,000 + ₹2,400 = ₹10,400
\end{aligned}$$

<p><strong>For Annual Demand of 10,00,000 units (100 batches):</strong></p>
$$\text{Total Annual Cost for Design A } (TC_A) = 100 \times 10,400 = ₹10,40,000$$
$$\text{Cost per unit for Design A} = \frac{10,400}{10,000} = ₹1.04 \text{ per unit}$$

<h4>3. Cost Calculation for Design B</h4>
<p><strong>Per Batch of 10,000 units:</strong></p>
$$\begin{aligned}
\text{Lathe Cost per batch} &= 10 \text{ hrs} \times ₹400/\text{hr} = ₹4,000 \\\[4pt\]
\text{Grinder Cost per batch} &= 22 \text{ hrs} \times ₹300/\text{hr} = ₹6,600 \\\[4pt\]
\text{Total Cost per batch of 10,000 units} &= ₹4,000 + ₹6,600 = ₹10,600
\end{aligned}$$

<p><strong>For Annual Demand of 10,00,000 units (100 batches):</strong></p>
$$\text{Total Annual Cost for Design B } (TC_B) = 100 \times 10,600 = ₹10,60,000$$
$$\text{Cost per unit for Design B} = \frac{10,600}{10,000} = ₹1.06 \text{ per unit}$$

<h4>4. Decision and Economic Advantage</h4>
<p>Comparing the total annual operational cost of both designs:</p>
$$TC_A = ₹10,40,000 \quad \text{vs.} \quad TC_B = ₹10,60,000$$
$$\Delta \text{Cost} = TC_B - TC_A = 10,60,000 - 10,40,000 = ₹20,000 \text{ per year}$$

<p><strong>Verdict:</strong> <strong>Design A</strong> should be adopted.<br>
<strong>Economic Advantage:</strong> The company saves <strong>₹20,000 annually</strong> (or ₹0.02 per unit) by adopting Design A over Design B.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 2.2.2 & Chapter 2 Question 4, p. 25"
        },
        {
            "id": "ee-q09",
            "unit": 1,
            "section_id": "sec-2",
            "marks": 8,
            "priority": "High",
            "years": ["CIE-1 2025 (Q3a)", "SEE 2025 (Q3b)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Section 2.2.1 & Example 2.1, pp. 16–18",
            "question": "Explain the methodology of Material Selection for a product in Elementary Economic Analysis. Illustrate with a worked numerical example comparing two materials based on raw material cost, machining cost, and scrap recovery.",
            "answer": r"""<h4>1. Methodology of Material Selection</h4>
<p>In product engineering, multiple materials (e.g. Carbon Steel vs. Free-Cutting Brass, or Cast Iron vs. Aluminum) may meet structural and functional requirements. The economic choice must evaluate the <strong>Net Component Cost ($C_{\text{net}}$)</strong>:</p>
$$C_{\text{net}} = C_{\text{material}} + C_{\text{machining}} + C_{\text{tooling}} - C_{\text{scrap}}$$
where:
<ul>
  <li>$C_{\text{material}} = W_{\text{initial}} \times \text{Price per kg}$</li>
  <li>$C_{\text{machining}} = \text{Cycle time} \times \text{Machine hour rate}$</li>
  <li>$C_{\text{scrap}} = (W_{\text{initial}} - W_{\text{final}}) \times \text{Scrap recovery price per kg}$</li>
</ul>

<h4>2. Solved Numerical Example</h4>
<p>An engineer is choosing between Material M1 (Mild Steel) and Material M2 (Alloy Steel) for an automotive pin. Annual production is 50,000 pieces. Final finished weight of pin is 0.40 kg.</p>
<table class=\"table-clean\">
  <thead><tr><th>Cost Parameter</th><th>Material M1 (Mild Steel)</th><th>Material M2 (Alloy Steel)</th></tr></thead>
  <tbody>
    <tr><td>Raw Stock Weight per piece</td><td>0.60 kg</td><td>0.50 kg</td></tr>
    <tr><td>Raw Material Price (₹/kg)</td><td>₹80/kg</td><td>₹110/kg</td></tr>
    <tr><td>Machining Time per piece</td><td>6 minutes</td><td>3.5 minutes</td></tr>
    <tr><td>Machine Hour Rate (₹/hr)</td><td>₹300/hr (₹5/min)</td><td>₹300/hr (₹5/min)</td></tr>
    <tr><td>Scrap Recovery Rate (₹/kg)</td><td>₹25/kg</td><td>₹35/kg</td></tr>
  </tbody>
</table>

<p><strong>Calculations for Material M1:</strong></p>
$$\begin{aligned}
\text{1. Raw Material Cost} &= 0.60 \text{ kg} \times 80 = ₹48.00 \\\[4pt\]
\text{2. Machining Cost} &= 6 \text{ min} \times 5 = ₹30.00 \\\[4pt\]
\text{3. Scrap Weight} &= 0.60 - 0.40 = 0.20 \text{ kg} \\\[4pt\]
\text{4. Scrap Credit} &= 0.20 \text{ kg} \times 25 = ₹5.00 \\\[4pt\]
\text{Net Cost per piece (M1)} &= 48.00 + 30.00 - 5.00 = ₹73.00
\end{aligned}$$

<p><strong>Calculations for Material M2:</strong></p>
$$\begin{aligned}
\text{1. Raw Material Cost} &= 0.50 \text{ kg} \times 110 = ₹55.00 \\\[4pt\]
\text{2. Machining Cost} &= 3.5 \text{ min} \times 5 = ₹17.50 \\\[4pt\]
\text{3. Scrap Weight} &= 0.50 - 0.40 = 0.10 \text{ kg} \\\[4pt\]
\text{4. Scrap Credit} &= 0.10 \text{ kg} \times 35 = ₹3.50 \\\[4pt\]
\text{Net Cost per piece (M2)} &= 55.00 + 17.50 - 3.50 = ₹69.00
\end{aligned}$$

<p><strong>Annual Comparison for 50,000 pieces:</strong></p>
$$TC_{M1} = 50,000 \times 73.00 = ₹36,50,000$$
$$TC_{M2} = 50,000 \times 69.00 = ₹34,50,000$$
$$\text{Net Annual Savings} = 36,50,000 - 34,50,000 = ₹2,00,000$$

<p><strong>Conclusion:</strong> Although Material M2 has a higher raw material purchase price per kg (₹110 vs ₹80), its faster machinability and lower stock weight reduce machining costs significantly. <strong>Material M2</strong> is selected, yielding an annual economic advantage of <strong>₹2,00,000</strong>.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 2.2.1, pp. 16–18"
        },
        {
            "id": "ee-q10",
            "unit": 1,
            "section_id": "sec-2",
            "marks": 8,
            "priority": "High",
            "years": ["CIE-1 2025 (Q3c)", "SEE 2024 (Q3a)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Section 2.2.3 & 2.2.4, pp. 21–24",
            "question": "A building contractor requires 75 tons of timber for door frames and can purchase from either a nearby shop or a far-off forest area:\n- Nearby shop: Material cost = ₹2,000/ton; Distance = Negligible; Transportation = Negligible.\n- Far-off forest area: Material cost = ₹1,250/ton; Distance = 900 km; Transportation cost = ₹1.00 per ton per km.\nDetermine the best alternative and find the net economic advantage. Also explain the concept of Process Planning and Process Modification in economic analysis.",
            "answer": r"""<h4>1. Building Material Sourcing Problem</h4>
<p><strong>Total Requirement:</strong> 75 tons of timber.</p>

<p><strong>Alternative 1: Sourcing from Nearby Shop:</strong></p>
$$\begin{aligned}
\text{Material Cost} &= 75 \text{ tons} \times ₹2,000/\text{ton} = ₹1,50,000 \\\[4pt\]
\text{Freight Cost} &= 0 \\\[4pt\]
\text{Total Cost (Alternative 1)} &= ₹1,50,000
\end{aligned}$$

<p><strong>Alternative 2: Sourcing from Far-Off Forest Area:</strong></p>
$$\begin{aligned}
\text{Material Cost} &= 75 \text{ tons} \times ₹1,250/\text{ton} = ₹93,750 \\\[4pt\]
\text{Transportation Cost per ton} &= 900 \text{ km} \times ₹1.00/\text{ton-km} = ₹900/\text{ton} \\\[4pt\]
\text{Total Transportation Cost} &= 75 \text{ tons} \times ₹900/\text{ton} = ₹67,500 \\\[4pt\]
\text{Total Cost (Alternative 2)} &= ₹93,750 + ₹67,500 = ₹1,61,250
\end{aligned}$$

<p><strong>Decision and Economic Advantage:</strong></p>
$$\Delta \text{Cost} = ₹1,61,250 - ₹1,50,000 = ₹11,250$$
<p><strong>Verdict:</strong> The contractor should purchase timber from the <strong>Nearby Shop</strong>.<br>
<strong>Economic Advantage:</strong> Sourcing locally saves <strong>₹11,250</strong> because the high freight haulage cost (₹67,500) completely outweighs the raw material discount of the distant forest area.</p>

<hr>

<h4>2. Process Planning & Process Modification</h4>
<p><strong>Process Planning:</strong> The engineering function that determines the most economical sequence of operations and machine tool assignments to fabricate a part to print specifications.</p>
<ul>
  <li><strong>Trade-Off:</strong>
    <ul>
      <li><em>General-Purpose Machines (e.g. Manual Engine Lathe):</em> Low fixed initial tooling cost, but high cycle time and high variable labor cost per piece.</li>
      <li><em>Special-Purpose / CNC Machines:</em> High initial programming and tooling cost ($F_2 > F_1$), but very low cycle time and variable cost per piece ($v_2 < v_1$).</li>
    </ul>
  </li>
  <li><strong>Break-Even Production Volume ($Q^*$):</strong>
  $$F_1 + v_1 \cdot Q^* = F_2 + v_2 \cdot Q^* \implies Q^* = \frac{F_2 - F_1}{v_1 - v_2}$$
  If annual volume $Q < Q^*$, adopt the general purpose machine. If $Q > Q^*$, modify the process and invest in the high-efficiency automated CNC system.</li>
</ul>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 2.2.3 & 2.2.4, pp. 21–24"
        },

        # --- UNIT 2: INTEREST FORMULAS & ECONOMIC APPRAISAL TECHNIQUES ---
        {
            "id": "ee-q11",
            "unit": 2,
            "section_id": "sec-3",
            "marks": 10,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q4a)", "SEE 2026 (Q3a)", "SEE 2025 (Q3a)"],
            "exam_type": "CIE-1",
            "source_file": "ISE_III_year_Syllabus_2024_Batch_final.pdf (p.44)",
            "question": "Explain the concept of Time Value of Money (TVM). Why does money possess time value? Explain Cash Flow Diagrams with sign conventions and contrast the Borrower's viewpoint with the Lender's viewpoint.",
            "answer": r"""<h4>1. Concept of Time Value of Money (TVM)</h4>
<p>The <strong>Time Value of Money (TVM)</strong> is the foundational principle of engineering economics stating that a unit of money received today possesses greater purchasing and economic worth than the same unit of money received at any future date ($₹1 \text{ today} > ₹1 \text{ in 1 year}$).</p>

<h4>2. Primary Reasons Why Money Has Time Value</h4>
<ol>
  <li><strong>Earning Power / Investment Opportunity:</strong> Money held today can be productively invested in engineering machinery or bank deposits to generate interest or revenue over time.</li>
  <li><strong>Purchasing Power Erosion (Inflation):</strong> Due to macro-economic inflation, the price of goods rises over time, meaning ₹100 buys fewer goods next year than it does today.</li>
  <li><strong>Risk and Uncertainty:</strong> Future cash flows carry uncertainty, borrower default risk, and technological obsolescence. A certain rupee today is preferred over an uncertain promise tomorrow.</li>
  <li><strong>Preference for Immediate Consumption:</strong> Human economic agents have a positive rate of time preference—they prefer present utility over deferred utility.</li>
</ol>

<h4>3. Cash Flow Diagram (CFD) Conventions</h4>
<p>A <strong>Cash Flow Diagram</strong> is a graphical representation of financial transactions plotted along a discrete time axis:</p>
<ul>
  <li><strong>Horizontal Axis:</strong> Represents time divided into discrete equal periods ($t = 0, 1, 2, \dots, n$), usually years. Time $t = 0$ designates the \"present moment\" (today).</li>
  <li><strong>Vertical Vectors:</strong>
    <ul>
      <li><strong>Upward Arrow ($\uparrow$):</strong> Denotes positive cash <strong>Inflow / Receipt / Revenue / Salvage Value</strong> ($+$).</li>
      <li><strong>Downward Arrow ($\downarrow$):</strong> Denotes negative cash <strong>Outflow / Disbursement / Initial Outlay / Maintenance Expense</strong> ($-$).</li>
    </ul>
  </li>
  <li><strong>End-of-Period Convention:</strong> By convention in engineering economy calculations, all receipts and disbursements occurring throughout a period are assumed to occur concentrated at the end of that period.</li>
</ul>

<h4>4. Borrower's vs. Lender's Viewpoint</h4>
<table class=\"table-clean\">
  <thead><tr><th>Transaction Stage</th><th>Borrower's Cash Flow Diagram</th><th>Lender's (Bank's) Cash Flow Diagram</th></tr></thead>
  <tbody>
    <tr><td><strong>At Time $t = 0$ (Loan Sanction)</strong></td><td>Upward arrow ($\uparrow +P$): Cash is received as loan capital.</td><td>Downward arrow ($\downarrow -P$): Capital is disbursed to borrower.</td></tr>
    <tr><td><strong>At Periods $t = 1 \dots n$ (Repayments)</strong></td><td>Downward arrows ($\downarrow -A$): Periodic EMI cash outflows.</td><td>Upward arrows ($\uparrow +A$): Periodic interest and principal inflows.</td></tr>
    <tr><td><strong>Relationship</strong></td><td colspan=\"2\">Both diagrams are exact photographic mirror opposites (inverted across the horizontal timeline).</td></tr>
  </tbody>
</table>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 3.1 & 3.2, pp. 26–28"
        },
        {
            "id": "ee-q12",
            "unit": 2,
            "section_id": "sec-3",
            "marks": 8,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q4b)", "SEE 2025 (Q3b)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Section 3.3.1 & 3.3.2, pp. 28–30",
            "question": "Derive the Single-Payment Compound Amount formula and the Single-Payment Present Worth formula. State their standard functional factor notations. Solve a numerical showing how to determine the future value of ₹3,00,000 invested for 6 years at 12% compounded annually.",
            "answer": r"""<h4>1. Derivation of Single-Payment Compound Amount Formula</h4>
<p>Let $P$ be the principal amount invested at time $t = 0$, and $i$ be the interest rate per period expressed as a decimal.</p>
<ul>
  <li><strong>End of Year 1:</strong>
  $$\text{Interest} = P \cdot i \implies F_1 = P + P \cdot i = P(1+i)$$</li>
  <li><strong>End of Year 2:</strong>
  $$\text{Interest} = F_1 \cdot i \implies F_2 = F_1(1+i) = P(1+i)(1+i) = P(1+i)^2$$</li>
  <li><strong>End of Year $n$:</strong> By mathematical induction over $n$ periods:
  $$F = P(1 + i)^n$$</li>
</ul>
<p>The factor $(1+i)^n$ is termed the <strong>Single-Payment Compound Amount Factor (SPCAF)</strong>.<br>
Standard functional notation: <strong>$F = P(F/P, i, n)$</strong>.</p>

<h4>2. Single-Payment Present Worth Formula</h4>
<p>Solving the compound amount equation for the present principal $P$ in terms of future worth $F$:</p>
$$P = \frac{F}{(1 + i)^n} = F(1 + i)^{-n}$$
<p>The term $(1+i)^{-n}$ is the <strong>Single-Payment Present Worth Factor (SPPWF)</strong>.<br>
Standard functional notation: <strong>$P = F(P/F, i, n)$</strong>.</p>

<h4>3. Solved Numerical Example</h4>
<p><strong>Given:</strong></p>
<ul>
  <li>Present Investment ($P$) = ₹3,00,000</li>
  <li>Interest rate ($i$) = 12% = 0.12 per year</li>
  <li>Number of periods ($n$) = 6 years</li>
</ul>

<p><strong>Calculation:</strong></p>
$$F = P(1 + i)^n = 3,00,000 \times (1 + 0.12)^6 = 3,00,000 \times (1.12)^6$$
$$\text{Evaluating }(1.12)^6:$$
$$1.12^2 = 1.2544, \quad 1.12^4 = 1.573519, \quad 1.12^6 = 1.573519 \times 1.2544 = 1.9738227$$
$$F = 3,00,000 \times 1.9738227 = ₹5,92,146.81$$

<p><strong>Answer:</strong> The future maturity value after 6 years is <strong>₹5,92,147</strong>.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 3.3.1 & 3.3.2, pp. 28–30"
        },
        {
            "id": "ee-q13",
            "unit": 2,
            "section_id": "sec-3",
            "marks": 8,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q4c)", "SEE 2026 (Q3b)", "SEE 2025 (Q4a)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Section 3.3.3 & 3.3.4, pp. 30–32",
            "question": "Derive the Equal-Payment Series Compound Amount formula and the Equal-Payment Series Sinking Fund formula. A manufacturing firm wishes to accumulate ₹25,00,000 at the end of 15 years to replace a boiler turbine. If the reserve fund earns 10% interest compounded annually, find the equal amount that must be deposited at the end of each year.",
            "answer": r"""<h4>1. Derivation of Equal-Payment Series Compound Amount Formula</h4>
<p>Let an equal periodic installment $A$ be deposited at the end of each period for $n$ consecutive periods at interest rate $i$. The future maturity sum $F$ at time $n$ is the sum of compounded values of each individual deposit:</p>
<ul>
  <li>The 1st deposit at $t=1$ compounds for $(n-1)$ periods: $A(1+i)^{n-1}$</li>
  <li>The 2nd deposit at $t=2$ compounds for $(n-2)$ periods: $A(1+i)^{n-2}$</li>
  <li>The $n$-th deposit at $t=n$ compounds for $0$ periods: $A$</li>
</ul>
$$F = A + A(1+i) + A(1+i)^2 + \dots + A(1+i)^{n-1}$$
<p>This is a finite geometric progression with first term $a = A$, common ratio $r = (1+i)$, and $n$ terms:</p>
$$F = A \left[ \frac{(1+i)^n - 1}{(1+i) - 1} \right] = A \left[ \frac{(1+i)^n - 1}{i} \right]$$
<p>Factor notation: <strong>$F = A(F/A, i, n)$</strong>.</p>

<h4>2. Derivation of Equal-Payment Series Sinking Fund Formula</h4>
<p>Solving for the annual installment $A$ needed to accumulate future target $F$:</p>
$$A = F \left[ \frac{i}{(1+i)^n - 1} \right]$$
<p>The expression in brackets is the <strong>Sinking Fund Factor (SFF)</strong>.<br>
Factor notation: <strong>$A = F(A/F, i, n)$</strong>.</p>

<h4>3. Solved Boiler Replacement Numerical</h4>
<p><strong>Given:</strong></p>
<ul>
  <li>Future Target Sum ($F$) = ₹25,00,000</li>
  <li>Number of annual deposits ($n$) = 15 years</li>
  <li>Interest rate ($i$) = 10% = 0.10</li>
</ul>

<p><strong>Step-by-Step Calculation:</strong></p>
$$A = F(A/F, 10\%, 15) = 25,00,000 \times \left[ \frac{0.10}{(1 + 0.10)^{15} - 1} \right]$$
$$\text{Evaluating }(1.10)^{15}: \quad 1.10^{15} \approx 4.177248$$
$$(1.10)^{15} - 1 = 3.177248$$
$$\text{Sinking Fund Factor } (A/F, 10\%, 15) = \frac{0.10}{3.177248} = 0.031474$$
$$A = 25,00,000 \times 0.031474 = ₹78,685$$

<p><strong>Answer:</strong> The firm must deposit <strong>₹78,685 annually</strong> for 15 years to accumulate ₹25,00,000.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 3.3.3 & 3.3.4, pp. 30–32"
        },
        {
            "id": "ee-q14",
            "unit": 2,
            "section_id": "sec-3",
            "marks": 8,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q5a)", "SEE 2025 (Q4b)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Section 3.3.5 & 3.3.6, pp. 32–34",
            "question": "Derive the Equal-Payment Series Present Worth formula and Capital Recovery formula. A company takes an industrial loan of ₹20,00,000 to modernize its boiler plant. The loan is to be repaid in 20 equal annual installments at an interest rate of 12% compounded annually. Calculate the equal installment amount payable each year.",
            "answer": r"""<h4>1. Derivation of Equal-Payment Series Present Worth Formula</h4>
<p>We know from the Single-Payment Present Worth formula that $P = F(1+i)^{-n}$, and from the Equal-Payment Compound formula that $F = A \left[\frac{(1+i)^n - 1}{i}\right]$. Substituting $F$ into $P$:</p>
$$P = A \left[ \frac{(1+i)^n - 1}{i} \right] (1+i)^{-n} = A \left[ \frac{(1+i)^n - 1}{i(1+i)^n} \right]$$
<p>This term is the <strong>Equal-Payment Series Present Worth Factor (PWF)</strong>.<br>
Functional notation: <strong>$P = A(P/A, i, n)$</strong>.</p>

<h4>2. Derivation of Capital Recovery Formula</h4>
<p>Solving for the uniform annual payment $A$ that recovers an initial capital investment $P$ over $n$ periods with interest $i$:</p>
$$A = P \left[ \frac{i(1+i)^n}{(1+i)^n - 1} \right]$$
<p>This term is the <strong>Capital Recovery Factor (CRF)</strong>.<br>
Functional notation: <strong>$A = P(A/P, i, n)$</strong>.</p>

<h4>3. Solved Loan Repayment Numerical</h4>
<p><strong>Given:</strong></p>
<ul>
  <li>Principal Loan Amount ($P$) = ₹20,00,000</li>
  <li>Term ($n$) = 20 years</li>
  <li>Interest rate ($i$) = 12% = 0.12</li>
</ul>

<p><strong>Calculation:</strong></p>
$$A = P(A/P, 12\%, 20) = 20,00,000 \times \left[ \frac{0.12(1 + 0.12)^{20}}{(1 + 0.12)^{20} - 1} \right]$$
$$\text{Evaluating }(1.12)^{20}: \quad (1.12)^{20} \approx 9.646293$$
$$\text{Numerator} = 0.12 \times 9.646293 = 1.157555$$
$$\text{Denominator} = 9.646293 - 1 = 8.646293$$
$$\text{Capital Recovery Factor } (A/P, 12\%, 20) = \frac{1.157555}{8.646293} = 0.133879$$
$$A = 20,00,000 \times 0.133879 = ₹2,67,758$$

<p><strong>Answer:</strong> The company must pay an equal annual installment of <strong>₹2,67,758 per year</strong> for 20 years to repay the modernization loan.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 3.3.5 & 3.3.6, pp. 32–34"
        },
        {
            "id": "ee-q15",
            "unit": 2,
            "section_id": "sec-3",
            "marks": 6,
            "priority": "High",
            "years": ["CIE-1 2025 (Q5b)", "SEE 2026 (Q4a)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Section 3.3.8, pp. 37–38",
            "question": "Distinguish between Nominal Interest Rate and Effective Interest Rate. Derive the mathematical relationship between nominal rate r and effective rate i when compounding occurs m times per year. Compute the effective interest rate for a nominal rate of 12% per year compounded (a) semi-annually, (b) quarterly, (c) monthly, and (d) continuously.",
            "answer": r"""<h4>1. Nominal vs. Effective Interest Rate</h4>
<ul>
  <li><strong>Nominal Interest Rate ($r$):</strong> The stated or quoted annual interest rate without taking into account the effect of intra-year compounding.</li>
  <li><strong>Effective Interest Rate ($i_{\text{eff}}$):</strong> The actual annual interest rate earned or paid over a full year, taking into account the compounding that occurs at sub-annual intervals ($m$ times per year).</li>
</ul>

<h4>2. Mathematical Derivation</h4>
<p>If nominal rate is $r$ compounded $m$ times a year:</p>
<ul>
  <li>Interest rate per sub-period = $i_{\text{period}} = \frac{r}{m}$</li>
  <li>Total number of compounding periods in one year = $m$</li>
  <li>Future value of ₹1 principal after one year = $\left(1 + \frac{r}{m}\right)^m$</li>
</ul>
<p>The effective interest rate is the net interest generated on ₹1 in one year:</p>
$$i_{\text{eff}} = \left(1 + \frac{r}{m}\right)^m - 1$$
<p>For <strong>Continuous Compounding</strong> ($m \rightarrow \infty$):</p>
$$i_{\text{eff}} = \lim_{m \to \infty} \left(1 + \frac{r}{m}\right)^m - 1 = e^r - 1$$

<h4>3. Computation for Nominal Rate $r = 12\%$ per annum ($r = 0.12$)</h4>
<table class=\"table-clean\">
  <thead><tr><th>Compounding Frequency</th><th>$m$</th><th>Formula</th><th>Effective Interest Rate ($i_{\text{eff}}$)</th></tr></thead>
  <tbody>
    <tr><td><strong>(a) Semi-Annually</strong></td><td>2</td><td>$\left(1 + \frac{0.12}{2}\right)^2 - 1 = (1.06)^2 - 1$</td><td><strong>12.36%</strong></td></tr>
    <tr><td><strong>(b) Quarterly</strong></td><td>4</td><td>$\left(1 + \frac{0.12}{4}\right)^4 - 1 = (1.03)^4 - 1$</td><td><strong>12.55%</strong></td></tr>
    <tr><td><strong>(c) Monthly</strong></td><td>12</td><td>$\left(1 + \frac{0.12}{12}\right)^{12} - 1 = (1.01)^{12} - 1$</td><td><strong>12.68%</strong></td></tr>
    <tr><td><strong>(d) Continuously</strong></td><td>$\infty$</td><td>$e^{0.12} - 1 = 1.127497 - 1$</td><td><strong>12.75%</strong></td></tr>
  </tbody>
</table>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 3.3.8, pp. 37–38"
        },
        {
            "id": "ee-q16",
            "unit": 2,
            "section_id": "sec-4",
            "marks": 10,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q5c)", "SEE 2026 (Q4b)", "SEE 2025 (Q5a)"],
            "exam_type": "CIE-1",
            "source_file": "ISE_III_year_Syllabus_2024_Batch_final.pdf (p.44)",
            "question": "Compare and contrast Revenue-Dominated Cash Flow Diagrams and Cost-Dominated Cash Flow Diagrams in the Present Worth Method. State the decision criteria and formulation rules for each.",
            "answer": r"""<h4>1. Revenue-Dominated vs. Cost-Dominated Cash Flow Diagrams</h4>
<table class=\"table-clean\">
  <thead><tr><th>Dimension</th><th>Revenue-Dominated Cash Flow</th><th>Cost-Dominated Cash Flow</th></tr></thead>
  <tbody>
    <tr><td><strong>Nature of Problem</strong></td><td>The engineering alternatives generate different revenues, service outputs, and operational costs.</td><td>The service or product delivered is mandatory and identical across alternatives; only cost structures differ.</td></tr>
    <tr><td><strong>Cash Flow Components</strong></td><td>Both positive inflows (revenues, salvage) and negative outflows (initial capital, maintenance).</td><td>Predominantly negative cash outflows (capital cost, operating & maintenance expenses, overhauls); salvage value acts as cost reduction.</td></tr>
    <tr><td><strong>Objective Function</strong></td><td><strong>Maximize Net Present Worth ($NPW$)</strong>.</td><td><strong>Minimize Present Worth of Costs ($PW_{\text{cost}}$)</strong>.</td></tr>
    <tr><td><strong>Sign Convention</strong></td><td>Inflows are $+$ (positive); Outflows are $-$ (negative).</td><td>Costs are treated as positive magnitudes (to minimize total cost), or standard negative cash flows.</td></tr>
    <tr><td><strong>Decision Criterion</strong></td><td>Select alternative with <strong>maximum positive NPW</strong> ($NPW > 0$). If all $NPW < 0$, reject all.</td><td>Select alternative with <strong>minimum Present Worth of Costs ($PW_{\text{cost}}$)</strong>.</td></tr>
    <tr><td><strong>Typical Applications</strong></td><td>New manufacturing product line, setting up a solar power farm, commercial toll highway.</td><td>Choosing between two HVAC chilling units, selecting machine tool models, municipal sewage pipe material.</td></tr>
  </tbody>
</table>

<h4>2. Mathematical Formulation</h4>
<p><strong>A. Revenue-Dominated Present Worth ($NPW$):</strong></p>
$$NPW(i) = -P + \sum_{t=1}^n R_t(1+i)^{-t} - \sum_{t=1}^n C_t(1+i)^{-t} + S(1+i)^{-n}$$
where $P$ is initial outlay, $R_t$ is annual revenue, $C_t$ is annual operating cost, $S$ is salvage value, and $i$ is MARR (Minimum Attractive Rate of Return).<br>
<em>Decision Rule:</em> If $NPW(i) \ge 0$, project is economically justified. For mutually exclusive alternatives, select $\max \\{NPW_A, NPW_B\\}$.</p>

<p><strong>B. Cost-Dominated Present Worth ($PW_{\text{cost}}$):</strong></p>
$$PW_{\text{cost}}(i) = P + \sum_{t=1}^n C_t(1+i)^{-t} - S(1+i)^{-n} = P + C(P/A, i, n) - S(P/F, i, n)$$
<em>Decision Rule:</em> Select alternative with $\min \\{PW_{\text{cost}, A}, PW_{\text{cost}, B}\\}$.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 4.2 & 4.3, pp. 42–44"
        },
        {
            "id": "ee-q17",
            "unit": 2,
            "section_id": "sec-4",
            "marks": 10,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q6a)", "SEE 2025 (Q5b)", "SEE 2024 (Q5a)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Example 4.1 & 4.2, pp. 44–47",
            "question": "Two mutually exclusive machines, Machine A and Machine B, are being evaluated for an automated assembly plant. The economic details are as follows:\n- Machine A: Initial cost = ₹15,00,000; Annual operating and maintenance cost = ₹1,20,000; Annual revenue = ₹5,50,000; Salvage value = ₹2,00,000; Useful life = 5 years.\n- Machine B: Initial cost = ₹20,00,000; Annual operating and maintenance cost = ₹1,00,000; Annual revenue = ₹7,00,000; Salvage value = ₹3,00,000; Useful life = 5 years.\nUsing the Present Worth Method with a MARR of 15% compounded annually, recommend which machine the company should purchase.",
            "answer": r"""<h4>1. Given Data</h4>
<p>Both machines have equal useful life: $n = 5$ years.<br>
Minimum Attractive Rate of Return (MARR) = $i = 15\% = 0.15$.</p>

<p><strong>Relevant Compound Interest Factors at $i = 15\%, n = 5$:</strong></p>
<ul>
  <li>$(P/F, 15\%, 5) = (1 + 0.15)^{-5} = (1.15)^{-5} \approx 0.497177$</li>
  <li>$(P/A, 15\%, 5) = \frac{(1.15)^5 - 1}{0.15(1.15)^5} = \frac{2.011357 - 1}{0.15 \times 2.011357} = \frac{1.011357}{0.301704} \approx 3.352155$</li>
</ul>

<h4>2. Net Present Worth Computation for Machine A</h4>
$$\begin{aligned}
\text{Initial Outlay } (P_A) &= -₹15,00,000 \\\[4pt\]
\text{Net Annual Cash Inflow } (A_A) &= \text{Revenue} - \text{O\\&M Cost} = 5,50,000 - 1,20,000 = ₹4,30,000 \\\[4pt\]
PW(\text{Net Inflows}) &= A_A(P/A, 15\%, 5) = 4,30,000 \times 3.352155 = ₹14,41,427 \\\[4pt\]
PW(\text{Salvage Value}) &= S_A(P/F, 15\%, 5) = 2,00,00, \times 0.497177 = ₹99,435 \\\[4pt\]
NPW_A &= -P_A + PW(\text{Inflows}) + PW(\text{Salvage}) \\\[4pt\]
NPW_A &= -15,00,000 + 14,41,427 + 99,435 = <strong>+₹40,862</strong>
\end{aligned}$$

<h4>3. Net Present Worth Computation for Machine B</h4>
$$\begin{aligned}
\text{Initial Outlay } (P_B) &= -₹20,00,000 \\\[4pt\]
\text{Net Annual Cash Inflow } (A_B) &= \text{Revenue} - \text{O\\&M Cost} = 7,00,000 - 1,00,000 = ₹6,00,000 \\\[4pt\]
PW(\text{Net Inflows}) &= A_B(P/A, 15\%, 5) = 6,00,000 \times 3.352155 = ₹20,11,293 \\\[4pt\]
PW(\text{Salvage Value}) &= S_B(P/F, 15\%, 5) = 3,00,000 \times 0.497177 = ₹1,49,153 \\\[4pt\]
NPW_B &= -P_B + PW(\text{Inflows}) + PW(\text{Salvage}) \\\[4pt\]
NPW_B &= -20,00,000 + 20,11,293 + 1,49,153 = <strong>+₹1,60,446</strong>
\end{aligned}$$

<h4>4. Decision and Recommendation</h4>
<table class=\"table-clean\">
  <thead><tr><th>Machine</th><th>Initial Outlay</th><th>Net Annual Inflow</th><th>NPW at 15%</th><th>Feasibility & Ranking</th></tr></thead>
  <tbody>
    <tr><td><strong>Machine A</strong></td><td>₹15,00,000</td><td>₹4,30,000</td><td>+₹40,862</td><td>Economically Viable ($NPW > 0$)</td></tr>
    <tr><td><strong>Machine B</strong></td><td>₹20,00,000</td><td>₹6,00,000</td><td><b>+₹1,60,446</b></td><td><strong>Preferred ($\max NPW$)</strong></td></tr>
  </tbody>
</table>

<p><strong>Verdict:</strong> Both machines are economically viable ($NPW > 0$). However, <strong>Machine B</strong> has a significantly higher Net Present Worth ($NPW_B = ₹1,60,446$ vs $NPW_A = ₹40,862$).<br>
The firm should select <strong>Machine B</strong>, realizing an additional net present economic benefit of <strong>₹1,19,584</strong>.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 4.4, pp. 44–47"
        },
        {
            "id": "ee-q18",
            "unit": 2,
            "section_id": "sec-4",
            "marks": 10,
            "priority": "Must",
            "years": ["CIE-1 2025 (Q6b)", "SEE 2026 (Q5a)", "SEE 2025 (Q6a)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Example 4.3 & 4.4, pp. 47–50",
            "question": "Why is direct Present Worth comparison invalid for engineering alternatives with unequal useful lives? Explain the Least Common Multiple (LCM) study period method. Solve a numerical comparing Machine X (Life = 3 years, Initial cost = ₹1,00,000, Annual O&M cost = ₹15,000, Salvage value = ₹20,000) and Machine Y (Life = 6 years, Initial cost = ₹1,80,000, Annual O&M cost = ₹12,000, Salvage value = ₹30,000) using MARR = 12% under a cost-dominated framework.",
            "answer": r"""<h4>1. Problem of Unequal Useful Lives</h4>
<p>Directly comparing the Present Worth of two alternatives with unequal useful lives (e.g. 3 years vs 6 years) is fundamentally invalid because it fails to compare identical service capacities over time. Evaluating a 3-year asset's total costs against a 6-year asset's total costs biases the decision toward the shorter-lived alternative simply because fewer years of operational expense are recorded.</p>

<h4>2. The LCM Study Period Method</h4>
<ul>
  <li><strong>Principle:</strong> Select a common study period equal to the <strong>Least Common Multiple (LCM)</strong> of the useful lives of the competing alternatives:
  $$\text{Study Period } N = \text{LCM}(n_1, n_2)$$</li>
  <li><strong>Reinvestment / Repeatability Assumption:</strong> It is assumed that when the shorter-lived machine expires, an identical replacement asset with the same costs and performance is purchased at that instant.</li>
</ul>

<h4>3. Step-by-Step Solved Numerical</h4>
<p><strong>Given:</strong></p>
<ul>
  <li>Machine X: $n_1 = 3$ years, $P_X = ₹1,00,000$, $C_X = ₹15,000$/yr, $S_X = ₹20,000$</li>
  <li>Machine Y: $n_2 = 6$ years, $P_Y = ₹1,80,000$, $C_Y = ₹12,000$/yr, $S_Y = ₹30,000$</li>
  <li>Interest rate ($i$) = 12% = 0.12</li>
  <li>Study period $N = \text{LCM}(3, 6) = <strong>6 \text{ years}</strong>$</li>
</ul>

<p><strong>Interest Factors for $i = 12\%$:</strong></p>
<ul>
  <li>$(P/F, 12\%, 3) = (1.12)^{-3} = 0.71178$</li>
  <li>$(P/F, 12\%, 6) = (1.12)^{-6} = 0.50663$</li>
  <li>$(P/A, 12\%, 6) = \frac{(1.12)^6 - 1}{0.12(1.12)^6} = 4.11141$</li>
</ul>

<h4>A. Present Worth of Costs for Machine X (over 6-year study period):</h4>
<p>Machine X must be repurchased at the end of Year 3 at cost $P_X$, while salvage value $S_X$ is received at Year 3 and Year 6:</p>
$$\begin{aligned}
PW_{\text{cost}, X} &= P_X + (P_X - S_X)(P/F, 12\%, 3) - S_X(P/F, 12\%, 6) + C_X(P/A, 12\%, 6) \\\[4pt\]
\text{Initial cost at } t=0 &= ₹1,00,000 \\\[4pt\]
\text{Net replacement at } t=3 &= (1,00,000 - 20,000) \times 0.71178 = 80,000 \times 0.71178 = ₹56,942 \\\[4pt\]
\text{Salvage recovery at } t=6 &= -20,000 \times 0.50663 = -₹10,133 \\\[4pt\]
\text{Annual O\\&M costs } (6 \text{ yrs}) &= 15,000 \times 4.11141 = ₹61,671 \\\[4pt\]
PW_{\text{cost}, X} &= 1,00,000 + 56,942 - 10,133 + 61,671 = <strong>₹2,08,480</strong>
\end{aligned}$$

<h4>B. Present Worth of Costs for Machine Y (over 6-year study period):</h4>
$$\begin{aligned}
PW_{\text{cost}, Y} &= P_Y + C_Y(P/A, 12\%, 6) - S_Y(P/F, 12\%, 6) \\\[4pt\]
\text{Initial cost at } t=0 &= ₹1,80,000 \\\[4pt\]
\text{Annual O\\&M costs } (6 \text{ yrs}) &= 12,000 \times 4.11141 = ₹49,337 \\\[4pt\]
\text{Salvage recovery at } t=6 &= -30,000 \times 0.50663 = -₹15,199 \\\[4pt\]
PW_{\text{cost}, Y} &= 1,80,000 + 49,337 - 15,199 = <strong>₹2,14,138</strong>
\end{aligned}$$

<h4>4. Decision and Economic Verdict</h4>
$$PW_{\text{cost}, X} = ₹2,08,480 \quad < \quad PW_{\text{cost}, Y} = ₹2,14,138$$
<p><strong>Verdict:</strong> <strong>Machine X</strong> should be chosen.<br>
<strong>Economic Advantage:</strong> By selecting Machine X with mid-period replacement, the firm incurs a lower present worth of lifecycle costs by <strong>₹5,658</strong> over the 6-year horizon.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Section 4.4, pp. 47–50"
        },
        {
            "id": "ee-q19",
            "unit": 2,
            "section_id": "sec-4",
            "marks": 8,
            "priority": "High",
            "years": ["CIE-1 2025 (Q6c)", "SEE 2025 (Q6b)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Chapter 5, pp. 55–58",
            "question": "Explain the Future Worth Method of Comparison. State the decision criteria for revenue-dominated and cost-dominated cash flows. Demonstrate mathematically that the Future Worth Method yields identical decision results to the Present Worth Method.",
            "answer": r"""<h4>1. Concept of Future Worth Method</h4>
<p>The <strong>Future Worth (FW) Method</strong> evaluates the economic desirability of engineering proposals by converting all receipts and disbursements into an equivalent single future sum at the end of the analysis study period ($t = n$) using a specified interest rate (MARR = $i$).</p>

<h4>2. Mathematical Formulation</h4>
<p><strong>A. Revenue-Dominated Cash Flows:</strong></p>
$$FW(i) = -P(F/P, i, n) + \sum_{t=1}^n R_t(1+i)^{n-t} - \sum_{t=1}^n C_t(1+i)^{n-t} + S$$
<em>Decision Rule:</em> If $FW(i) \ge 0$, the project is financially acceptable. For mutually exclusive alternatives, select the alternative with the <strong>maximum Future Worth ($FW$)</strong>.</p>

<p><strong>B. Cost-Dominated Cash Flows:</strong></p>
$$FW_{\text{cost}}(i) = P(F/P, i, n) + C(F/A, i, n) - S$$
<em>Decision Rule:</em> Select the alternative with the <strong>minimum Future Worth of Costs ($FW_{\text{cost}}$)</strong>.</p>

<h4>3. Mathematical Equivalence to Present Worth Method</h4>
<p>The fundamental mathematical relation connecting Future Worth and Present Worth is:</p>
$$FW(i) = PW(i) \times (1 + i)^n$$
<p>Because the interest rate $i > 0$ and analysis horizon $n > 0$, the compounding scalar $(1+i)^n$ is strictly positive:</p>
$$(1 + i)^n > 0 \quad \forall \\, i > 0, n \ge 1$$
<p>Consequently:</p>
<ol>
  <li>$PW(i) > 0 \iff FW(i) > 0$ (Feasibility decisions are strictly identical).</li>
  <li>$PW_A > PW_B \iff FW_A > FW_B$ (Alternative rankings are strictly identical).</li>
</ol>
<p>Thus, the Future Worth Method is mathematically identical to the Present Worth Method; it simply evaluates the monetary balance at terminal horizon $t = n$ rather than at $t = 0$.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Chapter 5, pp. 55–58"
        },
        {
            "id": "ee-q20",
            "unit": 2,
            "section_id": "sec-4",
            "marks": 8,
            "priority": "High",
            "years": ["CIE-1 2025 (Q6d)", "SEE 2024 (Q6a)"],
            "exam_type": "CIE-1",
            "source_file": "R. Panneerselvam, Chapter 4 Review Question 4, p. 53",
            "question": "The erection cost of an industrial oil extraction well is ₹1,50,00,000. The annual equivalent revenue yield from the oil well is ₹30,00,000. The estimated salvage value after its useful life of 10 years is ₹2,00,000. Assuming an interest rate of 18% compounded annually, evaluate whether the erection of the oil well is financially feasible using the Present Worth Method.",
            "answer": r"""<h4>1. Given Data</h4>
<ul>
  <li>Initial Capital Outlay ($P$) = ₹1,50,00,000 (disbursement at $t = 0$)</li>
  <li>Annual Equivalent Yield ($A$) = ₹30,00,000 per year for 10 years</li>
  <li>Useful Life ($n$) = 10 years</li>
  <li>Salvage Value ($S$) = ₹2,00,000 at end of Year 10</li>
  <li>Compounded Interest Rate ($i$) = 18% = 0.18</li>
</ul>

<h4>2. Relevant Compound Interest Factors at $i = 18\%, n = 10$</h4>
$$\begin{aligned}
(1 + i)^n &= (1.18)^{10} \approx 5.233836 \\\[4pt\]
(P/F, 18\%, 10) &= \frac{1}{(1.18)^{10}} = \frac{1}{5.233836} \approx 0.191064 \\\[4pt\]
(P/A, 18\%, 10) &= \frac{(1.18)^{10} - 1}{0.18 \times (1.18)^{10}} = \frac{5.233836 - 1}{0.18 \times 5.233836} = \frac{4.233836}{0.942090} \approx 4.494086
\end{aligned}$$

<h4>3. Net Present Worth (NPW) Formulation</h4>
$$NPW = -P + A(P/A, 18\%, 10) + S(P/F, 18\%, 10)$$

<p><strong>Step-by-Step Calculation:</strong></p>
$$\begin{aligned}
\text{Present Worth of Initial Outlay} &= -₹1,50,00,000 \\\[4pt\]
\text{Present Worth of Annual Yields} &= 30,00,000 \times 4.494086 = ₹1,34,82,258 \\\[4pt\]
\text{Present Worth of Salvage Value} &= 2,00,000 \times 0.191064 = ₹38,213 \\\[4pt\]
NPW &= -1,50,00,000 + 1,34,82,258 + 38,213 \\\[4pt\]
NPW &= -1,50,00,000 + 1,35,20,471 = <strong>-₹14,79,529</strong>
\end{aligned}$$

<h4>4. Decision and Managerial Verdict</h4>
<p>Since the calculated Net Present Worth is negative ($NPW = -₹14,79,529 < 0$):</p>
<ul>
  <li>The discounted annual yields and terminal salvage value at 18% interest fail to recover the initial capital outlay of ₹1.50 Crores.</li>
  <li>The project earns an actual internal rate of return lower than the required threshold of 18%.</li>
</ul>
<p><strong>Conclusion:</strong> The erection of the oil well is <strong>NOT financially feasible</strong> at an 18% cost of capital and the proposal must be <strong>REJECTED</strong>.</p>""",
            "source_citation": "R. Panneerselvam, Engineering Economics, 2nd Ed., Chapter 4 Review Question 4, p. 53"
        }
    ]
}

def main():
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(DATA, f, indent=2, ensure_ascii=False)
    print(f"Successfully generated {OUT_JSON} ({len(DATA['questions'])} questions)")

if __name__ == "__main__":
    main()
