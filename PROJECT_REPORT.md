# Project Report

## Design & Analysis of SRAM Cell using Transmission Gates

---

**Project Type:** Mini Project (VLSI / CMOS Memory Design)  
**Degree:** Bachelor of Technology (Electronics and Communication Engineering)  
**Institution:** Graphic Era (Deemed to be University), Dehradun, Uttarakhand  
**Academic Session:** 2026–2027 (as stated in submitted report)  
**Date:** November 2026 (as stated in submitted report)

**Submitted by:**  
- Madan Singh — University Roll No. 202610101  
- Priyanshu Bahuguna — University Roll No. 202610102  

**Mentor:**  
Prof. (Dr.) Abhay Sharma  
Head, Department of Electronics and Communication Engineering

**Documentation note:** This Markdown report is a cleaned, GitHub-ready version prepared from the submitted project materials. Unverified claims are explicitly marked. See [testing/TEST_RESULTS.md](testing/TEST_RESULTS.md).

---

## Certificate (Template)

This is to certify that the project work entitled **“Design & Analysis of SRAM Cell using Transmission Gates”** submitted by **Madan Singh (202610101)** and **Priyanshu Bahuguna (202610102)** in partial fulfillment of the requirements for the award of Bachelor of Technology in Electronics and Communication Engineering, Graphic Era (Deemed to be University), Dehradun, is a record of bona fide work carried out under my supervision.

**Mentor:** ___________________________  
Prof. (Dr.) Abhay Sharma  
Head, Department of Electronics and Communication Engineering  
Graphic Era (Deemed to be University), Dehradun

**Date:** ____________  &nbsp;&nbsp; **Place:** Dehradun

---

## Declaration

We, Madan Singh (202610101) and Priyanshu Bahuguna (202610102), declare that the work presented in this project report entitled **“Design & Analysis of SRAM Cell using Transmission Gates”** is an original record of work carried out under the mentorship of Prof. (Dr.) Abhay Sharma, Department of Electronics and Communication Engineering, Graphic Era (Deemed to be University), Dehradun. This work has not been submitted elsewhere for the award of any degree or diploma.

**Madan Singh** (202610101) — ____________________  
**Priyanshu Bahuguna** (202610102) — ____________________  
**Date:** ____________

---

## Acknowledgement

We express our sincere gratitude to **Prof. (Dr.) Abhay Sharma**, Head, Department of Electronics and Communication Engineering, Graphic Era (Deemed to be University), for guidance and support during this project. We also thank the Department of ECE and Graphic Era (Deemed to be University) for providing the academic environment and resources required for this work. *(Add any lab/TA/tool-access acknowledgements as applicable.)*

---

## Abstract

Static Random-Access Memory (SRAM) is a core on-chip storage element in caches and register files, where stability, speed, and power are critical. The conventional 6-transistor (6T) SRAM cell uses two cross-coupled CMOS inverters and two NMOS access transistors; the NMOS-only access path suffers from threshold-voltage degradation when passing a logic ‘1’ (`VDD - Vthn`), which can weaken write behavior and reduce signal margin.

This project studies an SRAM cell in which the NMOS access devices are replaced by **CMOS transmission gates (TG)** to provide a stronger rail-to-rail access path. The design was captured and simulated in the **Cadence Virtuoso/Spectre** environment (as reported) and evaluated using DC voltage-transfer-characteristic (VTC) sweeps. The Hold Static Noise Margin (SNM) was extracted using the 45° coordinate-rotation / maximum-inscribed-square method.

From the included DC sweep export (`tgate1.csv`, 0–1.8 V, 51 points), the inverter VTC shows full rail-to-rail output (VOH = 1.800 V, VOL ≈ 0 V), a switching threshold of approximately **0.864 V** (grid-interpolated), and a recomputed **Hold SNM of 644.54 mV** (35.8% of 1.8 V). The report also claims improvements in read/write SNM and access delay for the TG cell; however, transient/read/write baseline simulation data are not included in the available project files, so those specific numeric comparisons are marked **To Be Provided / Not verified** in this package.

