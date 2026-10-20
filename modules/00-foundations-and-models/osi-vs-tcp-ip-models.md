# 🏛️ Module 00: OSI 7-Layer vs. TCP/IP 4-Layer Models

> **"All problems in computer science can be solved by another level of indirection, except for the problem of too many levels of indirection."** — David Wheeler

---

## 1. The Two Architectures

To make heterogeneous hardware (Intel NICs, Cisco routers, Apple iPhones, Linux servers) communicate across global distances, networking is organized into **hierarchical abstractions**.

```
    OSI 7-LAYER MODEL                      TCP/IP 4-LAYER MODEL
┌─────────────────────────┐               ┌─────────────────────────┐
│ 7. Application          │               │                         │
├─────────────────────────┤               │                         │
│ 6. Presentation         │ ────────────► │ 4. Application          │
├─────────────────────────┤               │    (HTTP, DNS, SSH, TLS)│
│ 5. Session              │               │                         │
├─────────────────────────┤               ├─────────────────────────┤
│ 4. Transport            │ ────────────► │ 3. Transport            │
│    (TCP, UDP)           │               │    (TCP, UDP)           │
├─────────────────────────┤               ├─────────────────────────┤
│ 3. Network              │ ────────────► │ 2. Internet             │
│    (IP, ICMP)           │               │    (IPv4, IPv6, ICMP)   │
├─────────────────────────┤               ├─────────────────────────┤
│ 2. Data Link            │               │                         │
│    (Ethernet, Wi-Fi)    │ ────────────► │ 1. Network Access /     │
├─────────────────────────┤               │    Host-to-Network      │
│ 1. Physical             │               │    (Ethernet, 802.11)   │
│    (Copper, Fiber)      │               │                         │
└─────────────────────────┘               └─────────────────────────┘
```

---

## 2. Protocol Data Units (PDU) & Encapsulation

As data travels down the stack on the sender, each layer wraps the payload with its own **header** (and sometimes a **trailer**). This process is **Encapsulation**.  
On the receiver, each layer strips its header: **Decapsulation**.

```
Application Data:          [                    User Data / Payload                    ]
                                                        │
Layer 4 (Transport):       [ TCP Header ][              User Data / Payload            ]  <- SEGMENT
                                                        │
Layer 3 (Network):         [ IP Header  ][ TCP Header ][        Payload                ]  <- PACKET
                                                        │
Layer 2 (Data Link):  [MAC Hdr][ IP Header  ][ TCP Header ][   Payload   ][ FCS / CRC ]  <- FRAME
                                                        │
Layer 1 (Physical):   01001000 01100101 01101100 01101100 01101111...                     <- BITS
```

### PDU Naming Convention (Remember: **D-S-P-F-B**)
* Layer 7–5: **Data**
* Layer 4: **Segment** (TCP) or **Datagram** (UDP)
* Layer 3: **Packet**
* Layer 2: **Frame**
* Layer 1: **Bits**

---

## 3. Deep Dive into the 7 OSI Layers

### Layer 7: Application
* **Function:** Interface between software applications and the network.
* **Protocols:** HTTP/1.1, HTTP/2, HTTP/3, DNS, DHCP, SSH, FTP, SMTP, BGP (runs over TCP).
* **Key Concept:** End-user data representation.

### Layer 6: Presentation
* **Function:** Data formatting, encryption, serialization, and compression.
* **Examples:** ASCII vs EBCDIC, JSON/Protobuf serialization, SSL/TLS record layer, JPEG/PNG compression.

### Layer 5: Session
* **Function:** Establishes, manages, and terminates persistent dialogues/connections between local and remote applications.
* **Examples:** RPC (Remote Procedure Call), NetBIOS, SOCKS proxy sessions.

### Layer 4: Transport
* **Function:** End-to-end communication, port multiplexing, reliability, flow control, and congestion management.
* **Protocols:** TCP (RFC 793 / 9293), UDP (RFC 768), SCTP, QUIC (RFC 9000).
* **Addressing:** 16-bit Port Numbers (e.g., Port `80` HTTP, `443` HTTPS, `53` DNS).

### Layer 3: Network
* **Function:** Logical addressing, path determination across multiple networks (Routing), and packet fragmentation.
* **Protocols:** IPv4 (RFC 791), IPv6 (RFC 8200), ICMP, IPsec.
* **Addressing:** 32-bit IPv4 (`192.168.1.1`) or 128-bit IPv6 (`2001:db8::1`).
* **Devices:** Routers, Layer 3 Multilayer Switches.

### Layer 2: Data Link
* **Function:** Physical node-to-node frame transfer across a single link/hop, physical addressing, error detection (CRC/FCS), and media access control.
* **Protocols:** Ethernet (IEEE 802.3), Wi-Fi (IEEE 802.11), ARP, PPP.
* **Addressing:** 48-bit MAC Address (e.g., `00:1A:2B:3C:4D:5E`).
* **Devices:** Network Switches, Bridges, Wireless Access Points, Network Interface Cards (NICs).

### Layer 1: Physical
* **Function:** Transmission of raw, unstructured bit streams over physical transmission mediums.
* **Media:** Twisted-pair copper (Cat5e/Cat6 RJ-45), Fiber optic (Single-Mode / Multi-Mode), Radio frequencies (2.4GHz / 5GHz / 6GHz Wi-Fi, 5G NR).
* **Key Concept:** Modulation, voltage levels, light pulses, bit synchronization.

---

## 4. First-Principles AI Socratic Challenge

When you load this into your AI tutor, prompt it:
> *"Test me on OSI Layer Encapsulation. Ask me what happens to each header field (Source/Dest MAC, Source/Dest IP, Source/Dest Port, TTL, and Checksum) when a packet traverses a home Wi-Fi router doing NAT."*
