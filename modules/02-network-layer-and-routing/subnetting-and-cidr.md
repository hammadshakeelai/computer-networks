# 📐 Module 02: IPv4 Subnetting, VLSM & CIDR Masterclass

> **"Subnetting is not math; it is binary boundary alignment."**

---

## 1. The Structure of an IPv4 Address

An IPv4 address is **32 bits** divided into **4 octets** of 8 bits each:
$$\text{IP Address} = \underbrace{\text{Network Portion}}_{\text{Identifies the Subnet}} + \underbrace{\text{Host Portion}}_{\text{Identifies specific machine}}$$

### The 8-Bit Decimal Table (Memorize this!):
```
Bit Position:  128    64    32    16     8     4     2     1
Power of 2:    2^7   2^6   2^5   2^4   2^3   2^2   2^1   2^0
Accumulative:  128   192   224   240   248   252   254   255
```

---

## 2. The Universal CIDR Cheat Sheet

| CIDR Prefix | Subnet Mask | Total IPs ($2^H$) | Usable Hosts ($2^H - 2$) | Block Size (Magic Number) |
| :--- | :--- | :--- | :--- | :--- |
| **/24** | 255.255.255.0 | 256 | 254 | 1 |
| **/25** | 255.255.255.128 | 128 | 126 | 128 |
| **/26** | 255.255.255.192 | 64 | 62 | 64 |
| **/27** | 255.255.255.224 | 32 | 30 | 32 |
| **/28** | 255.255.255.240 | 16 | 14 | 16 |
| **/29** | 255.255.255.248 | 8 | 6 | 8 |
| **/30** | 255.255.255.252 | 4 | 2 (Point-to-Point links) | 4 |
| **/31** | 255.255.255.254 | 2 | 2 (RFC 3021 Router Links) | 2 |
| **/32** | 255.255.255.255 | 1 | 1 (Single Host / Loopback) | 1 |

*Note: Why subtract 2 for usable hosts? The first address is the **Network ID**, and the last address is the **Broadcast Address**.*

---

## 3. The 3-Step "Magic Number" Method

Given an IP and Subnet mask (e.g. `192.168.10.137 /27`):

### Step 1: Identify the "Interesting Octet"
Look at the prefix `/27`:
* Octet 1 = 8 bits
* Octet 2 = 16 bits
* Octet 3 = 24 bits
* Octet 4 = 32 bits  
Since 27 is between 25 and 32, the **4th octet** is the "interesting octet".
Borrow bits: $27 - 24 = 3$ bits borrowed in 4th octet.  
Subnet mask in 4th octet: $128 + 64 + 32 = \mathbf{224}$. Full mask: `255.255.255.224`.

### Step 2: Calculate the "Magic Number" (Block Size)
$$\text{Magic Number} = 256 - \text{Interesting Octet Mask Value}$$
$$\text{Magic Number} = 256 - 224 = \mathbf{32}$$

### Step 3: Find the Subnet Boundaries (Multiples of Magic Number)
Count in multiples of 32 in the 4th octet:
$$0, 32, 64, 96, 128, 160, 192, 224$$
Our host IP is `137`. 137 falls between **128** and **160**!
* **Network ID:** `192.168.10.128`
* **First Usable Host:** `192.168.10.129`
* **Last Usable Host:** `192.168.10.158`
* **Broadcast Address:** `192.168.10.159` (one less than the next block 160)
* **Next Network:** `192.168.10.160`

*You just calculated an entire subnet in 10 seconds!*

---

## 4. VLSM (Variable Length Subnet Masking)

In classical fixed subnetting, you assign the same `/26` to everyone, wasting hundreds of IPs on 2-host links.  
**VLSM Rule:** Always sort requirements from **LARGEST host requirement to SMALLEST host requirement**, and allocate sequentially!

### Example Scenario:
Given `10.0.0.0/24`. Allocate for:
1. Department A: 100 hosts
2. Department B: 50 hosts
3. WAN Link: 2 hosts

### Solution:
* **Dept A (100 hosts):** Needs block of 128 ($2^7$). Mask = `/25` (`255.255.255.128`).
  - Allocated: `10.0.0.0/25` (Range: `10.0.0.0` – `10.0.0.127`).
* **Dept B (50 hosts):** Needs block of 64 ($2^6$). Mask = `/26` (`255.255.255.192`).
  - Allocated: `10.0.0.128/26` (Range: `10.0.0.128` – `10.0.0.191`).
* **WAN Link (2 hosts):** Needs block of 4 ($2^2$). Mask = `/30` (`255.255.255.252`).
  - Allocated: `10.0.0.192/30` (Range: `10.0.0.192` – `10.0.0.195`).
* Remaining unused address space: `10.0.0.196` to `10.0.0.255` preserved!
