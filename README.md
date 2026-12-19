<div align="center">

# 🔐 # ed25519 CIPHER — Ed25519 Cryptography Lab
### *Ed25519 Cryptography Lab & Interactive Digital Signature Simulator*

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Cryptography](https://img.shields.io/badge/Curve-Twisted%20Edwards%20(Ed25519)-61AFEF?style=for-the-badge&logo=lock&logoColor=white)
![GUI](https://img.shields.io/badge/Interface-Tkinter%20Simulator-98C379?style=for-the-badge)
![Status](https://img.shields.io/badge/Implementation-Pure%20Python%20From%20Scratch-E5C07B?style=for-the-badge)

A from-scratch implementation and visual network simulator of the **Ed25519 Digital Signature Algorithm** built on Twisted Edwards elliptic curves. Watch **Alice** sign messages, intercept and tamper with packets as a **Man-in-the-Middle (Hacker)**, and verify mathematical integrity as **Bob**.

</div>

---
## Table of Contents
- [Alice, Hacker & Bob Interaction Flow](#alice-hacker--bob-interaction-flow)
  - [Phase 1 & 2: Setup and Signing](#phase-1--2-setup-and-signing)
  - [Phase 3: Delivery & MITM Attack Simulation](#phase-3-delivery--mitm-attack-simulation)
  - [Phase 4: Verification](#phase-4-verification)
- [Ed25519 Cryptography Pipeline](#ed25519-cryptography-pipeline)
- [🧮 Mathematical Foundation](#-mathematical-foundation)
  - [Unified Point Addition Formula (`add_points.py`)](#unified-point-addition-formula-add_pointspy)
  - [Why Verification Works](#why-verification-works)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [📚 References, Papers & Protocols](#-references-papers--protocols)

---

## Alice, Hacker & Bob Interaction Flow

### Phase 1 & 2: Setup and Signing
![Phase 1 and 2: Setup and Signing](assets/phase1and2.gif)

### Phase 3: Delivery & MITM Attack Simulation
![Phase 3: Delivery and MITM Attack Simulation](assets/phase3.gif)

### Phase 4: Verification
![Phase 4: Verification](assets/phase4.gif)

---
###  Ed25519 Cryptography Pipeline
This flowchart maps the exact execution pipeline across your Python modules—from curve parameters down to point addition and verification.

```mermaid
flowchart LR
    subgraph Params ["1. Curve Parameters (parameters.py)"]
        P1["Prime Field p = 2²⁵⁵ - 19"]
        P2["Twisted Edwards: ax² + y² = 1 + dx²y²"]
        P3["Base Point G & Group Order L"]
    end

    subgraph Core ["2. Elliptic Curve Math"]
        ADD["Point Addition<br/>(add_points.py)"]
        MUL["Double-and-Add<br/>Scalar Multiplication<br/>(apply_double_and_add_method.py)"]
        HASH["UTF-8 Int Encoding<br/>& SHA-256 Hashing<br/>(encoding_hashing.py)"]
    end

    subgraph Sign ["3. Signing (signeture.py)"]
        S1["r = H(m) mod L"]
        S2["R = r · G"]
        S3["h = H(Rₓ + Aₓ + m) mod L"]
        S4["s = (r + h · sk) mod L"]
    end

    subgraph Verify ["4. Verification (verification.py)"]
        V1["P₁ = s · G"]
        V2["P₂ = R + (h · A)"]
        V3{"P₁ == P₂ ?"}
    end

    Params --> Core
    HASH --> S1 --> S2 --> S3 --> S4
    MUL --> S2
    S4 -->|"Packet: (m, R, s)"| V1
    S4 -->|"Packet: (m, R, s)"| V2
    MUL --> V1
    ADD --> V2
    V1 --> V3
    V2 --> V3
    V3 -->|Yes| OK["✔ VALID"]
    V3 -->|No| FAIL["✖ INVALID"]
```
---
## 🧮 Mathematical Foundation

The lab operates over the **Twisted Edwards Curve** equivalent to Curve25519:

$$-x^2 + y^2 \equiv 1 + d x^2 y^2 \pmod{p}$$

Where:
- **Prime field:** $p = 2^{255} - 19$
- **Curve constants:** $a = -1$, $d = -\frac{121665}{121666} \bmod p$
- **Subgroup order:** $L = 2^{252} + 27742317777372353535851937790883648493$

### Unified Point Addition Formula (`add_points.py`)
Given $P = (x_1, y_1)$ and $Q = (x_2, y_2)$:

$$x_3 = \frac{x_1 y_2 + y_1 x_2}{1 + d x_1 x_2 y_1 y_2} \pmod{p}, \qquad y_3 = \frac{y_1 y_2 - a x_1 x_2}{1 - d x_1 x_2 y_1 y_2} \pmod{p}$$

### Why Verification Works
Because $s \equiv r + h \cdot sk \pmod{L}$, multiplying both sides by the base point $G$ yields:

$$s \cdot G = (r + h \cdot sk) \cdot G = r \cdot G + h \cdot (sk \cdot G) = R + h \cdot A$$

---
## Project Structure
```text
ed25519-CIPHER/
├── README.md
├── assets/
    ├── laptop.jpg
    ├── phase1and2.gif                   # Phase 1 & 2: Setup and Signing diagram
    ├── phase3.gif                       # Phase 3: Delivery & MITM simulation diagram
    └── phase4.gif                       # Phase 4: Verification diagram
├── ed25519_Algorithm
    ├── add_points.py                        # Twisted Edwards point addition
    ├── apply_double_and_add_method.py       # Double-and-add scalar multiplication
    ├── encoding_hashing.py                  # UTF-8 encoding and SHA-256 hashing
    ├── gui.py                               # Tkinter MITM simulator interface
    ├── parameters.py                        # Curve constants (p, a, d, G, L)
    ├── signeture.py                         # Ed25519 signature generation (R, s)
    └── verification.py                      # Ed25519 signature verification
```

---

## Getting Started

```bash
python gui.py
```

---

## 📚 References, Papers & Protocols

- **Original Ed25519 Paper:** Bernstein, D. J., Duif, N., Lange, T., Schwabe, P., & Yang, B.-Y. (2012). *High-speed high-security signatures.* Journal of Cryptographic Engineering. [PDF](https://ed25519.cr.yp.to/ed25519-20110926.pdf)
- **IETF Standard Protocol:** Josefsson, S., & Liusvaara, I. (2017). *RFC 8032: Edwards-Curve Digital Signature Algorithm (EdDSA).* [IETF RFC 8032](https://datatracker.ietf.org/doc/html/rfc8032)
- **Curve25519 Paper:** Bernstein, D. J. (2006). *Curve25519: new Diffie-Hellman speed records.* [cr.yp.to](https://cr.yp.to/ecdh.html)
- **Twisted Edwards Curves:** Bernstein, D. J., Birkner, P., Joye, M., Lange, T., & Peters, C. (2008). *Twisted Edwards Curves.* AFRICACRYPT 2008. [ePrint 2008/013](https://eprint.iacr.org/2008/013)
