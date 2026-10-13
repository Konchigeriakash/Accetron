# 📘 Computer Networks (24IS53) — Complete Solved PYQ Bank

> **Department of Information Science & Engineering · Semester V**  
> **CIE-1 & Semester-End Examination Preparation Kit**  
> Includes all **20 in-scope exam questions** categorized across Unit 1, Unit 2, and Unit 3 with verified step-by-step model answers, architectural diagrams, and textbook citations.

---

## 📑 Question Navigation Index

| Q# | Unit | Marks | Priority | Exam Occurrences | Question Summary |
|---|:---:|:---:|:---:|---|---|
| [1](#cn-q01) | Unit 1 | 6M | **High** | SEE 2025, SEE JAN 2026 | Define Data Communication and discuss its fundamental characteris... |
| [2](#cn-q02) | Unit 1 | 4M | **High** | CIE-1 2025, SEE 2025 | Compare mesh topology with star topology. Draw a hybrid topology ... |
| [3](#cn-q03) | Unit 1 | 10M | **High** | SEE 2024 | Enumerate the functions of each layer of TCP/IP protocol suite wi... |
| [4](#cn-q04) | Unit 1 | 7M | **High** | CIE-1 2025, SEE 2024, SEE JAN 2026 | What is transmission impairment? Briefly explain its causes with ... |
| [5](#cn-q05) | Unit 1 | 4M | **High** | CIE-1 2025 | We have a channel with a 2-MHz bandwidth. The SNR for this channe... |
| [6](#cn-q06) | Unit 1 | 4M | **High** | CIE-1 2025, SEE JAN 2026 | Convert the digital data 11001010 to a digital signal by applying... |
| [7](#cn-q07) | Unit 2 | 4M | **High** | CIE-1 2025 | Compare bit stuffing and byte stuffing with suitable examples. |
| [8](#cn-q08) | Unit 2 | 7M | **High** | CIE-1 2025, SEE 2025 | With a neat diagram, discuss the different fields of an ARP packe... |
| [9](#cn-q09) | Unit 2 | 7M | **High** | CIE-1 2025, SEE JAN 2026, SEE 2024, SEE 2025 | Define cyclic codes and linear block codes. Given the dataword 10... |
| [10](#cn-q10) | Unit 2 | 4M | **High** | CIE-1 2025, SEE JAN 2026 | Calculate the Internet checksum for the text 'ISE DEPARTMENT' at ... |
| [11](#cn-q11) | Unit 2 | 6M | **High** | CIE-2 2025, SEE 2024 | Briefly discuss the working of Stop-and-Wait protocol for a noisy... |
| [12](#cn-q12) | Unit 2 | 6M | **High** | CIE-2 2025 | Consider m=2, and with necessary diagrams justify the statement: ... |
| [13](#cn-q13) | Unit 2 | 6M | **Medium** | SEE JAN 2026 | Justify the statement 'Size of the send window must be less than ... |
| [14](#cn-q14) | Unit 2 | 6M | **Medium** | SEE 2024 | A pure ALOHA network transmits 200-bit frames on a shared channel... |
| [15](#cn-q15) | Unit 3 | 4M | **High** | CIE-1 2025, SEE 2024, SEE JAN 2023 | Differentiate between connection-oriented (Virtual Circuit) and c... |
| [16](#cn-q16) | Unit 3 | 4M | **High** | SEE 2025(O) | What is the purpose of a subnet mask in IPv4 addressing? How is i... |
| [17](#cn-q17) | Unit 3 | 10M | **High** | SEE 2025 | An ISP is granted a block of addresses starting with 120.50.0.0/1... |
| [18](#cn-q18) | Unit 3 | 10M | **High** | SEE JAN 2023 | A large number of consecutive IP addresses are available starting... |
| [19](#cn-q19) | Unit 3 | 6M | **Medium** | SEE 2024 | What are the restrictions imposed on classless address blocks? An... |
| [20](#cn-q20) | Unit 3 | 4M | **Medium** | SEE 2024 | Define Bandwidth-Delay Product (BDP) in networking. What does it ... |

---


# 🏛️ Unit 1: Introduction to Data Communications, Topologies, TCP/IP & Physical Layer

---

### <a id="cn-q01"></a>Question 1 [CN-Q01]: Define Data Communication and discuss its fundamental characteristics. With a neat diagram illustrate the five components of data communication.

- **Unit:** Unit 1 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** SEE 2025, SEE JAN 2026
- **Textbook Citation:** *Forouzan 5e, Chapter 1.1, pp. 3–6*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definition of Data Communication

**Data communication** is the exchange of data between two devices via some form of transmission medium (such as a wire cable or wireless link). For data communication to occur, communicating devices must be part of a communication system made up of a combination of hardware and software.

> 📊 **[Visual Architecture Diagram: Five Components of Data Communication]**  
> *Sender, Receiver, Transmission Medium, Message, and Protocol Rule sets.* (Rendered in SVG format in `CN_EXAM_REVISION_KIT.html`)

#### 2. Four Fundamental Characteristics

- **Delivery:** The system must deliver data to the correct destination. Data must be received only by the intended device or user.
- **Accuracy:** The system must deliver the data accurately. Altered data that are left uncorrected are unusable.
- **Timeliness:** The system must deliver data in a timely manner (real-time data delivery without significant delay). For audio and video, late data is useless.
- **Jitter:** Jitter refers to the variation in packet arrival time. It is the uneven delay in the delivery of audio or video packets that can cause jerky reception.

#### 3. Five Components of Data Communication

- **Message:** The information (data) to be communicated (text, numbers, pictures, audio, video).
- **Sender:** The device that creates and sends the message (computer, workstation, telephone handset, video camera).
- **Receiver:** The device that receives the message (computer, workstation, TV, telephone).
- **Transmission Medium:** The physical path by which a message travels from sender to receiver (twisted-pair wire, coaxial cable, fiber-optic cable, radio waves).
- **Protocol:** A set of rules that governs data communications. It represents an agreement between the communicating devices. Without a protocol, two devices may be connected but cannot communicate.

---

### <a id="cn-q02"></a>Question 2 [CN-Q02]: Compare mesh topology with star topology. Draw a hybrid topology with a star backbone and three bus networks.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE 2025
- **Textbook Citation:** *Forouzan 5e, Chapter 1.2, pp. 9–14*

#### 💡 Model Answer & Technical Analysis:

#### 1. Comparison: Mesh Topology vs Star Topology

> 📊 **[Visual Architecture Diagram: Hybrid Topology: Star Backbone with 3 Bus Networks (CIE-1 Question)]**  
> ** (Rendered in SVG format in `CN_EXAM_REVISION_KIT.html`)

| Parameter | Mesh Topology | Star Topology |
| --- | --- | --- |
| **Link Architecture** | Dedicated point-to-point links between every pair of nodes: $L = \frac{N(N-1)}{2}$ links. | Each node has a dedicated point-to-point link to a central controller (Hub/Switch): $N$ links. |
| **Port Requirement** | Every node requires $(N-1)$ I/O ports. | Each node requires only 1 I/O port; central device needs $N$ ports. |
| **Fault Tolerance** | Extremely robust. Failure of one link does not affect any other node communication. | Node link failure isolates only that node. However, central switch failure disables the entire network. |
| **Cost & Installation** | High cabling cost and complex installation due to bulk cabling. | Far less expensive and simple to install, configure, and reconfigure. |
#### 2. Hybrid Topology Diagram (Star Backbone with 3 Bus Networks)

---

### <a id="cn-q03"></a>Question 3 [CN-Q03]: Enumerate the functions of each layer of TCP/IP protocol suite with its layered diagram. What are the different types of addressing used at each layer?

- **Unit:** Unit 1 | **Marks:** 10 Marks | **Priority:** `High`
- **Exam Appearances:** SEE 2024
- **Textbook Citation:** *Forouzan 5e, Chapter 2.2–2.5, pp. 32–48*

#### 💡 Model Answer & Technical Analysis:

#### 1. TCP/IP Architecture & Layer Functions

> 📊 **[Visual Architecture Diagram: TCP/IP 5-Layer Protocol Architecture and PDUs]**  
> *Five layered protocol stack: Application, Transport, Network, Data Link, and Physical layers with corresponding Data Units and addressing schemes.* (Rendered in SVG format in `CN_EXAM_REVISION_KIT.html`)

- **Application Layer:** Provides network services directly to user applications. Deals with high-level protocols such as HTTP, SMTP, FTP, and DNS.
- **Transport Layer:** Responsible for end-to-end process-to-process communication. Performs segmentation, flow control, connection management, error checking, and multiplexing/demultiplexing via port numbers. TCP provides reliable connection-oriented service; UDP provides lightweight connectionless service.
- **Network Layer:** Responsible for host-to-host packet delivery across multiple interconnected networks. Handles logical addressing (IPv4/IPv6), routing (determining path via routing algorithms), and packet forwarding.
- **Data Link Layer:** Responsible for node-to-node (hop-to-hop) frame delivery across a single physical network segment. Performs framing, hardware physical addressing (MAC addresses), error detection (CRC), flow control, and medium access control (MAC).
- **Physical Layer:** Transmits individual raw bits over a physical transmission medium. Defines mechanical, electrical, and functional interfaces (voltage levels, data rates, bit duration, connectors).

#### 2. Addressing at Different Layers

| Layer | Address Type | Size / Format | Example |
| --- | --- | --- | --- |
| **Application** | Specific / Name Address | Variable URL/email string | `user@msrit.edu`, `www.ietf.org` |
| **Transport** | Port Address | 16-bit integer (0 to 65535) | Port 80 (HTTP), Port 443 (HTTPS), Port 53 (DNS) |
| **Network** | Logical (IP) Address | 32-bit (IPv4) / 128-bit (IPv6) | `192.168.1.1` (IPv4) |
| **Data Link** | Physical (MAC) Address | 48-bit (6 bytes hex) | `00:1A:2B:3C:4D:5E` |

---

### <a id="cn-q04"></a>Question 4 [CN-Q04]: What is transmission impairment? Briefly explain its causes with necessary diagrams.

- **Unit:** Unit 1 | **Marks:** 7 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE 2024, SEE JAN 2026
- **Textbook Citation:** *Forouzan 5e, Chapter 3.4, pp. 83–88*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definition of Transmission Impairment

Signals travel through transmission media, which are not perfect. The imperfection causes signal impairment. This means that the signal at the beginning of the medium is not identical to the signal at the end of the medium (what is sent is not what is received).

> 📊 **[Visual Architecture Diagram: Transmission Impairments: Attenuation, Distortion, and Noise]**  
> *Waveform representations of signal degradation: loss of amplitude (attenuation), phase shift (distortion), and thermal/induced additive noise.* (Rendered in SVG format in `CN_EXAM_REVISION_KIT.html`)

#### 2. Three Causes of Transmission Impairment

<li>**Attenuation (Loss of Energy):** When a signal travels through a medium, it loses energy overcoming the resistance of the medium. To compensate for this loss, amplifiers are used to amplify the signal.
*Measurement in Decibels:* $\text{dB} = 10 \log_{10} \left(\frac{P_2}{P_1}\right)$ where $P_1$ is input power and $P_2$ is output power.

</li>- **Distortion (Alteration of Waveform):** Occurs in composite signals made of different frequencies. Each frequency component has its own propagation speed through a medium and therefore arrives with a different phase delay at the receiver. Consequently, the components combine into a distorted shape.
- **Noise:** External electrical signals corrupting the original signal. Types include:
<li>*Thermal Noise:* Random motion of electrons in a conductor.
- *Induced Noise:* Comes from sources like motors and appliances (transmitters act as sending antennas and media act as receiving antennas).
- *Crosstalk:* Effect of one wire on another (leakage between twisted pairs).
- *Impulse Noise:* Spikes caused by lightning, power lines, or sparks.

Signal-to-Noise Ratio: $\text{SNR} = \frac{\text{Signal Power}}{\text{Noise Power}}$, $\text{SNR}_{\text{dB}} = 10 \log_{10}(\text{SNR})$.

</li>

---

### <a id="cn-q05"></a>Question 5 [CN-Q05]: We have a channel with a 2-MHz bandwidth. The SNR for this channel is 63. What are the appropriate bit rate and signal level? (To calculate signal level, consider the bit rate to be 4 Mbps less than the upper limit).

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025
- **Textbook Citation:** *Forouzan 5e, Chapter 3.5, pp. 89–93*

#### 💡 Model Answer & Technical Analysis:

#### Step-by-Step Numerical Solution

**Given Parameters:**

- Bandwidth $B = 2\text{ MHz} = 2 \times 10^6\text{ Hz}$
- Signal-to-Noise Ratio $\text{SNR} = 63$

#### Step 1: Calculate Theoretical Upper Limit (Shannon Capacity)

By Shannon's Capacity Formula:

$$\text{Capacity } C = B \log_2 (1 + \text{SNR})$$$$C = (2 \times 10^6) \times \log_2 (1 + 63) = (2 \times 10^6) \times \log_2 (64)$$$$\text{Since } 64 = 2^6 \implies \log_2(64) = 6$$$$C = 2 \times 10^6 \times 6 = 12 \times 10^6\text{ bps} = 12\text{ Mbps}$$The upper limit of data rate is **12 Mbps**.

#### Step 2: Determine Operating Bit Rate

According to the problem statement, the appropriate bit rate must be 4 Mbps less than the upper limit:

$$\text{Bit Rate } R = C - 4\text{ Mbps} = 12\text{ Mbps} - 4\text{ Mbps} = 8\text{ Mbps} = 8 \times 10^6\text{ bps}$$#### Step 3: Determine Required Signal Level ($M$) using Nyquist Bit Rate Formula

By Nyquist's Bit Rate Theorem for a noiseless channel operating at this rate:

$$R = 2 \times B \times \log_2(M)$$$$8 \times 10^6 = 2 \times (2 \times 10^6) \times \log_2(M)$$$$8 \times 10^6 = 4 \times 10^6 \times \log_2(M)$$$$\log_2(M) = \frac{8 \times 10^6}{4 \times 10^6} = 2$$$$M = 2^2 = 4\text{ signal levels}$$#### Final Result:

• **Appropriate Bit Rate:** `8 Mbps`
• **Required Signal Levels:** `4 signal levels`

---

### <a id="cn-q06"></a>Question 6 [CN-Q06]: Convert the digital data 11001010 to a digital signal by applying AMI and Differential Manchester line coding schemes.

- **Unit:** Unit 1 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE JAN 2026
- **Textbook Citation:** *Forouzan 5e, Chapter 4.1, pp. 101–110*

#### 💡 Model Answer & Technical Analysis:

#### Bit Sequence: `1 1 0 0 1 0 1 0`

#### 1. Alternate Mark Inversion (AMI) Scheme

- **Rule:** Binary `0` is represented by zero voltage ($0\text{ V}$). Binary `1`s are represented by alternating positive ($+V$) and negative ($-V$) voltages.
- **Bit-by-Bit Encoding:**
<li>1st bit = `1` $\rightarrow$ $+V$
- 2nd bit = `1` $\rightarrow$ $-V$ (alternate)
- 3rd bit = `0` $\rightarrow$ $0\text{ V}$
- 4th bit = `0` $\rightarrow$ $0\text{ V}$
- 5th bit = `1` $\rightarrow$ $+V$ (alternate)
- 6th bit = `0` $\rightarrow$ $0\text{ V}$
- 7th bit = `1` $\rightarrow$ $-V$ (alternate)
- 8th bit = `0` $\rightarrow$ $0\text{ V}$

</li>- **Waveform Levels:** `+V, -V, 0, 0, +V, 0, -V, 0`

#### 2. Differential Manchester Scheme

- **Rule:** Always contains a mid-bit transition for synchronization. Bit `0` forces a transition at the beginning of the bit interval. Bit `1` has NO transition at the beginning of the bit interval.
- Assuming initial state begins from High voltage:
<li>Bit 1 (`1`): No transition at start; mid-bit transition High $\rightarrow$ Low.
- Bit 2 (`1`): No transition at start; mid-bit transition Low $\rightarrow$ High.
- Bit 3 (`0`): Transition at start (High $\rightarrow$ Low); mid-bit transition Low $\rightarrow$ High.
- Bit 4 (`0`): Transition at start (High $\rightarrow$ Low); mid-bit transition Low $\rightarrow$ High.
- Bit 5 (`1`): No transition at start; mid-bit transition High $\rightarrow$ Low.
- Bit 6 (`0`): Transition at start (Low $\rightarrow$ High); mid-bit transition High $\rightarrow$ Low.
- Bit 7 (`1`): No transition at start; mid-bit transition Low $\rightarrow$ High.
- Bit 8 (`0`): Transition at start (High $\rightarrow$ Low); mid-bit transition Low $\rightarrow$ High.

</li>

---


# 🏛️ Unit 2: Data Link Layer, Error Control, Sliding Window Protocols & MAC Protocols

---

### <a id="cn-q07"></a>Question 7 [CN-Q07]: Compare bit stuffing and byte stuffing with suitable examples.

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025
- **Textbook Citation:** *Forouzan 5e, Chapter 11.1, pp. 311–315*

#### 💡 Model Answer & Technical Analysis:

#### 1. Byte Stuffing (Character-Oriented Framing)

In byte stuffing, a special 1-byte flag character (e.g., `FLAG = 01111110`) is added at the start and end of the frame. If the flag or escape byte appears in the payload text, a special escape byte (`ESC = 00011011`) is inserted before it.

- **Example:** Original payload text: `A  FLAG  B  ESC  C`
- **Transmitted Stuffed Payload:** `FLAG  A  ESC FLAG  B  ESC ESC  C  FLAG`
- **Receiver Processing:** Whenever `ESC` is seen, the receiver strips `ESC` and retains the following byte as pure data.

#### 2. Bit Stuffing (Bit-Oriented Framing)

In bit stuffing, frames begin and end with the unique 8-bit flag sequence `01111110` (six consecutive `1`s). To guarantee that the flag pattern never occurs accidentally in data, the sender automatically injects a special `0` bit after every sequence of **five consecutive 1s**, regardless of the next bit value.

- **Example:** Original bitstream: `0001111111001111101`
- **After Bit Stuffing:** `00011111<mark>0</mark>110011111<mark>0</mark>01` (underlined `0`s inserted).
- **Receiver Processing:** When the receiver sees five `1`s followed by a `0`, it strips the `0`. If it sees five `1`s followed by `10`, it detects the true end-of-frame flag!

| Parameter | Byte Stuffing | Bit Stuffing |
| --- | --- | --- |
| **Orientation** | Byte/Character-oriented (e.g., PPP) | Bit-oriented protocols (e.g., HDLC) |
| **Stuffing Unit** | Inserts an entire 8-bit byte (`ESC`) | Inserts a single bit (`0`) |
| **Overhead** | 8 bits added per stuffed instance | Only 1 bit added per stuffed instance |

---

### <a id="cn-q08"></a>Question 8 [CN-Q08]: With a neat diagram, discuss the different fields of an ARP packet. Explain the process of ARP in resolving IP addresses to physical MAC addresses.

- **Unit:** Unit 2 | **Marks:** 7 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE 2025
- **Textbook Citation:** *Forouzan 5e, Chapter 9.2, pp. 257–264*

#### 💡 Model Answer & Technical Analysis:

#### 1. ARP Packet Format (28 Bytes)

> 📊 **[Visual Architecture Diagram: ARP Packet Layout (RFC 826)]**  
> ** (Rendered in SVG format in `CN_EXAM_REVISION_KIT.html`)

#### 2. Field Explanations:

- **Hardware Type (16-bit):** Defines physical network type (e.g., Ethernet = `1`).
- **Protocol Type (16-bit):** Defines protocol used at network layer (IPv4 = `0x0800`).
- **Hardware Length (8-bit):** Length of MAC address in bytes (Ethernet = `6`).
- **Protocol Length (8-bit):** Length of logical IP address in bytes (IPv4 = `4`).
- **Operation Code (16-bit):** `1` for ARP Request, `2` for ARP Reply.
- **Sender Hardware & Protocol Address:** MAC and IP address of the inquiring device.
- **Target Hardware & Protocol Address:** In an ARP Request, Target MAC is unknown (all 0s); Target IP is the destination address to be resolved.

#### 3. ARP Resolution Process:

- **ARP Request (Broadcast):** Host A wants to send an IP datagram to Host B on the same LAN but knows only Host B's IP address. Host A encapsulates an ARP packet inside a broadcast Ethernet frame with destination MAC `FF:FF:FF:FF:FF:FF`. Every node on the LAN receives the packet.
- **Inspection & Reply (Unicast):** Every node checks the Target IP field. Nodes that do not match silently discard it. Host B recognizes its IP address, updates its local ARP cache with Host A's mapping, and sends an **ARP Reply unicast** directly to Host A's MAC address containing Host B's physical address.
- **Cache Storage:** Host A receives the reply, updates its ARP table (TTL cache), and immediately delivers the buffered IP datagram.

---

### <a id="cn-q09"></a>Question 9 [CN-Q09]: Define cyclic codes and linear block codes. Given the dataword 101011 and the divisor 10011, generate the codeword using CRC polynomial division.

- **Unit:** Unit 2 | **Marks:** 7 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE JAN 2026, SEE 2024, SEE 2025
- **Textbook Citation:** *Forouzan 5e, Chapter 10.3, pp. 286–295*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definitions

- **Linear Block Codes:** A code is linear if the modulo-2 sum (XOR) of any two valid codewords is also a valid codeword in the code. Block codes divide message data into fixed $k$-bit datawords and append $(n-k)$ parity bits to produce $n$-bit codewords.
- **Cyclic Codes:** A special subset of linear block codes where cyclically shifting any valid codeword produces another valid codeword. Implemented efficiently in hardware using feedback shift registers and modulo-2 polynomial division.

#### 2. CRC Generation Problem

**Given:**

- Dataword $D = 101011$ ($k = 6$ bits)
- Divisor $G = 10011$ ($n - k + 1 = 5$ bits $\implies$ polynomial degree $r = 4$)

#### Step 1: Append $r = 4$ zeros to the dataword

$$\text{Augmented Dataword } = 101011\mathbf{0000}$$$$(10\text{ bits total})$$#### Step 2: Modulo-2 Polynomial Division (XOR Division)

```text
<code>Dividend: 1010110000 | Divisor: 10011
1010110000 XOR 1001100000 -> 0011010000
0011010000 XOR 0010011000 -> 0001001000
0001001000 XOR 0001001100 -> 0000000100
Final Remainder (4 bits) = 0011</code>
```Quotient $= 101101$, Remainder $R = 0011$.

#### Step 3: Construct Codeword

$$\text{Codeword} = \text{Dataword} \cup \text{Remainder} = 101011\mathbf{0011}$$• **Transmitted CRC Codeword:** `1010110011`

---

### <a id="cn-q10"></a>Question 10 [CN-Q10]: Calculate the Internet checksum for the text 'ISE DEPARTMENT' at sender and receiver side (assume hexadecimal ASCII: I=49, S=53, E=45, space=32, D=44, P=50, A=41, R=52, T=54, M=4D, N=4E).

- **Unit:** Unit 2 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE JAN 2026
- **Textbook Citation:** *Forouzan 5e, Chapter 10.5, pp. 297–300*

#### 💡 Model Answer & Technical Analysis:

#### 1. ASCII to 16-Bit Word Mapping

The text is 14 characters: `"ISE DEPARTMENT"`

- `"IS"` = `4953` (hex)
- `"E "` = `4520` (hex) (E = 45, space = 32 in hex = 20)
- `"DE"` = `4445` (hex)
- `"PA"` = `5041` (hex)
- `"RT"` = `5254` (hex)
- `"ME"` = `4D45` (hex)
- `"NT"` = `4E54` (hex)

#### 2. Sender Side 16-Bit One's Complement Addition

$$\begin{aligned}4953 + 4520 &= 8E73 \\8E73 + 4445 &= D2B8 \\D2B8 + 5041 &= 122F9 \rightarrow (22F9 + 1) = 22FA \text{ (wrap carry)} \\22FA + 5254 &= 754E \\754E + 4D45 &= C293 \\C293 + 4E54 &= 110E7 \rightarrow (10E7 + 1) = 10E8 \text{ (wrap carry)}\end{aligned}$$$$\text{Sum} = 10E8_{16}$$$$\text{Checksum (One's complement of Sum)} = \sim(10E8) = EF17_{16}$$The sender transmits the data words along with the Checksum `EF17`.

#### 3. Receiver Side Verification

The receiver sums all 7 data words plus the received checksum:

$$\text{Sum of data words} = 10E8_{16}$$$$\text{Total Sum} = 10E8_{16} + EF17_{16} = FFFF_{16}$$$$\text{Receiver Checksum} = \sim(FFFF) = 0000_{16}$$Since the result is **all zeros ($0000_{16}$)**, the receiver confirms zero errors and accepts the packet!

---

### <a id="cn-q11"></a>Question 11 [CN-Q11]: Briefly discuss the working of Stop-and-Wait protocol for a noisy channel (Stop-and-Wait ARQ) with necessary flow diagrams.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-2 2025, SEE 2024
- **Textbook Citation:** *Forouzan 5e, Chapter 11.2, pp. 317–324*

#### 💡 Model Answer & Technical Analysis:

#### 1. Working of Stop-and-Wait ARQ

Stop-and-Wait Automatic Repeat reQuest (ARQ) adds error control and flow control mechanisms to simple Stop-and-Wait over noisy channels:

> 📊 **[Visual Architecture Diagram: Stop-and-Wait ARQ Protocol Normal and Timeout Scenarios]**  
> *Timeline showing Sender and Receiver exchange: Frame 0 with ACK 1, followed by lost Frame 1, timer expiration, and successful retransmission.* (Rendered in SVG format in `CN_EXAM_REVISION_KIT.html`)

- **Sequence Numbers:** Frames alternate between sequence number `0` and `1` (using 1-bit sequence number $m=1, 2^1=2$).
- **Acknowledgment Numbers:** ACKs announce the sequence number of the *next expected frame* (ACK 0 or ACK 1).
- **Retransmission Timer:** The sender maintains a timer. If an ACK does not arrive before timer expiration (due to a lost frame or lost ACK), the sender retransmits the copy kept in its buffer.

#### 2. Operation Scenarios:

- **Normal Operation:** Sender sends Frame 0 $\rightarrow$ Receiver receives Frame 0, sends ACK 1 $\rightarrow$ Sender sends Frame 1.
- **Lost Frame:** Sender sends Frame 0 $\rightarrow$ Frame lost in transit $\rightarrow$ Sender timer expires $\rightarrow$ Sender retransmits Frame 0 $\rightarrow$ Receiver receives Frame 0, sends ACK 1.
- **Lost ACK:** Sender sends Frame 0 $\rightarrow$ Receiver sends ACK 1, but ACK is lost $\rightarrow$ Sender timer expires $\rightarrow$ Sender retransmits Frame 0 $\rightarrow$ Receiver discards duplicate Frame 0 and re-sends ACK 1!

---

### <a id="cn-q12"></a>Question 12 [CN-Q12]: Consider m=2, and with necessary diagrams justify the statement: 'Size of the sender window must be equal to 2^(m-1) in Selective Repeat ARQ Protocol'.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-2 2025
- **Textbook Citation:** *Forouzan 5e, Chapter 11.2, pp. 331–335*

#### 💡 Model Answer & Technical Analysis:

#### 1. Theoretical Principle

In Selective Repeat ARQ, both sender window size $W_s$ and receiver window size $W_r$ must be equal, and satisfy:

> 📊 **[Visual Architecture Diagram: Selective Repeat ARQ Protocol (Window Size Sw = 2^(m-1))]**  
> *Timeline showing Sender and Receiver timelines with window size 2 for m=2, showing lost Frame 1, buffering of Frame 2, and selective retransmission.* (Rendered in SVG format in `CN_EXAM_REVISION_KIT.html`)

$$W_s = W_r = 2^{m-1}$$For $m = 2$ bits, sequence numbers are $0, 1, 2, 3$. The allowable window size is $W = 2^{2-1} = 2$.

#### 2. Proof by Contradiction: What happens if $W > 2^{m-1}$ (e.g., $W = 3$)?

- Suppose $W = 3$ with sequence numbers $0, 1, 2, 3$. Sender window contains frames $[0, 1, 2]$.
- Sender transmits frames 0, 1, and 2.
- Receiver correctly receives frames 0, 1, 2 and advances its window to $[3, 0, 1]$.
- Receiver sends ACKs 0, 1, 2 back to the sender, but **all ACKs are lost** in transit!
- Sender's timer expires for Frame 0. Sender retransmits Frame 0.
- The receiver is currently waiting for window $[3, 0, 1]$. Because `0` is in the receiver's new window, the receiver **mistakes the retransmitted duplicate Frame 0 for the brand new Frame 0 of the next cycle!**
- This causes fatal undetected duplicate data acceptance.

#### 3. Correct Case when $W = 2^{m-1} = 2$:

With $W = 2$, sender window is $[0, 1]$ and receiver window is $[0, 1]$. When receiver accepts frames 0 and 1, receiver window slides to $[2, 3]$. If all ACKs are lost and sender retransmits Frame 0, `0` is completely outside receiver's window $[2, 3]$. Receiver recognizes it as a duplicate and discards it! Hence, window size must be $\le 2^{m-1}$.

---

### <a id="cn-q13"></a>Question 13 [CN-Q13]: Justify the statement 'Size of the send window must be less than 2^m in Go-Back-N ARQ protocol' with suitable diagrams.

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE JAN 2026
- **Textbook Citation:** *Forouzan 5e, Chapter 11.2, pp. 325–330*

#### 💡 Model Answer & Technical Analysis:

#### 1. Principle of Go-Back-N Window Sizing

In Go-Back-N ARQ with an $m$-bit sequence number ($2^m$ sequence numbers $0$ to $2^m - 1$), the maximum send window size must satisfy:

$$W_s \le 2^m - 1$$#### 2. Justification (What if $W_s = 2^m$?):

- Let $m = 2$, so sequence numbers are $0, 1, 2, 3$ ($2^m = 4$). Suppose $W_s = 4$.
- Sender transmits frames 0, 1, 2, 3.
- Receiver receives all 4 frames in order and sends cumulative ACK 4 (meaning expecting Frame 0 of next cycle).
- If ACK 4 is lost, sender times out and retransmits frames 0, 1, 2, 3.
- The receiver is expecting Frame 0 of the *next* cycle. It cannot distinguish whether Frame 0 is a retransmitted duplicate or new data!
- By limiting $W_s \le 2^m - 1 = 3$, the window covers at most $[0, 1, 2]$. When ACK is lost, retransmitted Frame 0 can never overlap with next cycle's expected frame.

---

### <a id="cn-q14"></a>Question 14 [CN-Q14]: A pure ALOHA network transmits 200-bit frames on a shared channel of 200 kbps. What is the throughput if the system produces: (i) 1000 frames/sec, (ii) 500 frames/sec, (iii) 250 frames/sec?

- **Unit:** Unit 2 | **Marks:** 6 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE 2024
- **Textbook Citation:** *Forouzan 5e, Chapter 12.1, pp. 343–348*

#### 💡 Model Answer & Technical Analysis:

#### 1. Parameter Calculations

- Frame length $L = 200\text{ bits}$
- Channel bandwidth $R = 200\text{ kbps} = 200,000\text{ bps}$
- Frame transmission time $T_{\text{fr}} = \frac{L}{R} = \frac{200}{200,000} = 1\text{ ms} = 0.001\text{ sec}$

Throughput formula for Pure ALOHA: $S = G e^{-2G}$, where $G = \text{load} = N \times T_{\text{fr}}$

#### 2. Calculations for Each Load:

- **Case (i): 1000 frames/sec**
$G = 1000 \times 0.001 = 1.0$
$S = 1.0 \times e^{-2(1.0)} = 1.0 \times e^{-2} = 1.0 \times 0.1353 = 0.1353$ (13.53%)
Throughput in bps $= S \times R = 0.1353 \times 200\text{ kbps} = 27.06\text{ kbps}$ (or $135.3\text{ frames/sec}$).
- **Case (ii): 500 frames/sec**
$G = 500 \times 0.001 = 0.5$
$S = 0.5 \times e^{-2(0.5)} = 0.5 \times e^{-1} = 0.5 \times 0.3679 = 0.1839$ (18.39% — peak capacity!)
Throughput in bps $= 0.1839 \times 200\text{ kbps} = 36.79\text{ kbps}$ (or $183.9\text{ frames/sec}$).
- **Case (iii): 250 frames/sec**
$G = 250 \times 0.001 = 0.25$
$S = 0.25 \times e^{-2(0.25)} = 0.25 \times e^{-0.5} = 0.25 \times 0.6065 = 0.1516$ (15.16%)
Throughput in bps $= 0.1516 \times 200\text{ kbps} = 30.33\text{ kbps}$ (or $151.6\text{ frames/sec}$).

---


# 🏛️ Unit 3: Network Layer Services, IPv4 Addressing (Classful & Classless CIDR/VLSM)

---

### <a id="cn-q15"></a>Question 15 [CN-Q15]: Differentiate between connection-oriented (Virtual Circuit) and connectionless (Datagram) network services.

- **Unit:** Unit 3 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** CIE-1 2025, SEE 2024, SEE JAN 2023
- **Textbook Citation:** *Forouzan 5e, Chapter 18.2, pp. 524–528*

#### 💡 Model Answer & Technical Analysis:

#### Comparison: Datagram vs Virtual-Circuit Network Layer Service

| Feature | Datagram Approach (Connectionless) | Virtual-Circuit Approach (Connection-Oriented) |
| --- | --- | --- |
| **Connection Setup** | No setup phase. Packets are injected into the network immediately. | Mandatory 3-phase process: Connection setup, Data transfer, Teardown. |
| **Addressing in Packet** | Each packet contains full source and destination IP addresses. | Packets carry a short Virtual Circuit Identifier (VCI / Label). |
| **Routing & Path** | Each packet is routed independently. Packets may follow different routes. | All packets follow the exact same predetermined path. |
| **Packet Order** | Packets may arrive out of order at destination. | Packets arrive strictly in the order they were transmitted. |
| **Router State** | Routers do not hold state information about active connections. | Each intermediate switch maintains a state/forwarding table with active VCIs. |
| **Effect of Switch Failure** | Highly robust; remaining packets dynamically reroute around failed switches. | All virtual circuits traversing the failed switch terminate. |

---

### <a id="cn-q16"></a>Question 16 [CN-Q16]: What is the purpose of a subnet mask in IPv4 addressing? How is it used to determine the network and host portion of an IP address?

- **Unit:** Unit 3 | **Marks:** 4 Marks | **Priority:** `High`
- **Exam Appearances:** SEE 2025(O)
- **Textbook Citation:** *Forouzan 5e, Chapter 18.4, pp. 531–535*

#### 💡 Model Answer & Technical Analysis:

#### 1. Purpose of a Subnet Mask

A subnet mask is a 32-bit binary number that demarcates which part of an IPv4 address corresponds to the **network prefix** and which part corresponds to the **host identifier**. In dotted-decimal notation, 1s indicate network bits and 0s indicate host bits (e.g., `255.255.255.0` has 24 ones and 8 zeros, written as `/24`).

#### 2. Bitwise Operation to Extract Network Address

To determine the network address, the router performs a bitwise logical **AND** operation between the destination IP address and the subnet mask:

$$\text{Network Address} = \text{IP Address} \text{ AND } \text{Subnet Mask}$$
- **Example:** Given IP address `192.168.10.75` and mask `255.255.255.192 (/26)`:
<li>IP in binary: `11000000.10101000.00001010.01001011`
- Mask in binary: `11000000.11111111.11111111.11000000`
- Bitwise AND: `11000000.10101000.00001010.01000000` $\implies$ `192.168.10.64`

</li>- The remaining 6 bits identify host number $11_2 = 11$ within the subnet `192.168.10.64/26`.

---

### <a id="cn-q17"></a>Question 17 [CN-Q17]: An ISP is granted a block of addresses starting with 120.50.0.0/16. The ISP wants to distribute these addresses to three groups of customers: (i) Group 1: 64 customers, each needing 256 addresses; (ii) Group 2: 128 customers, each needing 128 addresses; (iii) Group 3: 128 customers, each needing 64 addresses. Design the sub-blocks, find first and last address for each customer, and calculate the number of unallocated addresses remaining.

- **Unit:** Unit 3 | **Marks:** 10 Marks | **Priority:** `High`
- **Exam Appearances:** SEE 2025
- **Textbook Citation:** *Forouzan 5e, Chapter 18.4, pp. 535–540*

#### 💡 Model Answer & Technical Analysis:

#### 1. Address Space Analysis

- Total addresses in granted block $120.50.0.0/16 = 2^{32 - 16} = 2^{16} = 65,536\text{ addresses}$.

#### 2. Sub-Block Design per Group

#### Group 1: 64 customers, each needing 256 addresses

- Each customer needs $256 = 2^8$ addresses $\implies$ host bits $= 8 \implies$ prefix length $n = 32 - 8 = /24$.
- Total addresses for Group 1 $= 64 \times 256 = 16,384\text{ addresses}$.
- **Customer 1:** `120.50.0.0/24` to `120.50.0.255/24`
- **Customer 2:** `120.50.1.0/24` to `120.50.1.255/24`
- ...
- **Customer 64:** `120.50.63.0/24` to `120.50.63.255/24`
- Group 1 ends at: `120.50.63.255`.

#### Group 2: 128 customers, each needing 128 addresses

- Each customer needs $128 = 2^7$ addresses $\implies$ host bits $= 7 \implies$ prefix length $n = 32 - 7 = /25$.
- Total addresses for Group 2 $= 128 \times 128 = 16,384\text{ addresses}$.
- Starts at next available IP: `120.50.64.0/25`
- **Customer 1:** `120.50.64.0/25` to `120.50.64.127/25`
- **Customer 2:** `120.50.64.128/25` to `120.50.64.255/25`
- **Customer 3:** `120.50.65.0/25` to `120.50.65.127/25`
- ...
- **Customer 128:** `120.50.127.128/25` to `120.50.127.255/25`
- Group 2 ends at: `120.50.127.255`.

#### Group 3: 128 customers, each needing 64 addresses

- Each customer needs $64 = 2^6$ addresses $\implies$ host bits $= 6 \implies$ prefix length $n = 32 - 6 = /26$.
- Total addresses for Group 3 $= 128 \times 64 = 8,192\text{ addresses}$.
- Starts at next available IP: `120.50.128.0/26`
- **Customer 1:** `120.50.128.0/26` to `120.50.128.63/26`
- **Customer 2:** `120.50.128.64/26` to `120.50.128.127/26`
- ...
- **Customer 128:** `120.50.159.192/26` to `120.50.159.255/26`
- Group 3 ends at: `120.50.159.255`.

#### 3. Unallocated Addresses Remaining

$$\begin{aligned}\text{Total Granted} &= 65,536 \\\text{Allocated Group 1} &= 16,384 \\\text{Allocated Group 2} &= 16,384 \\\text{Allocated Group 3} &= 8,192 \\\text{Total Allocated} &= 40,960 \\\text{Remaining Available} &= 65,536 - 40,960 = 24,576\text{ addresses}\end{aligned}$$The unallocated addresses span from `120.50.160.0/16` to `120.50.255.255/16`.

---

### <a id="cn-q18"></a>Question 18 [CN-Q18]: A large number of consecutive IP addresses are available starting at 198.16.0.0/16. Suppose that four organizations require: Org 1: 4000 addresses, Org 2: 2000 addresses, Org 3: 4000 addresses, Org 4: 8000 addresses. Determine address allocations and subnet masks.

- **Unit:** Unit 3 | **Marks:** 10 Marks | **Priority:** `High`
- **Exam Appearances:** SEE JAN 2023
- **Textbook Citation:** *Forouzan 5e, Chapter 18.4, pp. 538–542*

#### 💡 Model Answer & Technical Analysis:

#### 1. Block Size Rounding (Powers of 2)

- **Org 4 (8000 addresses):** Smallest power of 2 is $2^{13} = 8192$. Prefix length $= 32 - 13 = /19$. Mask: `255.255.224.0`.
- **Org 1 (4000 addresses):** Smallest power of 2 is $2^{12} = 4096$. Prefix length $= 32 - 12 = /20$. Mask: `255.255.240.0`.
- **Org 3 (4000 addresses):** Smallest power of 2 is $2^{12} = 4096$. Prefix length $= 32 - 12 = /20$. Mask: `255.255.240.0`.
- **Org 2 (2000 addresses):** Smallest power of 2 is $2^{11} = 2048$. Prefix length $= 32 - 11 = /21$. Mask: `255.255.248.0`.

#### 2. Sequential Allocation (Arranged largest to smallest for natural alignment):

- **Allocation 1 (Org 4 — 8192 IPs):**
• Range: `198.16.0.0/19` to `198.16.31.255/19`
• Subnet Mask: `255.255.224.0`
- **Allocation 2 (Org 1 — 4096 IPs):**
• Range: `198.16.32.0/20` to `198.16.47.255/20`
• Subnet Mask: `255.255.240.0`
- **Allocation 3 (Org 3 — 4096 IPs):**
• Range: `198.16.48.0/20` to `198.16.63.255/20`
• Subnet Mask: `255.255.240.0`
- **Allocation 4 (Org 2 — 2048 IPs):**
• Range: `198.16.64.0/21` to `198.16.71.255/21`
• Subnet Mask: `255.255.248.0`

Total addresses allocated = $8192 + 4096 + 4096 + 2048 = 18,432$ addresses. Unassigned addresses start at `198.16.72.0/16`.

> 📊 **[Visual Architecture Diagram: Diagram]**  
> ** (Rendered in SVG format in `CN_EXAM_REVISION_KIT.html`)

---

### <a id="cn-q19"></a>Question 19 [CN-Q19]: What are the restrictions imposed on classless address blocks? An Organization is granted the block 16.14.80.0/20. Divide this block into four equal subnets and find the subnet mask, first host, last host, and broadcast address for each subnet.

- **Unit:** Unit 3 | **Marks:** 6 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE 2024
- **Textbook Citation:** *Forouzan 5e, Chapter 18.4, pp. 536–541*

#### 💡 Model Answer & Technical Analysis:

#### 1. Three Restrictions on CIDR Address Blocks

- **Contiguity:** All addresses in a block must be contiguous (consecutive numbers).
- **Power of 2:** The number of addresses in a block must be a power of $2$ ($2^{32-n}$).
- **Divisibility:** The first address in the block must be evenly divisible by the total number of addresses in the block.

#### 2. Subnetting 16.14.80.0/20 into 4 Equal Subnets

- Original block has prefix $/20 \implies 2^{12} = 4096\text{ addresses}$.
- To divide into 4 equal subnets ($4 = 2^2$), we borrow 2 subnet bits $\implies$ new prefix $= 20 + 2 = /22$.
- Each subnet has $2^{32 - 22} = 2^{10} = 1024\text{ addresses}$.
- **Subnet Mask:** $/22 = \mathbf{255.255.252.0}$

| Subnet | Network Address | First Usable Host | Last Usable Host | Broadcast Address |
| --- | --- | --- | --- | --- |
| **Subnet 1** | `16.14.80.0/22` | `16.14.80.1` | `16.14.83.254` | `16.14.83.255` |
| **Subnet 2** | `16.14.84.0/22` | `16.14.84.1` | `16.14.87.254` | `16.14.87.255` |
| **Subnet 3** | `16.14.88.0/22` | `16.14.88.1` | `16.14.91.254` | `16.14.91.255` |
| **Subnet 4** | `16.14.92.0/22` | `16.14.92.1` | `16.14.95.254` | `16.14.95.255` |

---

### <a id="cn-q20"></a>Question 20 [CN-Q20]: Define Bandwidth-Delay Product (BDP) in networking. What does it physically represent?

- **Unit:** Unit 3 | **Marks:** 4 Marks | **Priority:** `Medium`
- **Exam Appearances:** SEE 2024
- **Textbook Citation:** *Forouzan 5e, Chapter 3.6, pp. 95–97*

#### 💡 Model Answer & Technical Analysis:

#### 1. Definition and Formula

The **Bandwidth-Delay Product (BDP)** is the product of a link's transmission bandwidth (in bits per second) and its one-way propagation delay (in seconds):

$$\text{BDP} = \text{Bandwidth (bps)} \times \text{Propagation Delay (seconds)}$$#### 2. Physical Interpretation: 'Volume of the Pipe'

- BDP defines the maximum number of bits that can fill the transmission medium at any given instant.
- Think of the link as a pipe carrying bits. Bandwidth is the cross-sectional area of the pipe, and delay is the length of the pipe. BDP is the total *volume* of the pipe in bits.
- **Importance:** If a sender wishes to achieve 100% link utilization without stalling, its sender window size must be at least equal to $2 \times \text{BDP}$ (round-trip bandwidth-delay product).

---


## 🚫 Out-of-Scope Questions Log (Preserved for SEE / Full Syllabus Reference)

| Q# | Subject Unit | Question Summary | Exclusion Reason |
|---|:---:|---|---|
| `cn-out-01` | Unit N/A | Elaborate on the different error reporting messages and quer... | ICMP is in Unit 3 after IPv4 Classless addressing (CIE-1 cutoff). |
| `cn-out-02` | Unit N/A | With a neat diagram, discuss the procedure for NAT address t... | NAT is listed after classless addressing in syllabus order. |
| `cn-out-03` | Unit N/A | Applying Link State Routing, calculate the shortest path fro... | Routing algorithms (Dijkstra, Bellman-Ford) are out of CIE-1 scope. |
| `cn-out-04` | Unit N/A | An IPv4 datagram has arrived with the following header in he... | IPv4 datagram format and fragmentation are out of CIE-1 scope. |
| `cn-out-05` | Unit N/A | Discuss the different strategies to achieve transition from ... | IPv6 is part of Unit 4. |
| `cn-out-06` | Unit N/A | Explain three-way handshaking in Transmission Control Protoc... | TCP connection management belongs to Unit 5. |
| `cn-out-07` | Unit N/A | Explain the TCP segment structure and how TCP handles lost s... | TCP congestion control is part of Unit 5. |
| `cn-out-08` | Unit N/A | Explain how recursive and iterative resolution solve the nam... | DNS is an Application Layer protocol in Unit 5. |

