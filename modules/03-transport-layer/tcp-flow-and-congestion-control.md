# 🌊 Module 03: TCP Flow Control vs. Congestion Control

> **"Flow control protects the receiver from drowning. Congestion control protects the network from collapsing."**

---

## 1. Flow Control: The Sliding Window

Flow control prevents a fast sender from overflowing the **receive buffer** of a slow receiver.

* **Receiver Window (`rwnd`):** Advertised in every TCP header by the receiver. Tells the sender: *"I currently have X bytes of empty space in my socket buffer."*
* **Sliding Window Mechanics:** The sender is allowed to transmit unacknowledged bytes up to `rwnd`.
* **Zero Window Probe (ZWP):** If `rwnd = 0`, the sender stops transmitting data, but starts a persist timer to send 1-byte "Window Probe" packets periodically to ask: *"Do you have buffer space yet?"*

---

## 2. Congestion Control: The 4 Classic Phases (RFC 5681)

The sender maintains a private state variable: **`cwnd` (Congestion Window)**.  
The maximum data in flight is:
$$\text{Max in Flight} = \min(\text{cwnd}, \text{rwnd})$$

```
cwnd (Segments)
    ▲
 32 ┼                       ssthresh reached -> Congestion Avoidance
    │                             ┌───┐   (Linear Additive Increase)
 16 ┼            ssthresh ───────/     \
    │                           /       \
  8 ┼                          /         \ 3 Dup ACKs -> Fast Recovery
    │                         /           \   (Halve ssthresh)
  4 ┼           /────────────┘             \────/───
    │          /  Slow Start (Exponential)
  1 ┼─────────┴────────────────────────────────────────► Time (RTTs)
```

### Phase 1: Slow Start (Exponential Growth)
* Starts at `cwnd = 1` to 10 MSS (Initial Window).
* For **every ACK received**, `cwnd` increments by 1 MSS.
* Result: `cwnd` **doubles every RTT** ($1 \to 2 \to 4 \to 8 \to 16 \dots$) until it hits `ssthresh` (Slow Start Threshold).

### Phase 2: Congestion Avoidance (Linear Growth — AIMD)
* Once $\text{cwnd} \ge \text{ssthresh}$, switch to **Additive Increase Multiplicative Decrease (AIMD)**.
* Increments by roughly **1 MSS per RTT** ($16 \to 17 \to 18 \dots$) to probe for capacity gently.

### Phase 3: Fast Retransmit (3 Duplicate ACKs)
* If packet #3 is lost, but #4, #5, #6 arrive, the receiver keeps generating duplicate ACKs for packet #2.
* Upon receiving **3 Duplicate ACKs**, sender does NOT wait for the coarse Retransmission Timeout (RTO) timer. It immediately retransmits the missing segment!

### Phase 4: Fast Recovery
* Modern algorithms do NOT reset `cwnd` back to 1. They halve `ssthresh` ($\text{ssthresh} = \frac{\text{cwnd}}{2}$) and resume linear congestion avoidance.

---

## 3. The New King: TCP BBR (Bottleneck Bandwidth and RTT)

* **Legacy Loss-Based Algorithms (Reno, Cubic):** Assume *any* packet drop means network congestion. This leads to **Bufferbloat** because they fill up buffers completely until drops occur.
* **Google BBR:** Models the physical link directly! It measures:
  1. Maximum Delivery Rate (Bottleneck Bandwidth)
  2. Minimum RTT (Propagation Delay)
* BBR regulates pacing rate directly to match the bottleneck rate without causing queuing delay or packet loss. It delivers **massive throughput gains over Wi-Fi, satellite, and long-haul cloud links**.
