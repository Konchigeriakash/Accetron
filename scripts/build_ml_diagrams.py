#!/usr/bin/env python3
"""
build_ml_diagrams.py
Defines and returns clean, responsive EXAM DIAGRAMS (drawings meant for exams)
for all 20 questions in the Machine Learning Question Bank.
"""

import os
import re

def load_unit_svgs():
    svgs = {}
    files = [
        (1, 'notes/ml/unit1/unit-1-notes.html'),
        (2, 'notes/ml/unit2/unit-2-notes.html'),
        (3, 'notes/ml/unit3/unit-3-notes.html'),
    ]
    for unit, path in files:
        if not os.path.exists(path):
            continue
        with open(path, 'r', encoding='utf-8') as f:
            html = f.read()
        for m in re.finditer(r'<svg([^>]*)>(.*?)</svg>', html, re.DOTALL):
            attrs = m.group(1)
            content = m.group(2)
            full_svg = f'<svg{attrs}>{content}</svg>'
            m_aria = re.search(r'aria-label="([^"]+)"', attrs)
            if m_aria:
                svgs[m_aria.group(1)] = full_svg
    return svgs

# Custom vector SVG generators for questions not directly in unit notes:

def make_ordinal_pipeline_svg():
    return '''<svg viewBox="0 0 760 170" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <defs>
    <marker id="arr1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#0284c7"/></marker>
  </defs>
  <!-- Step 1 -->
  <rect x="20" y="35" width="200" height="90" rx="8" fill="#f0f9ff" stroke="#0284c7" stroke-width="2"/>
  <text x="120" y="62" text-anchor="middle" font-weight="700" fill="#0369a1" font-size="13">1. RAW ORDINAL RANK</text>
  <text x="120" y="85" text-anchor="middle" fill="#334155" font-size="12">Rank: r_if ∈ {1, 2, ..., M}</text>
  <text x="120" y="105" text-anchor="middle" fill="#64748b" font-size="11">e.g. Fair=1, Good=2, Exc=3 (M=3)</text>
  <!-- Arrow 1 -> 2 -->
  <line x1="225" y1="80" x2="265" y2="80" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arr1)"/>
  <!-- Step 2 -->
  <rect x="275" y="35" width="210" height="90" rx="8" fill="#f0fdf4" stroke="#16a34a" stroke-width="2"/>
  <text x="380" y="62" text-anchor="middle" font-weight="700" fill="#15803d" font-size="13">2. NORMALIZATION TO [0, 1]</text>
  <text x="380" y="86" text-anchor="middle" fill="#1e293b" font-weight="600" font-size="13">z_if = (r_if - 1) / (M - 1)</text>
  <text x="380" y="106" text-anchor="middle" fill="#64748b" font-size="11">Maps ranks equally onto [0.0, 1.0]</text>
  <!-- Arrow 2 -> 3 -->
  <line x1="490" y1="80" x2="530" y2="80" stroke="#0284c7" stroke-width="2.5" marker-end="url(#arr1)"/>
  <!-- Step 3 -->
  <rect x="540" y="35" width="200" height="90" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>
  <text x="640" y="62" text-anchor="middle" font-weight="700" fill="#b91c1c" font-size="13">3. DISSIMILARITY DISTANCE</text>
  <text x="640" y="86" text-anchor="middle" fill="#1e293b" font-weight="600" font-size="13">d(i, j) = |z_if - z_jf|</text>
  <text x="640" y="106" text-anchor="middle" fill="#64748b" font-size="11">Standard Euclidean / Manhattan metric</text>
</svg>'''

def make_bias_variance_svg():
    return '''<svg viewBox="0 0 760 300" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <!-- Coordinate Axes -->
  <line x1="80" y1="240" x2="700" y2="240" stroke="#334155" stroke-width="2.5"/>
  <line x1="80" y1="240" x2="80" y2="30" stroke="#334155" stroke-width="2.5"/>
  <polygon points="700,240 690,235 690,245" fill="#334155"/>
  <polygon points="80,30 75,40 85,40" fill="#334155"/>
  <text x="400" y="275" text-anchor="middle" font-weight="700" fill="#1e293b" font-size="13">Model Complexity → (Degree of Polynomial / Tree Depth)</text>
  <text x="35" y="130" text-anchor="middle" font-weight="700" fill="#1e293b" font-size="13" transform="rotate(-90 35 130)">Error Rate →</text>
  <!-- Zones -->
  <rect x="95" y="180" width="180" height="45" rx="6" fill="#dbeafe" opacity="0.6"/>
  <text x="185" y="208" text-anchor="middle" font-weight="700" fill="#1e40af" font-size="12">Underfitting Zone (High Bias)</text>
  <rect x="500" y="180" width="180" height="45" rx="6" fill="#fef3c7" opacity="0.6"/>
  <text x="590" y="208" text-anchor="middle" font-weight="700" fill="#92400e" font-size="12">Overfitting Zone (High Variance)</text>
  <!-- Curves -->
  <!-- Bias^2 (decreasing) -->
  <path d="M 100 65 Q 260 170 680 230" fill="none" stroke="#2563eb" stroke-width="3.5"/>
  <text x="685" y="235" font-weight="700" fill="#2563eb" font-size="13">Bias²</text>
  <!-- Variance (increasing) -->
  <path d="M 100 225 Q 480 215 680 65" fill="none" stroke="#d97706" stroke-width="3.5"/>
  <text x="685" y="70" font-weight="700" fill="#d97706" font-size="13">Variance</text>
  <!-- Total Error (U-shaped) -->
  <path d="M 100 95 Q 390 220 680 85" fill="none" stroke="#dc2626" stroke-width="4"/>
  <text x="685" y="95" font-weight="700" fill="#dc2626" font-size="13">Total Error</text>
  <!-- Optimal point line -->
  <line x1="390" y1="240" x2="390" y2="152" stroke="#16a34a" stroke-width="2.5" stroke-dasharray="5,4"/>
  <circle cx="390" cy="152" r="6" fill="#16a34a"/>
  <rect x="330" y="18" width="120" height="28" rx="6" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="390" y="37" text-anchor="middle" font-weight="700" fill="#15803d" font-size="12">Optimal Complexity</text>
</svg>'''

