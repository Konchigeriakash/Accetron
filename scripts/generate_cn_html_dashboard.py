#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_cn_html_dashboard.py
Generates an interactive, standalone HTML revision dashboard for CN:
CN_Materials/CN_EXAM_REVISION_KIT.html
"""

import os
import json
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TARGET_PATH = os.path.join(ROOT, "CN_Materials", "CN_EXAM_REVISION_KIT.html")
DATA_PYQ = os.path.join(ROOT, "data", "pyq", "cn.json")

def load_data():
    with open(DATA_PYQ, "r", encoding="utf-8") as f:
        return json.load(f)

def generate_dashboard():
    data = load_data()
    questions = data.get("questions", [])

    # Escape and prepare questions JSON for embedded client-side search and rendering
    questions_json_str = json.dumps(questions, ensure_ascii=False)

    html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Computer Networks (24IS53) — Interactive Exam Revision Kit</title>
  <link rel="stylesheet" href="../../css/theme.css">
  <link rel="stylesheet" href="../../css/main.css">
  <style>
    :root {{
      --bg-primary: #0f172a;
      --bg-secondary: #1e293b;
      --bg-tertiary: #334155;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --accent: #38bdf8;
      --accent-hover: #0ea5e9;
      --border-color: rgba(255, 255, 255, 0.1);
      --card-bg: rgba(30, 41, 59, 0.7);
      --success: #10b981;
      --warning: #f59e0b;
      --purple: #a855f7;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: var(--bg-primary);
      color: var(--text-main);
      line-height: 1.6;
      padding: 0;
      margin: 0;
    }}
    header {{
      background: linear-gradient(135deg, #1e1b4b 0%, #0f172a 100%);
      border-bottom: 1px solid var(--border-color);
      padding: 2.5rem 1.5rem 1.5rem;
      text-align: center;
      position: sticky;
      top: 0;
      z-index: 100;
      backdrop-filter: blur(12px);
    }}
    .badge {{
      display: inline-block;
      padding: 0.25rem 0.75rem;
      border-radius: 9999px;
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 0.75rem;
    }}
    .badge-primary {{ background: rgba(56, 189, 248, 0.2); color: var(--accent); border: 1px solid var(--accent); }}
    .badge-unit {{ background: rgba(168, 85, 247, 0.2); color: var(--purple); border: 1px solid var(--purple); }}
    .badge-marks {{ background: rgba(16, 185, 129, 0.2); color: var(--success); border: 1px solid var(--success); }}
    h1 {{ font-size: 2.2rem; margin-bottom: 0.5rem; font-weight: 800; }}
    .subtitle {{ color: var(--text-muted); font-size: 1rem; max-width: 800px; margin: 0 auto 1.5rem; }}
    .nav-tabs {{
      display: flex;
      justify-content: center;
      gap: 0.5rem;
      flex-wrap: wrap;
      margin-top: 1rem;
    }}
    .nav-btn {{
      background: var(--bg-secondary);
      color: var(--text-muted);
      border: 1px solid var(--border-color);
      padding: 0.6rem 1.2rem;
      border-radius: 8px;
      font-size: 0.9rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s ease;
    }}
    .nav-btn:hover {{ color: var(--text-main); background: var(--bg-tertiary); }}
    .nav-btn.active {{
      background: var(--accent);
      color: #0f172a;
      border-color: var(--accent);
      box-shadow: 0 0 15px rgba(56, 189, 248, 0.4);
    }}
    .container {{
      max-width: 1200px;
      margin: 2rem auto;
      padding: 0 1.5rem 4rem;
    }}
    .tab-content {{ display: none; }}
    .tab-content.active {{ display: block; animation: fadeIn 0.3s ease; }}
    @keyframes fadeIn {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: translateY(0); }} }}

    /* Cards & Layout */
    .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 1.5rem; margin-top: 1.5rem; }}
    .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; margin-top: 1.5rem; }}
    .card {{
      background: var(--card-bg);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.5rem;
      backdrop-filter: blur(8px);
      transition: border-color 0.2s, transform 0.2s;
    }}
    .card:hover {{ border-color: rgba(56, 189, 248, 0.4); transform: translateY(-2px); }}
    .card h3 {{ color: var(--accent); font-size: 1.3rem; margin-bottom: 0.75rem; }}
    .card h4 {{ color: var(--text-main); font-size: 1.05rem; margin: 1rem 0 0.5rem; }}
    .formula-box {{
      background: #020617;
      border: 1px solid #1e293b;
      border-left: 4px solid var(--accent);
      padding: 1rem;
      border-radius: 6px;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 0.95rem;
      color: #38bdf8;
      margin: 0.75rem 0;
      overflow-x: auto;
    }}

    /* Search & Filter Bar */
    .filter-panel {{
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      padding: 1.25rem;
      border-radius: 12px;
      margin-bottom: 2rem;
      display: flex;
      flex-wrap: wrap;
      gap: 1rem;
      align-items: center;
    }}
    .search-input {{
      flex: 1;
      min-width: 250px;
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.75rem 1rem;
      border-radius: 8px;
      font-size: 0.95rem;
      outline: none;
    }}
    .search-input:focus {{ border-color: var(--accent); box-shadow: 0 0 10px rgba(56, 189, 248, 0.2); }}
    .filter-select {{
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.75rem 1rem;
      border-radius: 8px;
      font-size: 0.9rem;
      outline: none;
      cursor: pointer;
    }}

    /* Question Accordion */
    .q-card {{
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      margin-bottom: 1rem;
      overflow: hidden;
      transition: all 0.2s ease;
    }}
    .q-header {{
      padding: 1.25rem;
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      user-select: none;
    }}
    .q-header:hover {{ background: var(--bg-tertiary); }}
    .q-meta {{ display: flex; gap: 0.5rem; align-items: center; flex-wrap: wrap; margin-bottom: 0.5rem; }}
    .q-title {{ font-size: 1.05rem; font-weight: 600; color: var(--text-main); line-height: 1.4; }}
    .q-body {{
      padding: 1.5rem;
      background: #0f172a;
      border-top: 1px solid var(--border-color);
      display: none;
    }}
    .q-body.open {{ display: block; }}
    pre.pyq-ascii-art, pre {{
      background: #020617;
      padding: 1rem;
      border-radius: 6px;
      border: 1px solid #1e293b;
      overflow-x: auto;
      font-family: monospace;
      font-size: 0.85rem;
      color: #93c5fd;
      margin: 1rem 0;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 1rem 0;
      font-size: 0.9rem;
    }}
    th, td {{
      border: 1px solid var(--border-color);
      padding: 0.75rem 1rem;
      text-align: left;
    }}
    th {{ background: var(--bg-tertiary); color: var(--accent); }}
    tr:nth-child(even) {{ background: rgba(255, 255, 255, 0.02); }}

    /* Interactive Calculator Tool */
    .calc-card {{
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 1.5rem;
      margin-top: 1rem;
    }}
    .calc-row {{
      display: flex;
      gap: 1rem;
      flex-wrap: wrap;
      margin: 1rem 0;
      align-items: center;
    }}
    .calc-input {{
      background: var(--bg-primary);
      border: 1px solid var(--border-color);
      color: var(--text-main);
      padding: 0.6rem 0.8rem;
      border-radius: 6px;
      font-size: 0.95rem;
      width: 140px;
    }}
    .calc-btn {{
      background: var(--accent);
      color: #0f172a;
      border: none;
      padding: 0.6rem 1.2rem;
      border-radius: 6px;
      font-weight: 700;
      cursor: pointer;
    }}
    .calc-result {{
      padding: 1rem;
      background: #020617;
      border-radius: 6px;
      border-left: 4px solid var(--success);
      font-weight: 600;
      color: #34d399;
      margin-top: 1rem;
    }}

    /* Links & Buttons */
    .btn-link {{
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      background: var(--bg-tertiary);
      color: var(--text-main);
      text-decoration: none;
      padding: 0.6rem 1rem;
      border-radius: 6px;
      font-size: 0.85rem;
      font-weight: 600;
      transition: background 0.2s;
    }}
    .btn-link:hover {{ background: var(--accent); color: #0f172a; }}
  </style>
</head>
<body>

  <header>
    <span class="badge badge-primary">Department of Information Science & Engineering · Sem V</span>
    <h1>🌐 Computer Networks (24IS53)</h1>
    <p class="subtitle">Comprehensive Master Revision Kit · Solved PYQs, Architectural Diagrams, Interactive Formula Calculators & Lecture Documents</p>
    <div class="nav-tabs">
      <button class="nav-btn active" onclick="switchTab('tab-overview')">📌 Overview</button>
      <button class="nav-btn" onclick="switchTab('tab-summary')">📖 Master Summary</button>
      <button class="nav-btn" onclick="switchTab('tab-pyqs')">🎯 Solved PYQs (20)</button>
      <button class="nav-btn" onclick="switchTab('tab-calc')">🧮 Formula Lab</button>
      <button class="nav-btn" onclick="switchTab('tab-library')">📂 Document Library</button>
    </div>
  </header>

  <div class="container">

    <!-- TAB 1: OVERVIEW -->
    <div id="tab-overview" class="tab-content active">
      <div class="grid-3">
        <div class="card">
          <span class="badge badge-unit">Unit 1 Coverage</span>
          <h3>Data Comm & Physical Layer</h3>
          <p>5 Components, 4 Characteristics, Simplex/Half/Full Duplex, Topologies ($N(N-1)/2$), Circuit vs Packet Switching, TCP/IP 5-Layer Suite vs OSI, Impairments, Nyquist & Shannon, Line Coding (AMI, Manchester).</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit1/unit-1-notes.html">📖 Open Unit 1 Interactive Note</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-unit">Unit 2 Coverage</span>
          <h3>Data Link & MAC Layer</h3>
          <p>Framing (Bit & Byte stuffing), Error Detection (CRC Modulo-2 division, Checksum, Hamming distance), ARQ Protocols (Stop-and-Wait, GBN, SR), Pure/Slotted ALOHA, CSMA/CD ($L_{{min}}$ derivation), CDMA, Ethernet Frame.</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit2/unit-2-notes.html">📖 Open Unit 2 Interactive Note</a>
          </div>
        </div>

        <div class="card">
          <span class="badge badge-unit">Unit 3 Coverage</span>
          <h3>Network Layer & IPv4</h3>
          <p>Network layer services, Datagram vs Virtual Circuit, 32-bit IPv4 Addressing, Classful scheme limits, Classless CIDR rules, Subnetting & Supernetting, Hierarchical VLSM Allocation, Bandwidth-Delay Product.</p>
          <div style="margin-top: 1rem;">
            <a class="btn-link" href="./Notes_and_Slides/Unit3/unit-3-notes.html">📖 Open Unit 3 Interactive Note</a>
          </div>
        </div>
      </div>

      <div class="card" style="margin-top: 2rem;">
        <h3>🎯 Fast Navigation to Standalone Documents</h3>
        <p style="margin-bottom: 1rem; color: var(--text-muted);">All materials are consolidated locally within this folder for 100% offline access:</p>
        <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
          <a class="btn-link" href="./CN_EXAM_MASTER_SUMMARY.md">📄 Master Summary Markdown</a>
          <a class="btn-link" href="./CN_ALL_PYQS_SOLVED.md">📄 Solved PYQs Markdown</a>
          <a class="btn-link" href="./Handwritten_Notes/cn-unit1-handwritten.pdf">✍️ Unit 1 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/cn-unit2-handwritten.pdf">✍️ Unit 2 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/cn-unit3-handwritten.pdf">✍️ Unit 3 Handwritten PDF</a>
          <a class="btn-link" href="./Handwritten_Notes/cn-pyq-handwritten.pdf">✍️ PYQs Handwritten PDF</a>
          <a class="btn-link" href="./Previous_Year_Papers/cn-cie-1-and-2.pdf">📝 CIE 1 & 2 Question Papers</a>
          <a class="btn-link" href="./Previous_Year_Papers/cn-see-2025.pdf">📝 SEE 2025 Question Paper</a>
        </div>
      </div>
    </div>

    <!-- TAB 2: MASTER SUMMARY -->
    <div id="tab-summary" class="tab-content">
      <div class="card">
        <h3>📖 High-Yield Exam Formulas & Derivations Summary</h3>
        <p>Comprehensive theory and formulas are fully compiled in <code>CN_EXAM_MASTER_SUMMARY.md</code>. Below is a quick-scan reference table of core derivations:</p>
        
        <table>
          <thead>
            <tr>
              <th>Topic</th>
              <th>Formula / Condition</th>
              <th>Exam Application</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Mesh Topology Links</strong></td>
              <td><code>L = N(N - 1) / 2</code></td>
              <td>Number of physical duplex cables needed for N nodes. Each node requires <code>N - 1</code> ports.</td>
            </tr>
            <tr>
              <td><strong>Shannon Capacity</strong></td>
              <td><code>C = B * log2(1 + SNR)</code></td>
              <td>Max capacity on noisy channel. <em>Remember: convert SNR from dB: SNR = 10^(SNR_dB / 10).</em></td>
            </tr>
            <tr>
              <td><strong>Nyquist Bit Rate</strong></td>
              <td><code>C = 2 * B * log2(L)</code></td>
              <td>Max data rate for noiseless channel with L discrete signaling levels.</td>
            </tr>
            <tr>
              <td><strong>Bit Stuffing</strong></td>
              <td>Stuff '0' after five consecutive 1s</td>
              <td>Prevents data pattern from being mistaken as Flag byte (<code>01111110</code>).</td>
            </tr>
            <tr>
              <td><strong>Hamming Distance</strong></td>
              <td><code>d_min >= s + 1</code> (Detect s errors)<br><code>d_min >= 2t + 1</code> (Correct t errors)</td>
              <td>Minimum Hamming distance conditions for linear block codes.</td>
            </tr>
            <tr>
              <td><strong>Go-Back-N Send Window</strong></td>
              <td><code>Sw <= 2^m - 1</code></td>
              <td>Prevents receiver from accepting duplicate frame as new data when all ACKs are lost.</td>
            </tr>
            <tr>
              <td><strong>Selective Repeat Window</strong></td>
              <td><code>Sw = Rw <= 2^(m - 1)</code></td>
              <td>Prevents overlap between sender and receiver windows (<code>Sw + Rw <= 2^m</code>).</td>
            </tr>
            <tr>
              <td><strong>Pure ALOHA Max Throughput</strong></td>
              <td><code>S = G * e^(-2G) => S_max = 1/(2e) = 18.4%</code></td>
              <td>Occurs at offered load G = 0.5. Vulnerable time = <code>2 * T_fr</code>.</td>
            </tr>
            <tr>
              <td><strong>Slotted ALOHA Max Throughput</strong></td>
              <td><code>S = G * e^(-G) => S_max = 1/e = 36.8%</code></td>
              <td>Occurs at offered load G = 1.0. Vulnerable time = <code>T_fr</code>.</td>
            </tr>
            <tr>
              <td><strong>CSMA/CD Min Frame Size</strong></td>
              <td><code>L_min >= (2 * R * d) / v</code></td>
              <td>Frame transmission time must be >= round-trip propagation time (<code>2 * T_prop</code>).</td>
            </tr>
            <tr>
              <td><strong>CIDR Block Size & Divisibility</strong></td>
              <td><code>N = 2^(32 - n)</code>, First IP mod N == 0</td>
              <td>Block addresses must be contiguous, power of 2, and first address divisible by block size.</td>
            </tr>
            <tr>
              <td><strong>Bandwidth-Delay Product</strong></td>
              <td><code>BDP = Bandwidth (bps) * Delay (s)</code></td>
              <td>Volume of communication pipe in bits; sets minimum sliding window buffer capacity.</td>
            </tr>
          </tbody>
        </table>

        <div style="margin-top: 1.5rem;">
          <a class="btn-link" href="./CN_EXAM_MASTER_SUMMARY.md">📑 Read Full 43KB Master Markdown Summary</a>
        </div>
      </div>
    </div>

    <!-- TAB 3: SOLVED PYQS -->
    <div id="tab-pyqs" class="tab-content">
      <div class="filter-panel">
        <input type="text" id="pyqSearch" class="search-input" placeholder="🔍 Search questions, topics, protocols (e.g. CRC, ALOHA, CIDR)..." oninput="filterPYQs()">
        
        <select id="unitFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Units (1, 2, 3)</option>
          <option value="1">Unit 1 (Data Comm & Phys)</option>
          <option value="2">Unit 2 (DLL & MAC)</option>
          <option value="3">Unit 3 (Network & IPv4)</option>
        </select>

        <select id="marksFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Marks</option>
          <option value="4">4 Marks</option>
          <option value="6">6 Marks</option>
          <option value="7">7 Marks</option>
          <option value="10">10 Marks</option>
        </select>

        <select id="prioFilter" class="filter-select" onchange="filterPYQs()">
          <option value="all">All Priorities</option>
          <option value="High">High Priority</option>
          <option value="Medium">Medium Priority</option>
        </select>
      </div>

      <div id="pyqContainer">
        <!-- Injected via JavaScript -->
      </div>
    </div>

    <!-- TAB 4: FORMULA LAB -->
    <div id="tab-calc" class="tab-content">
      <div class="grid-2">
        
        <!-- Shannon Capacity Calculator -->
        <div class="calc-card">
          <h3>⚡ Shannon Channel Capacity Calculator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Calculates maximum theoretical data rate: <code>C = B * log2(1 + SNR)</code></p>
          <div class="calc-row">
            <label>Bandwidth (MHz):</label>
            <input type="number" id="calcB" class="calc-input" value="2" step="0.1">
            <label>SNR (dB):</label>
            <input type="number" id="calcSNR" class="calc-input" value="56" step="1">
            <button class="calc-btn" onclick="calculateShannon()">Compute Capacity</button>
          </div>
          <div id="shannonResult" class="calc-result">Result: 37.21 Mbps (Linear SNR: 398,107)</div>
        </div>

        <!-- CIDR Block Size Calculator -->
        <div class="calc-card">
          <h3>🌐 CIDR Block Calculator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Calculates total addresses, subnet mask, and host capacity for any prefix <code>/n</code>.</p>
          <div class="calc-row">
            <label>Prefix Length (/n):</label>
            <input type="number" id="calcPrefix" class="calc-input" value="24" min="1" max="32">
            <button class="calc-btn" onclick="calculateCIDR()">Compute CIDR</button>
          </div>
          <div id="cidrResult" class="calc-result">Result: /24 has 256 addresses (254 usable hosts). Mask: 255.255.255.0</div>
        </div>

        <!-- ALOHA Throughput Calculator -->
        <div class="calc-card">
          <h3>📡 ALOHA Throughput Calculator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Compares Pure ALOHA (<code>G*e^(-2G)</code>) vs Slotted ALOHA (<code>G*e^(-G)</code>).</p>
          <div class="calc-row">
            <label>Offered Load (G):</label>
            <input type="number" id="calcG" class="calc-input" value="0.5" step="0.1" min="0">
            <button class="calc-btn" onclick="calculateALOHA()">Compute Throughput</button>
          </div>
          <div id="alohaResult" class="calc-result">Pure ALOHA: 18.39% | Slotted ALOHA: 30.33%</div>
        </div>

        <!-- Mesh Topology Links Calculator -->
        <div class="calc-card">
          <h3>🕸️ Mesh Topology Calculator</h3>
          <p style="color: var(--text-muted); font-size: 0.9rem;">Calculates links <code>N(N-1)/2</code> and required duplex I/O ports per device.</p>
          <div class="calc-row">
            <label>Number of Nodes (N):</label>
            <input type="number" id="calcNodes" class="calc-input" value="6" min="2">
            <button class="calc-btn" onclick="calculateMesh()">Compute Mesh</button>
          </div>
          <div id="meshResult" class="calc-result">Physical Links: 15 | Ports per Node: 5 | Total Ports: 30</div>
        </div>

      </div>
    </div>

    <!-- TAB 5: DOCUMENT LIBRARY -->
    <div id="tab-library" class="tab-content">
      <div class="grid-2">
        <div class="card">
          <h3>📂 Handwritten Vector Notebooks</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Vector-font handwritten notes designed for rapid visual recall:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Handwritten_Notes/cn-unit1-handwritten.pdf">✍️ Unit 1 Handwritten Notes (34 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/cn-unit2-handwritten.pdf">✍️ Unit 2 Handwritten Notes (24 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/cn-unit3-handwritten.pdf">✍️ Unit 3 Handwritten Notes (16 Pages)</a></li>
            <li><a class="btn-link" href="./Handwritten_Notes/cn-pyq-handwritten.pdf">✍️ Solved PYQs Handwritten Notebook (23 Pages)</a></li>
          </ul>
        </div>

        <div class="card">
          <h3>📝 Examination Question Papers</h3>
          <p style="color: var(--text-muted); margin-bottom: 1rem;">Official department and university question papers:</p>
          <ul style="list-style: none; display: flex; flex-direction: column; gap: 0.6rem;">
            <li><a class="btn-link" href="./Previous_Year_Papers/cn-cie-1-and-2.pdf">📑 CIE-1 and CIE-2 Midterm Papers</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/cn-see-2025.pdf">📑 SEE 2025 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/cn-see-2024.pdf">📑 SEE 2024 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/cn-see-jan-2026.pdf">📑 SEE January 2026 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/cn-see-jan-2023.pdf">📑 SEE January 2023 Question Paper</a></li>
            <li><a class="btn-link" href="./Previous_Year_Papers/cn-see-makeup-2023.pdf">📑 SEE Makeup 2023 Question Paper</a></li>
          </ul>
        </div>
      </div>
    </div>

  </div>

  <script>
    const questions = {questions_json_str};

    function switchTab(tabId) {{
      document.querySelectorAll('.tab-content').forEach(tab => tab.classList.remove('active'));
      document.querySelectorAll('.nav-btn').forEach(btn => btn.classList.remove('active'));
      document.getElementById(tabId).classList.add('active');
      event.target.classList.add('active');
    }}

    function renderPYQs(filteredList) {{
      const container = document.getElementById('pyqContainer');
      if (filteredList.length === 0) {{
        container.innerHTML = '<div class="card" style="text-align: center; color: var(--text-muted);">No questions match your filter criteria.</div>';
        return;
      }}
      container.innerHTML = filteredList.map((q, idx) => `
        <div class="q-card" id="${{q.id}}">
          <div class="q-header" onclick="toggleAnswer('${{q.id}}')">
            <div>
              <div class="q-meta">
                <span class="badge badge-unit">Unit ${{q.unit}}</span>
                <span class="badge badge-marks">${{q.marks}} Marks</span>
                <span class="badge" style="background: rgba(245, 158, 11, 0.2); color: var(--warning); border: 1px solid var(--warning);">${{q.priority}} Priority</span>
                <span style="font-size: 0.8rem; color: var(--text-muted);">${{q.years.join(', ')}}</span>
              </div>
              <div class="q-title">Q${{idx + 1}}. ${{q.question}}</div>
            </div>
            <span id="icon-${{q.id}}" style="font-size: 1.2rem; color: var(--accent); margin-left: 1rem;">▼</span>
          </div>
          <div class="q-body" id="body-${{q.id}}">
            <div style="font-size: 0.85rem; color: var(--accent); margin-bottom: 1rem;">
              <strong>Source Citation:</strong> <em>${{q.source_citation || 'Prescribed Textbook'}}</em>
            </div>
            ${{q.answer}}
          </div>
        </div>
      `).join('');
    }}

    function toggleAnswer(id) {{
      const body = document.getElementById('body-' + id);
      const icon = document.getElementById('icon-' + id);
      if (body.classList.contains('open')) {{
        body.classList.remove('open');
        icon.textContent = '▼';
      }} else {{
        body.classList.add('open');
        icon.textContent = '▲';
      }}
    }}

    function filterPYQs() {{
      const search = document.getElementById('pyqSearch').value.toLowerCase();
      const unit = document.getElementById('unitFilter').value;
      const marks = document.getElementById('marksFilter').value;
      const prio = document.getElementById('prioFilter').value;

      const filtered = questions.filter(q => {{
        const matchSearch = q.question.toLowerCase().includes(search) || q.answer.toLowerCase().includes(search);
        const matchUnit = (unit === 'all') || (q.unit.toString() === unit);
        const matchMarks = (marks === 'all') || (q.marks.toString() === marks);
        const matchPrio = (prio === 'all') || (q.priority === prio);
        return matchSearch && matchUnit && matchMarks && matchPrio;
      }});

      renderPYQs(filtered);
    }}

    // Calculation functions
    function calculateShannon() {{
      const B = parseFloat(document.getElementById('calcB').value) * 1e6;
      const snrdB = parseFloat(document.getElementById('calcSNR').value);
      const snrLinear = Math.pow(10, snrdB / 10);
      const C = B * Math.log2(1 + snrLinear);
      const Mbps = (C / 1e6).toFixed(2);
      document.getElementById('shannonResult').innerHTML = `Result: <strong>${{Mbps}} Mbps</strong> (Linear SNR: ${{Math.round(snrLinear).toLocaleString()}})`;
    }}

    function calculateCIDR() {{
      const n = parseInt(document.getElementById('calcPrefix').value);
      if (n < 0 || n > 32) return;
      const total = Math.pow(2, 32 - n);
      const usable = n >= 31 ? (n === 31 ? 2 : 1) : total - 2;
      
      let maskBits = ("1".repeat(n) + "0".repeat(32 - n)).match(/.{{1,8}}/g);
      let mask = maskBits.map(b => parseInt(b, 2)).join('.');

      document.getElementById('cidrResult').innerHTML = `Result: /${{n}} has <strong>${{total.toLocaleString()}} addresses</strong> (${{usable.toLocaleString()}} usable hosts).<br>Subnet Mask: <strong>${{mask}}</strong>`;
    }}

    function calculateALOHA() {{
      const G = parseFloat(document.getElementById('calcG').value);
      const S_pure = (G * Math.exp(-2 * G) * 100).toFixed(2);
      const S_slotted = (G * Math.exp(-G) * 100).toFixed(2);
      document.getElementById('alohaResult').innerHTML = `At G = ${{G}}: Pure ALOHA Throughput: <strong>${{S_pure}}%</strong> | Slotted ALOHA: <strong>${{S_slotted}}%</strong>`;
    }}

    function calculateMesh() {{
      const N = parseInt(document.getElementById('calcNodes').value);
      const links = (N * (N - 1)) / 2;
      const portsPerNode = N - 1;
      const totalPorts = N * (N - 1);
      document.getElementById('meshResult').innerHTML = `Physical Duplex Links: <strong>${{links}}</strong> | Ports per Node: <strong>${{portsPerNode}}</strong> | Total Ports: <strong>${{totalPorts}}</strong>`;
    }}

    // Initial render
    window.addEventListener('DOMContentLoaded', () => {{
      renderPYQs(questions);
    }});
  </script>
</body>
</html>
"""
    with open(TARGET_PATH, "w", encoding="utf-8") as f:
        f.write(html_template)
    print(f"Generated dashboard at {TARGET_PATH} ({len(html_template)} bytes)")

if __name__ == "__main__":
    generate_dashboard()
