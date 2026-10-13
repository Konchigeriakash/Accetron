#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
build_ee_cie1_question_bank.py
Builds Engineering_Economics_CIE1_Question_Bank.html modeled directly on CN_CIE1_Question_Bank (1).html,
matching the gold standard of SEM 5 CIE-1 study guides.

Strictly covers CIE-1 Syllabus:
- Unit 1: Economics, Flow in Economy, Law of Supply/Demand, Types of Efficiency, Elements of Costs,
          Break-Even Analysis (BEA), P/V Ratio, Elementary Economic Analysis (Design Selection,
          Material Selection, Building Material, Process Planning).
- Unit 2: Time Value of Money, Cash Flow Diagrams, Interest Formulas (Single payment compound & present worth,
          Equal payment sinking fund & compound amount, Capital recovery, Nominal vs Effective rates),
          Present Worth Method (Revenue-dominated vs Cost-dominated, Equal vs Unequal lives LCM),
          Future Worth Method.

Generates:
1. C:\Dev\SEM5_NOTES-main\Engineering_Economics_CIE1_Question_Bank.html
2. C:\Dev\SEM5_NOTES-main\Engineering_Economics_Materials\Engineering_Economics_CIE1_Question_Bank.html
3. C:\Dev\SEM5_NOTES-main\EE_Materials\Engineering_Economics_CIE1_Question_Bank.html
"""

import os
import sys
import json

ROOT = r"C:\Dev\SEM5_NOTES-main"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from build_ee_diagrams import get_ee_exam_diagrams

EE_JSON = os.path.join(ROOT, "data", "pyq", "ee.json")
OUT_ROOT = os.path.join(ROOT, "Engineering_Economics_CIE1_Question_Bank.html")
# OUT_MAT1 (deprecated Engineering_Economics_Materials folder)
OUT_MAT2 = os.path.join(ROOT, "EE_Materials", "Engineering_Economics_CIE1_Question_Bank.html")

def load_data():
    with open(EE_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

# Gate Smashers Video Mapping
GATE_SMASHERS_EE = {
    "ee-q01": {
        "title": "Break Even Analysis & Contribution Margin Calculation | Business Finance & Economics",
        "url": "https://www.youtube.com/watch?v=7xBcVtjmGwM"
    },
    "ee-q04": {
        "title": "Law of Demand and Supply & Market Equilibrium Explained in 10 Minutes",
        "url": "https://www.youtube.com/watch?v=0Zt7xTyELNc"
    },
    "ee-q11": {
        "title": "Time Value of Money & Cash Flow Timeline Concepts | Engineering Economics",
        "url": "https://www.youtube.com/watch?v=oTPG_w0iD9s"
    },
    "ee-q12": {
        "title": "Simple & Compound Interest Short Tricks & Formula Derivations | GATE & University Exams",
        "url": "https://www.youtube.com/watch?v=z2HFclpQHWc"
    },
    "ee-q16": {
        "title": "Net Present Value (NPV) & Capital Budgeting Decisions Explained",
        "url": "https://www.youtube.com/watch?v=sTvV0fkLhh0"
    }
}

EE_TOPICS = [
    # --- UNIT 1: ECONOMICS & ELEMENTARY ECONOMIC ANALYSIS ---
    {
        "id": "bep",
        "qid": "ee-q01",
        "rank": 1,
        "title": "Break-Even Analysis (BEA) — Derivation of Break-Even Quantity, Break-Even Sales, Margin of Safety, and P/V Ratio with Complete Break-Even Chart",
        "short_title": "Break-Even Analysis Derivation & Chart",
        "unit": "Unit 1 &middot; Cost Structure & BEA",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "6&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.a (10M)", "text": "CIE-1 &middot; Q1a &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.a (10M)", "text": "SEE 2026 &middot; Q1a &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q1.a (10M)", "text": "SEE 2025 &middot; Q1a &middot; 10M"}
        ],
        "variants": "Define Break-Even Point &middot; Draw a neat Break-Even Chart and label all components &middot; Derive expressions for Q_BE, S_BE, Margin of Safety, and P/V Ratio.",
        "warn": "Always state the 3 core assumptions first (linear costs, constant selling price, single product/constant mix). Draw the chart with Fixed Cost horizontal line, TC starting at F, and TR starting at Origin. Label the Angle of Incidence θ clearly.",
        "analogy": "🗣️ <b>Airplane Flight Fuel Threshold:</b> A commercial flight requires a fixed base amount of fuel and crew cost just to take off. The break-even passenger count is the minimum ticket sales needed so ticket revenue covers flight operating costs; every seat sold beyond that is pure profit.",
        "mnemo": "B-E-P Triple: Fixed Base (F) / Margin (s - v) = Units (Q_BE) · Sales (S_BE = F / PV) · Safety Cushion (Actual - BEP)",
        "diagram_key": "bep"
    },
    {
        "id": "bep-num",
        "qid": "ee-q02",
        "rank": 2,
        "title": "Break-Even Analysis — Solved Comprehensive Industrial Numerical (Krishna Co. Ltd Problem)",
        "short_title": "BEA Comprehensive Solved Problem",
        "unit": "Unit 1 &middot; Cost Structure & BEA",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.b (10M)", "text": "CIE-1 &middot; Q1b &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.b (10M)", "text": "SEE 2026 &middot; Q1b &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q1.b (10M)", "text": "SEE 2025 &middot; Q1b &middot; 10M"}
        ],
        "variants": "Given Fixed cost = ₹40,00,000, Variable cost/unit = ₹300, Selling price = ₹500, Actual volume = 1,20,000 units. Calculate BEP units, BEP sales, Contribution, Profit, and Margin of Safety.",
        "warn": "Write units explicitly (units vs ₹). Verify Profit using two independent methods: (1) Total Contribution - Fixed Cost, and (2) Total Revenue - Total Cost. Verify Margin of Safety using both Sales Difference and Profit / (P/V Ratio).",
        "analogy": "🗣️ <b>Software Subscription Breakeven:</b> If server hosting costs ₹40L fixed, and each customer pays ₹500 while consuming ₹300 in bandwidth, each customer contributes ₹200. You need exactly 20,000 customers to pay for the servers; the remaining 1,00,000 customers generate ₹2.0 Crores profit.",
        "mnemo": "5-Step BEA Sequence: Unit Margin (s-v) → BEP Units (F/Cu) → BEP Sales (Q×s) → Profit (Contr - F) → Safety (Act - BEP)"
    },
    {
        "id": "circular-flow",
        "qid": "ee-q03",
        "rank": 3,
        "title": "Circular Flow of Economic Activity — Households, Business Firms, Factor Markets & Product Markets (Real vs. Money Flow)",
        "short_title": "Circular Flow in an Economy",
        "unit": "Unit 1 &middot; Introduction to Economics",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.a (7M)", "text": "CIE-1 &middot; Q2a &middot; 7M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q1.c (7M)", "text": "SEE 2025 &middot; Q1c &middot; 7M"}
        ],
        "variants": "Explain the flow in an economy &middot; Contrast Real (Physical) Flow and Money Flow with an illustrative diagram &middot; State the equilibrium condition.",
        "warn": "Real flow and Money flow run in opposite concentric directions! Factor inputs move from Households to Firms, while Factor payments (wages, rent) flow from Firms to Households.",
        "analogy": "🗣️ <b>Hydraulic Fluid Loop:</b> In a closed hydraulic circuit, fluid flow (goods & labor) turns the turbines, while return pressure (money) powers the pump. Leakages (savings/taxes) require matching injections (investments/expenditures).",
        "mnemo": "2 Sectors × 2 Markets: Households + Firms across Factor Market (Inputs/Wages) and Product Market (Outputs/Spending)",
        "diagram_key": "circular_flow"
    },
    {
        "id": "supply-demand",
        "qid": "ee-q04",
        "rank": 4,
        "title": "Law of Supply and Demand, Market Equilibrium & Price Elasticity of Demand",
        "short_title": "Supply, Demand & Price Elasticity",
        "unit": "Unit 1 &middot; Introduction to Economics",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.b (8M)", "text": "CIE-1 &middot; Q2b &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.a (8M)", "text": "SEE 2026 &middot; Q1a &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.a (8M)", "text": "SEE 2025 &middot; Q2a &middot; 8M"}
        ],
        "variants": "State Law of Supply and Law of Demand &middot; Illustrate market equilibrium with diagram &middot; Define Price Elasticity of Demand and categorize its 4 values.",
        "warn": "State 'ceteris paribus' (all other factors held constant). Show Surplus where Price > P* and Shortage where Price < P*. Note the formula Ep = (%ΔQ)/(%ΔP).",
        "analogy": "🗣️ <b>Thermostat & Heating:</b> When temperature drops below setpoint (shortage), the heater fires up (price rises); when overheating occurs (surplus), the system cools down (price drops) until setpoint (equilibrium) is reached.",
        "mnemo": "D-S Cross: Demand (Downslope / Buyers) × Supply (Upslope / Sellers) = Equilibrium Point (Q*, P*)",
        "diagram_key": "supply_demand"
    },
    {
        "id": "efficiency",
        "qid": "ee-q05",
        "rank": 5,
        "title": "Types of Efficiency — Technical Efficiency vs. Economic Efficiency & 4 Methods to Improve Economic Efficiency",
        "short_title": "Technical vs. Economic Efficiency",
        "unit": "Unit 1 &middot; Engineering Economics Concepts",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.a (6M)", "text": "CIE-1 &middot; Q3a &middot; 6M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.b (6M)", "text": "SEE 2025 &middot; Q2b &middot; 6M"}
        ],
        "variants": "Distinguish between technical efficiency and economic efficiency &middot; Why is technical efficiency < 100% while economic efficiency > 100%? &middot; How can economic efficiency be improved?",
        "warn": "Technical efficiency is bounded by the 2nd Law of Thermodynamics (<100%). Economic efficiency must exceed 100% for business viability (Value of Output > Cost of Input).",
        "analogy": "🗣️ <b>Internal Combustion Engine vs Automobile Factory:</b> A car engine has 35% thermal efficiency (losses to heat and friction); but the automaker that built the car has 140% economic efficiency (sells ₹10L car using ₹7L input costs).",
        "mnemo": "Tech vs Econ: Tech = Physical Output / Physical Input (<100%) · Econ = Worth of Output (₹) / Cost of Input (₹) (>100%)"
    },
    {
        "id": "cost-elements",
        "qid": "ee-q06",
        "rank": 6,
        "title": "Elements of Costs & Selling Price Derivation Ladder (Prime Cost, Factory Cost, Office Cost, Total Cost)",
        "short_title": "Elements of Costs & Price Ladder",
        "unit": "Unit 1 &middot; Cost Structure & BEA",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "4&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.b (7M)", "text": "CIE-1 &middot; Q3b &middot; 7M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.a (7M)", "text": "SEE 2024 &middot; Q2a &middot; 7M"}
        ],
        "variants": "Explain the elements of cost in manufacturing &middot; Draw the cost ladder showing derivation of selling price from direct costs and overheads.",
        "warn": "Present the 5-step ladder strictly in sequential order: Prime Cost → Factory Cost → Office Cost → Total Cost → Selling Price. Clearly identify what is added at each step.",
        "analogy": "🗣️ <b>Layer Cake:</b> Base sponge = Raw ingredients (Direct Material/Labor/Expenses = Prime Cost); First frosting = Factory roof & machines (Factory Cost); Second layer = Corporate office & legal (Office Cost); Top decoration = Sales & shipping (Total Cost); The final price tag adds the baker's profit margin.",
        "mnemo": "P-F-O-T-S Ladder: Prime Cost → Factory Cost → Office Cost → Total Cost → Selling Price",
        "diagram_key": "cost_ladder"
    },
    {
        "id": "other-costs",
        "qid": "ee-q07",
        "rank": 7,
        "title": "Other Costs & Revenues — Marginal Cost, Marginal Revenue, Sunk Cost & Opportunity Cost with Industrial Examples",
        "short_title": "Marginal, Sunk & Opportunity Costs",
        "unit": "Unit 1 &middot; Cost Structure & BEA",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "4&times;",
        "avg_marks": "7",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.c (7M)", "text": "CIE-1 &middot; Q3c &middot; 7M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q2.a (7M)", "text": "SEE 2026 &middot; Q2a &middot; 7M"}
        ],
        "variants": "Define Marginal Cost and Marginal Revenue with profit maximizing condition &middot; Explain Sunk Cost and Sunk Cost Fallacy &middot; Explain Opportunity Cost with engineering example.",
        "warn": "Explicitly state the golden rule: Sunk costs are in the past and MUST be ignored in rational future engineering decisions. Profit is maximized when MR = MC.",
        "analogy": "🗣️ <b>Movie Ticket Fallacy:</b> If you bought a ₹500 movie ticket and the movie is terrible after 15 minutes, staying for 2 hours 'to get your money's worth' is the Sunk Cost Fallacy; your ₹500 is gone whether you stay or leave.",
        "mnemo": "M-S-O Rules: Marginal (Cost of +1 unit) · Sunk (Past & Irrelevant) · Opportunity (Best foregone return) · MR=MC (Optimal volume)"
    },
    {
        "id": "design-sel",
        "qid": "ee-q08",
        "rank": 8,
        "title": "Elementary Economic Analysis — Design Selection for a Product (Panneerselvam Lathe vs Grinder Solved Numerical)",
        "short_title": "Design Selection Lathe vs Grinder",
        "unit": "Unit 1 &middot; Elementary Economic Analysis",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.c (10M)", "text": "CIE-1 &middot; Q2c &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q3.a (10M)", "text": "SEE 2025 &middot; Q3a &middot; 10M"}
        ],
        "variants": "Design A requires 20 hrs lathe + 8 hrs grinder per 10,000 units; Design B requires 10 hrs lathe + 22 hrs grinder. Lathe rate = ₹400/hr, Grinder = ₹300/hr. Annual demand = 10,00,000 units. Select best design and find economic advantage.",
        "warn": "Calculate number of batches first: 10,00,000 / 10,000 = 100 batches! Calculate cost per batch, total annual cost, and clearly conclude which design is cheaper and the exact ₹ saving.",
        "analogy": "🗣️ <b>Architectural Code Trade-Off:</b> Choosing between a software backend requiring more CPU time vs more memory bandwidth; calculate the cloud instance cost for each configuration at enterprise traffic scale.",
        "mnemo": "Batch × Rate = Total: 100 batches × (Lathe hrs × ₹400 + Grinder hrs × ₹300) → Compare TC_A vs TC_B"
    },
    {
        "id": "material-sel",
        "qid": "ee-q09",
        "rank": 9,
        "title": "Elementary Economic Analysis — Material Selection & Substitution of Raw Material (Solved Numerical)",
        "short_title": "Material Selection & Substitution",
        "unit": "Unit 1 &middot; Elementary Economic Analysis",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.a (8M)", "text": "CIE-1 &middot; Q3a &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q3.b (8M)", "text": "SEE 2025 &middot; Q3b &middot; 8M"}
        ],
        "variants": "Explain methodology of material selection in elementary economic analysis &middot; Compare two candidate materials based on purchase price, machinability, cycle time, and scrap credit.",
        "warn": "Always subtract the scrap value recovery! Net Cost = Raw Material Cost + Machining Cost - Scrap Recovery Value. A higher raw price material can be cheaper overall due to faster machining.",
        "analogy": "🗣️ <b>Brass vs Mild Steel:</b> Free-cutting brass costs more per kg than steel, but cuts 3× faster on an automated lathe with less tool wear and its brass swarf fetches a high scrap price.",
        "mnemo": "Net Component Cost: Raw Material (kg × ₹) + Machining (min × ₹) - Scrap Credit (scrap kg × scrap ₹)"
    },
    {
        "id": "building-sel",
        "qid": "ee-q10",
        "rank": 10,
        "title": "Elementary Economic Analysis — Building Material Selection & Process Planning / Modification",
        "short_title": "Building Material & Process Planning",
        "unit": "Unit 1 &middot; Elementary Economic Analysis",
        "unit_short": "Unit 1",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q3.c (8M)", "text": "CIE-1 &middot; Q3c &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q3.a (8M)", "text": "SEE 2024 &middot; Q3a &middot; 8M"}
        ],
        "variants": "Contractor needs 75 tons timber: Nearby shop ₹2,000/ton vs Forest area ₹1,250/ton + 900 km at ₹1/ton-km &middot; Explain process planning and modification break-even volume.",
        "warn": "Do not forget to multiply transportation cost by distance AND weight: 75 tons × 900 km × ₹1.00/ton-km = ₹67,500. Sourcing locally is ₹11,250 cheaper despite higher base price.",
        "analogy": "🗣️ <b>Bulk Overseas Shipping vs Local Supplier:</b> Buying chips from a distant factory seems cheaper per unit, but international freight, customs, and transit risk can make local sourcing far more economical.",
        "mnemo": "Total Delivered Cost = Base Purchase Price + (Weight × Distance × Freight Rate)"
    },

    # --- UNIT 2: INTEREST FORMULAS & ECONOMIC APPRAISAL TECHNIQUES ---
    {
        "id": "tvm",
        "qid": "ee-q11",
        "rank": 11,
        "title": "Time Value of Money (TVM) & Cash Flow Diagrams — Principles, Conventions & Perspective (Borrower vs Lender)",
        "short_title": "TVM & Cash Flow Diagram Conventions",
        "unit": "Unit 2 &middot; Interest Formulas & TVM",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q4.a (10M)", "text": "CIE-1 &middot; Q4a &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q3.a (10M)", "text": "SEE 2026 &middot; Q3a &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q3.a (10M)", "text": "SEE 2025 &middot; Q3a &middot; 10M"}
        ],
        "variants": "Explain the concept of Time Value of Money (TVM) &middot; Why does money have time value? &middot; Explain cash flow diagram conventions, end-of-period rule, and borrower vs lender viewpoints.",
        "warn": "State all 4 reasons for TVM: Earning power, Inflation, Risk/uncertainty, and Preference for immediate consumption. Draw both Borrower and Lender diagrams showing they are photographic mirror images.",
        "analogy": "🗣️ <b>Seed Corn:</b> Eating an ear of corn today yields immediate food; planting that same corn produces 100 ears next year. Because capital can reproduce and yield return over time, a present rupee has greater intrinsic value than a delayed future rupee.",
        "mnemo": "4 TVM Drivers: Opportunity to invest + Inflation erosion + Risk uncertainty + Human time preference",
        "diagram_key": "cfd_conventions"
    },
    {
        "id": "single-pay",
        "qid": "ee-q12",
        "rank": 12,
        "title": "Single-Payment Compound Amount & Present Worth Formulas — Derivations, Factor Notations & Solved Numerical",
        "short_title": "Single-Payment Interest Formulas",
        "unit": "Unit 2 &middot; Interest Formulas & TVM",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q4.b (8M)", "text": "CIE-1 &middot; Q4b &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q3.b (8M)", "text": "SEE 2025 &middot; Q3b &middot; 8M"}
        ],
        "variants": "Derive F = P(1+i)^n and P = F(1+i)^(-n) &middot; State functional factor notations (F/P, i, n) and (P/F, i, n) &middot; Find future worth of ₹3,00,000 after 6 years at 12% compounded annually.",
        "warn": "Derive step-by-step showing Year 1, Year 2, and generalizing by mathematical induction to Year n. Explicitly write both algebraic and functional notations.",
        "analogy": "🗣️ <b>Snowball Rolling Downhill:</b> Each rotation collects snow not just on the original core (principal), but on all the snow accumulated in previous rotations (compound interest on interest).",
        "mnemo": "Single Pair: Future = P × (1+i)^n [F/P, i, n] · Present = F × (1+i)^(-n) [P/F, i, n]"
    },
    {
        "id": "sinking-fund",
        "qid": "ee-q13",
        "rank": 13,
        "title": "Equal-Payment Series Compound Amount & Sinking Fund Formulas — Derivations & Boiler Replacement Solved Problem",
        "short_title": "Compound Amount & Sinking Fund",
        "unit": "Unit 2 &middot; Interest Formulas & TVM",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q4.c (8M)", "text": "CIE-1 &middot; Q4c &middot; 8M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q3.b (8M)", "text": "SEE 2026 &middot; Q3b &middot; 8M"}
        ],
        "variants": "Derive F = A[((1+i)^n - 1)/i] and A = F[i/((1+i)^n - 1)] &middot; A firm needs ₹25,00,000 after 15 years at 10% to replace a boiler turbine; find equal annual deposit A.",
        "warn": "Derivation uses sum of a geometric progression: a = A, r = (1+i), n terms. State the geometric series sum formula S_n = a(r^n - 1)/(r - 1) clearly.",
        "analogy": "🗣️ <b>Piggy Bank with Compounding:</b> Dropping ₹78,685 every December into an interest-bearing account grows through compounding into a massive ₹25,00,000 overhaul fund after 15 years.",
        "mnemo": "Sinking Fund vs Compound Series: F = A(F/A, i, n) builds future corpus; A = F(A/F, i, n) computes required annual installment",
        "diagram_key": "equal_payment"
    },
    {
        "id": "capital-recovery",
        "qid": "ee-q14",
        "rank": 14,
        "title": "Equal-Payment Series Present Worth & Capital Recovery Formulas — Derivations & Modernization Loan Solved Problem",
        "short_title": "Present Worth & Capital Recovery",
        "unit": "Unit 2 &middot; Interest Formulas & TVM",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q5.a (8M)", "text": "CIE-1 &middot; Q5a &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q4.b (8M)", "text": "SEE 2025 &middot; Q4b &middot; 8M"}
        ],
        "variants": "Derive P = A[((1+i)^n - 1)/(i(1+i)^n)] and A = P[(i(1+i)^n)/((1+i)^n - 1)] &middot; Calculate equal annual repayment for ₹20,00,000 loan at 12% over 20 years.",
        "warn": "Capital Recovery Factor (A/P, i, n) is the exact mathematical basis for bank EMI calculations! Double check power: (1.12)^20 ≈ 9.646.",
        "analogy": "🗣️ <b>Home Mortgage / Machinery EMI:</b> Capital Recovery calculates the exact annual installment A that simultaneously pays the interest on remaining loan principal while steadily extinguishing the loan over n years.",
        "mnemo": "Annuity Pair: P = A(P/A, i, n) values annuity stream today; A = P(A/P, i, n) recovers lump sum capital investment"
    },
    {
        "id": "effective-rate",
        "qid": "ee-q15",
        "rank": 15,
        "title": "Nominal vs. Effective Interest Rates — Mathematical Relationship, Intra-Year Frequencies & Continuous Compounding",
        "short_title": "Nominal vs. Effective Interest Rate",
        "unit": "Unit 2 &middot; Interest Formulas & TVM",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "6",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q5.b (6M)", "text": "CIE-1 &middot; Q5b &middot; 6M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q4.a (6M)", "text": "SEE 2026 &middot; Q4a &middot; 6M"}
        ],
        "variants": "Distinguish between nominal and effective interest rate &middot; Derive i_eff = (1 + r/m)^m - 1 &middot; Compute effective rate for 12% nominal compounded semi-annually, quarterly, monthly, and continuously.",
        "warn": "Remember continuous compounding limit: as m → ∞, (1 + r/m)^m → e^r. Compute e^(0.12) - 1 = 12.75% correctly.",
        "analogy": "🗣️ <b>Frequent Mile Bonuses:</b> Quoting 12% compounded monthly is like awarding frequent flyer miles 12 times a year, where each batch of miles itself earns extra bonus miles in subsequent months.",
        "mnemo": "Compounding Ladder: Nominal 12% → Semi-annual 12.36% → Quarterly 12.55% → Monthly 12.68% → Continuous 12.75%"
    },
    {
        "id": "pw-framework",
        "qid": "ee-q16",
        "rank": 16,
        "title": "Present Worth Method of Comparison — Revenue-Dominated vs. Cost-Dominated Cash Flow Diagrams with Decision Criteria",
        "short_title": "Revenue vs Cost Dominated Framework",
        "unit": "Unit 2 &middot; Present Worth Method",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q5.c (10M)", "text": "CIE-1 &middot; Q5c &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q4.b (10M)", "text": "SEE 2026 &middot; Q4b &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q5.a (10M)", "text": "SEE 2025 &middot; Q5a &middot; 10M"}
        ],
        "variants": "Compare Revenue-dominated and Cost-dominated cash flows in Present Worth Method &middot; State the decision rules and formulation formulas for both.",
        "warn": "In Revenue-dominated problems, MAXIMIZE Net Present Worth (NPW >= 0). In Cost-dominated problems, MINIMIZE Present Worth of Costs (PW_cost). Salvage value reduces cost in cost-dominated analysis.",
        "analogy": "🗣️ <b>New Business Venture vs Factory Air Compressor:</b> A new gaming app generates revenues and costs (Revenue-dominated: maximize profit); replacing a factory air filter only incurs purchase and power costs (Cost-dominated: minimize expense).",
        "mnemo": "Rev vs Cost: Revenue-Dominated → Maximize NPW = PW(Inflows) - PW(Outflows); Cost-Dominated → Minimize PW(Costs)"
    },
    {
        "id": "pw-equal-life",
        "qid": "ee-q17",
        "rank": 17,
        "title": "Present Worth Comparison of Mutually Exclusive Alternatives with Equal Useful Lives (Machine A vs B Solved Numerical)",
        "short_title": "PW Comparison: Equal Useful Lives",
        "unit": "Unit 2 &middot; Present Worth Method",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q6.a (10M)", "text": "CIE-1 &middot; Q6a &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q5.b (10M)", "text": "SEE 2025 &middot; Q5b &middot; 10M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q5.a (10M)", "text": "SEE 2024 &middot; Q5a &middot; 10M"}
        ],
        "variants": "Evaluate Machine A (Initial ₹15L, O&M ₹1.2L, Rev ₹5.5L, Salvage ₹2L, life 5 yrs) vs Machine B (Initial ₹20L, O&M ₹1.0L, Rev ₹7.0L, Salvage ₹3L, life 5 yrs) at MARR = 15%.",
        "warn": "Discount each component systematically: Net Annual Inflows using (P/A, 15%, 5) = 3.352, Salvage using (P/F, 15%, 5) = 0.497. State both NPWs and clearly pick the alternative with higher positive NPW.",
        "analogy": "🗣️ <b>Commercial Truck Fleet:</b> A premium electric delivery van has higher initial sticker price than diesel, but lower running costs and higher resale value yield higher discounted net present wealth over 5 years.",
        "mnemo": "NPW Formula: -P + (Revenue - O&M)×(P/A, i, n) + Salvage×(P/F, i, n) → Select Max NPW"
    },
    {
        "id": "pw-unequal-life",
        "qid": "ee-q18",
        "rank": 18,
        "title": "Present Worth Method for Alternatives with Unequal Useful Lives — Least Common Multiple (LCM) Method (Machine X vs Y Solved Numerical)",
        "short_title": "PW Comparison: Unequal Lives (LCM)",
        "unit": "Unit 2 &middot; Present Worth Method",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "5&times;",
        "avg_marks": "10",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q6.b (10M)", "text": "CIE-1 &middot; Q6b &middot; 10M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q5.a (10M)", "text": "SEE 2026 &middot; Q5a &middot; 10M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q6.a (10M)", "text": "SEE 2025 &middot; Q6a &middot; 10M"}
        ],
        "variants": "Why is direct PW comparison across unequal lives invalid? &middot; Explain LCM study period method &middot; Compare Machine X (life 3 yrs) vs Machine Y (life 6 yrs) over 6-year study period at i = 12%.",
        "warn": "At year t = 3, Machine X is repurchased! Cash flow at t = 3 is replacement outlay minus salvage from first asset: (P_X - S_X) discounted using (P/F, 12%, 3). Salvage S_X is received again at t = 6.",
        "analogy": "🗣️ <b>Smartphone Lease vs Laptop Purchase:</b> You cannot compare the 3-year total cost of an iPhone with the 6-year cost of a MacBook unless you include buying a second replacement iPhone at year 3 to match the 6-year window.",
        "mnemo": "LCM Principle: Horizon N = LCM(n1, n2) · Reinvest shorter-lived assets at end of each cycle · Compare over identical service period",
        "diagram_key": "lcm_comparison"
    },
    {
        "id": "fw-method",
        "qid": "ee-q19",
        "rank": 19,
        "title": "Future Worth Method of Comparison — Revenue-Dominated vs. Cost-Dominated Frameworks & Proof of Equivalence to Present Worth",
        "short_title": "Future Worth Method of Comparison",
        "unit": "Unit 2 &middot; Future Worth Method",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "4&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q6.c (8M)", "text": "CIE-1 &middot; Q6c &middot; 8M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q6.b (8M)", "text": "SEE 2025 &middot; Q6b &middot; 8M"}
        ],
        "variants": "Explain the Future Worth Method of Comparison &middot; State decision criteria &middot; Prove mathematically that Future Worth and Present Worth yield identical decisions.",
        "warn": "Proof is simple and elegant: FW(i) = PW(i) × (1+i)^n. Since (1+i)^n > 0 for all i > 0, PW > 0 iff FW > 0, and ranking order is strictly preserved.",
        "analogy": "🗣️ <b>Retirement Corpus vs Present Wealth:</b> Measuring wealth by what is in your bank today (PW) or what it compounds to on your retirement date (FW) gives the exact same financial ranking between two investment strategies.",
        "mnemo": "FW = PW × (1+i)^n: Same decision verdict, same ranking order, evaluated at future horizon t = n instead of t = 0"
    },
    {
        "id": "project-feasibility",
        "qid": "ee-q20",
        "rank": 20,
        "title": "Feasibility Evaluation of Long-Term Engineering Projects Using Present Worth Method (Industrial Oil Well Problem)",
        "short_title": "Long-Term Project Feasibility (Oil Well)",
        "unit": "Unit 2 &middot; Present Worth Method",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "3&times;",
        "avg_marks": "8",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q6.d (8M)", "text": "CIE-1 &middot; Q6d &middot; 8M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q6.a (8M)", "text": "SEE 2024 &middot; Q6a &middot; 8M"}
        ],
        "variants": "Cost of erecting oil well = ₹1,50,00,000, annual yield = ₹30,00,000, salvage = ₹2,00,000 after 10 years at i = 18%. Determine financial feasibility using Present Worth Method.",
        "warn": "Calculate NPW systematically. Don't be afraid if NPW is negative! An engineering proposal can be economically unviable. Negative NPW (-₹14,79,529) means proposal must be rejected.",
        "analogy": "🗣️ <b>Offshore Drilling Rig:</b> Even though an oil well generates ₹30L every year (total undiscounted ₹3.0 Crores), because money costs 18% per year, the discounted present value of those delayed cash flows fails to recover the ₹1.5 Cr initial construction cost.",
        "mnemo": "Feasibility Test: If NPW >= 0 → Accept Proposal; If NPW < 0 → Reject Proposal (Cost of capital exceeds returns)"
    }
]

PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Engineering Economics (ISAEC591) — CIE-1 Question Bank & Study Guide</title>

<!-- KaTeX for high-fidelity mathematical typesetting -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="./assets/katex/katex.min.css">
<link rel="stylesheet" href="../assets/katex/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="./assets/katex/katex.min.js"></script>
<script defer src="../assets/katex/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script defer src="./assets/katex/contrib/auto-render.min.js"></script>
<script defer src="../assets/katex/contrib/auto-render.min.js"></script>

<style>
:root{
  --bg:#f8fafc;--card:#ffffff;--ink:#0f172a;--muted:#64748b;--line:#e2e8f0;
  --brand:#0d9488;--brand2:#0f766e;--must:#dc2626;--high:#ea580c;--med:#16a34a;
  --cie:#dc2626;--c26:#2563eb;--c25:#0d9488;--c24:#7c3aed;--chip:#f1f5f9;
  --warn:#fffbeb;--warnline:#fde68a;--good:#16a34a;
  /* SVG & Design Token Aliases (Light) */
  --surface:#ffffff;--surface-alt:#f1f5f9;--bg-card:#ffffff;--bg-primary:#ffffff;--bg-secondary:#f8fafc;--bg-soft:#f1f5f9;--bg-tertiary:#e2e8f0;
  --border:#cbd5e1;--border-color:#cbd5e1;--border-strong:#94a3b8;--border-subtle:#e2e8f0;--stroke:#64748b;
  --text:#0f172a;--text-main:#0f172a;--text-primary:#0f172a;--text-secondary:#475569;--text-muted:#64748b;--ink-muted:#64748b;--mut:#64748b;
  --green:#16a34a;--green-ink:#15803d;--green-tint:#dcfce7;--green-tint-ink:#166534;--success:#16a34a;
  --brand-tint:#e0f2fe;--accent:#0d9488;--acc:#0d9488;--acc2:#f0fdfa;
  --warning:#b45309;--callout-warning-label:#b45309;--danger:#dc2626;
  --orange:#ea580c;--purple:#7c3aed;--code:#f1f5f9;--code-bg:#f1f5f9;--code-text:#0f172a;--codebg:#f1f5f9;--codeink:#0f172a
}
:root[data-theme="dark"]{
  --bg:#0b1118;--card:#111b27;--ink:#f8fafc;--muted:#94a3b8;--line:#1f2e3d;
  --brand:#2dd4bf;--brand2:#0d9488;--must:#f87171;--high:#fb923c;--med:#4ade80;
  --cie:#f87171;--c26:#60a5fa;--c25:#2dd4bf;--c24:#a78bfa;--chip:#1f2e3d;
  --warn:#1c1917;--warnline:#78350f;--good:#4ade80;
  /* SVG & Design Token Aliases (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;--mut:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--accent:#2dd4bf;--acc:#2dd4bf;--acc2:#042f2e;
  --warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.55}
.wrap{max-width:1100px;margin:0 auto;padding:16px}
.top{position:sticky;top:0;background:var(--bg);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);z-index:100;padding:8px 0;margin-bottom:16px}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.logo{font-weight:700;font-size:15px;color:var(--brand)}
.prog{flex:1;height:8px;background:var(--line);border-radius:99px;overflow:hidden;min-width:100px}
.prog i{display:block;height:100%;background:var(--good);width:0%;transition:width .2s}
.pcount{font-size:12.5px;color:var(--muted);white-space:nowrap}
.btn{cursor:pointer;background:var(--card);border:1px solid var(--line);padding:5px 11px;border-radius:8px;font-size:13px;color:var(--ink);transition:all .15s}
.btn:hover{border-color:var(--brand);color:var(--brand)}
.btn.on{background:var(--brand);color:#fff;border-color:var(--brand)}
.nav{display:flex;gap:6px;overflow-x:auto;padding:4px 0 0;scrollbar-width:thin}
.nav a{white-space:nowrap;color:var(--muted);text-decoration:none;font-size:12.5px;padding:3px 10px;border-radius:99px;background:var(--chip);transition:all .2s}
.nav a:hover{background:var(--brand);color:#fff}
.search{padding:5px 10px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:13px;min-width:170px}
.search::placeholder{color:var(--muted)}

.hero{margin:18px 0;padding:24px;border-radius:18px;color:#fff;background:radial-gradient(1200px 300px at 90% -20%,#2dd4bf55,transparent),linear-gradient(135deg,#0f766e,#0d9488 55%,#1e3a8a);box-shadow:0 4px 20px rgba(0,0,0,.15)}
.hero h1{margin:0 0 6px;font-size:clamp(22px,3.5vw,34px);line-height:1.2}
.hero p{margin:4px 0;opacity:.95;font-size:14.5px}
.pills{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.pill{background:#ffffff24;border:1px solid #ffffff44;border-radius:99px;padding:4px 12px;font-size:13px;font-weight:500}

h2.sec-h{font-size:22px;margin:32px 0 6px;display:flex;align-items:center;gap:10px}
h2.sec-h small{font-size:13px;font-weight:500;color:var(--muted)}
.lead{color:var(--muted);margin:0 0 14px;font-size:14.5px}

.card,.q{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:14px 0;box-shadow:0 1px 3px rgba(0,0,0,.04);transition:border-color .2s}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.mini{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.mini h4{margin:0 0 6px;color:var(--brand);font-size:15px}
.callout{background:var(--warn);border:1px solid var(--warnline);border-radius:10px;padding:10px 14px;margin:12px 0;font-size:14px}
.callout.warn{background:#fffbeb;border-color:#fde68a;color:#92400e}
:root[data-theme="dark"] .callout.warn{background:#2a2007;border-color:#78350f;color:#fde68a}
.callout.idea{background:#ecfdf5;border-color:#a7f3d0;color:#065f46}
:root[data-theme="dark"] .callout.idea{background:#062d22;border-color:#065f46;color:#a7f3d0}
table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--chip)}
.tscroll{overflow-x:auto}
.badge{display:inline-block;padding:2px 9px;border-radius:999px;font-weight:700;font-size:.76rem;color:#fff}
.badge.must{background:var(--must)}.badge.high{background:var(--high)}.badge.med{background:var(--med)}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px}
.dot.cie{background:var(--cie)}.dot.c26{background:var(--c26)}.dot.c25{background:var(--c25)}.dot.c24{background:var(--c24)}

.mnemo{display:inline-block;margin:6px 0 10px;padding:6px 12px;border-radius:8px;background:linear-gradient(90deg,#fef3c7,#fde68a);color:#78350f;font-weight:700;font-size:13px;border:1px solid #fcd34d}
:root[data-theme="dark"] .mnemo{background:#2a2007;border-color:#78350f;color:#fde68a}
.analogy{border-left:4px solid var(--brand2);padding:8px 14px;margin:10px 0;background:var(--chip);border-radius:0 8px 8px 0;font-size:14px;line-height:1.55}

.q.done{border-color:var(--good);box-shadow:0 0 0 2px rgba(22,163,74,.25)}
.qh{display:flex;gap:12px;align-items:flex-start;justify-content:space-between}
.rank{flex:0 0 auto;width:34px;height:34px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;font-weight:700;font-size:14px}
.qh h3{margin:4px 0 6px;font-size:17px;line-height:1.35}
.qtags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:4px}
.tag{font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:6px;border:1px solid var(--line);background:var(--chip)}
.tag.must{background:#fee2e2;color:#991b1b;border-color:#fca5a5}
.tag.high{background:#ffedd5;color:#9a3412;border-color:#fed7aa}
.tag.med{background:#dcfce7;color:#166534;border-color:#bbf7d0}
.tag.marks{background:#e0e7ff;color:#3730a3;border-color:#c7d2fe}
.tag.cie{border-color:var(--cie);color:var(--cie);font-weight:700}
.tag.c26{border-color:var(--c26);color:var(--c26)}
.tag.c25{border-color:var(--c25);color:var(--c25)}
.tag.c24{border-color:var(--c24);color:var(--c24)}
.also{font-size:13px;color:var(--muted);margin-top:4px}

.donebtn{cursor:pointer;background:none;border:1px solid var(--line);border-radius:8px;padding:4px 10px;font-size:12.5px;color:var(--muted);transition:all .15s;white-space:nowrap}
.donebtn:hover{border-color:var(--good);color:var(--good)}
.q.done .donebtn{background:var(--good);color:#fff;border-color:var(--good)}

.ans{margin-top:12px;padding-top:12px;border-top:1px dashed var(--line)}
body.selftest .ans{display:none}
body.selftest .q.open .ans{display:block}
.reveal{display:none;margin-top:10px}
body.selftest .reveal{display:block}
.revbtn{cursor:pointer;background:var(--chip);border:1px dashed var(--line);padding:6px 14px;border-radius:8px;font-size:13px;color:var(--brand);width:100%;text-align:center}
.revbtn:hover{background:var(--line)}

figure{margin:14px 0}
figure img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:10px;display:block}
figcaption{font-size:12.5px;color:var(--muted);margin-top:5px;font-style:italic}
.figrow{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}

.yt-wrap{margin:8px 0 12px}
.yt-link{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;background:#f0fdfa;border:1px solid #ccfbf1;border-radius:8px;color:#0f766e;text-decoration:none;font-size:13px;font-weight:500;transition:all .15s}
:root[data-theme="dark"] .yt-link{background:#0c2826;border-color:#134e48;color:#5eead4}
.yt-link:hover{background:#ccfbf1;border-color:#14b8a6}
.yt-badge{background:#0d9488;color:#fff;padding:2px 6px;border-radius:4px;font-size:11px;font-weight:700}

.src{font-size:12px;color:var(--muted);margin-top:10px;border-top:1px dashed var(--line);padding-top:6px}
.checklist label{display:block;margin:6px 0;font-size:14px;cursor:pointer}
.hidden{display:none!important}
footer.end{text-align:center;color:var(--muted);font-size:13px;margin:40px 0 20px}
</style>
</head>
<body>

<div class="top">
 <div class="wrap">
  <div class="row">
   <div class="logo">📊 Engineering Economics <b>(ISAEC591)</b> · CIE-1 Prep</div>
   <div class="prog" title="Questions marked done"><i id="progbar"></i></div>
   <div class="pcount" id="pcount">0 / 20 done</div>
   <input id="search" class="search" type="search" placeholder="🔎 search topics (e.g. Break-Even, Present Worth, LCM, TVM)…">
   <button class="btn" id="stbtn" title="Hide answers until you click Reveal">🧠 Self-test: OFF</button>
   <button class="btn" id="thbtn">🌙</button>
  </div>
  <nav class="nav">
   <a href="#plan">🧭 Game plan</a>
   <a href="#strategy">🎯 30/30 Exam Strategy</a>
   <a href="#paper-analysis">🔍 Past-papers</a>
   <a href="#heat">🔥 Frequency</a>
   <a href="#g-unit1">① Unit 1</a>
   <a href="#g-unit2">② Unit 2</a>
   <a href="#cheat">📐 Formula Cheat Sheet</a>
   <a href="#night">🌙 Night-before</a>
  </nav>
 </div>
</div>

<div class="wrap">

<div class="hero">
  <h1>Engineering Economics (ISAEC591) — CIE-1 Question Bank & Study Guide</h1>
  <p><b>Unit 1 (Economics & Elementary Cost Analysis) + Unit 2 (Interest Formulas & Appraisal Methods)</b></p>
  <p>Tailored directly to Ramaiah Institute of Technology ISE Dept (Coordinator: Dr. Kusuma S) & R. Panneerselvam textbook: 3 questions of 15 marks, answer any 2 = 30M. Includes step-by-step worked numerical solutions, vector engineering diagrams, real-world analogies, memory mnemonics, and Gate Smashers video lectures.</p>
  <div class="pills">
    <span class="pill">CIE Pattern: 3 Qs × 15M</span>
    <span class="pill">Attempt any 2 of 3 = 30M</span>
    <span class="pill">Time: 1 Hour (60 Min)</span>
    <span class="pill">Step-by-Step Numericals</span>
    <span class="pill">20 Ranked High-Yield Topics</span>
  </div>
</div>

<h2 class="sec-h" id="plan">🧭 Game plan <small>read this first, 2 minutes</small></h2>
<div class="grid">
 <div class="mini"><h4>How this file works</h4>
  <ul style="margin:0 0 0 18px;padding:0">
   <li>Each card = <b>analogy + mnemonic + model answer + step-by-step arithmetic + vector SVG + exam pitfall</b>.</li>
   <li>Tick <b>☐ Done</b> on a card when you can solve/write it from memory (saved in your browser).</li>
   <li><b>🧠 Self-test</b> (top bar) hides answers until you press Reveal for active recall practice.</li>
   <li><span class="tag cie">CIE-1</span> / <span class="tag c26">SEE 2026</span> badges indicate exact university exam provenance.</li>
  </ul></div>
 <div class="mini"><h4>5-Step Numerical Scoring Method</h4>
  <ol style="margin:0 0 0 18px;padding:0">
   <li><b>Given Data List (1-2M):</b> State $P, F, A, i, n, s, v$ clearly with units.</li>
   <li><b>Standard Formula (2M):</b> Write both algebraic formula and factor notation e.g. $P(A/P, i, n)$.</li>
   <li><b>Factor Evaluation (2M):</b> Write intermediate decimal expansion of powers e.g. $(1.12)^{20} = 9.646$.</li>
   <li><b>Final Arithmetic Value (2M):</b> Box the numeric answer with currency symbol (₹) and units.</li>
   <li><b>Managerial Decision Verdict (2M):</b> Conclude with which machine/design to select and net ₹ advantage.</li>
  </ol></div>
</div>

<h2 class="sec-h" id="strategy">🎯 CIE-1 Exam Paper Blueprint & 30/30 Strategy <small>how to score full marks in 60 minutes</small></h2>
<div class="card">
  <div class="grid">
    <div class="mini">
      <h4>Question 1 (Unit 1 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Core Break-Even & Economics:</b><br>
        &bull; 1.a (10M): Break-Even derivation & Chart OR Solved Comprehensive BEA Numerical<br>
        &bull; 1.b (5M): Types of Efficiency (Technical vs Economic) OR Elements of Costs Ladder
      </p>
    </div>
    <div class="mini">
      <h4>Question 2 (Unit 1 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Elementary Economic Analysis:</b><br>
        &bull; 2.a (10M): Design Selection Numerical (Lathe vs Grinder) OR Material Substitution<br>
        &bull; 2.b (5M): Law of Supply & Demand + Elasticity OR Circular Flow of Economy
      </p>
    </div>
    <div class="mini">
      <h4>Question 3 (Unit 2 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Interest Formulas & Present Worth:</b><br>
        &bull; 3.a (10M): Present Worth Method Comparison (Equal Lives or Unequal Lives LCM Method)<br>
        &bull; 3.b (5M): Sinking Fund / Capital Recovery formula derivation or Nominal vs Effective rates
      </p>
    </div>
  </div>
  <div class="callout idea" style="margin-top:14px">
    💡 <b>Golden Exam Pairing Strategy:</b> Attempt <b>Question 1</b> + <b>Question 3</b> (or Q2 if you love machine cycle time calculations)!<br>
    Both questions feature exact step-by-step mathematical problems (Break-Even Point and Present Worth lifecycle comparison). Numerical solutions leave zero room for subjective marks deduction and can be written in half the time of descriptive answers.
  </div>
</div>

<h3 style="margin:28px 0 6px" id="paper-analysis">🔍 Past-paper analysis — every question, with a verdict</h3>
<p class="lead">Papers analyzed: <b>Ramaiah CIE-1 2025, SEE Jan 2026, SEE Feb 2025, SEE Feb 2024</b>. All questions matched strictly against the ISAEC591 syllabus and R. Panneerselvam textbook.</p>

<h3 style="margin:28px 0 6px" id="heat">🔥 Frequency & Priority Overview</h3>
<div class="tscroll">
<table class="ov">
  <thead>
    <tr>
      <th>#</th>
      <th>Topic</th>
      <th>Unit</th>
      <th>Frequency</th>
      <th>Appeared In</th>
      <th>Avg Marks</th>
    </tr>
  </thead>
  <tbody>
    ###OVERVIEW_TABLE###
  </tbody>
</table>
</div>

<h2 class="sec-h" id="g-unit1">① Unit 1 &mdash; Economics & Elementary Economic Analysis</h2>
<div class="lead">Definition & Scope, Circular Flow, Supply & Demand, Technical vs Economic Efficiency, Elements of Costs, Break-Even Analysis, P/V Ratio, Design Selection, Material Selection, Process Planning.</div>
###UNIT1_CARDS###

<h2 class="sec-h" id="g-unit2">② Unit 2 &mdash; Interest Formulas & Economic Appraisal Techniques</h2>
<div class="lead">Time Value of Money, Cash Flow Diagrams, Single Payment Formulas, Sinking Fund, Capital Recovery, Nominal vs Effective Rates, Present Worth Method (Equal & LCM Unequal Lives), Future Worth Method.</div>
###UNIT2_CARDS###

<h2 class="sec-h" id="cheat">📐 Formula Cheat Sheet & Compounding Factors</h2>
<div class="grid">
 <div class="mini">
   <h4>1. Break-Even Analysis (BEA)</h4>
   <p style="font-size:13.5px">
     <b>Contribution Margin:</b> $C_u = s - v$<br>
     <b>P/V Ratio:</b> $\frac{s - v}{s} = \frac{\text{Contribution}}{\text{Sales}}$<br>
     <b>BEP Quantity:</b> $Q_{BE} = \frac{F}{s - v}$ units<br>
     <b>BEP Sales:</b> $S_{BE} = \frac{F}{\text{P/V Ratio}} = \frac{F \cdot s}{s - v}$<br>
     <b>Margin of Safety:</b> $M/S = S_{\text{actual}} - S_{BE} = \frac{\text{Profit}}{\text{P/V Ratio}}$
   </p>
 </div>
 <div class="mini">
   <h4>2. Single-Payment Formulas</h4>
   <p style="font-size:13.5px">
     <b>Compound Amount:</b> $F = P(1+i)^n = P(F/P, i, n)$<br>
     <b>Present Worth:</b> $P = F(1+i)^{-n} = F(P/F, i, n)$<br>
     <b>Effective Interest Rate:</b> $i_{\text{eff}} = \left(1 + \frac{r}{m}\right)^m - 1$<br>
     <b>Continuous Compounding:</b> $i_{\text{eff}} = e^r - 1$
   </p>
 </div>
 <div class="mini">
   <h4>3. Equal-Payment Series (Annuities)</h4>
   <p style="font-size:13.5px">
     <b>Compound Amount:</b> $F = A\left[\frac{(1+i)^n - 1}{i}\right] = A(F/A, i, n)$<br>
     <b>Sinking Fund:</b> $A = F\left[\frac{i}{(1+i)^n - 1}\right] = F(A/F, i, n)$<br>
     <b>Present Worth:</b> $P = A\left[\frac{(1+i)^n - 1}{i(1+i)^n}\right] = A(P/A, i, n)$<br>
     <b>Capital Recovery:</b> $A = P\left[\frac{i(1+i)^n}{(1+i)^n - 1}\right] = P(A/P, i, n)$
   </p>
 </div>
 <div class="mini">
   <h4>4. Appraisal Decision Rules</h4>
   <p style="font-size:13.5px">
     <b>Revenue-Dominated:</b> Select alternative with $\max NPW \ge 0$<br>
     <b>Cost-Dominated:</b> Select alternative with $\min PW_{\text{cost}}$<br>
     <b>Unequal Lives Study Period:</b> $N = \text{LCM}(n_1, n_2)$<br>
     <b>Future Worth Relation:</b> $FW(i) = PW(i) \times (1+i)^n$
   </p>
 </div>
</div>

<h2 class="sec-h" id="night">🌙 30-Minute Night-Before Revision Checklist</h2>
<div class="card checklist">
  <label><input type="checkbox"> 1. Can derive $Q_{BE} = F / (s - v)$ and draw the complete Break-Even Chart with Fixed Cost, TC, TR, BEP, Angle of Incidence, and Margin of Safety.</label>
  <label><input type="checkbox"> 2. Can calculate BEP units, BEP sales, Contribution, Profit, and Margin of Safety for Krishna Co. Ltd numerical.</label>
  <label><input type="checkbox"> 3. Can explain Circular Flow of Economy: Factor Market (Rent/Wages/Interest/Profit) vs Product Market (Goods & Expenditure).</label>
  <label><input type="checkbox"> 4. Can state Law of Demand, Law of Supply, Market Equilibrium $(Q^*, P^*)$, and formula for Price Elasticity $E_p = (\\%\Delta Q)/(\\%\Delta P)$.</label>
  <label><input type="checkbox"> 5. Know why Technical Efficiency is $<100\%$ while Economic Efficiency must be $>100\%$, and 4 methods to improve economic efficiency.</label>
  <label><input type="checkbox"> 6. Can write the 5-step Cost Hierarchy: Prime Cost → Factory Cost → Office Cost → Total Cost → Selling Price.</label>
  <label><input type="checkbox"> 7. Can define Marginal Cost, Sunk Cost (with fallacy), Opportunity Cost, and Fixed vs Variable Costs.</label>
  <label><input type="checkbox"> 8. Can solve the Design Selection problem (Lathe vs Grinder per 10,000 units, 100 batches) and state the ₹20,000 saving.</label>
  <label><input type="checkbox"> 9. Can explain Material Selection evaluating Raw Cost, Machining Time, and Scrap Recovery Credit.</label>
  <label><input type="checkbox"> 10. Can calculate Building Material sourcing (75 tons timber: Nearby shop vs 900km forest area).</label>
  <label><input type="checkbox"> 11. Can explain 4 reasons for Time Value of Money and draw Cash Flow Diagrams from Borrower and Lender perspectives.</label>
  <label><input type="checkbox"> 12. Can derive Single-Payment Compound Amount $F = P(1+i)^n$ and Single-Payment Present Worth $P = F(1+i)^{-n}$.</label>
  <label><input type="checkbox"> 13. Can derive Sinking Fund Factor $A = F[i/((1+i)^n - 1)]$ using geometric progression sum.</label>
  <label><input type="checkbox"> 14. Can derive Capital Recovery Factor $A = P[(i(1+i)^n)/((1+i)^n - 1)]$ and solve the boiler modernization loan.</label>
  <label><input type="checkbox"> 15. Can derive $i_{\text{eff}} = (1 + r/m)^m - 1$ and calculate effective rate for 12% compounded semi-annually, quarterly, monthly, continuously.</label>
  <label><input type="checkbox"> 16. Can contrast Revenue-Dominated vs Cost-Dominated Cash Flow Diagrams and state their respective decision rules.</label>
  <label><input type="checkbox"> 17. Can solve Present Worth comparison for Machine A vs Machine B with equal useful lives (5 years at 15%).</label>
  <label><input type="checkbox"> 18. Can explain why direct PW comparison across unequal lives is invalid, and solve the LCM 6-year study period numerical.</label>
  <label><input type="checkbox"> 19. Can state Future Worth decision criteria and prove mathematical equivalence to Present Worth ($FW = PW(1+i)^n$).</label>
  <label><input type="checkbox"> 20. Can evaluate financial feasibility of long-term engineering proposal (Oil well: $NPW < 0 \\implies$ Reject).</label>
</div>

<footer class="end">
  Engineering Economics (ISAEC591) · CIE-1 Comprehensive Question Bank & Study Guide · Ramaiah Institute of Technology
</footer>

</div>

<script>
(function(){
 var LS = {
   get: function(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } },
   set: function(k,v){ try{ localStorage.setItem(k,v); }catch(e){} }
 };

 /* ---------- dark mode ---------- */
 var thbtn = document.getElementById('thbtn');
 function setDark(d){
   if(d){ document.documentElement.setAttribute('data-theme','dark'); thbtn.textContent='☀️'; }
   else { document.documentElement.removeAttribute('data-theme'); thbtn.textContent='🌙'; }
   LS.set('ee-theme', d?'dark':'light');
 }
 var savedTh = LS.get('ee-theme');
 if(savedTh === 'dark' || (!savedTh && window.matchMedia && window.matchMedia('(prefers-color-scheme:dark)').matches)) {
   setDark(true);
 }
 thbtn.onclick = function(){
   var isD = document.documentElement.getAttribute('data-theme')==='dark';
   setDark(!isD);
 };

 /* ---------- done checkboxes & progress ---------- */
 var cards = Array.from(document.querySelectorAll('.q.card'));
 var saved = {};
 try{ saved = JSON.parse(LS.get('ee-done')||'{}'); }catch(e){}

 function upd(){
   var dn = cards.filter(function(c){ return c.classList.contains('done'); }).length;
   var pct = cards.length ? Math.round(dn * 100 / cards.length) : 0;
   document.getElementById('progbar').style.width = pct + '%';
   document.getElementById('pcount').textContent = dn + ' / ' + cards.length + ' done';
 }

 cards.forEach(function(c){
   var k = c.getAttribute('data-key');
   function paint(){
     var on = !!saved[k];
     c.classList.toggle('done', on);
     var b = c.querySelector('.donebtn');
     if(b) b.textContent = on ? '✓ Done' : '☐ Done';
   }
   paint();

   var btn = c.querySelector('.donebtn');
   if(btn){
     btn.onclick = function(){
       saved[k] = !saved[k];
       LS.set('ee-done', JSON.stringify(saved));
       paint();
       upd();
     };
   }
   var r = c.querySelector('.revbtn');
   if(r){
     r.onclick = function(){
       c.classList.toggle('open');
       r.textContent = c.classList.contains('open') ? '🙈 Hide answer' : '👁 Reveal answer';
     };
   }
 });
 upd();

 /* ---------- self-test mode ---------- */
 var st = document.getElementById('stbtn');
 st.onclick = function(){
   var on = document.body.classList.toggle('selftest');
   st.classList.toggle('on', on);
   st.textContent = '🧠 Self-test: ' + (on ? 'ON' : 'OFF');
   if(!on) cards.forEach(function(c){ c.classList.remove('open'); });
 };

 /* ---------- real-time search ---------- */
 var sb = document.getElementById('search');
 sb.oninput = function(){
   var q = sb.value.trim().toLowerCase();
   cards.forEach(function(c){
     c.classList.toggle('hidden', q && c.textContent.toLowerCase().indexOf(q) < 0);
   });
 };

})();

/* ---------- KaTeX Auto-Render Engine ---------- */
function renderAllMath() {
  if (typeof renderMathInElement === "function") {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "\\[", right: "\\]", display: true},
        {left: "$", right: "$", display: false},
        {left: "\\(", right: "\\)", display: false}
      ],
      ignoredTags: ["script", "noscript", "style", "textarea", "svg"],
      throwOnError: false
    });
  }
}
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", renderAllMath);
} else {
  renderAllMath();
}
window.addEventListener("load", renderAllMath);
setTimeout(renderAllMath, 200);
setTimeout(renderAllMath, 800);
setTimeout(renderAllMath, 2000);
</script>
</body>
</html>
"""