def make_worked_linear_regression_svg():
    return '''<svg viewBox="0 0 760 300" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <!-- Axes -->
  <line x1="90" y1="240" x2="700" y2="240" stroke="#334155" stroke-width="2.5"/>
  <line x1="90" y1="240" x2="90" y2="30" stroke="#334155" stroke-width="2.5"/>
  <text x="400" y="275" text-anchor="middle" font-weight="700" fill="#1e293b" font-size="13">Study Hours X (Hours / Week)</text>
  <text x="35" y="130" text-anchor="middle" font-weight="700" fill="#1e293b" font-size="13" transform="rotate(-90 35 130)">Exam Marks Y (%)</text>
  <!-- Ticks -->
  <text x="80" y="245" text-anchor="end" font-size="11" fill="#64748b">40</text>
  <text x="80" y="195" text-anchor="end" font-size="11" fill="#64748b">50</text>
  <text x="80" y="145" text-anchor="end" font-size="11" fill="#64748b">60</text>
  <text x="80" y="95" text-anchor="end" font-size="11" fill="#64748b">70</text>
  <text x="80" y="45" text-anchor="end" font-size="11" fill="#64748b">80</text>
  <text x="150" y="258" text-anchor="middle" font-size="11" fill="#64748b">2</text>
  <text x="270" y="258" text-anchor="middle" font-size="11" fill="#64748b">4</text>
  <text x="390" y="258" text-anchor="middle" font-size="11" fill="#64748b">6</text>
  <text x="450" y="258" text-anchor="middle" font-weight="700" fill="#2563eb">7*</text>
  <text x="510" y="258" text-anchor="middle" font-size="11" fill="#64748b">8</text>
  <text x="630" y="258" text-anchor="middle" font-size="11" fill="#64748b">10</text>
  <!-- Fitted Line: y = 4.5*x + 41. At x=0: 41 (y=235). At x=10: 86 (y=20) -->
  <line x1="90" y1="235" x2="650" y2="25" stroke="#2563eb" stroke-width="3.5"/>
  <text x="655" y="30" font-weight="700" fill="#2563eb" font-size="13">ŷ = 4.50X + 41.00</text>
  <!-- Observed Points -->
  <!-- (2, 50): x=150, y=195 (line is at 50 -> y=195) -->
  <circle cx="150" cy="195" r="7" fill="#16a34a"/>
  <text x="150" y="180" text-anchor="middle" font-size="11" font-weight="600" fill="#15803d">(2, 50)</text>
  <!-- (4, 60): x=270, y=145 (line is at 59 -> y=150) -->
  <circle cx="270" cy="145" r="7" fill="#16a34a"/>
  <text x="270" y="130" text-anchor="middle" font-size="11" font-weight="600" fill="#15803d">(4, 60)</text>
  <!-- (6, 65): x=390, y=120 (line is at 68 -> y=105). Residual: -3 -->
  <line x1="390" y1="120" x2="390" y2="105" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="3,3"/>
  <circle cx="390" cy="120" r="7" fill="#16a34a"/>
  <text x="390" y="138" text-anchor="middle" font-size="11" font-weight="600" fill="#15803d">(6, 65)</text>
  <!-- (8, 80): x=510, y=45 (line is at 77 -> y=60). Residual: +3 -->
  <line x1="510" y1="45" x2="510" y2="60" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="3,3"/>
  <circle cx="510" cy="45" r="7" fill="#16a34a"/>
  <text x="510" y="35" text-anchor="middle" font-size="11" font-weight="600" fill="#15803d">(8, 80)</text>
  <!-- (10, 85): x=630, y=25 (line is at 86 -> y=20) -->
  <circle cx="630" cy="25" r="7" fill="#16a34a"/>
  <text x="630" y="42" text-anchor="middle" font-size="11" font-weight="600" fill="#15803d">(10, 85)</text>
  <!-- Test interpolation at X=7: ŷ = 72.5 -->
  <line x1="450" y1="240" x2="450" y2="82" stroke="#2563eb" stroke-width="2" stroke-dasharray="4,4"/>
  <line x1="90" y1="82" x2="450" y2="82" stroke="#2563eb" stroke-width="2" stroke-dasharray="4,4"/>
  <circle cx="450" cy="82" r="7" fill="#2563eb"/>
  <rect x="465" y="70" width="145" height="26" rx="5" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
  <text x="537" y="88" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-size="11.5">ŷ(7) = 72.50 Marks</text>
</svg>'''

