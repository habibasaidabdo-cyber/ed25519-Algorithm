# ed25519 CIPHER — Ed25519 Cryptography Lab

Ed25519 digital signature lab from scratch in Python with an interactive MITM simulator.

## Table of Contents
- [Alice, Hacker & Bob Interaction Flow](#alice-hacker--bob-interaction-flow)
  - [Phase 1 & 2: Setup and Signing](#phase-1--2-setup-and-signing)
  - [Phase 3: Delivery & MITM Attack Simulation](#phase-3-delivery--mitm-attack-simulation)
  - [Phase 4: Verification](#phase-4-verification)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Sources](#sources)

---

## Alice, Hacker & Bob Interaction Flow

### Phase 1 & 2: Setup and Signing
![Phase 1 and 2: Setup and Signing](assets/phase1and2.gif)

### Phase 3: Delivery & MITM Attack Simulation
![Phase 3: Delivery and MITM Attack Simulation](assets/phase3.gif)

### Phase 4: Verification
![Phase 4: Verification](assets/phase4.gif)

---

## Project Structure
```text
ed25519-CIPHER/
├── README.md
├── assets/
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

| File | Purpose |
| :--- | :--- |
| `gui.py` | Tkinter MITM simulator interface |
| `parameters.py` | Defines Twisted Edwards curve constants ($p = 2^{255}-19$, $a = -1$, $d$, $G$, $L$) |
| `add_points.py` | Twisted Edwards point addition with curve assertion |
| `apply_double_and_add_method.py` | Double-and-add scalar multiplication |
| `encoding_hashing.py` | UTF-8 to integer encoding and SHA-256 hashing |
| `signeture.py` | Ed25519 signature generation $(R, s)$ |
| `verification.py` | Ed25519 signature verification ($s \cdot G == R + h \cdot A$) |

---

## Getting Started

```bash
python gui.py
```

---

## Sources

### Protocols & Standards
- **RFC 8032** — [Edwards-Curve Digital Signature Algorithm (EdDSA)](https://datatracker.ietf.org/doc/html/rfc8032)

### Research Papers
- **Bernstein et al.** — [High-Speed High-Security Signatures (Ed25519)](https://troll.iis.sinica.edu.tw/by-publ/recent/ed25519.pdf)
