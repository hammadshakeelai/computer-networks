# 🔒 Module 04: TLS 1.3 & HTTPS Cryptography

> **RFC 8446 (The Transport Layer Security Protocol Version 1.3)**

---

## 1. Why We Need Both Asymmetric and Symmetric Encryption

* **Symmetric Encryption (AES-256-GCM, ChaCha20-Poly1305):** Extremely fast (hardware-accelerated via AES-NI instructions). *Problem:* How do two strangers across the internet agree on the secret key without an eavesdropper stealing it?
* **Asymmetric Encryption (RSA, Elliptic Curves / X25519):** Uses a Public Key (known to the world) and a Private Key (kept secret). *Problem:* Computationally 1,000x slower than symmetric encryption.
* **The Hybrid Solution (TLS):** Use **Asymmetric Cryptography** (Diffie-Hellman) for 1 Round-Trip to securely negotiate a temporary **Symmetric Session Key**. Then, encrypt all subsequent HTTP traffic using lightning-fast symmetric ciphers!

---

## 2. TLS 1.3 Handshake (1-RTT Full Handshake)

TLS 1.3 deprecated old, vulnerable ciphers (RSA key exchange, CBC mode, RC4, MD5, SHA-1) and cut handshake latency in half compared to TLS 1.2:

```
Client                                                   Server
  │                                                         │
  │ ─── 1. ClientHello ───────────────────────────────────► │
  │        • Supported Ciphers (e.g. TLS_AES_256_GCM_SHA384)│
  │        • Client Random Number                           │
  │        • Key Share (Client's ECDH Public Key!) ─────────┼──► (Computes Master Secret)
  │                                                         │
  │ ◄── 2. ServerHello ──────────────────────────────────── │
  │        • Selected Cipher Suite                          │
  │        • Server Random Number                           │
  │        • Key Share (Server's ECDH Public Key!)          │
  │        • {EncryptedExtensions}                          │
  │        • {Certificate} (Server's Identity)              │
  │        • {CertificateVerify} (Digital Signature)        │
  │        • {Finished} (HMAC over handshake) ──────────────┼──► (Computes Master Secret)
  │                                                         │
(Both derive identical Symmetric Keys)                     │
  │                                                         │
  │ ─── 3. [Encrypted HTTP Data: GET /index.html] ────────► │
  │ ◄── 4. [Encrypted HTTP Response: 200 OK + HTML] ─────── │
```

---

## 3. Digital Certificates & PKI (Public Key Infrastructure)

How does your browser know `google.com` is really Google, and not a hacker at Starbucks?
1. Google creates an asymmetric key pair.
2. Google sends its Public Key to a trusted **Certificate Authority (CA)** (e.g., Let's Encrypt, DigiCert).
3. The CA verifies domain ownership, bundles the domain name + Google's Public Key + expiration date into an **X.509 Certificate**, and cryptographically **signs it with the CA's private key**.
4. Your operating system/browser ships with pre-installed Root CA Public Keys.
5. Your browser verifies the digital signature mathematically!
