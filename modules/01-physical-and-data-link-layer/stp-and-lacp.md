# 🔄 Module 01: Spanning Tree Protocol (STP) & Link Aggregation (LACP)

---

## 1. The Catastrophe of Layer 2 Loops

In Layer 3, IP packets have a **TTL (Time to Live)** field that decrements at every router hop. When TTL reaches 0, the packet is discarded with an ICMP Time Exceeded message.

**Ethernet frames have NO TTL field.**  
If you connect two switches with redundant cables for fault-tolerance without STP, a broadcast frame (like an ARP request) will circulate in an infinite loop forever:
* **Broadcast Storm:** Switches flood frames endlessly at line rate.
* **CAM Table Thrashing:** Switch flips the MAC address between ports thousands of times per second.
* **Network Meltdown:** CPU hits 100%, links saturate, the entire LAN drops offline within 5 seconds.

---

## 2. Spanning Tree Protocol (STP — IEEE 802.1D / RSTP 802.1w)

STP logically breaks physical loops by calculating a loop-free tree topology and placing redundant switch ports into a **Blocking / Discarding** state. If a primary link fails, STP unblocks the backup port!

### The Election Process (BPDU Packets):
Switches exchange **BPDUs (Bridge Protocol Data Units)** every 2 seconds.
1. **Elect the Root Bridge:** The switch with the lowest **Bridge ID (BID)** wins.
   $$\text{Bridge ID} = \text{Bridge Priority (default 32768)} + \text{System ID Extension (VLAN ID)} + \text{Base MAC}$$
2. **Elect Root Ports (RP):** Every non-root switch selects exactly ONE port with the lowest path cost back to the Root Bridge.
3. **Elect Designated Ports (DP):** Every network segment selects ONE port to forward traffic towards the root. All ports on the Root Bridge are Designated Ports.
4. **Non-Designated / Alternate Ports:** All remaining ports are placed in **Blocking / Discarding state**!

### Evolution to RSTP (802.1w):
* Classic STP took **30 to 50 seconds** to converge (Listening -> Learning -> Forwarding).
* **RSTP** converges in **< 1 second** using an explicit Proposal/Agreement handshake mechanism.
* **PortFast & BPDU Guard:** Configured on access ports connected to end-host PCs. Bypasses listening/learning immediately, and shuts down the port if a rogue switch is plugged in.

---

## 3. Link Aggregation (LACP — IEEE 802.3ad / 802.1AX)

Instead of blocking redundant links, **LACP (Link Aggregation Control Protocol)** bundles up to 8 physical Ethernet interfaces into a single high-bandwidth, redundant logical pipe (EtherChannel / Port-Channel / Bond).

* **Bandwidth Multiplication:** 4x 1 Gbps links = 4 Gbps aggregate throughput.
* **Hashing Algorithm:** Traffic is load-balanced based on a hash of Layer 2 (Src/Dst MAC), Layer 3 (Src/Dst IP), or Layer 4 (Src/Dst Port).
