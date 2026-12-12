# Hardware / Circuit Documentation

> **Project type:** transistor-level CMOS simulation (Cadence Virtuoso/Spectre). There is **no physical PCB or bench hardware**. This document describes the *circuit-level* "hardware" (transistors, nodes, and test conditions) as evidenced by the report and schematic screenshots.

## 1. Component / Device List (transistor-level)

| Ref (report naming) | Device type | Role | Reported sizing (W/L) | Notes |
|---|---|---|---|---|
| P1, P2 | PMOS | Pull-up load (cross-coupled inverters) | 0.5 µm / 180 nm | Reported |
| N1, N2 | NMOS | Pull-down driver (cross-coupled inverters) | 1.0 µm / 180 nm | Reported |
| AX1, AX2 | NMOS | Access transistors (6T baseline concept) | 0.5 µm / 180 nm | Reported |
| TG_N1, TG_N2 | NMOS (inside TG) | TG access, strong '0' conduction | 0.5 µm / 180 nm (implied) | Confirm in schematic |
| TG_P1, TG_P2 | PMOS (inside TG) | TG access, strong '1' conduction | 0.5 µm / 180 nm | Reported |
| INV (WL) | CMOS inverter | Generates `WL_bar` for TG control | To Be Provided | Present in schematic view; not sized in report |

**Sizing/PDK inconsistency (must be confirmed):**
- Report text: 180 nm PDK, L=180 nm, W=1.0/0.5 µm, VDD=1.8 V.
- 6T schematic screenshot: shows `gpdk090` device labels and W=120n, L=180n.
- TG schematic screenshot: shows `gpdk045` device labels and W=120n, L=45n.
- The authoritative PDK and final sizing are **To Be Provided** by the project owner.

## 2. Node / Pin Map

| Signal | Direction / type | Description |
|---|---|---|
| `VDD` | Power | Supply (reported 1.8 V) |
| `GND` / `VSS` | Power | Ground reference (0 V) |
| `Q` | Storage node / I-O | Internal storage node (true) |
| `QB` | Storage node / I-O | Internal storage node (complement) |
| `WL` | Control input | Word line; enables access |
| `WL_bar` | Control input | Complementary word line (for TG PMOS/NMOS control) |
| `BL` | Bitline / I-O | Bit line (true) |
| `BLB` | Bitline / I-O | Bit line (complement) |

## 3. Circuit Explanation

### 3.1 Storage latch
Two CMOS inverters are cross-coupled (`Q` drives inverter feeding `QB`, and vice versa). This positive feedback forms a bistable element with two stable states (`Q=1,QB=0` and `Q=0,QB=1`).

### 3.2 6T access (baseline, as described)
A single NMOS pass transistor connects each storage node to its bitline. When `WL=1`, the cell is accessible. The NMOS passes logic '0' well but passes a degraded logic '1' (`VDD - Vthn`), which is the core limitation studied.

### 3.3 Transmission-gate access (project design)
Each access NMOS is paralleled with a PMOS. `WL` drives NMOS gates; `WL_bar` drives PMOS gates. For a logic '1' transfer the PMOS provides a strong pull-up path to VDD, and for a logic '0' the NMOS provides a strong pull-down path to GND, giving (ideally) rail-to-rail transfer.

### 3.4 DC testbench (as evidenced)
- A DC voltage source is applied to node `Q` and swept 0 → 1.8 V (51 steps, 0.036 V).
- `QB` is observed to obtain the inverter VTC.
- The two VTC curves (forward and mirrored) form the butterfly plot; Hold SNM is extracted by 45° rotation.

## 4. Power Requirements

| Parameter | Reported value | Verification status |
|---|---:|---|
| VDD | 1.8 V | Reported; verify vs actual PDK nominal voltage |
| Temperature | 27 °C | Reported |
| Static current / power | Not reported | To Be Provided (measure in Spectre) |
| Dynamic energy/access | 18.5 fJ (6T), 22.1 fJ (TG) | **Not verified** — no transient/power data in repo |

## 5. Wiring / Connection Notes (schematic)
- Ensure inverter cross-coupling polarity is correct (`Q` -> input of inverter producing `QB`).
- `WL` and `WL_bar` must be complementary and non-overlapping in real timing-sensitive tests.
- Bitlines must be precharged for read simulations (testbench-dependent).
- Body/bulk connections: NMOS bulks to GND/VSS, PMOS bulks to VDD (standard CMOS) — confirm in schematic.

## 6. Safety / ESD / Lab Precautions
- This is a simulation-only project: no mains-powered hardware was built.
- If reproducing on real silicon/test chips: observe ESD protection, latch-up rules, and PDK maximum-voltage limits.
- Do not apply 1.8 V to a 45 nm (1.0 V nominal) device model; use the PDK-specified VDD.

## 7. Evidence (screenshots)

Schematic (source on Q):  
![TG SRAM schematic](docs/circuit/tg-sram-schematic-source-on-q.jpeg)

Transmission-gate view:  
![Transmission gate](docs/circuit/transmission-gate-schematic.jpeg)

Butterfly curve (Cadence):  
![Butterfly](docs/diagrams/butterfly-curve-tg.jpeg)
