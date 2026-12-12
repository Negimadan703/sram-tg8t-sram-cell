# Installation & Reproduction Guide

This project is a **Cadence Virtuoso/Spectre simulation** study. The original simulation requires licensed EDA tools and a CMOS PDK that are **not** included in this repository. What you *can* reproduce from this repo is the **VTC plot and Hold SNM calculation** from the included CSV exports.

## 1. Reproduce the included analysis (no Cadence required)

### Prerequisites
- Python 3.10+ (tested with Python 3.12)
- `matplotlib` (for plot generation)

### Steps
```bash
# from the repository root
python -m pip install matplotlib

# regenerate plots and print the extracted VM/SNM
python reproduce_snm.py
```

Outputs:
- `docs/diagrams/vtc-curve.png` — DC transfer characteristic
- `docs/diagrams/snm-butterfly.png` — butterfly curve with max inscribed square
- Console: `VM` and `Hold SNM` values

### Input data
- `testing/data/tgate1.csv` — DC sweep export (Cadence Spectre), 51 points, 0–1.8 V.

## 2. Re-run the Cadence simulation (requires tools/licenses)

> The exact Cadence library/cell/PDK files are **not included**. The steps below reconstruct the reported workflow; confirm the PDK/node with the project owner.

### Software prerequisites
| Tool | Reported version / note | Required |
|---|---|---|
| Cadence Virtuoso | IC 6.1.8 (schematic capture) | Yes (for schematic) |
| Cadence Spectre | Circuit simulator (via ADE) | Yes (for simulation) |
| CMOS PDK | Reported: 180 nm generic/TSMC; screenshots show gpdk090/gpdk045 labels — **confirm** | Yes |
| MATLAB / Python | For SNM extraction (45° rotation) | For SNM post-processing |

### Reported schematic/testbench setup
1. Create a cell `sramcellusingtgates` containing:
   - Cross-coupled inverters: P1/N1, P2/N2.
   - Transmission-gate access devices (NMOS + PMOS in parallel) controlled by `WL` and `WL_bar`.
   - Wordline inverter to generate `WL_bar`.
2. Reported transistor sizing (from report — *verify against actual PDK*):
   - Pull-down NMOS (N1,N2): W=1.0 µm, L=180 nm
   - Pull-up PMOS (P1,P2): W=0.5 µm, L=180 nm
   - Access NMOS (AX1,AX2): W=0.5 µm, L=180 nm
   - TG PMOS (TG_P1,TG_P2): W=0.5 µm, L=180 nm
3. Set VDD = 1.8 V, temperature = 27 °C.
4. DC analysis (hold VTC): sweep V(Q) from 0 to 1.8 V in 0.036 V steps (51 points); record V(QB).
5. Export CSV and compute Hold SNM via 45° rotation (see `reproduce_snm.py`).

### To produce the missing evidence (recommended)
- **Transient:** run a tran analysis with WL/BL stimulus (rise/fall 50 ps, 100 MHz as reported) and measure write/read delays.
- **Read SNM:** DC sweep with WL=VDD and BL/BLB precharged to VDD.
- **Write margin:** write-N-curve / write butterfly per standard SRAM methodology.
- **Baseline:** simulate the conventional 6T cell in the *same* PDK and same conditions.

## 3. Troubleshooting

| Issue | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: matplotlib` | matplotlib not installed | `python -m pip install matplotlib` |
| SNM differs slightly | Different interpolation/grid density | Use the same 45°-rotation method; small floating-point differences are expected |
| Cadence model not found | PDK not attached / wrong library | Attach the correct PDK; confirm whether gpdk045/gpdk090/180nm PDK was used |
| 1.8 V with gpdk045 | 1.8 V exceeds nominal gpdk045 supply | Use the PDK's nominal VDD or the 180 nm PDK reported in the text — confirm intended setup |
| No transient/read results | Not simulated / not exported | Run the corresponding ADE analyses and export waveforms/CSV |

## 4. Configuration notes
- No API keys, passwords, or secrets are used.
- No build system is required.
- The CSV files are the canonical raw measurement exports included in this package.