def make_projection_svg():
    return '''<svg viewBox="0 0 760 260" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <defs>
    <marker id="arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#1e293b"/></marker>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#2563eb"/></marker>
    <marker id="arrRed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#dc2626"/></marker>
  </defs>
  <!-- Subspace plane Col(X) -->
  <polygon points="120,200 480,220 640,130 280,110" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/>
  <text x="540" y="195" font-weight="700" fill="#64748b" font-size="13">Column Space Col(X) ⊂ ℝⁿ</text>
  <!-- Vector Y (outside plane) -->
  <line x1="200" y1="180" x2="380" y2="40" stroke="#1e293b" stroke-width="3" marker-end="url(#arr2)"/>
  <text x="280" y="95" font-weight="700" fill="#1e293b" font-size="14">Y (Observed Target Vector)</text>
  <!-- Projected Vector Ŷ = Xβ̂ (in plane) -->
  <line x1="200" y1="180" x2="380" y2="160" stroke="#2563eb" stroke-width="3.5" marker-end="url(#arrBlue)"/>
  <text x="270" y="190" font-weight="700" fill="#2563eb" font-size="13">Ŷ = Xβ̂ (Projection)</text>
  <!-- Error vector e = Y - Ŷ (orthogonal) -->
  <line x1="380" y1="160" x2="380" y2="45" stroke="#dc2626" stroke-width="3" stroke-dasharray="5,4" marker-end="url(#arrRed)"/>
  <text x="400" y="105" font-weight="700" fill="#dc2626" font-size="13">e = Y - Xβ̂  (Residual Vector)</text>
  <!-- Right angle mark -->
  <polyline points="380,145 365,145 365,160" fill="none" stroke="#dc2626" stroke-width="2"/>
  <!-- Key equation badge -->
  <rect x="470" y="45" width="260" height="55" rx="8" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
  <text x="600" y="68" text-anchor="middle" font-weight="700" fill="#1e40af" font-size="13">Orthogonality Condition:</text>
  <text x="600" y="88" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-size="13">Xᵀ e = 0  ⟹  β̂ = (XᵀX)⁻¹ XᵀY</text>
</svg>'''

def make_regularization_contours_svg():
    return '''<svg viewBox="0 0 760 280" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <!-- Lasso Panel -->
  <g transform="translate(40, 20)">
    <text x="150" y="20" text-anchor="middle" font-weight="700" fill="#b91c1c" font-size="14">LASSO REGRESSION (L1 NORM)</text>
    <!-- Axes -->
    <line x1="20" y1="140" x2="280" y2="140" stroke="#64748b" stroke-width="1.5"/>
    <line x1="150" y1="250" x2="150" y2="40" stroke="#64748b" stroke-width="1.5"/>
    <text x="275" y="132" font-size="11" fill="#64748b">β₁</text>
    <text x="155" y="48" font-size="11" fill="#64748b">β₂</text>
    <!-- L1 Diamond Constraint: |β1| + |β2| <= t -->
    <polygon points="150,75 215,140 150,205 85,140" fill="#fee2e2" stroke="#dc2626" stroke-width="2.5"/>
    <!-- OLS Contours (Ellipses centered at (230, 70)) -->
    <ellipse cx="230" cy="70" rx="30" ry="18" fill="none" stroke="#2563eb" stroke-width="1.5" stroke-dasharray="3,2" transform="rotate(-30 230 70)"/>
    <ellipse cx="230" cy="70" rx="60" ry="36" fill="none" stroke="#2563eb" stroke-width="2" transform="rotate(-30 230 70)"/>
    <ellipse cx="230" cy="70" rx="85" ry="50" fill="none" stroke="#2563eb" stroke-width="2.5" transform="rotate(-30 230 70)"/>
    <!-- Solution Point on Corner (β1=0) -->
    <circle cx="150" cy="75" r="6" fill="#dc2626"/>
    <text x="145" y="65" text-anchor="end" font-weight="700" fill="#b91c1c" font-size="11">β̂_Lasso (Corner: β₁=0)</text>
    <text x="150" y="240" text-anchor="middle" font-weight="600" fill="#1e293b" font-size="11">Sharp corner contact → Exact Sparsity (Feature Selection)</text>
  </g>
  <!-- Divider -->
  <line x1="380" y1="30" x2="380" y2="260" stroke="#e2e8f0" stroke-width="2"/>
  <!-- Ridge Panel -->
  <g transform="translate(420, 20)">
    <text x="150" y="20" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-size="14">RIDGE REGRESSION (L2 NORM)</text>
    <!-- Axes -->
    <line x1="20" y1="140" x2="280" y2="140" stroke="#64748b" stroke-width="1.5"/>
    <line x1="150" y1="250" x2="150" y2="40" stroke="#64748b" stroke-width="1.5"/>
    <text x="275" y="132" font-size="11" fill="#64748b">β₁</text>
    <text x="155" y="48" font-size="11" fill="#64748b">β₂</text>
    <!-- L2 Circle Constraint: β1^2 + β2^2 <= t^2 -->
    <circle cx="150" cy="140" r="65" fill="#dbeafe" stroke="#2563eb" stroke-width="2.5"/>
    <!-- OLS Contours -->
    <ellipse cx="230" cy="70" rx="30" ry="18" fill="none" stroke="#2563eb" stroke-width="1.5" stroke-dasharray="3,2" transform="rotate(-30 230 70)"/>
    <ellipse cx="230" cy="70" rx="55" ry="32" fill="none" stroke="#2563eb" stroke-width="2" transform="rotate(-30 230 70)"/>
    <ellipse cx="230" cy="70" rx="78" ry="46" fill="none" stroke="#2563eb" stroke-width="2.5" transform="rotate(-30 230 70)"/>
    <!-- Solution Point on Smooth Arc -->
    <circle cx="185" cy="88" r="6" fill="#2563eb"/>
    <text x="195" y="85" font-weight="700" fill="#1e40af" font-size="11">β̂_Ridge (Arc Point)</text>
    <text x="150" y="240" text-anchor="middle" font-weight="600" fill="#1e293b" font-size="11">Smooth circle contact → Shrinkage (No exact zero)</text>
  </g>
</svg>'''

