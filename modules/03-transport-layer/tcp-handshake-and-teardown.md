# 🤝 Module 03: TCP 3-Way Handshake & 4-Way Teardown

> **RFC 793 / RFC 9293**

---

## 1. TCP Header Anatomy (20 to 60 Bytes)

```
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                        Sequence Number                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Acknowledgment Number                      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Data |           |U|A|P|R|S|F|                               |
| Offset| Reserved  |R|C|S|S|Y|I|            Window             |
|       |           |G|K|H|T|N|N|                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|           Checksum            |        Urgent Pointer         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options                    |    Padding    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                             data                              |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

### The 6 Critical Control Flags:
* **SYN (Synchronize):** Initiates a connection, synchronizes initial sequence numbers (ISN).
* **ACK (Acknowledgment):** Indicates the Acknowledgment Number field is valid.
* **FIN (Finish):** Sender has finished transmitting data; requests graceful termination.
* **RST (Reset):** Abruptly aborts/rejects an invalid connection attempt or half-open socket.
* **PSH (Push):** Tells receiver buffer to push data immediately to application layer without waiting for buffer to fill.
* **URG (Urgent):** Marks high-priority out-of-band data (rarely used today).

---

## 2. The 3-Way Handshake (Connection Establishment)

```
Client (CLOSED)                                          Server (LISTEN)
      │                                                         │
      │ ─── 1. [SYN] Seq=X, MSS=1460, WS=128 ─────────────────► │ (SYN_RCVD)
      │                                                         │
      │ ◄── 2. [SYN, ACK] Seq=Y, Ack=X+1, MSS=1460 ─────────── │
(ESTAB)                                                        │
      │ ─── 3. [ACK] Seq=X+1, Ack=Y+1 ────────────────────────► │ (ESTABLISHED)
```

### Why a Random Initial Sequence Number (ISN)?
ISNs are **NOT initialized to 0**! They are pseudo-randomly generated based on a cryptographic clock counter. Why?
1. **Prevent Old Duplicate Confusion:** Packets delayed in internet queues from a previous dead connection won't accidentally be accepted by a new connection sharing the same ports.
2. **Prevent Blind TCP Spoofing Attacks:** If sequence numbers were predictable (0, 1, 2...), an off-path attacker could inject malicious data into an ongoing TCP session without seeing the server's replies.

---

## 3. The 4-Way Teardown (Graceful Termination)

Because TCP is **Full-Duplex**, each direction must be closed independently:

```
Client (ESTABLISHED)                                     Server (ESTABLISHED)
      │                                                         │
      │ ─── 1. [FIN] Seq=u ───────────────────────────────────► │ (CLOSE_WAIT)
(FIN_WAIT_1)                                                    │
      │ ◄── 2. [ACK] Ack=u+1 ────────────────────────────────── │
(FIN_WAIT_2)                                                    │
      │                                (Server flushes pending) │
      │ ◄── 3. [FIN] Seq=v, Ack=u+1 ─────────────────────────── │ (LAST_ACK)
      │                                                         │
      │ ─── 4. [ACK] Ack=v+1 ─────────────────────────────────► │ (CLOSED)
 (TIME_WAIT: 2*MSL)                                             │
      │                                                         │
   (CLOSED)
```

### Why the `TIME_WAIT` State (2 * MSL)?
The client that initiates the close enters `TIME_WAIT` for **$2 \times \text{MSL}$ (Maximum Segment Lifetime, typically 60 to 120 seconds)**. Why?
1. **ACK Resend Insurance:** If the client's final ACK (packet #4) is lost, the server will retransmit its FIN. The client must stay alive in `TIME_WAIT` to resend the ACK; otherwise, it would respond with an RST!
2. **Draining Delayed Segments:** Guarantees all rogue duplicate packets from the connection expire in transit before the same port tuple `(SrcIP, SrcPort, DstIP, DstPort)` can be reused.
