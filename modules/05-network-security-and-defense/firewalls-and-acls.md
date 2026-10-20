# 🛡️ Module 05: Firewalls, Connection Tracking & ACLs

---

## 1. Firewall Generations

* **1st Gen (Stateless Packet Filter):** Inspects each packet in total isolation. Checks: `Source IP`, `Dest IP`, `Source Port`, `Dest Port`, `Protocol`.  
  *Vulnerability:* If you allow incoming packets on port 80, an attacker can send packets with Source Port 80, bypassing the rule because the firewall doesn't remember if an internal user actually requested anything!
* **2nd Gen (Stateful Inspection / Conntrack):** Maintains a dynamic **Connection Tracking Table (`conntrack`)**.
  - Tracks states: `NEW`, `ESTABLISHED`, `RELATED`, `INVALID`.
  - When an internal user initiates an outbound connection to Google (`SYN`), the firewall records the session. When Google replies (`SYN/ACK`), the firewall automatically permits it because it is `ESTABLISHED`!
* **3rd Gen (Next-Gen Application Firewall / NGFW):** Reassembles full application layer streams to inspect actual HTTP/TLS payloads, detect malware, block SQL injections, and classify Layer 7 protocols (e.g. blocking BitTorrent even if it runs on port 443).

---

## 2. Linux Kernel Firewalls (`nftables` / `iptables`)

The Linux kernel processes all network packets using the **Netfilter** framework across 5 core hooks:
1. `PREROUTING`: Before routing decision (DNAT / Port forwarding happens here).
2. `INPUT`: Packets destined for the local machine itself.
3. `FORWARD`: Packets being routed through this box to another network.
4. `OUTPUT`: Packets created locally by processes on this box.
5. `POSTROUTING`: After routing decision, right before wire egress (SNAT / Masquerade happens here).

### Canonical Stateful Firewall Ruleset (`nftables`):
```bash
# Flush old rules
nft flush ruleset

# Create base IPv4/IPv6 table
nft add table inet filter

# Create input chain: drop by default
nft add chain inet filter input { type filter hook input priority 0 \; policy drop \; }

# 1. Accept localhost loopback traffic
nft add rule inet filter input iif "lo" accept

# 2. Accept established & related connections (The Stateful Core!)
nft add rule inet filter input ct state { established, related } accept

# 3. Drop invalid packets
nft add rule inet filter input ct state invalid drop

# 4. Accept ICMP ping (rate limited)
nft add rule inet filter input ip protocol icmp icmp type echo-request limit rate 5/second accept

# 5. Allow incoming SSH (port 22)
nft add rule inet filter input tcp dport 22 ct state new accept
```
