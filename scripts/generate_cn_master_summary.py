#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_cn_master_summary.py
Generates the comprehensive, exam-grade master revision guide:
CN_Materials/CN_EXAM_MASTER_SUMMARY.md
"""

import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TARGET_PATH = os.path.join(ROOT, "CN_Materials", "CN_EXAM_MASTER_SUMMARY.md")

SUMMARY_CONTENT = r"""# 📖 Computer Networks (24IS53) — Exam Master Revision Guide & Cheatsheet

> **Department of Information Science & Engineering · Semester V**  
> **Course Code:** `24IS53` | **Credits:** `4:0:0`  
> **Target Examinations:** CIE-1 Midterms & Semester End Examination (SEE)  
> **Authoritative Scope:** Unit 1 (Full), Unit 2 (Full), Unit 3 (Up to Classless IPv4 / CIDR / VLSM)

---

## 📑 Table of Contents

1. [Exam Scope, Pattern & Mark Weightage](#1-exam-scope-pattern--mark-weightage)
2. [Master Formula Sheet & Rapid Calculation Reference](#2-master-formula-sheet--rapid-calculation-reference)
3. [Unit 1: Fundamentals of Data Communication & Physical Layer](#3-unit-1-fundamentals-of-data-communication--physical-layer)
   - [1.1 Five Components of Data Communication](#11-five-components-of-data-communication)
   - [1.2 Four Fundamental Characteristics](#12-four-fundamental-characteristics)
   - [1.3 Transmission Modes: Simplex, Half-Duplex, Full-Duplex](#13-transmission-modes-simplex-half-duplex-full-duplex)
   - [1.4 Network Topologies & Formulas (Mesh, Star, Bus, Ring, Hybrid)](#14-network-topologies--formulas)
   - [1.5 Circuit Switching vs Packet Switching](#15-circuit-switching-vs-packet-switching)
   - [1.6 OSI 7-Layer vs TCP/IP 5-Layer Suite & Encapsulation](#16-osi-7-layer-vs-tcpip-5-layer-suite--encapsulation)
   - [1.7 Transmission Impairments (Attenuation, Distortion, Noise)](#17-transmission-impairments)
   - [1.8 Data Rate Limits: Nyquist Bit Rate & Shannon Capacity](#18-data-rate-limits-nyquist--shannon)
   - [1.9 Digital Line Coding Techniques & Waveforms](#19-digital-line-coding-techniques--waveforms)
4. [Unit 2: Data Link Layer, Error Control, Sliding Windows & MAC](#4-unit-2-data-link-layer-error-control-sliding-windows--mac)
   - [2.1 Data Link Layer Services & Framing (Bit & Byte Stuffing)](#21-data-link-layer-services--framing)
   - [2.2 Error Control & Hamming Distance Conditions](#22-error-control--hamming-distance-conditions)
   - [2.3 Cyclic Redundancy Check (CRC) Polynomial Division](#23-cyclic-redundancy-check-crc-polynomial-division)
   - [2.4 Internet Checksum Calculation (16-bit 1's Complement)](#24-internet-checksum-calculation)
   - [2.5 Sliding Window ARQ Protocols (Stop-and-Wait, GBN, SR)](#25-sliding-window-arq-protocols)
   - [2.6 Multiple Access Protocols (ALOHA, CSMA, CSMA/CD, CSMA/CA)](#26-multiple-access-protocols)
   - [2.7 Controlled Access & CDMA Orthogonal Sequences](#27-controlled-access--cdma-orthogonal-sequences)
   - [2.8 IEEE 802.3 Ethernet Frame & Minimum Length Derivation](#28-ieee-8023-ethernet-frame--minimum-length-derivation)
   - [2.9 Address Resolution Protocol (ARP - RFC 826)](#29-address-resolution-protocol-arp---rfc-826)
5. [Unit 3: Network Layer Services & IPv4 Addressing](#5-unit-3-network-layer-services--ipv4-addressing)
   - [3.1 Network Layer Services: Datagram vs Virtual Circuit](#31-network-layer-services-datagram-vs-virtual-circuit)
   - [3.2 IPv4 Addressing & Notation](#32-ipv4-addressing--notation)
   - [3.3 Classful Addressing Scheme & Flaws](#33-classful-addressing-scheme--flaws)
   - [3.4 Classless Addressing (CIDR) Rules & Subnet Masks](#34-classless-addressing-cidr-rules--subnet-masks)
   - [3.5 Variable Length Subnet Masking (VLSM) Allocation Trace](#35-variable-length-subnet-masking-vlsm-allocation-trace)
   - [3.6 Bandwidth-Delay Product (BDP)](#36-bandwidth-delay-product-bdp)
6. [Top High-Yield Exam Traps & Examiner Tips](#6-top-high-yield-exam-traps--examiner-tips)

---

# 1. Exam Scope, Pattern & Mark Weightage

### 🎯 Syllabus Boundary (CIE-1 Strict Limits)
- **Included**:
  - **Unit 1**: Full (Data communications, topologies, switching, OSI/TCP-IP, impairments, data rate limits, line coding, media).
  - **Unit 2**: Full (Framing, error control, block codes, Hamming distance, CRC, checksum, Stop-and-Wait, Go-Back-N, Selective Repeat, ALOHA, CSMA, CSMA/CD, CSMA/CA, CDMA, Ethernet frame, ARP).
  - **Unit 3**: Truncated strictly up to **Classless IPv4 Addressing / CIDR / VLSM**.
- **Excluded (Out of Scope for CIE-1)**:
  - Unit 3 after IPv4 classless: NAT, IPv4 datagram header fields/fragmentation, ICMP, Routing algorithms (Dijkstra, Bellman-Ford, DVMRP).
  - Units 4 & 5: IPv6, Transport Layer (TCP/UDP, congestion control), Application Layer (DNS, HTTP).

### 📊 Marks Breakdown by Topic Type
- **Numerical Problems (30–40% Marks)**:
  - Mesh topology links & ports calculation ($N(N-1)/2$).
  - Shannon Channel Capacity & Nyquist Bit Rate calculations ($C = B \log_2(1+\text{SNR})$).
  - Modulo-2 binary CRC division & codeword verification.
  - 16-bit Internet Checksum addition and verification.
  - Pure & Slotted ALOHA throughput calculations ($S = G e^{-2G}$, $S = G e^{-G}$).
  - CSMA/CD minimum frame size calculation ($L_{\min} = 2 \times R \times d / v$).
  - CIDR block allocation, first/last address, and VLSM sub-allocation tables.
- **Proofs & Justifications (20–25% Marks)**:
  - Justify why Send Window size $S_w \le 2^m - 1$ in Go-Back-N protocol.
  - Justify why Send Window size $S_w \le 2^{m-1}$ in Selective Repeat protocol.
  - Minimum Hamming distance conditions ($d_{\min} \ge s+1$ and $d_{\min} \ge 2t+1$).
- **Architecture & Protocol Diagrams (35–45% Marks)**:
  - TCP/IP 5-layer model with PDUs & OSI comparison.
  - Star-Bus hybrid network architecture.
  - Stop-and-Wait ARQ lost frame & lost ACK sequence diagrams.
  - Selective Repeat ARQ window movement diagrams.
  - ARP packet layout (28-byte RFC 826).
  - IEEE 802.3 Ethernet frame structure.

---

# 2. Master Formula Sheet & Rapid Calculation Reference

| Concept | Formula | Key Variables & Units | Exam Tips / Traps |
|---|---|---|---|
| **Mesh Topology Physical Links** | $L = \frac{N(N - 1)}{2}$ | $N =$ number of nodes | Each node requires $N - 1$ duplex ports |
| **Star Topology Physical Links** | $L = N$ | $N =$ number of nodes | Requires 1 central hub/switch with $N$ ports |
| **Decibel Attenuation / Gain** | $\text{dB} = 10 \log_{10}\left(\frac{P_2}{P_1}\right)$ | $P_1 =$ input power, $P_2 =$ output power | If signal is attenuated, $P_2 < P_1 \implies \text{dB}$ is negative |
| **Signal-to-Noise Ratio (Linear)** | $\text{SNR} = 10^{\frac{\text{SNR}_{\text{dB}}}{10}}$ | $\text{SNR}_{\text{dB}}$ in decibels | **Trap:** Never plug $\text{dB}$ value directly into Shannon formula! Must convert to linear first! |
| **Nyquist Maximum Bit Rate** | $C_{\text{Nyquist}} = 2B \log_2(L)$ | $B =$ bandwidth (Hz), $L =$ signal levels | Applies to **noiseless** channels only |
| **Shannon Channel Capacity** | $C_{\text{Shannon}} = B \log_2(1 + \text{SNR})$ | $B =$ bandwidth (Hz), $\text{SNR} =$ linear ratio | Theoretical maximum capacity for **noisy** channels |
| **Bit Stuffing Rule** | Stuff `0` after five consecutive `1`s | Flag: `01111110` (`0x7E`) | Receiver deletes any `0` appearing after five consecutive `1`s |
| **Hamming Distance for Error Detection** | $d_{\min} \ge s + 1$ | $s =$ number of bits corrupted | To detect 2-bit errors: $d_{\min} \ge 3$ |
| **Hamming Distance for Error Correction** | $d_{\min} \ge 2t + 1$ | $t =$ number of bits correctable | To correct 1-bit error: $d_{\min} \ge 3$ |
| **CRC FCS Length** | $r = \text{deg}(G(x))$ | $G(x) =$ generator polynomial of degree $r$ | Append $r$ zeros to dataword before modulo-2 division |
| **Stop-and-Wait Efficiency** | $\eta = \frac{T_{\text{tx}}}{T_{\text{tx}} + 2 T_{\text{prop}}} = \frac{1}{1 + 2a}$ | $a = \frac{T_{\text{prop}}}{T_{\text{tx}}}$, $T_{\text{prop}} = \frac{d}{v}$, $T_{\text{tx}} = \frac{L}{R}$ | In high-latency links ($a \gg 1$), efficiency collapses close to $0$ |
| **Go-Back-N Max Send Window** | $S_w \le 2^m - 1$ | $m =$ sequence number bit length | Receive window is strictly $R_w = 1$ |
| **Selective Repeat Max Windows** | $S_w = R_w \le 2^{m-1}$ | $m =$ sequence number bit length | Condition: $S_w + R_w \le 2^m \implies S_w \le 2^{m-1}$ |
| **Pure ALOHA Throughput** | $S = G e^{-2G}$ | $G =$ offered load in frames per $T_{\text{fr}}$ | Max throughput $S_{\max} = \frac{1}{2e} \approx 0.184$ (18.4%) at $G = 0.5$ |
| **Slotted ALOHA Throughput** | $S = G e^{-G}$ | $G =$ offered load in frames per $T_{\text{fr}}$ | Max throughput $S_{\max} = \frac{1}{e} \approx 0.368$ (36.8%) at $G = 1.0$ |
| **CSMA/CD Minimum Frame Length** | $T_{\text{tx}} \ge 2 \times T_{\text{prop}} \implies L_{\min} \ge \frac{2 \times R \times d}{v}$ | $R =$ data rate (bps), $d =$ max cable length (m), $v =$ wave velocity (m/s) | Factor of 2 represents **round-trip propagation time** ($2\tau$) |
| **Ethernet Minimum Frame Size** | $L_{\min} = 64 \text{ bytes (512 bits)}$ | $R = 10 \text{ Mbps}$, Slot Time $= 51.2\ \mu\text{s}$ | Payload minimum $= 46 \text{ bytes}$ ($46 + 18 \text{ header/trailer} = 64\text{B}$) |
| **CIDR Block Size** | $N = 2^{32 - n}$ | $n =$ prefix length (slash value $/n$) | Must be an exact power of 2 |
| **CIDR Network (First) Address** | $\text{First Address} = \text{IP} \ \mathbf{AND}\ \text{Mask}$ | Bitwise AND operation | Host portion (last $32-n$ bits) all zeros |
| **CIDR Broadcast (Last) Address** | $\text{Last Address} = \text{IP}\ \mathbf{OR}\ (\mathbf{NOT}\ \text{Mask})$ | Bitwise OR with inverted mask | Host portion (last $32-n$ bits) all ones |
| **Bandwidth-Delay Product (BDP)** | $\text{BDP} = \text{Bandwidth (bps)} \times \text{Delay (s)}$ | Volume of the link pipe in bits | Maximum bits in flight; dictates minimum buffer size |

---

# 3. Unit 1: Fundamentals of Data Communication & Physical Layer

## 1.1 Five Components of Data Communication
Data communication is the exchange of data between two devices via a transmission medium. Every data communication system consists of 5 components:

```text
               +-------------------------------------------+
               |                  MESSAGE                  |
               +-------------------------------------------+
                                     |
                                     v
+------------+               +---------------+               +------------+
|   SENDER   | ------------> | MEDIUM (LINK) | ------------> |  RECEIVER  |
+------------+               +---------------+               +------------+
      ^                                                            ^
      |                                                            |
+------------+                                               +------------+
|  PROTOCOL  | <============ Rule Set Governs =============> |  PROTOCOL  |
+------------+                                               +------------+
```

1. **Message**: The information (data) to be communicated (text, numbers, pictures, audio, video).
2. **Sender**: The device that creates and transmits the data message (computer, workstation, telephone handset, video camera).
3. **Receiver**: The device that receives the message (computer, TV set, printer).
4. **Transmission Medium**: The physical path over which a message travels from sender to receiver (twisted pair, coaxial cable, fiber optic cable, or radio waves).
5. **Protocol**: A set of rules that governs data communications. It represents an agreement between communicating devices without which two devices may be connected but cannot communicate (just like two people speaking different languages).

---

## 1.2 Four Fundamental Characteristics
For a data communication system to be effective, it must satisfy four key characteristics:
1. **Delivery**: The system must deliver data to the correct destination. Data must be received only by the intended device or user.
2. **Accuracy**: The system must deliver data accurately without corruption. Data that has been altered in transmission and left uncorrected is unusable.
3. **Timeliness**: The system must deliver data in a timely manner. Data delivered late is useless (e.g., real-time audio and video streams must be delivered with minimum delay).
4. **Jitter**: Jitter refers to the variation in packet arrival time. It is the uneven delay in the delivery of audio or video packets. High jitter causes choppy audio/video playback.

---

## 1.3 Transmission Modes: Simplex, Half-Duplex, Full-Duplex

```text
1. Simplex:
   [Station A] -------------------------------------> [Station B]
   (Unidirectional only; e.g., Traditional Keyboard to CPU, Television Broadcast)

2. Half-Duplex:
   [Station A] -------------------------------------> [Station B] (Time 1)
   [Station A] <------------------------------------- [Station B] (Time 2)
   (Bidirectional, but only ONE direction at a time; e.g., Walkie-talkie)

3. Full-Duplex:
   [Station A] <====================================> [Station B] (Simultaneous)
   (Bidirectional simultaneously; channel capacity shared; e.g., Telephone network)
```

- **Simplex**: Communication is strictly unidirectional. Only one of the two devices can transmit; the other can only receive.
- **Half-Duplex**: Both stations can transmit and receive, but **not at the same time**. When one device is transmitting, the other can only listen. The entire capacity of the channel is taken over by whichever of the two devices is transmitting at that moment.
- **Full-Duplex**: Both stations can transmit and receive simultaneously. Signals going in either direction share the link capacity, either via physically separate transmission paths or by dividing channel bandwidth into two frequencies.

---

## 1.4 Network Topologies & Formulas

A network topology is the geometric representation of the relationship of all the links and linking nodes to one another.

```text
       MESH                         STAR                          BUS
     [A]-----[B]                    [A]   [B]              ===+========+========+===
      | \   / |                       \   /                   |        |        |
      |  \ /  |                      [SWITCH]                [A]      [B]      [C]
      |   X   |                       /   \
      |  / \  |                     [C]   [D]                 Tap & Drop Lines
     [C]-----[D]
```

### Comparative Analysis Table:

| Metric | Mesh Topology | Star Topology | Bus Topology | Ring Topology |
|---|---|---|---|---|
| **Physical Links Formula** | $\mathbf{\frac{N(N-1)}{2}}$ | $\mathbf{N}$ | **1 backbone** + $N$ drops | $\mathbf{N}$ point-to-point |
| **I/O Ports Required Per Device** | $\mathbf{N - 1}$ ports | **1 port** (Switch needs $N$) | **1 port** | **2 ports** (RX & TX) |
| **Cabling Requirement** | Highest (quadratic growth) | Moderate (linear growth) | Lowest | Low |
| **Fault Isolation** | Excellent (dedicated line) | Excellent (faulty link isolated) | Poor (break halts entire bus)| Poor (unidirectional break) |
| **Bottleneck Point** | None | **Central Hub / Switch** | Backbone Cable | Any single repeater |
| **Security / Privacy** | Maximum (dedicated links) | High | Low (broadcast medium) | Low (token passes through all)|

### Star-Bus Hybrid Topology (Exam Favorite Problem):
A common architecture in modern campus or department buildings: a **Star backbone** connecting multiple **Bus network branches**.

```text
                     +----------------------------+
                     |    CENTRAL HUB / SWITCH    |
                     +----------------------------+
                       /            |           \
         Drop cable 1 /  Drop cable | 2          \ Drop cable 3
                     v              v             v
                [Hub/Tap 1]    [Hub/Tap 2]    [Hub/Tap 3]
                 |   |   |      |   |   |      |   |   |
                W1  W2  W3     W4  W5  W6     W7  W8  W9
               <---Bus 1--->  <---Bus 2--->  <---Bus 3--->
```
- **Advantages**: Combines the isolation and centralization of star with the cost-effective cabling of bus subnets. If one bus subnet fails, all other subnets remain completely operational.

---

## 1.5 Circuit Switching vs Packet Switching

| Parameter | Circuit Switching | Packet Switching (Datagram) | Packet Switching (Virtual Circuit) |
|---|---|---|---|
| **Dedicated Path** | Yes, physical copper/frequency dedicated | No, dynamic packet routing | Logical dedicated path (VCI based) |
| **Call Setup Phase** | **Mandatory** before data transfer | **None** (Connectionless) | **Mandatory** setup phase |
| **Bandwidth Reservation**| Guaranteed, dedicated (wasted if idle) | Dynamic statistical multiplexing | Dynamic with QoS reservation |
| **Store & Forward Delay**| None once established | Yes, at every intermediate router | Yes, at every intermediate switch |
| **Routing Decision** | Made once at call establishment | Made **independently for every packet**| Made once during call setup |
| **Packet Sequence** | In-order delivery guaranteed | Out-of-order possible; reassembly needed | In-order delivery guaranteed |
| **Header Overhead** | Minimal (no destination address per frame)| High (full source/dest IP in each packet)| Low (short VCI tag in header) |
| **Failure Recovery** | Call drops if any node on path fails | Packets dynamically detour around failure | Path must be torn down and reset |

---

## 1.6 OSI 7-Layer vs TCP/IP 5-Layer Suite & Encapsulation

```text
  OSI 7-LAYER MODEL             TCP/IP 5-LAYER SUITE             DATA UNIT (PDU)
+-------------------+          +-------------------+          +-------------------+
| 7. Application    | \        |                   |          |                   |
| 6. Presentation   |  ----->  | 5. Application    |  ----->  | Message / Data    |
| 5. Session        | /        |                   |          |                   |
+-------------------+          +-------------------+          +-------------------+
| 4. Transport      |  ----->  | 4. Transport      |  ----->  | Segment / User Datagram
+-------------------+          +-------------------+          +-------------------+
| 3. Network        |  ----->  | 3. Network (IP)   |  ----->  | Packet / Datagram |
+-------------------+          +-------------------+          +-------------------+
| 2. Data Link      |  ----->  | 2. Data Link      |  ----->  | Frame             |
+-------------------+          +-------------------+          +-------------------+
| 1. Physical       |  ----->  | 1. Physical       |  ----->  | Bits (0s and 1s)  |
+-------------------+          +-------------------+          +-------------------+
```

### Functions of Each Layer:
1. **Physical Layer**: Transmission of raw bitstream over physical medium; mechanical and electrical specifications, bit rate, bit synchronization, line configuration, physical topology, and transmission mode.
2. **Data Link Layer**: Node-to-node (hop-to-hop) error-free frame delivery; framing, physical (MAC) addressing, flow control, error detection/correction (CRC), access control (MAC protocols).
3. **Network Layer**: Source-to-destination (host-to-host) delivery of individual packets across multiple networks; logical (IP) addressing, routing, forwarding, packetizing.
4. **Transport Layer**: Process-to-process delivery of the entire message; service-point (port) addressing, segmentation and reassembly, connection control (TCP vs UDP), flow control, error control.
5. **Application Layer**: Enables user/application access to network services; HTTP, DNS, SMTP, FTP.

---

## 1.7 Transmission Impairments

Signals travel through transmission media which are not perfect. Signal impairment leads to signal corruption:

```text
                  TRANSMISSION IMPAIRMENTS
                /           |             \
          Attenuation   Distortion       Noise
          (Loss of      (Form change;    (Spurious signals;
           energy)       phase shift)     thermal, induced, crosstalk, impulse)
```

1. **Attenuation**: Loss of energy as a signal propagates through a medium. Amplifiers or repeaters are used to restore signal strength.
   $$\text{Attenuation (dB)} = 10 \log_{10}\left(\frac{P_2}{P_1}\right)$$
2. **Distortion**: The signal alters its form or shape. Occurs in composite signals composed of different frequency components because each frequency component travels at a different speed through the medium, causing delay distortion and phase shifts.
3. **Noise**: Unwanted external energy introduced into the transmission link:
   - **Thermal Noise**: Random motion of electrons in conductors; proportional to absolute temperature.
   - **Induced Noise**: Electromagnetic interference from external motors, appliances, power lines.
   - **Crosstalk**: Effect of one wire on another (induction between adjacent parallel wire pairs).
   - **Impulse Noise**: Sudden, high-energy spikes caused by lightning, power transients, or mechanical relays (primary cause of digital transmission burst errors).

---

## 1.8 Data Rate Limits: Nyquist & Shannon

### A. Nyquist Bit Rate (Noiseless Channel)
For an idealized, noiseless channel of bandwidth $B$ (Hz) transmitting a signal with $L$ distinct discrete signal levels:
$$C_{\text{Nyquist}} = 2 \times B \times \log_2(L) \quad \text{bps}$$

### B. Shannon Channel Capacity (Noisy Channel)
For a channel with bandwidth $B$ subjected to random Gaussian thermal noise with signal-to-noise ratio $\text{SNR}$:
$$C_{\text{Shannon}} = B \times \log_2(1 + \text{SNR}) \quad \text{bps}$$

> [!WARNING]
> If SNR is given in decibels ($\text{SNR}_{\text{dB}}$), **always convert to linear first**:
> $$\text{SNR}_{\text{linear}} = 10^{\frac{\text{SNR}_{\text{dB}}}{10}}$$

### Worked Exam Problem:
**Problem:** A channel has a bandwidth of $2\text{ MHz}$. The SNR for this channel is $56\text{ dB}$.
1. Calculate the maximum theoretical channel capacity.
2. If we wish to achieve this capacity, how many signal levels $L$ are required?

**Solution Step-by-Step:**
1. Convert $\text{SNR}_{\text{dB}} = 56\text{ dB}$ to linear ratio:
   $$\text{SNR} = 10^{56 / 10} = 10^{5.6} \approx 398,107.17$$
2. Compute Shannon Capacity:
   $$C = B \log_2(1 + \text{SNR}) = 2 \times 10^6 \times \log_2(398,108.17)$$
   Since $\log_2(x) = \frac{\ln(x)}{\ln(2)}$:
   $$\log_2(398,108.17) = \frac{12.8945}{0.69315} \approx 18.604 \implies C \approx 2 \times 10^6 \times 18.604 = 37.21\text{ Mbps}$$
3. Find signal levels $L$ using Nyquist formula:
   $$C = 2 B \log_2(L) \implies 37.21 \times 10^6 = 2 \times (2 \times 10^6) \times \log_2(L)$$
   $$\log_2(L) = \frac{37.21}{4} = 9.3025 \implies L = 2^{9.3025} \approx 632 \text{ discrete levels}$$
   *(In practical modulation schemes, $L$ is rounded to a power of 2, i.e., $L = 512$ or $1024$ levels).*

---

## 1.9 Digital Line Coding Techniques & Waveforms

Line coding converts a sequence of binary bits into a discrete digital signal waveform.

```text
Bit Stream:     1       1       0       0       1       0       1       0
-----------------------------------------------------------------------------
NRZ-L:       [ -V ]  [ -V ]  [ +V ]  [ +V ]  [ -V ]  [ +V ]  [ -V ]  [ +V ]
             (Level represents bit value: 1 = negative voltage, 0 = positive)

NRZ-I:       [Trans] [Trans] [NoTr]  [NoTr]  [Trans] [NoTr]  [Trans] [NoTr]
             (Invert/transition on 1; no transition on 0)

Manchester:  [H -> L][H -> L][L -> H][L -> H][H -> L][L -> H][H -> L][L -> H]
             (Transition in the middle of EVERY bit: 1 = High to Low, 0 = Low to High)

Diff. Manch: [Trans at start for 0; transition in middle always]

Bipolar AMI: [ +V ]  [ -V ]  [  0 ]  [  0 ]  [ +V ]  [  0 ]  [ -V ]  [  0 ]
             (0 = Zero voltage; 1 = Alternating positive and negative voltages)

Pseudoternary:[  0 ]  [  0 ]  [ +V ]  [ -V ]  [  0 ]  [ +V ]  [  0 ]  [ -V ]
             (1 = Zero voltage; 0 = Alternating positive and negative voltages)
```

- **DC Component**: When voltage stays non-zero for long periods, DC buildup occurs, preventing signal passage through transformers and capacitive couplers. Bipolar AMI and Manchester eliminate DC component.
- **Baseline Wandering**: Long strings of 0s or 1s cause the receiver's averaging threshold to drift. Prevented by transition-rich codes (Manchester) or scrambling (B8ZS, HDB3).

---

# 4. Unit 2: Data Link Layer, Error Control, Sliding Windows & MAC

## 2.1 Data Link Layer Services & Framing
Framing separates bits belonging to one source from bits belonging to another by packaging physical bits into discrete frames:

```text
1. Byte Stuffing (Character-Oriented Framing):
   [FLAG] ... [Data Bytes] ... [FLAG]
   If FLAG or ESC occurs inside Data, transmitter precedes it with ESC byte.
   Payload: [A] [FLAG] [B] ----Stuffed----> [A] [ESC] [FLAG] [B]
   Payload: [A] [ESC]  [B] ----Stuffed----> [A] [ESC] [ESC]  [B]

2. Bit Stuffing (Bit-Oriented Framing):
   [01111110] ... [Frame Payload Bits] ... [01111110]
   Transmitter rule: Whenever FIVE consecutive 1s (11111) are encountered in data,
   STUFF a '0' bit immediately after the 5th 1.
   Receiver rule: Whenever FIVE consecutive 1s are followed by a '0', DROP the '0'.
```

### Worked Bit Stuffing Example:
- **Original Data**: `0111111011111001`
- **After Stuffing**: `011111`**0**`1011111`**0**`001`
- Flag `01111110` is added at start and end. The receiver will never confuse data with the flag pattern!

---

## 2.2 Error Control & Hamming Distance Conditions

### Hamming Distance $d(x,y)$:
The number of bit positions in which two codewords of equal length differ (computed via XOR, count the number of 1s).
- **Minimum Hamming Distance $d_{\min}$**: The smallest Hamming distance between all valid pairs of codewords in a code.

### Fundamental Theorems:
1. **Error Detection Condition**: To guarantee detection of up to $s$ bit errors:
   $$\mathbf{d_{\min} \ge s + 1}$$
   *Intuition*: Corrupting $s$ bits transforms a valid codeword into an invalid word that is distance $s$ away. Since $d_{\min} \ge s+1$, the corrupted word cannot equal any other valid codeword!
2. **Error Correction Condition**: To guarantee correction of up to $t$ bit errors:
   $$\mathbf{d_{\min} \ge 2t + 1}$$
   *Intuition*: Non-overlapping decision spheres of radius $t$ around each valid codeword ensure the nearest valid codeword is uniquely determined.

---

## 2.3 Cyclic Redundancy Check (CRC) Polynomial Division

CRC is a hardware-efficient linear block code based on modulo-2 binary arithmetic (XOR without carries or borrows).

```text
Sender Steps:
1. Given Dataword D of k bits and Generator Polynomial G(x) of degree r (divisor has r+1 bits).
2. Append r zeros to the dataword: D * 2^r.
3. Divide (D * 2^r) by G using Modulo-2 binary division.
4. The r-bit remainder is the Frame Check Sequence (FCS) / CRC bits.
5. Transmit Codeword C = [Dataword | FCS].

Receiver Steps:
1. Divide received Codeword C' by G using Modulo-2 binary division.
2. If Remainder == 0: Accept frame (no error detected).
3. If Remainder != 0: Reject frame (error detected).
```

### Worked Exam Problem:
- **Dataword**: `101011` ($k = 6$ bits)
- **Divisor**: $x^3 + x + 1 \implies \mathbf{1011}$ (degree $r = 3$)
- **Appended Zeros**: $r = 3$ zeros $\implies \mathbf{101011000}$

```text
               100111  (Quotient)
         -------------
  1011  ) 101011000
          1011
          ----
            0111
            0000
            ----
             1111
             1011
             ----
              1000
              1011
              ----
               0110
               0000
               ----
                1100
                1011
                ----
                 111   <-- Remainder (FCS = 111, 3 bits)
```
- **Transmitted Codeword**: `101011` + `111` = **`101011111`**
- **Receiver Verification**: Modulo-2 division of `101011111` by `1011` yields remainder `000` $\implies$ Accepted!

---

## 2.4 Internet Checksum Calculation (16-bit 1's Complement)

Used in IPv4, TCP, and UDP headers.

```text
Sender:
1. Divide data into 16-bit words (pad last word with 0s if odd byte length).
2. Add all 16-bit words using 1's complement addition (any carry past bit 15 is wrapped around and added to LSB).
3. Invert all bits of the sum (take 1's complement) = CHECKSUM.
4. Transmit data words + Checksum.

Receiver:
1. Sum all 16-bit words INCLUDING the Checksum using 1's complement addition.
2. Invert total sum.
3. If result == 0 (sum was all 1s / 0xFFFF): Accept packet. Else: Drop.
```

---

## 2.5 Sliding Window ARQ Protocols

```text
  STOP-AND-WAIT ARQ                GO-BACK-N ARQ (GBN)             SELECTIVE REPEAT ARQ (SR)
+-----------------------+      +--------------------------+      +---------------------------+
| Sw = 1, Rw = 1        |      | Sw <= 2^m - 1, Rw = 1    |      | Sw = Rw <= 2^(m-1)        |
| 1 frame outstanding   |      | Multiple frames sent;    |      | Individual ACKs / NAKs;   |
| Low throughput        |      | cumulative ACK;          |      | out-of-order buffering;   |
|                       |      | retran all from lost on  |      | only retransmits damaged  |
+-----------------------+      +--------------------------+      +---------------------------+
```

### Critical Exam Proof 1: In Go-Back-N, Why Must $S_w \le 2^m - 1$?
- **Statement**: If sequence numbers are $m$ bits ($0 \dots 2^m - 1$), the send window size cannot exceed $2^m - 1$.
- **Proof by Contradiction**:
  - Suppose $m = 2 \implies 2^m = 4$. Sequence numbers are $0, 1, 2, 3$.
  - Let $S_w = 2^m = 4$.
  - Sender transmits frames $0, 1, 2, 3$.
  - Receiver receives all 4 frames in order and sends cumulative $\text{ACK } 0$ (meaning: "I have received frames $0,1,2,3$ and am now expecting frame $0$ of the next cycle").
  - **Catastrophic Failure Scenario**: Suppose all ACKs are lost in transit.
  - Sender's timer expires. Sender retransmits frame $0$.
  - Receiver receives frame $0$. Because receiver is expecting frame $0$ of the *next* window, it accepts frame $0$ as **new data**!
  - **Conclusion**: A duplicate frame is accepted as new data. To avoid this ambiguity, the window cannot wrap around completely $\implies \mathbf{S_w \le 2^m - 1}$.

### Critical Exam Proof 2: In Selective Repeat, Why Must $S_w \le 2^{m-1}$?
- In Selective Repeat, both sender and receiver maintain sliding windows.
- Condition to prevent window overlap:
  $$\mathbf{S_w + R_w \le 2^m}$$
- Since symmetric throughput requires $S_w = R_w$:
  $$2 S_w \le 2^m \implies \mathbf{S_w \le 2^{m-1}}$$
- If $m = 2 \implies S_w = 2^{2-1} = 2$.

---

## 2.6 Multiple Access Protocols (MAC)

```text
                       MULTIPLE ACCESS PROTOCOLS
             /                    |                   \
       Random Access       Controlled Access      Channelization
       - Pure ALOHA         - Reservation          - FDMA
       - Slotted ALOHA      - Polling              - TDMA
       - CSMA (1/non/p)     - Token Passing        - CDMA (Walsh Codes)
       - CSMA/CD
       - CSMA/CA
```

### Pure vs Slotted ALOHA:
- **Pure ALOHA**: Stations transmit whenever they have data.
  - Vulnerable time: $2 \times T_{\text{fr}}$
  - Throughput: $S = G e^{-2G}$
  - Maximum throughput: $S_{\max} = \frac{1}{2e} \approx \mathbf{18.4\%}$ (at $G = 0.5$).
- **Slotted ALOHA**: Time divided into slots of duration $T_{\text{fr}}$. Transmission allowed only at slot boundaries.
  - Vulnerable time: $T_{\text{fr}}$
  - Throughput: $S = G e^{-G}$
  - Maximum throughput: $S_{\max} = \frac{1}{e} \approx \mathbf{36.8\%}$ (at $G = 1.0$).

### CSMA/CD Minimum Frame Size Derivation:
- Station must detect collision before it finishes transmitting its frame:
  $$T_{\text{frame}} \ge 2 \times T_{\text{propagation}}$$
  $$\frac{L_{\min}}{R} \ge 2 \times \frac{d}{v} \implies \mathbf{L_{\min} \ge \frac{2 \times R \times d}{v}}$$
  *(Factor of 2 accounts for round-trip propagation time $2\tau$ so the sender hears the collision while still transmitting).*

---

## 2.7 Controlled Access & CDMA Orthogonal Sequences

### Code Division Multiple Access (CDMA):
- Each station is assigned a unique, mutually orthogonal chip sequence $C_i$ of length $N$ (Walsh code).
- Properties of chip sequences:
  1. Inner product of any sequence with itself: $C_i \cdot C_i = N$
  2. Inner product of any two distinct sequences: $C_i \cdot C_j = 0$ (orthogonal!)
- If station $i$ sends bit `1`, it transmits $+C_i$. If it sends bit `0`, it transmits $-C_i$. If silent, $0$.
- Shared channel carries sum of signals: $S = \sum_{k} d_k C_k$.
- Receiver extracts data for station $i$ by taking inner product:
  $$\frac{1}{N} (S \cdot C_i) = \frac{1}{N} \left( d_i (C_i \cdot C_i) + \sum_{j \ne i} d_j (C_j \cdot C_i) \right) = \frac{1}{N} (d_i \times N + 0) = \mathbf{d_i}$$

---

## 2.8 IEEE 802.3 Ethernet Frame & Minimum Length

```text
+----------+-------+---------------+---------------+-------------+-----------------+----------+
| Preamble |  SFD  | Dest. Address | Src. Address  | Type/Length | Payload Data    |   CRC    |
| 7 Bytes  | 1 Byte|    6 Bytes    |    6 Bytes    |   2 Bytes   | 46 - 1500 Bytes | 4 Bytes  |
+----------+-------+---------------+---------------+-------------+-----------------+----------+
|<----------------- Header: 14 Bytes ------------->|             |<-- Trailer: 4B ->|
```

- **Preamble (7 Bytes)**: `10101010` pattern for clock synchronization.
- **SFD (1 Byte)**: `10101011` signals start of frame delimiter.
- **MAC Addresses (6 Bytes each)**: 48-bit physical addresses.
- **Payload (46 to 1500 Bytes)**: Minimum payload is **46 bytes** so that total frame length reaches $46 + 14 + 4 = \mathbf{64\text{ bytes}}$ ($512\text{ bits}$).
- At $10\text{ Mbps}$, transmitting $512\text{ bits}$ takes $51.2\ \mu\text{s}$ (the Ethernet slot time), ensuring collision detection over a $2.5\text{ km}$ coaxial segment.

---

## 2.9 Address Resolution Protocol (ARP - RFC 826)

ARP resolves a known **32-bit Logical IP Address** into a **48-bit Physical MAC Address**.

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|       Hardware Type (1=Ethernet)|    Protocol Type (0x0800=IPv4)|
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| HLEN (6 bytes)| PLEN (4 bytes)|          Operation Code       |
|               |               |   (1 = Request, 2 = Reply)    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                 Sender Hardware Address (Bytes 0-3)           |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Sender HW (Bytes 4-5)        |  Sender Protocol Addr (0-1)   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Sender Protocol Addr (2-3)    |  Target Hardware Addr (0-1)   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                 Target Hardware Address (Bytes 2-5)           |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                 Target Protocol Address (Bytes 0-3)           |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```
- **ARP Request**: Sent as a **Broadcast** (Destination MAC `FF:FF:FF:FF:FF:FF`) asking *"Who has IP X.X.X.X? Tell me."*
- **ARP Reply**: Sent as a **Unicast** directly back to the requester's MAC address containing the requested hardware address.

---

# 5. Unit 3: Network Layer Services & IPv4 Addressing

## 3.1 Network Layer Services: Datagram vs Virtual Circuit

- **Datagram Subnet (Connectionless)**:
  - Each packet treated independently.
  - Routers maintain no per-connection state.
  - Robust to link and router crashes; packets dynamically detour.
- **Virtual Circuit Subnet (Connection-Oriented)**:
  - Requires 3 distinct phases: Call Setup, Data Transfer, Call Teardown.
  - All packets follow the exact same pre-established physical/logical path.
  - Packets carry a short Virtual Circuit Identifier (VCI).
  - Guarantees in-order delivery; vulnerable to switch failures along path.

---

## 3.2 IPv4 Addressing & Notation
- 32-bit binary number uniquely identifying a host's network connection.
- Total address space: $2^{32} = 4,294,967,296$ addresses.
- Formats:
  - Binary: `11000000 10101000 00000001 00000001`
  - Dotted-Decimal: `192.168.1.1`
  - Hexadecimal: `0xC0A80101`

---

## 3.3 Classful Addressing Scheme & Flaws

| Class | Leading Bits | 1st Octet Range | NetID / HostID Bits | Default Subnet Mask | Total Blocks | Addresses per Block |
|---|:---:|:---:|:---:|---|:---:|:---:|
| **Class A** | `0` | `0 – 127` | 8 bits / 24 bits | `255.0.0.0` (`/8`) | 128 | $16,777,216$ |
| **Class B** | `10` | `128 – 191` | 16 bits / 16 bits | `255.255.0.0` (`/16`)| 16,384 | 65,536 |
| **Class C** | `110` | `192 – 223` | 24 bits / 8 bits | `255.255.255.0` (`/24`)| 2,097,152 | 256 |
| **Class D** | `1110`| `224 – 239` | Multicast (No NetID/HostID) | N/A | N/A | N/A |
| **Class E** | `1111`| `240 – 255` | Reserved for future/experimental | N/A | N/A | N/A |

### Fatal Flaws of Classful Addressing:
1. **Gross Address Wastage**: An organization needing 500 addresses had to be assigned a Class B block (65,536 addresses), wasting $>99\%$ of assigned space.
2. **Rapid Exhaustion**: Class B addresses were completely exhausted by the mid-1990s.
3. **Routing Table Explosion**: Assigning hundreds of Class C blocks flooded internet core routers with unmanageable routing table entries.

---

## 3.4 Classless Addressing (CIDR) Rules & Subnet Masks

In CIDR (RFC 1519), boundaries between network and host portions can occur at **any arbitrary bit position**: `a.b.c.d /n`.

### The Three Strict Rules for a Valid CIDR Block:
1. **Contiguity**: All IP addresses in the block must be contiguous.
2. **Power of Two**: The total number of addresses $N$ must be a power of 2:
   $$\mathbf{N = 2^{32 - n}}$$
3. **Divisibility Rule**: The first address in the block must be **evenly divisible** by the block size $N$:
   $$\mathbf{\text{Decimal value of 1st IP} \pmod N = 0}$$
   *(Equivalently, the last $32-n$ bits of the 32-bit binary address must be all zeros).*

### Determining Block Properties from `a.b.c.d/n`:
1. **Subnet Mask**: First $n$ bits are `1`, remaining $32-n$ bits are `0`.
2. **Number of Addresses**: $N = 2^{32-n}$.
3. **First Address (Network Address)**:
   $$\text{First Address} = \text{IP Address} \ \mathbf{AND}\ \text{Subnet Mask}$$
4. **Last Address (Broadcast Address)**:
   $$\text{Last Address} = \text{IP Address}\ \mathbf{OR}\ (\mathbf{NOT}\ \text{Subnet Mask})$$

---

## 3.5 Variable Length Subnet Masking (VLSM) Allocation Trace

### High-Yield Exam Problem (ISP Block Allocation):
**Problem:** An ISP is granted a block of addresses starting with `120.50.0.0/16` ($65,536$ addresses).  
The ISP must distribute these addresses to 3 groups of customers:
- **Group 1**: $64$ customers, each needing $256$ addresses.
- **Group 2**: $128$ customers, each needing $128$ addresses.
- **Group 3**: $128$ customers, each needing $64$ addresses.

Design the sub-blocks, specify the first and last address for each group, and find how many addresses remain.

### Step-by-Step Solution:

#### 1. Total Address Budget:
- Total ISP addresses in `/16`: $2^{32-16} = 2^{16} = \mathbf{65,536}$ addresses.

#### 2. Group 1 Allocation:
- Each customer needs $256$ addresses $\implies 2^8 = 256 \implies 32 - 8 = \mathbf{/24}$.
- Total customers: $64 \implies 64 \times 256 = \mathbf{16,384}$ addresses.
- Sub-block 1: `120.50.0.0/24` (Addresses: `120.50.0.0` to `120.50.0.255`)
- Sub-block 64: `120.50.63.0/24` (Addresses: `120.50.63.0` to `120.50.63.255`)
- **Group 1 Range**: **`120.50.0.0` to `120.50.63.255`**

#### 3. Group 2 Allocation:
- Starts immediately after Group 1 at `120.50.64.0`.
- Each customer needs $128$ addresses $\implies 2^7 = 128 \implies 32 - 7 = \mathbf{/25}$.
- Total customers: $128 \implies 128 \times 128 = \mathbf{16,384}$ addresses ($64$ full class C equivalents).
- Sub-block 1: `120.50.64.0/25` (`120.50.64.0` to `120.50.64.127`)
- Sub-block 2: `120.50.64.128/25` (`120.50.64.128` to `120.50.64.255`)
- Sub-block 128: `120.50.127.128/25` (`120.50.127.128` to `120.50.127.255`)
- **Group 2 Range**: **`120.50.64.0` to `120.50.127.255`**

#### 4. Group 3 Allocation:
- Starts immediately after Group 2 at `120.50.128.0`.
- Each customer needs $64$ addresses $\implies 2^6 = 64 \implies 32 - 6 = \mathbf{/26}$.
- Total customers: $128 \implies 128 \times 64 = \mathbf{8,192}$ addresses ($32$ full class C equivalents).
- Sub-block 1: `120.50.128.0/26` (`120.50.128.0` to `120.50.128.63`)
- Sub-block 128: `120.50.159.192/26` (`120.50.159.192` to `120.50.159.255`)
- **Group 3 Range**: **`120.50.128.0` to `120.50.159.255`**

#### 5. Remaining Address Calculation:
$$\text{Total Allocated} = 16,384 + 16,384 + 8,192 = \mathbf{40,960}\text{ addresses}$$
$$\text{Addresses Remaining} = 65,536 - 40,960 = \mathbf{24,576}\text{ addresses}$$
- Remaining Pool Range: **`120.50.160.0` to `120.50.255.255`**

---

## 3.6 Bandwidth-Delay Product (BDP)

- **Definition**: The product of a network link's transmission bandwidth (in bits per second) and its round-trip (or one-way) propagation delay (in seconds):
  $$\mathbf{\text{BDP} = \text{Bandwidth (bps)} \times \text{Delay (seconds)}}$$
- **Physical Meaning**: Represents the **volume of the communication pipe in bits**. It is the maximum number of bits that can be "in flight" on the transmission medium at any single moment.
- **Protocol Design Impact**:
  - In sliding window protocols (such as TCP or Go-Back-N), the window size must be at least equal to the BDP ($S_w \ge \text{BDP}$) to keep the pipe fully saturated without stalling for acknowledgments.

---

# 6. Top High-Yield Exam Traps & Examiner Tips

1. ⚠️ **Shannon Formula SNR Trap**:
   - Examiners regularly state *"The SNR is 20 dB"*.
   - **Never write** $C = B \log_2(1 + 20)$!
   - You **must convert first**: $\text{SNR} = 10^{20/10} = 10^2 = 100$.
   - Then compute: $C = B \log_2(1 + 100) = B \log_2(101)$.

2. ⚠️ **CRC Remainder Length**:
   - If the generator polynomial has degree $r$ (e.g., $x^3 + x + 1 \implies r = 3$), the remainder **must have exactly $r$ bits**.
   - If the division yields remainder $11$, write it as **`011`**! Failing to prepend the zero alters the transmitted codeword length.

3. ⚠️ **Go-Back-N vs Selective Repeat Window Sizes**:
   - GBN: $S_w \le 2^m - 1$ (Receive window is fixed at $R_w = 1$).
   - Selective Repeat: $S_w = R_w \le 2^{m-1}$ (Both windows are equal to half the sequence space).
   - *Mnemonic*: In GBN, you can never have the full $2^m$ window because the sender wouldn't be able to distinguish between a new frame and a retransmission when all ACKs are lost.

4. ⚠️ **Classless Divisibility Requirement**:
   - When asked whether an IP address like `192.168.1.32/27` can be the first address of a CIDR block:
   - Block size $N = 2^{32-27} = 2^5 = 32$.
   - Last octet is $32$. Since $32 \pmod{32} = 0$, **YES**, it is a valid base address!
   - If it were `192.168.1.30/27`, $30 \pmod{32} \ne 0 \implies$ **INVALID** base address.

5. ⚠️ **Ethernet 64-Byte Rule**:
   - Remember: 64 bytes is the **minimum entire frame size** (including header and trailer).
   - The **minimum payload** is $64 - 18 = 46$ bytes.
   - Preamble (7B) and SFD (1B) are physical framing elements and are **not** counted in the 64-byte minimum.
"""

def generate():
    with open(TARGET_PATH, "w", encoding="utf-8") as f:
        f.write(SUMMARY_CONTENT)
    print(f"Generated master summary at {TARGET_PATH} ({len(SUMMARY_CONTENT)} bytes)")

if __name__ == "__main__":
    generate()