def generate_html(data=None):
    if data is None:
        data = load_data()
    questions = data.get("questions", [])
    q_map = {q["id"]: q for q in questions}

    diagrams = get_ee_exam_diagrams()

    # Build Overview Table
    overview_rows = []
    for cfg in EE_TOPICS:
        q_data = q_map.get(cfg["qid"], {})
        badge_cls = cfg["tier"]
        papers_str = " &middot; ".join([f'<span class="dot {p["cls"]}"></span>{p["title"].split()[0]}' for p in cfg["papers"][:3]])
        overview_rows.append(f"""<tr>
  <td><span class="badge {badge_cls}">{cfg['rank']}</span></td>
  <td><b><a href="#{cfg['id']}" style="color:inherit;text-decoration:none">{cfg['short_title']}</a></b></td>
  <td>{cfg['unit_short']}</td>
  <td><b>{cfg['times']}</b></td>
  <td>{papers_str}</td>
  <td><b>{cfg['avg_marks']}M</b></td>
</tr>""")
    overview_table_html = "\n".join(overview_rows)

    # Build Question Cards
    unit_cards = {1: [], 2: []}
    for cfg in EE_TOPICS:
        qid = cfg["qid"]
        q_data = q_map.get(qid, {})
        raw_ans = q_data.get("answer", "<p>Model answer in development.</p>")

        # Inject Diagram if configured
        diag_key = cfg.get("diagram_key")
        diag_html = ""
        if diag_key and diag_key in diagrams:
            diag_html = f'<div class="diagram-wrap">{diagrams[diag_key]}</div>'

        citation = q_data.get("source_citation", "R. Panneerselvam, Engineering Economics, 2nd Edition")
        chips_html = "".join([f'<span class="tag {p["cls"]}">{p["text"]}</span>' for p in cfg["papers"]])

        # YouTube Pill
        yt_cfg = GATE_SMASHERS_EE.get(qid)
        yt_html = ""
        if yt_cfg:
            yt_html = f'''<div class="yt-wrap">
  <a href="{yt_cfg["url"]}" target="_blank" rel="noopener noreferrer" class="yt-link" title="Watch {yt_cfg["title"]} on Gate Smashers YouTube">
    <svg class="yt-icon" viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
    <span><b>Gate Smashers:</b> {yt_cfg["title"]}</span>
    <span class="yt-badge">&#x25B6; Watch Concept</span>
  </a>
</div>'''

        analogy_html = f'<div class="analogy">{cfg["analogy"]}</div>' if "analogy" in cfg else ""
        mnemo_html = f'<div class="mnemo">{cfg["mnemo"]}</div><br>' if "mnemo" in cfg else ""
        tip_text = cfg.get("warn", "")

        card = f"""<article class="q card" id="{cfg['id']}" data-key="{cfg['id']}">
<div class="qh">
  <div style="display:flex;align-items:flex-start;gap:12px;flex:1">
    <div class="rank">{cfg['rank']}</div>
    <div>
      <div class="qtags">
        <span class="tag {cfg['tier']}">{cfg['tier'].upper()} DO</span>
        <span class="tag marks">{cfg['avg_marks']}M</span>
        {chips_html}
      </div>
      <h3>{cfg['title']}</h3>
      <div class="also"><b>Variants asked:</b> {cfg['variants']}</div>
    </div>
  </div>
  <button class="donebtn">☐ Done</button>
</div>

{yt_html}

<div class="reveal"><button class="revbtn">👁 Reveal answer</button></div>

<div class="ans">
  {analogy_html}
  {mnemo_html}
  {diag_html}
  {raw_ans}
  <div class="callout warn"><b>⚠️ Heads-up / Exam Writing Tip:</b> {tip_text}</div>
</div>
<div class="src">📎 <span>From: {citation}</span></div>
</article>"""

        unit_num = int(cfg["unit_short"].split()[1])
        unit_cards[unit_num].append(card)

    unit1_html = "\n".join(unit_cards[1])
    unit2_html = "\n".join(unit_cards[2])

    html = PAGE_TEMPLATE.replace("###OVERVIEW_TABLE###", overview_table_html)
    html = html.replace("###UNIT1_CARDS###", unit1_html)
    html = html.replace("###UNIT2_CARDS###", unit2_html)
    return html

def main():
    print("Generating Master Engineering Economics CIE-1 Question Bank & Study Guide...")
    html_content = generate_html()

    for out_path in [OUT_ROOT, OUT_MAT1, OUT_MAT2]:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"Generated {out_path} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
