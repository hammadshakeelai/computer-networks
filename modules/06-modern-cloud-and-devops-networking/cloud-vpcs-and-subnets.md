# ☁️ Module 06: Cloud Networking: VPCs, Subnets & Gateways

---

## 1. The Virtual Private Cloud (VPC) Topology

In modern cloud computing (AWS, GCP, Azure), you do not buy physical switches. You provision an **SDN (Software-Defined Network) overlay** called a VPC.

```
                              THE INTERNET
                                   ▲
                                   │
                         [ Internet Gateway (IGW) ]
                                   │
               ┌───────────────────┴───────────────────┐
               │                                       │
     ┌─────────▼─────────┐                   ┌─────────▼─────────┐
     │   PUBLIC SUBNET   │                   │   PRIVATE SUBNET  │
     │   10.0.1.0/24     │                   │   10.0.2.0/24     │
     │                   │                   │                   │
     │ [NAT Gateway] ◄───┼── (Outbound Web) ─┼── [Database / App]│
     │ [Public Nginx]    │                   │                   │
     └───────────────────┘                   └───────────────────┘
```

### Components:
* **CIDR Block:** The private IP range of the entire cloud network (e.g. `10.0.0.0/16` = 65,536 IPs).
* **Public Subnet:** Associated with a Route Table containing a route to the **Internet Gateway (`0.0.0.0/0 -> igw-xxx`)**. Resources get public IPs.
* **Private Subnet:** Has NO route to the IGW. Isolated from direct internet ingress.
* **NAT Gateway:** Sits in the Public Subnet. Allows instances in the Private Subnet (like database servers pulling security patches) to reach out to the internet, but **blocks inbound internet connections**.
* **Security Groups vs. Network ACLs (NACLs):**
  - **Security Group:** **Stateful** firewall operating at the virtual NIC (instance) level. (If inbound allowed, outbound reply automatically allowed).
  - **Network ACL (NACL):** **Stateless** subnet-level packet filter with ordered rule numbers (100, 200...). Both inbound AND ephemeral outbound ports must be explicitly permitted!