def make_linear_vs_logistic_svg():
    return '''<svg viewBox="0 0 760 270" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <!-- Linear Panel -->
  <g transform="translate(30, 20)">
    <text x="160" y="20" text-anchor="middle" font-weight="700" fill="#dc2626" font-size="13">LINEAR REGRESSION (UNBOUNDED)</text>
    <line x1="30" y1="210" x2="310" y2="210" stroke="#334155" stroke-width="2"/>
    <line x1="30" y1="210" x2="30" y2="40" stroke="#334155" stroke-width="2"/>
    <text x="25" y="180" font-size="11" fill="#64748b">0</text>
    <text x="25" y="80" font-size="11" fill="#64748b">1</text>
    <!-- Class Points -->
    <circle cx="60" cy="180" r="5" fill="#dc2626"/><circle cx="90" cy="180" r="5" fill="#dc2626"/><circle cx="120" cy="180" r="5" fill="#dc2626"/>
    <circle cx="210" cy="80" r="5" fill="#16a34a"/><circle cx="240" cy="80" r="5" fill="#16a34a"/><circle cx="280" cy="80" r="5" fill="#16a34a"/>
    <!-- Straight line overflowing [0, 1] -->
    <line x1="30" y1="220" x2="310" y2="45" stroke="#dc2626" stroke-width="3"/>
    <text x="200" y="55" font-weight="700" fill="#b91c1c" font-size="11">ŷ &gt; 1 (Invalid prob!)</text>
    <text x="40" y="240" font-weight="700" fill="#b91c1c" font-size="11">ŷ &lt; 0 (Invalid prob!)</text>
    <text x="160" y="248" text-anchor="middle" fill="#64748b" font-size="11">Unbounded straight line; sensitive to outliers</text>
  </g>
  <!-- Divider -->
  <line x1="380" y1="30" x2="380" y2="250" stroke="#e2e8f0" stroke-width="2"/>
  <!-- Logistic Panel -->
  <g transform="translate(410, 20)">
    <text x="160" y="20" text-anchor="middle" font-weight="700" fill="#16a34a" font-size="13">LOGISTIC REGRESSION (SIGMOID)</text>
    <line x1="30" y1="210" x2="310" y2="210" stroke="#334155" stroke-width="2"/>
    <line x1="30" y1="210" x2="30" y2="40" stroke="#334155" stroke-width="2"/>
    <text x="25" y="180" font-size="11" fill="#64748b">0</text>
    <text x="25" y="80" font-size="11" fill="#64748b">1</text>
    <!-- Asymptote lines -->
    <line x1="30" y1="80" x2="310" y2="80" stroke="#cbd5e1" stroke-dasharray="3,3"/>
    <line x1="30" y1="180" x2="310" y2="180" stroke="#cbd5e1" stroke-dasharray="3,3"/>
    <!-- Points -->
    <circle cx="60" cy="180" r="5" fill="#dc2626"/><circle cx="90" cy="180" r="5" fill="#dc2626"/><circle cx="120" cy="180" r="5" fill="#dc2626"/>
    <circle cx="210" cy="80" r="5" fill="#16a34a"/><circle cx="240" cy="80" r="5" fill="#16a34a"/><circle cx="280" cy="80" r="5" fill="#16a34a"/>
    <!-- Sigmoid S-curve -->
    <path d="M 30 178 C 130 178, 140 82, 310 82" fill="none" stroke="#16a34a" stroke-width="3.5"/>
    <!-- Threshold at P=0.5 -->
    <circle cx="165" cy="130" r="6" fill="#15803d"/>
    <line x1="165" y1="210" x2="165" y2="130" stroke="#16a34a" stroke-dasharray="3,3"/>
    <text x="175" y="135" font-weight="700" fill="#15803d" font-size="11">Threshold: P = 0.5 (z = 0)</text>
    <text x="160" y="248" text-anchor="middle" fill="#64748b" font-size="11">Calibrated probabilities strictly in [0, 1]</text>
  </g>
</svg>'''

