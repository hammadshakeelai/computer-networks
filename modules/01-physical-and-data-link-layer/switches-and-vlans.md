# 🔀 Module 01: Layer 2 Switches, CAM Tables & VLANs (802.1Q)

---

## 1. How a Network Switch Works (The 4 Rules)

Unlike old Layer 1 Hubs that mindlessly repeat incoming electrical signals to every port, an Ethernet Switch operates at **Layer 2**. It maintains a **CAM (Content Addressable Memory) Table** mapping MAC addresses to physical switch ports.

```
+--------------------+----------------+---------+
|    MAC Address     |  Switch Port   |  VLAN   |
+--------------------+----------------+---------+
| 00:1A:2B:3C:4D:01  | FastEthernet0/1|   10    |
| 00:1A:2B:3C:4D:02  | FastEthernet0/2|   10    |
| 00:1A:2B:3C:4D:03  | GigabitEthernet0/1 | 20  |
+--------------------+----------------+---------+
```

### The 4 Switch Actions on every incoming frame:
1. **LEARN (Source MAC):** Look at the **Source MAC**. If not in the CAM table, add it with the ingress port and reset the aging timer (default 300 seconds).
2. **FORWARD (Known Unicast):** Look at the **Destination MAC**. If it is in the CAM table and on a different port, forward it out **only** that specific port.
3. **FILTER (Same Port):** If the Destination MAC is on the exact same port the frame arrived on, drop it (already delivered on shared media).
4. **FLOOD (Unknown Unicast / Broadcast):** If Destination MAC is `FF:FF:FF:FF:FF:FF` OR an unknown unicast address not in the CAM table, flood the frame out **every active port in that VLAN except the ingress port**.

---

## 2. VLANs (Virtual Local Area Networks) & 802.1Q Trunking

A **VLAN** breaks a single physical switch into multiple isolated logical broadcast domains. Host on VLAN 10 **cannot** communicate with VLAN 20 without a Layer 3 Router!

### Port Types:
* **Access Port:** Connects to end-user devices (PCs, printers, servers). Carries untagged standard Ethernet frames. Belongs to exactly 1 VLAN.
* **Trunk Port:** Connects switches together or to a router. Carries traffic for **multiple VLANs** simultaneously by inserting an **IEEE 802.1Q tag** into the Ethernet header!

### The 802.1Q Header (4 Extra Bytes):
```
[ Dest MAC ][ Src MAC ][ 802.1Q Tag (4 Bytes) ][ EtherType ][ Payload ][ FCS ]
                               │
              ┌────────────────┴───────────────┐
              │ TPID (0x8100) │ Priority │ DEI │ VLAN ID (12 bits) │
              │   (16 bits)   │ (3 bits) │(1b) │   (0 to 4095)     │
              └───────────────┴──────────┴─────┴───────────────────┘
```
* **VLAN ID:** 12 bits = $2^{12} = 4096$ possible VLANs (VLAN 1 = default, 1002–1005 = legacy Token Ring).
* **Native VLAN:** Untagged frames crossing a trunk port are implicitly mapped to the Native VLAN (default VLAN 1). *Security best practice: Change Native VLAN to an unused ID (e.g. VLAN 999) to prevent VLAN hopping attacks.*
