# 🚀 Module 04: The Evolution of HTTP (1.1 ➔ 2 ➔ 3 / QUIC)

> **RFC 9112 (HTTP/1.1) | RFC 9113 (HTTP/2) | RFC 9114 (HTTP/3)**

---

## 1. Feature Comparison Matrix

| Feature | HTTP/1.1 (1997) | HTTP/2 (2015) | HTTP/3 (2022) |
| :--- | :--- | :--- | :--- |
| **Transport Protocol** | TCP | TCP | **QUIC (over UDP)** |
| **Format** | Textual (ASCII) | Binary Framing | Binary Framing |
| **Multiplexing** | No (Head-of-Line blocking) | Yes (Single TCP connection) | **True Independent Streams** |
| **Head-of-Line Blocking** | At Application layer | At TCP Transport layer | **Eliminated Completely** |
| **Connection Setup** | 1-RTT TCP + 1-RTT TLS | 1-RTT TCP + 1-RTT TLS | **1-RTT / 0-RTT Combined** |
| **Header Compression** | None (Cookies sent repeatedly) | HPACK | **QPACK** |
| **Connection Migration** | Breaks on Wi-Fi $\to$ 5G switch | Breaks on IP switch | **Seamless (Connection ID)** |

---

## 2. The Head-of-Line (HoL) Blocking Problem

### In HTTP/1.1 (Application HoL):
Browsers could only request 1 resource per TCP connection at a time. If `styles.css` is slow, `script.js` waits behind it. Browsers hacked around this by opening **6 parallel TCP connections per domain**.

### In HTTP/2 (TCP Transport HoL):
HTTP/2 introduced **binary multiplexed streams** over a single TCP connection. However, TCP guarantees strict in-order byte delivery.  
*If a single packet belonging to Stream #1 is dropped on Wi-Fi, the entire TCP connection stalls while waiting for the retransmission. Streams #2, #3, and #4 are blocked inside the kernel buffer even though their packets arrived fine!*

### In HTTP/3 (Solved via QUIC / UDP):
HTTP/3 runs over **QUIC (UDP Port 443)**.  
QUIC implements stream framing natively. If a packet for Stream #1 is dropped, **only Stream #1 waits**. Streams #2, #3, and #4 proceed straight to the browser without any delay!

---

## 3. 0-RTT Connection Resumption

* **HTTP/1.1 + TLS 1.2:** 1 RTT (TCP SYN) + 2 RTT (TLS Handshake) = **3 RTTs (~150 ms)** before sending the first byte of HTTP GET!
* **HTTP/3 + QUIC:** Merges transport and cryptographic handshakes into **1 RTT** for new connections, and **0 RTT** (data sent in the very first packet) for returning visitors!