def make_gradient_descent_contours_svg():
    return '''<svg viewBox="0 0 760 270" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <defs>
    <marker id="arrB" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#2563eb"/></marker>
    <marker id="arrS" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#dc2626"/></marker>
    <marker id="arrM" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#16a34a"/></marker>
  </defs>
  <!-- Elliptical Contours of MSE Loss Function -->
  <ellipse cx="400" cy="140" rx="320" ry="105" fill="none" stroke="#cbd5e1" stroke-width="1.5"/>
  <ellipse cx="400" cy="140" rx="240" ry="80" fill="none" stroke="#94a3b8" stroke-width="1.5"/>
  <ellipse cx="400" cy="140" rx="160" ry="55" fill="none" stroke="#64748b" stroke-width="1.5"/>
  <ellipse cx="400" cy="140" rx="80" ry="28" fill="none" stroke="#475569" stroke-width="2"/>
  <circle cx="400" cy="140" r="5" fill="#0f172a"/>
  <text x="400" y="162" text-anchor="middle" font-weight="700" fill="#0f172a" font-size="12">Minimum w*</text>
  <!-- Path 1: Batch GD (Smooth, direct) -->
  <path d="M 140 60 Q 280 80 395 136" fill="none" stroke="#2563eb" stroke-width="3" marker-end="url(#arrB)"/>
  <circle cx="140" cy="60" r="5" fill="#2563eb"/>
  <!-- Path 2: SGD (Noisy, high variance) -->
  <path d="M 140 220 L 220 180 L 260 230 L 330 170 L 360 210 L 395 144" fill="none" stroke="#dc2626" stroke-width="2.5" marker-end="url(#arrS)"/>
  <circle cx="140" cy="220" r="5" fill="#dc2626"/>
  <!-- Path 3: Mini-batch GD (Balanced) -->
  <path d="M 660 60 Q 560 70 510 110 T 405 137" fill="none" stroke="#16a34a" stroke-width="3" marker-end="url(#arrM)"/>
  <circle cx="660" cy="60" r="5" fill="#16a34a"/>
  <!-- Legend Box -->
  <rect x="50" y="15" width="660" height="32" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <circle cx="90" cy="31" r="5" fill="#2563eb"/><text x="105" y="35" font-weight="600" fill="#1e40af" font-size="12">Batch GD (All N samples · Smooth)</text>
  <circle cx="330" cy="31" r="5" fill="#dc2626"/><text x="345" y="35" font-weight="600" fill="#b91c1c" font-size="12">Stochastic GD (1 sample · Noisy)</text>
  <circle cx="550" cy="31" r="5" fill="#16a34a"/><text x="565" y="35" font-weight="600" fill="#15803d" font-size="12">Mini-Batch GD (B samples · Balanced)</text>
</svg>'''

