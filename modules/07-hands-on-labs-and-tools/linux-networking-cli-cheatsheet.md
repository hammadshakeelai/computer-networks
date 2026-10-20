# 🐧 Module 07: Linux Networking CLI Master Cheatsheet

> **Modern Linux Systems Administration & Troubleshooting (`iproute2`, `ss`, `tcpdump`, `nftables`)**

---

## 1. Network Interface & IP Management (`iproute2`)

```bash
# View all network interfaces with MAC addresses & state
ip link show

# View IP addresses assigned to interfaces
ip -c -br addr show

# Assign static IP and subnet to eth0
sudo ip addr add 192.168.1.50/24 dev eth0

# Bring interface UP or DOWN
sudo ip link set dev eth0 up
sudo ip link set dev eth0 down

# Inspect local ARP / Neighbor cache
ip neigh show
```

---

## 2. Routing Table & Next-Hop Inspection

```bash
# Show IPv4 routing table
ip -c route show

# Identify which route will be selected for a specific destination IP!
ip route get 8.8.8.8
# Output shows: 8.8.8.8 via 192.168.1.1 dev eth0 src 192.168.1.50 uid 1000

# Add a static route to a remote subnet
sudo ip route add 10.50.0.0/16 via 192.168.1.254 dev eth0

# Change the default gateway
sudo ip route replace default via 192.168.1.1 dev eth0
```

---

## 3. Active Sockets & Port Listening (`ss`)

*(Note: `netstat` is deprecated. Use `ss` — it queries kernel socket tables directly and is 100x faster).*

```bash
# Display all listening TCP & UDP sockets with Process Name and PID
sudo ss -tulpn

# Show all established TCP connections with timers
ss -tan state established

# Filter connections to a specific remote port (e.g. HTTPS)
ss -tan dst :443

# Show socket buffer memory (Send-Q and Recv-Q in bytes)
ss -tmp
```

---

## 4. Live Packet Capture (`tcpdump`)

```bash
# Capture packets on interface eth0 with numeric IPs and ports (no slow DNS lookups)
sudo tcpdump -nn -i eth0

# Capture only HTTP traffic on port 80 or 8080
sudo tcpdump -nn -i eth0 'tcp port 80 or tcp port 8080'

# Capture and print full packet contents in ASCII and HEX
sudo tcpdump -nn -i eth0 -vv -X 'tcp port 443'

# Filter strictly for TCP SYN packets (detecting connection attempts or SYN floods)
sudo tcpdump -nn -i eth0 'tcp[tcpflags] & (tcp-syn) != 0 and tcp[tcpflags] & (tcp-ack) == 0'

# Write capture to a pcap file to open in Wireshark later
sudo tcpdump -nn -i eth0 -w /tmp/capture.pcap
```

---

## 5. DNS & Latency Diagnostics

```bash
# Query DNS records with full iteration trace from root servers
dig +trace www.google.com

# Reverse DNS lookup for an IP
dig -x 142.250.202.46

# ICMP ping with custom interval (0.2s) and packet size (1400 bytes)
ping -i 0.2 -s 1400 1.1.1.1

# Trace route using TCP SYN packets on port 443 (bypassing firewall ICMP blocks!)
sudo traceroute -T -p 443 google.com
```