**Keywords:** SRAM, 6T cell, transmission gate, Cadence Virtuoso, Spectre, VTC, butterfly curve, static noise margin (SNM), CMOS.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Problem Statement](#2-problem-statement)
3. [Objectives](#3-objectives)
4. [Literature Review](#4-literature-review)
5. [Proposed Methodology](#5-proposed-methodology)
6. [System Architecture / Circuit Design](#6-system-architecture--circuit-design)
7. [Tools & Requirements](#7-tools--requirements)
8. [Implementation](#8-implementation)
9. [Working Principle](#9-working-principle)
10. [Results and Testing](#10-results-and-testing)
11. [Applications](#11-applications)
12. [Limitations](#12-limitations)
13. [Future Scope](#13-future-scope)
14. [Conclusion](#14-conclusion)
15. [References](#15-references)

---

## 1. Introduction

Static Random-Access Memory (SRAM) is widely used for on-chip caches (L1/L2/L3), register files, and embedded memories because it provides fast access without refresh. A conventional 6T SRAM cell stores one bit using two cross-coupled CMOS inverters and two NMOS access transistors. The stored complementary nodes are commonly named `Q` and `QB`, accessed through bitlines `BL` and `BLB` under control of the word line (`WL`).

As CMOS technology scales, SRAM stability becomes sensitive to device mismatch, supply noise, and read disturb. The conventional 6T access path also exhibits a voltage degradation for logic-high transfer through NMOS pass transistors. This project investigates a transmission-gate-based access structure to improve signal transfer and evaluates the cell using DC transfer characteristics and SNM extraction.

*Figure reference (submitted):* Conventional 6T SRAM schematic — see `docs/circuit/` and `resources/original-submission/`.

## 2. Problem Statement

In a conventional 6T SRAM cell, a single NMOS access transistor passes a degraded logic ‘1’ (approximately `VDD - Vthn`), which reduces the effective high level written into/read from the storage node. At the same time, SRAM design faces a read-stability vs. write-ability trade-off controlled by transistor sizing (cell ratio and pull-up ratio).

**Problem addressed:** Design and analyze a TG-access SRAM cell in Cadence and evaluate whether the transmission-gate access improves rail-to-rail transfer and static stability (as measured by Hold SNM), while documenting the trade-offs and evidence limits.

## 3. Objectives

1. Design a transistor-level SRAM cell schematic in Cadence Virtuoso (reported: TG-8T / TG-access cell).
2. Understand bistable storage behavior of cross-coupled CMOS inverters.
3. Analyze the role of access devices, `WL`, `WL_bar`, `BL`, and `BLB` in hold/read/write operations.
4. Obtain DC VTCs using Spectre DC sweep.
5. Construct butterfly curves and compute Hold SNM using 45° coordinate rotation.
6. Study sizing concepts (cell ratio, pull-up ratio) and read/write stability trade-offs.
7. Document a reproducible analysis workflow (CSV + SNM script included in this repo).

## 4. Literature Review

| Ref | Contribution | Relevance to this project |
|---|---|---|
| Seevinck et al. (1987) [2] | SNM definition and graphical butterfly-curve method | Basis for Hold SNM extraction |
| Weste & Harris (2011) [3] | CMOS VLSI design principles, SRAM sizing | Cell ratio / pull-up ratio concepts |
| Rabaey et al. (2003) [4] | Digital IC design, device/circuit trade-offs | SRAM operation and scaling context |
| Takeda et al. (2006) [5] | Read-SNM-free 8T SRAM concept | Motivation for alternate access/read structures |
| Birla et al. (2010) [6] | Leakage/stability in multi-transistor SRAM cells | Trade-off context (area vs stability) |
| Srinu et al. (2024) [1] | 12T SRAM with leakage/power control | Modern multi-T SRAM direction |

(Full list in [docs/references/REFERENCES.md](docs/references/REFERENCES.md).)

## 5. Proposed Methodology

1. **Literature/Concept review:** 6T SRAM modes, sizing ratios, SNM.
2. **Schematic entry:** Build SRAM latch and access structure in Cadence Virtuoso.
3. **Testbench setup:** Apply VDD and DC sweep source on storage node.
4. **DC simulation:** Spectre DC sweep (0–1.8 V, 51 points) to capture VTC.
5. **Data export:** Export nodal voltages to CSV.
6. **SNM extraction:** Plot butterfly curves and compute Hold SNM by 45° rotation / max inscribed square.
7. **Comparison (planned/reported):** compare 6T and TG-access behavior for SNM, delay, energy. *Only DC Hold SNM is verifiable from included data.*

## 6. System Architecture / Circuit Design

### 6.1 Conventional 6T SRAM (baseline)
- **Latch:** P1/N1 and P2/N2 cross-coupled inverters.
- **Access:** AX1, AX2 NMOS pass gates controlled by `WL`.
- **Bitlines:** `BL`, `BLB`.

### 6.2 TG-access SRAM (project focus)
- **Access:** CMOS transmission gate (NMOS || PMOS) per side.
- **Control:** `WL` and complementary `WL_bar` (generated via inverter).
- **Reported count:** 8T (core) / 10T including WL inverter (naming should be clarified by owner).

### 6.3 Reported transistor sizing (to be confirmed)

| Device | Reported W/L | Role |
|---|---:|---|
| N1, N2 | 1.00 µm / 180 nm | Pull-down drivers |
| P1, P2 | 0.50 µm / 180 nm | Pull-up loads |
| AX1, AX2 | 0.50 µm / 180 nm | NMOS access (6T) |
| TG PMOS | 0.50 µm / 180 nm | TG PMOS branch |

*Note:* Schematic screenshots show gpdk090/gpdk045 device labels and 120n widths; this conflicts with the report text. See [Limitations](#12-limitations).

## 7. Tools & Requirements

| Category | Item | Status |
|---|---|---|
| Schematic | Cadence Virtuoso IC 6.1.8 | Reported |
| Simulation | Cadence Spectre (ADE) | Reported |
| PDK | 180 nm CMOS (reported) | **To Be Confirmed** |
| Post-processing | MATLAB Online (reported); Python script included | Python reproduction included |
| OS/compute | Not specified | To Be Provided |
| Physical hardware | None (simulation project) | N/A |

## 8. Implementation

### 8.1 Schematic capture
The TG SRAM cell was captured in Cadence with cross-coupled inverters, transmission-gate access devices, and a WL inverter for complementary control. Screenshots are in `docs/circuit/` and `images/`.

### 8.2 DC sweep (evidence-backed)
- Node swept: `Q` (reported).
- Range: 0.000 V to 1.800 V.
- Step: 0.036 V (51 points).
- Observed: `QB`.
- Export: CSV (`tgate1.csv`, `tgate2.csv`, `tgates0.csv`).

### 8.3 SNM extraction (evidence-backed)
The butterfly curve is formed by VTC and its mirrored inverse. A 45° rotation maps the lobe diagonal to a vertical gap:
- `u = (V1 - V2) / sqrt(2)`, `v = (V1 + V2) / sqrt(2)`
- `SNM = max|v1(u) - v2(u)| / sqrt(2)`

Reproduction: `python reproduce_snm.py`.

## 9. Working Principle

- **Hold (WL=0):** access off; latch retains state via positive feedback.
- **Read (WL=1, BL/BLB precharged):** the node storing '0' discharges its bitline through driver+access; cell ratio must prevent read disturb.
- **Write (WL=1, BL/BLB forced):** bitlines overpower the latch to flip state; pull-up ratio affects writeability.
- **TG advantage (design intent):** parallel PMOS conducts strong '1', NMOS conducts strong '0', reducing threshold-loss on high transfer.

## 10. Results and Testing

### 10.1 Verified (recomputed from CSV)

| Metric | Result |
|---|---:|
| DC sweep | 0–1.8 V, 51 points, 0.036 V step |
| VOH / VOL | 1.800000 V / 0.000000 V |
| VM (crossing) | 0.86374 V |
| Max slope (grid-limited) | 12.76 V/V |
| Hold SNM | **644.54 mV** (35.81% of VDD) |

![VTC](docs/diagrams/vtc-curve.png)
![Butterfly SNM](docs/diagrams/snm-butterfly.png)

### 10.2 Reported but not verified (no raw evidence in repo)

| Metric | 6T (reported) | TG-8T (reported) | Status |
|---|---:|---:|---|
| Hold SNM | 620 mV | 644.51 mV | TG value reproducible; 6T baseline not in repo |
| Read SNM | 280 mV | 375 mV | Not verified |
| Write margin | 410 mV | 530 mV | Not verified |
| Write delay | 142 ps | 102 ps | Not verified |
| Read delay | 115 ps | 98 ps | Not verified |
| Dynamic energy/access | 18.5 fJ | 22.1 fJ | Not verified |
| Area (normalized) | 1.00× | 1.32× | Not verified (no layout) |

See [testing/TEST_RESULTS.md](testing/TEST_RESULTS.md) for the full evidence table.

## 11. Applications

- SRAM bit-cell design education (VLSI/CMOS courses).
- Understanding SNM and butterfly-curve-based stability analysis.
- Access-device topology comparison (NMOS pass vs transmission gate).
- Basis for low-voltage / robust SRAM studies (with further simulation).

## 12. Limitations

- **Evidence gap:** only DC VTC CSVs are included; no transient/read/write/PVT/Monte Carlo/layout files.
- **PDK/sizing inconsistency:** report states 180 nm (1.0/0.5 µm, L=180 nm, VDD=1.8 V) while schematics show gpdk090/gpdk045 and 120 n widths. The actual PDK/node must be confirmed.
- **Baseline missing:** no 6T baseline CSV/simulation in the same setup; 6T comparison numbers are not reproducible from this repo.
- **Unverified metrics:** delay/energy/read-SNM/write-margin values are reported in the DOCX but not backed by raw data here.
- **Naming:** "TG-8T" vs "TG6T" vs "10T including WL inverter" is inconsistent across artifacts.
- **No layout:** area is an estimate; no DRC/LVS/PEX.
- **Source artifacts:** original screenshots are WhatsApp-compressed images; native Cadence files not included.

## 13. Future Scope

- Re-run both 6T and TG cells in one confirmed PDK with identical conditions.
- Add transient simulations for read/write delay and power.
- Perform read-static-noise-margin and write-margin sweeps.
- Perform PVT corners and Monte Carlo mismatch analysis.
- Complete layout, DRC/LVS, and post-layout parasitic extraction.
- Explore alternate cells (8T read-decoupled, 10T) for low-voltage operation.

## 14. Conclusion

This project documents the design and DC analysis of a transmission-gate-access SRAM cell. The included Cadence-exported DC sweep data confirms full rail-to-rail transfer behavior and a recomputed Hold SNM of **644.54 mV** at VDD = 1.8 V (35.8%). The transmission-gate concept is technically sound for eliminating NMOS threshold drop on logic-high transfer; however, the broader 6T-vs-TG performance claims in the submitted report (delay, energy, read/write margins) require additional simulation evidence before they can be treated as verified results.

## 15. References

See [docs/references/REFERENCES.md](docs/references/REFERENCES.md).