def make_polynomial_regression_svg():
    return '''<svg viewBox="0 0 760 260" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <!-- Panel 1: Underfitting d=1 -->
  <g transform="translate(30, 20)">
    <text x="105" y="20" text-anchor="middle" font-weight="700" fill="#dc2626" font-size="13">Degree d = 1 (Underfitting)</text>
    <rect x="10" y="35" width="190" height="180" fill="#f8fafc" stroke="#cbd5e1" rx="6"/>
    <!-- Points along parabola -->
    <circle cx="30" cy="180" r="4" fill="#334155"/><circle cx="60" cy="120" r="4" fill="#334155"/><circle cx="105" cy="80" r="4" fill="#334155"/><circle cx="150" cy="120" r="4" fill="#334155"/><circle cx="180" cy="180" r="4" fill="#334155"/>
    <!-- Straight line fit (cannot bend) -->
    <line x1="20" y1="140" x2="190" y2="140" stroke="#dc2626" stroke-width="3"/>
    <text x="105" y="235" text-anchor="middle" font-weight="600" fill="#b91c1c" font-size="11">High Bias · Rigid Model</text>
  </g>
  <!-- Panel 2: Balanced d=2 or 3 -->
  <g transform="translate(280, 20)">
    <text x="105" y="20" text-anchor="middle" font-weight="700" fill="#16a34a" font-size="13">Degree d = 2 (Balanced Fit)</text>
    <rect x="10" y="35" width="190" height="180" fill="#f0fdf4" stroke="#86efac" rx="6"/>
    <circle cx="30" cy="180" r="4" fill="#334155"/><circle cx="60" cy="120" r="4" fill="#334155"/><circle cx="105" cy="80" r="4" fill="#334155"/><circle cx="150" cy="120" r="4" fill="#334155"/><circle cx="180" cy="180" r="4" fill="#334155"/>
    <!-- True quadratic curve -->
    <path d="M 20 195 Q 105 50 190 195" fill="none" stroke="#16a34a" stroke-width="3.5"/>
    <text x="105" y="235" text-anchor="middle" font-weight="600" fill="#15803d" font-size="11">Optimal Generalization</text>
  </g>
  <!-- Panel 3: Overfitting d=15 -->
  <g transform="translate(530, 20)">
    <text x="105" y="20" text-anchor="middle" font-weight="700" fill="#d97706" font-size="13">Degree d = 15 (Overfitting)</text>
    <rect x="10" y="35" width="190" height="180" fill="#fefce8" stroke="#fde047" rx="6"/>
    <circle cx="30" cy="180" r="4" fill="#334155"/><circle cx="60" cy="120" r="4" fill="#334155"/><circle cx="105" cy="80" r="4" fill="#334155"/><circle cx="150" cy="120" r="4" fill="#334155"/><circle cx="180" cy="180" r="4" fill="#334155"/>
    <!-- Wild oscillations passing through every point -->
    <path d="M 15 205 C 25 120, 28 190, 30 180 C 40 50, 50 160, 60 120 C 80 40, 95 110, 105 80 C 120 40, 140 160, 150 120 C 160 50, 175 200, 180 180 C 185 160, 195 210, 195 205" fill="none" stroke="#d97706" stroke-width="2.5"/>
    <text x="105" y="235" text-anchor="middle" font-weight="600" fill="#92400e" font-size="11">High Variance · Fits Noise</text>
  </g>
</svg>'''

def make_r2_variance_svg():
    return '''<svg viewBox="0 0 760 260" width="100%" xmlns="http://www.w3.org/2000/svg" style="max-width:760px;height:auto;display:block;margin:0 auto;font-family:system-ui,-apple-system,sans-serif;">
  <rect width="100%" height="100%" fill="#ffffff" rx="10"/>
  <!-- Total Sum of Squares Panel -->
  <g transform="translate(40, 20)">
    <text x="150" y="20" text-anchor="middle" font-weight="700" fill="#dc2626" font-size="13">TOTAL VARIATION (SS_tot around ȳ)</text>
    <rect x="15" y="35" width="280" height="175" fill="#fef2f2" stroke="#fca5a5" rx="6"/>
    <!-- Mean line ȳ -->
    <line x1="25" y1="120" x2="285" y2="120" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="4,3"/>
    <text x="250" y="112" font-weight="700" fill="#dc2626" font-size="12">Mean ȳ</text>
    <!-- Points & vertical dev to mean -->
    <line x1="60" y1="70" x2="60" y2="120" stroke="#dc2626" stroke-width="2"/><circle cx="60" cy="70" r="5" fill="#334155"/>
    <line x1="120" y1="160" x2="120" y2="120" stroke="#dc2626" stroke-width="2"/><circle cx="120" cy="160" r="5" fill="#334155"/>
    <line x1="180" y1="60" x2="180" y2="120" stroke="#dc2626" stroke-width="2"/><circle cx="180" cy="60" r="5" fill="#334155"/>
    <line x1="240" y1="170" x2="240" y2="120" stroke="#dc2626" stroke-width="2"/><circle cx="240" cy="170" r="5" fill="#334155"/>
    <text x="155" y="232" text-anchor="middle" font-weight="600" fill="#b91c1c" font-size="12">SS_tot = Σ (y_i - ȳ)² (Baseline Error)</text>
  </g>
  <!-- Divider -->
  <line x1="380" y1="30" x2="380" y2="245" stroke="#e2e8f0" stroke-width="2"/>
  <!-- Residual Sum of Squares Panel -->
  <g transform="translate(420, 20)">
    <text x="150" y="20" text-anchor="middle" font-weight="700" fill="#16a34a" font-size="13">RESIDUAL VARIATION (SS_res around ŷ)</text>
    <rect x="15" y="35" width="280" height="175" fill="#f0fdf4" stroke="#86efac" rx="6"/>
    <!-- Fitted regression line ŷ -->
    <line x1="25" y1="160" x2="285" y2="60" stroke="#16a34a" stroke-width="3"/>
    <text x="250" y="55" font-weight="700" fill="#16a34a" font-size="12">Line ŷ</text>
    <!-- Points & short residuals to line -->
    <line x1="60" y1="70" x2="60" y2="147" stroke="#16a34a" stroke-width="2" stroke-dasharray="2,2"/><circle cx="60" cy="70" r="5" fill="#334155"/>
    <line x1="120" y1="160" x2="120" y2="125" stroke="#16a34a" stroke-width="2" stroke-dasharray="2,2"/><circle cx="120" cy="160" r="5" fill="#334155"/>
    <line x1="180" y1="60" x2="180" y2="103" stroke="#16a34a" stroke-width="2" stroke-dasharray="2,2"/><circle cx="180" cy="60" r="5" fill="#334155"/>
    <line x1="240" y1="170" x2="240" y2="80" stroke="#16a34a" stroke-width="2" stroke-dasharray="2,2"/><circle cx="240" cy="170" r="5" fill="#334155"/>
    <text x="155" y="232" text-anchor="middle" font-weight="600" fill="#15803d" font-size="12">R² = 1 - (SS_res / SS_tot)</text>
  </g>
</svg>'''

