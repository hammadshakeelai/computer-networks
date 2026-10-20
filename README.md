# 🌐 Computer Networks Mastery & AI Deep-Learning Curriculum

> **A rigorous, production-grade computer networking curriculum engineered for deep, first-principles understanding through interactive AI Socratic tutoring, packet-level analysis, and hands-on labs.**

[![GitHub License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Curriculum](https://img.shields.io/badge/Curriculum-Undergrad%20%2B%20Industry%20Standard-success.svg)](#curriculum-map)
[![AI-Assisted](https://img.shields.io/badge/AI--Learning-Engineered%20for%20LLMs-purple.svg)](AI_TUTOR_GUIDE.md)
[![Packet Tracer](https://img.shields.io/badge/Labs-Cisco%20Packet%20Tracer%20%26%20Wireshark-orange.svg)](modules/07-hands-on-labs-and-tools/)

---

## 🧭 Why This Repository Exists

Most networking courses either drown you in dry academic theory without real-world context, or focus solely on rote memorization for certification exams. 

This repository bridges that gap by providing:
1. **First-Principles Theory:** From physical bit transmission up to HTTP/3 and TLS 1.3 cryptographic handshakes.
2. **Packet-Level Reality:** Real Wireshark dissection, bitfield diagrams, and RFC-standard header analyses.
3. **AI-Native Interactive Learning:** Specially crafted system prompts and drill modules that turn any LLM (Claude, ChatGPT, Gemini, or local models via Ollama) into a world-class, Socratic networking professor that quizzes, diagnoses, and mentors you.
4. **Hands-On Verification:** Ready-to-deploy Cisco Packet Tracer topologies, Linux CLI commands (`ip`, `ss`, `tcpdump`), and raw socket programming in Python and C.

---

## 🤖 The AI Learning Engine: How to Learn Deeply with AI

This repository is built from the ground up to pair with an AI assistant. Instead of passively reading text, you use the structured modules and our specialized prompt templates to active-recall every concept.

### The 3-Step AI Deep-Learning Loop

```
  ┌────────────────────────┐
  │ 1. Read Module Concept │
  └───────────┬────────────┘
              ▼
  ┌────────────────────────┐      "Quiz me on TCP Congestion Control
  │ 2. Load AI Prompt      │ ───►  at the packet level. Don't give
  └───────────┬────────────┘      answers; use Socratic inquiry."
              ▼
  ┌────────────────────────┐
  │ 3. Hands-On Lab Drill  │ ───► Verify in Wireshark / Packet Tracer
  └────────────────────────┘
```

👉 **Read the complete guide in [AI_TUTOR_GUIDE.md](AI_TUTOR_GUIDE.md)**

### Available AI Prompt Templates (`prompts/`)
* **[`01-socratic-interactive-tutor.md`](prompts/01-socratic-interactive-tutor.md):** Converts your AI into a demanding MIT/Cisco professor who asks probing edge-case questions.
* **[`02-subnetting-drill-coach.md`](prompts/02-subnetting-drill-coach.md):** Generates endless custom VLSM/CIDR subnetting drills and checks your math instantly.
* **[`03-packet-flow-tracer.md`](prompts/03-packet-flow-tracer.md):** Deeply traces what happens under the hood when you type `https://example.com` and hit Enter.
* **[`04-packet-tracer-lab-designer.md`](prompts/04-packet-tracer-lab-designer.md):** Generates Cisco Packet Tracer topology challenges and reviews your Cisco IOS config.
* **[`05-wireshark-pcap-analyzer.md`](prompts/05-wireshark-pcap-analyzer.md):** Feed raw packet headers or Wireshark summaries to diagnose network anomalies.
* **[`06-interview-drill-simulator.md`](prompts/06-interview-drill-simulator.md):** High-stakes systems/DevOps/networking interview questions.

---

## 🗺️ Curriculum Map

```
========================================================================================
Layer 7: Application    HTTP/1.1, HTTP/2, HTTP/3 (QUIC) | DNS | TLS 1.3 | DHCP | SSH
----------------------------------------------------------------------------------------
Layer 4: Transport      TCP (Handshake, Sockets, CUBIC/BBR Congestion Control) | UDP
----------------------------------------------------------------------------------------
Layer 3: Network        IPv4 / IPv6 | Subnetting & CIDR | ICMP | Routing (OSPF, BGP) | NAT
----------------------------------------------------------------------------------------
Layer 2: Data Link      Ethernet (802.3) | MAC & ARP | Switching & VLANs (802.1Q) | STP
----------------------------------------------------------------------------------------
Layer 1: Physical       Media (Copper, Fiber, Radio) | Encoding & Modulation | Bitrates
========================================================================================
Cross-Cutting:          Network Security | Cloud VPCs & Overlays | K8s CNI | Socket Dev
========================================================================================
```

### Module Breakdown

| Module | Core Concepts Covered | Hands-On Tools |
| :--- | :--- | :--- |
| **[00. Foundations & Models](modules/00-foundations-and-models/)** | OSI 7-Layer vs TCP/IP 4-Layer, Encapsulation, Bandwidth-Delay Product (BDP) | Protocol Analogy Maps |
| **[01. Physical & Data Link](modules/01-physical-and-data-link-layer/)** | Media, Framing, MAC addresses, ARP cache poisoning, Switching CAM table, VLANs, STP/RSTP, LACP | `ip link`, `arp -a`, Wireshark |
| **[02. Network & Routing](modules/02-network-layer-and-routing/)** | IPv4/IPv6 headers, Subnetting (VLSM/CIDR), ICMP, Static Routing, OSPF, BGP, NAT/PAT | `ip route`, `traceroute`, Packet Tracer |
| **[03. Transport Layer](modules/03-transport-layer/)** | UDP, TCP 3-Way Handshake & 4-Way Teardown, Sliding Window, CUBIC & BBR, Sockets, TIME_WAIT | `ss -tuna`, `tcpdump`, Wireshark |
| **[04. Application Layer](modules/04-application-layer/)** | DNS recursive resolution, HTTP/1.1 vs HTTP/2 vs HTTP/3, TLS 1.3 Cryptography, DHCP DORA | `dig`, `curl -v`, OpenSSL s_client |
| **[05. Security & Defense](modules/05-network-security-and-defense/)** | Stateful Firewalls, IPsec/WireGuard VPNs, DDoS & SYN Floods, MitM attacks, Zero Trust | `nftables`, `iptables`, WireGuard |
| **[06. Cloud & DevOps](modules/06-modern-cloud-and-devops-networking/)** | Cloud VPCs, Subnets & Gateways, SDN & OpenFlow, VXLAN overlays, Kubernetes CNI | Docker networks, CNI specs |
| **[07. Labs & Tooling](modules/07-hands-on-labs-and-tools/)** | Cisco Packet Tracer configurations, Wireshark lab analysis, Linux CLI cheat sheet | Packet Tracer, Wireshark, CLI |
| **[08. Socket Programming](code/)** | Raw TCP & UDP Client/Server implementations, Multi-client Chat, Web Server | Python 3, ANSI C |

---

## 📅 Structured Study Roadmaps

Whether you have 4 weeks for an intensive boot-camp or 12 weeks for a university semester, follow our structured guide:
* **[STUDY_ROADMAP.md](STUDY_ROADMAP.md):** 4-Week, 8-Week, and 12-Week pathways.

---

## 💻 Socket Programming Examples (`code/`)

| Script | Language | Purpose |
| :--- | :--- | :--- |
| [`tcp_echo_server.py`](code/python/tcp_echo_server.py) | Python | Low-level TCP socket server accepting client connections |
| [`tcp_echo_client.py`](code/python/tcp_echo_client.py) | Python | TCP socket client with timing and byte-stream verification |
| [`udp_server.py`](code/python/udp_server.py) | Python | Connectionless UDP datagram server |
| [`udp_client.py`](code/python/udp_client.py) | Python | Datagram transmission and timeout handling |
| [`multi_client_chat_server.py`](code/python/multi_client_chat_server.py) | Python | Non-blocking socket I/O with `selectors` |
| [`simple_http_server.py`](code/python/simple_http_server.py) | Python | Raw HTTP/1.1 socket parser without frameworks |
| [`port_scanner.py`](code/python/port_scanner.py) | Python | Multi-threaded TCP SYN/Connect port discovery tool |
| [`simple_tcp_server.c`](code/c/simple_tcp_server.c) | C | POSIX BSD socket server demonstrating memory buffers |
| [`simple_tcp_client.c`](code/c/simple_tcp_client.c) | C | POSIX BSD socket client communicating via syscalls |

---

## 📜 RFC & Academic Standards Citations

This curriculum is rooted in primary IETF standards:
* **RFC 791:** Internet Protocol (IPv4)
* **RFC 792:** Internet Control Message Protocol (ICMP)
* **RFC 793 / RFC 9293:** Transmission Control Protocol (TCP)
* **RFC 768:** User Datagram Protocol (UDP)
* **RFC 1034 / 1035:** Domain Name System (DNS)
* **RFC 9110 / 9112:** HTTP/1.1 Semantics
* **RFC 9113:** HTTP/2 Binary Framing
* **RFC 9000:** QUIC: A UDP-Based Multiplexed and Secure Transport
* **RFC 8446:** The Transport Layer Security (TLS) Protocol Version 1.3
* **RFC 2328:** OSPF Version 2
* **RFC 4271:** A Border Gateway Protocol 4 (BGP-4)

---

## 🤝 Contributing

Contributions, lab scenarios, Wireshark captures, and prompt improvements are welcome! Please open an Issue or submit a Pull Request.

---

## ⚖️ License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.
