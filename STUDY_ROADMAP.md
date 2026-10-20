# 📅 Computer Networks Study Roadmaps

Choose your track based on your available timeline and academic or professional goals:

---

## 🏃 Track A: 4-Week "Fast-Track" Bootcamp
*Ideal for: Technical interview prep, rapid refresher, or exam crunch.*
*Commitment: ~10 hours / week.*

### Week 1: Foundations, Layer 2 & Switching
* **Days 1–2:** OSI vs TCP/IP Models, Encapsulation/Decapsulation, PDU, Bandwidth-Delay Product.
* **Days 3–4:** Ethernet (802.3), MAC addresses, ARP resolution & poisoning.
* **Days 5–7:** Switching mechanics (CAM table), VLANs (802.1Q), Trunking, STP/RSTP loops.
* **AI Drill:** Run [`prompts/01-socratic-interactive-tutor.md`](prompts/01-socratic-interactive-tutor.md) on Layer 2 edge cases.

### Week 2: IP Addressing, Subnetting & Basic Routing
* **Days 8–10:** IPv4 header fields, Subnetting, VLSM & CIDR drills.
* **Days 11–12:** IPv6 architecture, SLAAC vs DHCPv6.
* **Days 13–14:** Static routing, Default routes, ICMP (Ping/Traceroute mechanics).
* **AI Drill:** Run [`prompts/02-subnetting-drill-coach.md`](prompts/02-subnetting-drill-coach.md) until you can calculate `/27`, `/28`, `/29` subnets in < 15 seconds.

### Week 3: Transport Layer & TCP Mechanics
* **Days 15–17:** UDP vs TCP, TCP 3-Way Handshake, Sequence/Ack numbers, 4-Way Teardown.
* **Days 18–19:** Flow Control (Sliding Window) vs Congestion Control (Slow Start, CUBIC, BBR).
* **Days 20–21:** Sockets, Ports, TIME_WAIT state, SYN floods & defenses.
* **Hands-on:** Build Python TCP/UDP clients in [`code/python/`](code/python/). Inspect handshake in Wireshark.

### Week 4: Application Layer, Security & End-to-End Tracing
* **Days 22–24:** DNS hierarchy, recursive resolution, HTTP/1.1 vs HTTP/2 vs HTTP/3.
* **Days 25–26:** TLS 1.3 cryptographic handshake, Firewalls & NAT/PAT.
* **Days 27–28:** End-to-end packet flow tracing with [`prompts/03-packet-flow-tracer.md`](prompts/03-packet-flow-tracer.md) and [`prompts/06-interview-drill-simulator.md`](prompts/06-interview-drill-simulator.md).

---

## 🎓 Track B: 8-Week University & CCNA Track
*Ideal for: Computer Science undergraduate students, CCNA 200-301 candidates, or junior systems engineers.*
*Commitment: ~6–8 hours / week.*

* **Week 1:** Digital transmission, Physical media, Framing, OSI 7-Layer & TCP/IP.
* **Week 2:** Ethernet, MAC, ARP, Switching mechanics, CAM table flooding.
* **Week 3:** VLANs, Trunking (802.1Q), Inter-VLAN Routing (Router-on-a-Stick), STP (802.1D/w), LACP (802.3ad).
* **Week 4:** IPv4 deep-dive, Subnetting, VLSM masterclass, Supernetting, IPv6.
* **Week 5:** Routing protocols: Distance Vector (RIP) vs Link State (OSPF Area 0, LSAs, Dijkstra SPF), NAT/PAT.
* **Week 6:** Transport Layer: UDP, TCP internal state machines, Sliding Window, Congestion avoidance algorithms.
* **Week 7:** Application protocols: DNS, DHCP (DORA), HTTP/1.1 -> HTTP/3, TLS 1.3, SSH.
* **Week 8:** Packet Tracer labs (VLANs, OSPF, NAT, ACLs) + Wireshark challenge captures.

---

## 🚀 Track C: 12-Week Cloud, DevOps & Systems Engineering Track
*Ideal for: Senior engineering preparation, Site Reliability Engineers (SRE), Cloud Architects, and Core Systems engineers.*

* **Weeks 1–6:** Complete Track B (Underlying networking foundations).
* **Week 7:** Advanced Routing: BGP (Autonomous Systems, eBGP vs iBGP, Path Vectors, Peering).
* **Week 8:** Network Security: Stateful firewalls (`nftables`), IPsec & WireGuard tunneling, Zero Trust.
* **Week 9:** Cloud Networking: AWS/GCP VPCs, Subnets, Route Tables, Internet Gateways, NAT Gateways, VPC Peering.
* **Week 10:** SDN & Overlay Networks: OpenFlow, Control vs Data Plane, VXLAN, GRE, GENEVE encapsulation.
* **Week 11:** Container & Kubernetes Networking: CNI plugins (Flannel vs Calico), ClusterIP, NodePort, Ingress, kube-proxy, Service Mesh (Envoy).
* **Week 12:** Linux Kernel Networking: `iproute2`, socket syscalls, `epoll`, eBPF networking, High-performance tuning (BDP, buffer sizing).
