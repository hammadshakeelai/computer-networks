# 🗺️ Module 02: Routing Fundamentals & Table Lookup

---

## 1. What a Router Does at Layer 3

When an IP packet arrives at a router interface:
1. **L2 Decapsulation:** Strips the incoming Ethernet header and trailer. Checks FCS integrity.
2. **TTL Decrement:** Decrements the IP **TTL (Time to Live)** by 1. If $\text{TTL} = 0$, drops packet and sends back ICMP Type 11 (Time to Live exceeded in Transit).
3. **Routing Table Lookup:** Compares Destination IP against all routes in the FIB (Forwarding Information Base) using **Longest Prefix Match**.
4. **Determine Next-Hop & Egress Interface:** Resolves the Next-Hop IP or direct interface.
5. **L2 Re-encapsulation:** Queries ARP cache for the Next-Hop MAC address. Wraps packet in a new Ethernet header with:
   - Source MAC = Router's Egress Interface MAC
   - Destination MAC = Next-Hop Router's Ingress MAC
6. **Transmission:** Pushes frame bits out the egress interface.

*Notice: Source and Destination IP addresses remain unchanged across hops (unless NAT is active). But Source and Destination MAC addresses change at EVERY single router hop!*

---

## 2. Longest Prefix Match (LPM)

If multiple routes match an incoming destination IP, **the most specific route (longest subnet mask) ALWAYS wins**, regardless of protocol or administrative distance!

### Example:
Packet Destination: `172.16.10.45`
Routing Table entries:
1. `0.0.0.0/0` via `192.168.1.1` (Default route, mask length = 0)
2. `172.16.0.0/16` via `10.1.1.1` (Mask length = 16)
3. `172.16.10.0/24` via `10.2.2.1` (Mask length = 24)
4. `172.16.10.32/27` via `10.3.3.1` (Mask length = 27)

*Analysis:*
Does `172.16.10.45` fall into `172.16.10.32/27` (range 32 to 63)? **YES!**  
Since `/27` is the longest prefix match, the router forwards to **`10.3.3.1`**, ignoring the others!

---

## 3. Administrative Distance (AD) & Metrics

When a router learns the exact same route prefix from multiple different sources, it uses **Administrative Distance (Trustworthiness)** to break the tie:

| Route Source | Administrative Distance (Cisco Standard) |
| :--- | :--- |
| **Directly Connected** | 0 |
| **Static Route** | 1 |
| **eBGP** | 20 |
| **EIGRP (Internal)** | 90 |
| **OSPF** | 110 |
| **IS-IS** | 115 |
| **RIP** | 120 |
| **iBGP** | 200 |
| **Unreachable / Unknown** | 255 |

*Metric:* Used *within* the same protocol to pick the best path (e.g. RIP uses Hop Count; OSPF uses Cost = $\frac{10^8}{\text{Bandwidth}}$; BGP uses Path Attributes).
