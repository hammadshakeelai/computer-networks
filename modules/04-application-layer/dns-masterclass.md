# 🔍 Module 04: Domain Name System (DNS) Masterclass

> **RFC 1034 / RFC 1035 / RFC 8484 (DNS over HTTPS)**

---

## 1. The Distributed Hierarchical Tree

DNS is the world's largest, most resilient distributed database, resolving human-readable names (`antigravity.google.com`) into routable IP addresses.

```
                              Root Domain (".")
                       [ 13 Root Server Identities ]
                      (a.root-servers.net to m...)
                                   │
         ┌─────────────────────────┼─────────────────────────┐
       .com                      .org                      .edu  (TLDs)
         │                         │                         │
     google.com               wikipedia.org               mit.edu (Second-Level)
         │
    www.google.com / mail.google.com (Subdomains)
```

---

## 2. Recursive vs. Iterative Queries

```
Client (PC)       Local DNS Resolver         Root Server (".")       .com TLD Server       Google Auth Server
    │                     │                          │                       │                      │
    │ ── 1. Query? ─────► │                          │                       │                      │
    │   (Recursive)       │ ── 2. Where is google? ─►│                       │                      │
    │                     │ ◄─ 3. Ask .com TLD ──────│                       │                      │
    │                     │                                                  │                      │
    │                     │ ── 4. Where is google? ─────────────────────────►│                      │
    │                     │ ◄─ 5. Ask ns1.google.com ────────────────────────│                      │
    │                     │                                                                         │
    │                     │ ── 6. What is IP of www.google.com? ───────────────────────────────────►│
    │                     │ ◄─ 7. IP is 142.250.202.46 (TTL=300) ───────────────────────────────────│
    │                     │
    │ ◄── 8. Answer ───── │
    │   142.250.202.46    │
```

* **Recursive Query (Client $\leftrightarrow$ Resolver):** Client demands a final answer or failure: *"Give me the IP, do the legwork for me."*
* **Iterative Query (Resolver $\leftrightarrow$ Authority):** Server replies with referrals: *"I don't know the IP, but ask this next authority."*

---

## 3. Core DNS Record Types

| Record | Type | Purpose | Example |
| :--- | :--- | :--- | :--- |
| **A** | IPv4 Address | Maps hostname to 32-bit IPv4 | `example.com. IN A 93.184.216.34` |
| **AAAA** | IPv6 Address | Maps hostname to 128-bit IPv6 | `example.com. IN AAAA 2606:2800:220:1::` |
| **CNAME** | Canonical Name | Alias pointing to another domain | `www.example.com. IN CNAME example.com.` |
| **MX** | Mail Exchanger | Specifies mail servers + priority | `IN MX 10 mail.example.com.` |
| **TXT** | Text Attributes | Domain ownership, SPF, DKIM, DMARC | `v=spf1 include:_spf.google.com ~all` |
| **NS** | Name Server | Delegates authority for a zone | `example.com. IN NS ns1.example.com.` |
| **PTR** | Pointer | Reverse DNS (IP to hostname) | `34.216.184.93.in-addr.arpa. IN PTR ...` |
| **SOA** | Start of Authority | Zone serial, refresh, retry, expire | Primary master zone metadata |

---

## 4. Modern Privacy: DoT vs. DoH

* **Legacy DNS:** Unencrypted UDP Port 53. Anyone on Wi-Fi or ISP can inspect and log every website you visit.
* **DNS over TLS (DoT — RFC 7858):** Wraps DNS queries in TLS encryption over **TCP Port 853**.
* **DNS over HTTPS (DoH — RFC 8484):** Wraps DNS queries inside standard HTTP/2 or HTTP/3 HTTPS POST requests over **TCP/UDP Port 443**, making DNS indistinguishable from normal web browsing traffic.
