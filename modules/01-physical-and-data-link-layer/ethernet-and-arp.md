# ⚡ Module 01: Ethernet (802.3) & ARP Mechanics

> **"IP addresses describe where you want to go logically across the planet. MAC addresses describe who takes the next physical step on the wire."**

---

## 1. Ethernet II Frame Anatomy (RFC 894 / IEEE 802.3)

Every packet moving over Ethernet cables or modern Wi-Fi is encapsulated inside an Ethernet II frame:

```
┌──────────────┬──────────────┬───────────┬──────────────────────────┬───────────┐
│  Preamble &  │ Destination  │  Source   │        EtherType         │  Payload  │    FCS    │
│     SFD      │ MAC Address  │    MAC    │ (0x0800 IPv4, 0x0806 ARP)│ (IP Pkt)  │  (CRC32)  │
│  (8 Bytes)   │  (6 Bytes)   │ (6 Bytes) │        (2 Bytes)         │(46-1500B) │ (4 Bytes) │
└──────────────┴──────────────┴───────────┴──────────────────────────┴───────────┘
```

* **Preamble & SFD (Start Frame Delimiter):** Alternating 1s and 0s (`10101010...10101011`) to synchronize receiver clock.
* **MAC Address (48 bits / 6 bytes):** 
  - First 24 bits: **OUI** (Organizationally Unique Identifier, e.g. Cisco, Apple, Intel).
  - Last 24 bits: Unique vendor NIC serial number.
  - Broadcast MAC: `FF:FF:FF:FF:FF:FF`.
* **EtherType:** Identifies the Layer 3 protocol contained inside:
  - `0x0800`: IPv4
  - `0x0806`: ARP (Address Resolution Protocol)
  - `0x86DD`: IPv6
  - `0x8100`: 802.1Q VLAN Tagged frame
* **MTU (Maximum Transmission Unit):** Standard Ethernet MTU is **1500 bytes** of payload (excluding headers).
* **FCS (Frame Check Sequence):** 32-bit CRC (Cyclic Redundancy Check) to detect bit corruption on the wire. If invalid, the frame is silently dropped!

---

## 2. Address Resolution Protocol (ARP) — RFC 826

When Host A (`192.168.1.10`) wants to talk to Host B (`192.168.1.20`) on the same subnet, Host A knows the destination IP, but the network card cannot put an IP address on an Ethernet wire — it **must** have Host B's physical MAC address.

### The ARP Resolution Dance:
1. **Host A checks its ARP Cache:** (`arp -a` or `ip neigh`).
2. **If missing, Host A sends an ARP Request:**
   - Layer 2 Destination: `FF:FF:FF:FF:FF:FF` (Broadcast to every device on switch).
   - Question: *"Who has IP 192.168.1.20? Tell 192.168.1.10 at MAC AA:AA:AA:AA:AA:AA."*
3. **Switch Floods the Request:** All devices on the VLAN receive it.
4. **Host B recognizes its own IP:** Host B updates its ARP table with Host A's MAC.
5. **Host B sends an ARP Reply:**
   - Layer 2 Destination: `AA:AA:AA:AA:AA:AA` (**Unicast** directly back to Host A).
   - Answer: *"192.168.1.20 is at MAC BB:BB:BB:BB:BB:BB."*
6. **Host A updates its ARP Cache** and sends the buffered IP packet.

### ARP Spoofing / Poisoning (Security Vector):
* ARP is **stateless and unauthenticated**.
* An attacker (Host C) can send unsolicited "Gratuitous ARP" replies claiming: *"192.168.1.1 (Default Gateway) is at Attacker MAC CC:CC:CC:CC:CC:CC"*.
* Host A now sends all outbound internet traffic to the attacker (Man-in-the-Middle).
* **Mitigation:** Dynamic ARP Inspection (DAI) on managed switches paired with DHCP Snooping.
