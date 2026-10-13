# 📦 Computer Networks (24IS53) — Comprehensive Materials & Exam Kit

Welcome to the **Computer Networks (24IS53)** dedicated revision and study package. This directory consolidates all notes, presentations, vector handwritten notebooks, solved previous year questions (PYQs), question papers, and calculation tools in one place.

---

## 🗂️ Directory Structure & Contents

```text
CN_Materials/
│
├── 📖 CN_EXAM_MASTER_SUMMARY.md       -> The definitive high-yield exam revision guide & cheatsheet
├── 📘 CN_ALL_PYQS_SOLVED.md           -> All 20 in-scope exam questions with 100% verified model answers
├── 🌐 CN_EXAM_REVISION_KIT.html       -> Interactive, self-contained offline study dashboard & formula lab
├── 📜 README.md                       -> This directory guide
│
├── 📂 Notes_and_Slides/               -> Lecture presentations (PPTX), converted PDFs, and interactive HTML
│   ├── Unit1/
│   │   ├── cn-unit1-complete.pdf      (Full Unit 1 lecture presentation - 34 slides)
│   │   ├── cn-unit1-complete.pptx     (Original PowerPoint file)
│   │   └── unit-1-notes.html          (Full interactive textbook note with interactive quizzes)
│   ├── Unit2/
│   │   ├── cn-unit2-complete.pdf      (Full Unit 2 lecture presentation - 24 slides)
│   │   ├── cn-unit2-complete.pptx     (Original PowerPoint file)
│   │   └── unit-2-notes.html          (Full interactive textbook note)
│   └── Unit3/
│       ├── cn-unit3a-ipv4.pdf         (Unit 3 IPv4 Addressing presentation - 16 slides)
│       ├── cn-unit3a-ipv4.pptx        (Original PowerPoint file)
│       ├── is53-cn-unit3a-ipv4.pdf    (Department lecture deck)
│       └── unit-3-notes.html          (Classful & Classless CIDR/VLSM interactive textbook note)
│
├── 📂 Handwritten_Notes/              -> High-resolution vector handwritten notebooks (open-source vector fonts)
│   ├── cn-unit1-handwritten.pdf       (Unit 1 handwritten exam notebook - 34 pages)
│   ├── cn-unit2-handwritten.pdf       (Unit 2 handwritten exam notebook - 24 pages)
│   ├── cn-unit3-handwritten.pdf       (Unit 3 handwritten exam notebook - 16 pages)
│   └── cn-pyq-handwritten.pdf         (Solved PYQs handwritten revision notebook - 23 pages)
│
├── 📂 Previous_Year_Papers/           -> Actual question papers from CIE & SEE examinations
│   ├── cn-cie-1-and-2.pdf             (CIE-1 & CIE-2 Midterm question papers)
│   ├── cn-see-2024.pdf                (SEE 2024 Question Paper)
│   ├── cn-see-2025.pdf                (SEE 2025 Question Paper)
│   ├── cn-see-2025-old.pdf            (SEE 2025 Old Scheme Question Paper)
│   ├── cn-see-jan-2023.pdf            (SEE January 2023 Question Paper)
│   ├── cn-see-jan-2026.pdf            (SEE January 2026 Question Paper)
│   ├── cn-see-makeup-2023.pdf         (SEE Makeup 2023 Question Paper)
│   └── pyq-answers.html               (Web-ready PYQ browser application)
│
└── 📂 Data_and_Scripts/               -> Underlying dataset and enrichment generation scripts
    ├── cn.json                        (Canonical JSON database containing all 20 questions + model answers)
    ├── build_cn_u1_enriched.py        (Unit 1 enrichment script)
    ├── build_cn_u2_enriched.py        (Unit 2 enrichment script)
    ├── build_cn_u3_enriched.py        (Unit 3 enrichment script)
    ├── generate_cn_u1_assets.py       (Asset generator)
    ├── generate_cn_u2_assets.py       (Asset generator)
    ├── generate_cn_u3_assets.py       (Asset generator)
    └── inspect_cn_u3.py               (Syllabus cutoff verification inspector)
```

---

## 🎯 Exam Syllabus Scope & Cutoffs (CIE-1 & SEE Target)

| Unit | Scope Coverage | High-Frequency Exam Topics | Solved PYQs Available |
|:---:|---|---|:---:|
| **Unit 1** | Components, Topologies, Switching, TCP/IP vs OSI, Impairments, Nyquist & Shannon, Line Coding | Hybrid Topology derivation ($N(N-1)/2$), TCP/IP 5-layer functions, Nyquist/Shannon SNR calculations, AMI line coding | **6 Questions** (cn-q01 to cn-q06) |
| **Unit 2** | Framing (Bit/Byte stuffing), Error Control (CRC, Checksum, Hamming), ARQ (Stop-and-Wait, GBN, SR), MAC (ALOHA, CSMA/CD, CSMA/CA), CDMA, Ethernet Frame | CRC Modulo-2 division, Checksum calculation, ARP Packet format, Sliding window proofs ($S_w \le 2^m - 1$ and $S_w \le 2^{m-1}$), Pure/Slotted ALOHA throughput | **8 Questions** (cn-q07 to cn-q14) |
| **Unit 3** | Network Layer Services, Datagram vs Virtual Circuit, IPv4 Classful & Classless (CIDR / VLSM) | Datagram vs VC comparison, Subnet mask mechanics, Hierarchical CIDR allocation (ISP blocks), VLSM design, Bandwidth-Delay Product | **6 Questions** (cn-q15 to cn-q20) |

---

## 🚀 Quick Start Guide

1. **For Fast 1-Night Exam Revision**:  
   Read [`CN_EXAM_MASTER_SUMMARY.md`](./CN_EXAM_MASTER_SUMMARY.md) for formulas, definitions, diagrams, and high-yield derivations.
2. **For Practicing Exam Numerical & Theory Questions**:  
   Review [`CN_ALL_PYQS_SOLVED.md`](./CN_ALL_PYQS_SOLVED.md) which contains step-by-step model answers for all 20 past paper questions.
3. **For Interactive Browser Study & Diagram Viewing**:  
   Double click and open [`CN_EXAM_REVISION_KIT.html`](./CN_EXAM_REVISION_KIT.html) in any modern web browser (Edge, Chrome, Brave, Firefox).
4. **For Printing / Handwritten Practice**:  
   Browse the [`Handwritten_Notes/`](./Handwritten_Notes/) directory for vector handwritten notebook PDFs.