def wrap_exam_figure(svg_html, fig_num, caption, tip=None):
    tip_html = f'<span class="diag-tip">{tip}</span>' if tip else ''
    return f'''<figure class="exam-diag">
  <div class="diag-header">
    <span class="diag-badge">Exam Diagram &middot; Draw in Exam</span>
    {tip_html}
  </div>
  <div class="diag-body">
    {svg_html}
  </div>
  <figcaption><strong>Figure {fig_num}:</strong> {caption}</figcaption>
</figure>'''

def get_ml_exam_diagrams():
    unit_svgs = load_unit_svgs()
    diagrams = {}

    # Q1: Supervised vs Unsupervised
    if "Taxonomy of Machine Learning Paradigms" in unit_svgs:
        diagrams["ml-q01"] = wrap_exam_figure(
            unit_svgs["Taxonomy of Machine Learning Paradigms"],
            "1.1",
            "Taxonomy of Machine Learning Paradigms (Supervised, Unsupervised, Reinforcement Learning)",
            "Label classification vs regression and clustering tasks"
        )

    # Q2: 7-step ML Engineering Pipeline
    if "End-to-End Machine Learning Process Pipeline" in unit_svgs:
        diagrams["ml-q02"] = wrap_exam_figure(
            unit_svgs["End-to-End Machine Learning Process Pipeline"],
            "1.2",
            "7-Stage End-to-End Machine Learning Engineering Pipeline with Hyperparameter Loop",
            "Essential 8-mark diagram for Ramaiah CIE-1 / SEE"
        )

    # Q3: Confusion Matrix
    if "Confusion Matrix and Diagnostic Classification Metrics Map" in unit_svgs:
        diagrams["ml-q03"] = wrap_exam_figure(
            unit_svgs["Confusion Matrix and Diagnostic Classification Metrics Map"],
            "1.3",
            "2×2 Confusion Matrix Diagnostic Quadrants & Metric Derivations (TP=70, TN=50, FP=10, FN=20)",
            "Draw the 2×2 grid with actual vs predicted labels and metric formulas"
        )

    # Q4: Covariance & Pearson Correlation
    if "Scatter Plot Patterns" in unit_svgs:
        diagrams["ml-q04"] = wrap_exam_figure(
            unit_svgs["Scatter Plot Patterns"],
            "1.4",
            "Pearson Correlation Distributions ($r=+1, r=-1, r=0$) and Covariance Geometries",
            "Sketch the 4 scatter plots to secure full 6 marks"
        )

    # Q5: Ordinal Dissimilarity
    diagrams["ml-q05"] = wrap_exam_figure(
        make_ordinal_pipeline_svg(),
        "1.5",
        "Ordinal Attribute 3-Step Normalization and Dissimilarity Pipeline",
        "Show rank transformation to [0, 1] followed by distance computation"
    )

    # Q6: Covariance Matrix & PCA
    if "Principal Component Analysis 2D Geometric Projection" in unit_svgs:
        diagrams["ml-q06"] = wrap_exam_figure(
            unit_svgs["Principal Component Analysis 2D Geometric Projection"],
            "2.1",
            "Covariance Matrix Bivariate Normal Distribution & Principal Component Projection Axis",
            "Illustrate orthogonal eigenvector axes and variance stretch"
        )

    # Q7: Mitchell's Learning System Architecture
    if "Mitchell's Learning System Architecture" in unit_svgs:
        diagrams["ml-q07"] = wrap_exam_figure(
            unit_svgs["Mitchell's Learning System Architecture"],
            "2.2",
            "Tom Mitchell's 4-Module Learning System Architecture (Checkers Learning Loop)",
            "Draw closed loop: Experiment Generator → Performance System → Critic → Generalizer"
        )

    # Q8: Concept Learning & Find-S
    if "Version Space Dual Boundary Representation" in unit_svgs:
        diagrams["ml-q08"] = wrap_exam_figure(
            unit_svgs["Version Space Dual Boundary Representation"],
            "2.3",
            "Find-S Algorithm Specific-to-General Hypothesis Generalization Lattice",
            "Show S₀ stepping up the hypothesis ordering lattice"
        )

    # Q9: Candidate Elimination & Version Space
    if "Version Space and Hypothesis Lattice" in unit_svgs:
        diagrams["ml-q09"] = wrap_exam_figure(
            unit_svgs["Version Space and Hypothesis Lattice"],
            "2.4",
            "Candidate Elimination Version Space Dual Boundaries ($G_0$ and $S_0$ Evolution)",
            "Draw G at top, S at bottom, and arrows of specialization and generalization"
        )

    # Q10: Bias-Variance Tradeoff
    diagrams["ml-q10"] = wrap_exam_figure(
        make_bias_variance_svg(),
        "2.5",
        "Bias-Variance Tradeoff Curves vs Model Complexity (Underfitting vs Overfitting vs Minimum Total Error)",
        "Must-draw U-shaped total error curve with optimal complexity vertex"
    )

    # Q11: Linear Regression Worked Problem
    diagrams["ml-q11"] = wrap_exam_figure(
        make_worked_linear_regression_svg(),
        "3.1",
        "Scatter Plot with OLS Best-Fit Regression Line and Interpolated Marks Target ($X=7, \\hat{Y}=72.50$)",
        "Plot observed sample points and show vertical residuals"
    )

    # Q12: OLS Derivation
    if "Ordinary Least Squares Linear Regression Best-Fit Line and Residuals" in unit_svgs:
        diagrams["ml-q12"] = wrap_exam_figure(
            unit_svgs["Ordinary Least Squares Linear Regression Best-Fit Line and Residuals"],
            "3.2",
            "Ordinary Least Squares (OLS) Best-Fit Line, Intercept (β₀), Slope (β₁), and Residuals ($e_i = y_i - \\hat{y}_i$)",
            "Core exam diagram for closed-form calculus derivation"
        )

    # Q13: Multiple Linear Regression Matrix Projection
    diagrams["ml-q13"] = wrap_exam_figure(
        make_projection_svg(),
        "3.3",
        "Multiple Linear Regression Orthogonal Geometric Projection ($Y = X\\hat{\\beta} + e$)",
        "Show orthogonal projection of Y onto Col(X) proving normal equations"
    )

    # Q14: Regularization (Ridge vs Lasso)
    diagrams["ml-q14"] = wrap_exam_figure(
        make_regularization_contours_svg(),
        "3.4",
        "Geometric Comparison of Regularization Constraints — Lasso L1 (Diamond Sparsity) vs Ridge L2 (Circular Shrinkage)",
        "Illustrate why Lasso hits axes at sharp corners causing feature selection"
    )

    # Q15: Linear vs Logistic Regression
    diagrams["ml-q15"] = wrap_exam_figure(
        make_linear_vs_logistic_svg(),
        "3.5",
        "Linear Regression Unbounded Fit vs Logistic Regression Sigmoid Probability Curve",
        "Show why linear regression fails for binary targets ($Y \\notin [0, 1]$)"
    )

    # Q16: Sigmoid Activation Curve
    if "Sigmoid Activation Curve" in unit_svgs:
        diagrams["ml-q16"] = wrap_exam_figure(
            unit_svgs["Sigmoid Activation Curve"],
            "3.6",
            "Logistic Sigmoid Activation Function $\\sigma(z) = \\frac{1}{1 + e^{-z}}$ and Decision Threshold ($z=0, P=0.5$)",
            "Label horizontal asymptotes at 0 and 1 with midpoint at z=0"
        )

    # Q17: Polynomial Regression Fits
    diagrams["ml-q17"] = wrap_exam_figure(
        make_polynomial_regression_svg(),
        "3.7",
        "Polynomial Degree vs Model Fit (Degree 1 Underfitting, Degree 2 Balanced Fit, Degree 15 Overfitting)",
        "Illustrate Runge's phenomenon and high-frequency edge oscillations"
    )

    # Q18: Gradient Descent Optimization
    diagrams["ml-q18"] = wrap_exam_figure(
        make_gradient_descent_contours_svg(),
        "3.8",
        "Loss Surface Optimization Trajectories — Batch GD, Stochastic GD (SGD), and Mini-Batch GD",
        "Draw elliptical MSE contours and trace the three descent paths"
    )

    # Q19: Regression Evaluation Metrics
    diagrams["ml-q19"] = wrap_exam_figure(
        make_r2_variance_svg(),
        "3.9",
        "Geometric Decomposition of Variation — Total Sum of Squares ($SS_{\\text{tot}}$) vs Residual Error ($SS_{\\text{res}}$)",
        "Illustrate baseline mean error vs fitted regression error for $R^2$"
    )

    # Q20: Five-Number Summary & Boxplot Outlier Detection
    if "Anatomy of a Box Plot and the 5-Number Summary" in unit_svgs:
        diagrams["ml-q20"] = wrap_exam_figure(
            unit_svgs["Anatomy of a Box Plot and the 5-Number Summary"],
            "1.6",
            "Box Plot Anatomy — Five-Number Summary ($Min, Q_1, Median, Q_3, Max$) and $1.5 \\times IQR$ Outlier Fences",
            "Label whiskers, IQR box, median line, and outlier asterisks"
        )

    return diagrams

if __name__ == '__main__':
    diags = get_ml_exam_diagrams()
    print(f"Successfully generated {len(diags)} exam diagrams out of 20 questions:")
    for k in sorted(diags.keys()):
        print(f" - {k}: {len(diags[k])} chars")
