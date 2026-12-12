# SRAM-TG8T — SRAM Cell Using Transmission Gates

A transistor-level **CMOS SRAM cell** study comparing a conventional **6T SRAM** access structure with a **transmission-gate (TG) access SRAM** (reported as TG-8T). The project captures schematics in **Cadence Virtuoso**, runs **DC transfer sweeps in Cadence Spectre**, exports VTC data to CSV, and extracts **Hold Static Noise Margin (SNM)** using the 45° coordinate-rotation (maximum inscribed square) method.

> **Status / evidence note (important):** This repository is a documentation package built from the submitted project materials. Only the **DC VTC sweep and Hold SNM** are directly reproducible from the included CSV data. Transient delay/energy, read SNM, write margin, layout, and PVT/Monte Carlo results are **not included as raw evidence** in the source materials and are marked **To Be Provided / Not verified** where referenced.

## Project Snapshot

| Field | Value |
|---|---|
| Project title | Design & Analysis of SRAM Cell using Transmission Gates |
| Domain | VLSI / CMOS Memory (SRAM), transistor-level simulation |
| Topology (reported) | Conventional 6T SRAM vs. TG-access SRAM (TG-8T) |
| Tools (reported) | Cadence Virtuoso IC 6.1.8 (schematic), Cadence Spectre (simulation), MATLAB (SNM extraction) |
| Technology (reported) | 180 nm CMOS PDK, VDD = 1.8 V, T = 27 °C |
| Raw data included | 3 DC-sweep CSV exports (`tgate1.csv`, `tgate2.csv`, `tgates0.csv`) |
| Verified result | Hold SNM = **644.54 mV** (35.8% of 1.8 V VDD), recomputed from CSV |
| Authors | Madan Singh (202610101), Priyanshu Bahuguna (202610102) |
| Mentor | Prof. (Dr.) Abhay Sharma, Head, Dept. of ECE |
| Institution | Graphic Era (Deemed to be University), Dehradun |
| Academic session | 2026–2027 (as stated in report) |

## Features (as documented)

- Transistor-level SRAM latch schematic (cross-coupled CMOS inverters + access devices).
- Transmission-gate access path (NMOS || PMOS) to target full rail-to-rail signal transfer.
- DC sweep testbench (0 → 1.8 V, 51 points) for inverter VTC extraction.
- Butterfly-curve construction and Hold SNM extraction by 45° rotation.
- Comparison framework for 6T vs. TG-8T (stability/speed/area trade-offs) — *quantitative comparison beyond Hold SNM requires additional evidence; see [testing/TEST_RESULTS.md](testing/TEST_RESULTS.md))*.

## Repository Structure

```text
SRAM-TG8T-GitHub/
├── README.md
├── LICENSE
├── .gitignore
├── PROJECT_REPORT.md
├── PROJECT_REPORT.pdf
├── INSTALLATION.md
├── HARDWARE_DOCUMENTATION.md
├── GITHUB_READINESS_CHECKLIST.md
├── docs/
│   ├── circuit/
│   │   ├── tg-sram-schematic-source-on-q.jpeg
│   │   └── transmission-gate-schematic.jpeg
│   ├── diagrams/
│   │   ├── vtc-curve.png                 # generated from CSV
│   │   ├── snm-butterfly.png              # generated from CSV
│   │   └── butterfly-curve-tg.jpeg        # Cadence screenshot (source)
│   └── references/
│       └── REFERENCES.md
├── hardware/
│   └── bom/
│       ├── BOM.csv
│       └── BILL_OF_MATERIALS.xlsx
├── images/
│   ├── source on Q .jpeg
│   ├── source on Q and source on QB.jpeg
│   ├── sourseonqb.jpeg
│   ├── transmisssiongate.jpeg
│   ├── butterflywithtransmission gate.jpeg
│   └── tgatewithtransmission gate.jpeg
├── testing/
│   ├── TEST_RESULTS.md
│   └── data/
│       ├── tgate1.csv
│       ├── tgate2.csv
│       └── tgates0.csv
└── resources/
    └── original-submission/               # original submitted artifacts (for traceability)
```

## Architecture / Working Principle

### Conventional 6T SRAM (baseline concept)
- Two cross-coupled CMOS inverters (P1/N1, P2/N2) form a bistable latch storing `Q` and `QB`.
- Two NMOS access transistors (AX1/AX2) connect the latch to bitlines `BL/BLB` when `WL = 1`.
- Known limitation: an NMOS pass transistor passes a degraded logic-high (`VDD - Vthn`), which can affect write/signal margin.

### TG-access SRAM (project focus)
- Access path uses a **CMOS transmission gate** (NMOS || PMOS) controlled by complementary signals (`WL`, `WL_bar`).
- NMOS passes strong '0', PMOS passes strong '1' — together enabling near rail-to-rail transfer.
- Trade-off: extra PMOS devices and complementary WL routing increase area/complexity.

### Operating modes (design intent)
| Mode | WL | Behaviour |
|---|---:|---|
| Hold | 0 | Access devices off; cross-coupled inverters retain state |
| Read | 1 | BL/BLB precharged; sense discharge on the '0' side (read stability depends on sizing) |
| Write | 1 | BL/BLB driven complementary; access devices overwrite the latch |

## Reproduced Result (from included data)

The plot below is regenerated from `testing/data/tgate1.csv` (DC sweep export). The Hold SNM is computed by the 45° rotation / maximum-inscribed-square method.

![VTC Curve](docs/diagrams/vtc-curve.png)

![Butterfly / SNM](docs/diagrams/snm-butterfly.png)

| Metric | Value (recomputed) | Evidence |
|---|---:|---|
| Sweep range | 0.000 V → 1.800 V | `tgate1.csv` |
| Sweep points / step | 51 points, 0.036 V | `tgate1.csv` |
| VOH / VOL | 1.800000 V / 0.000000 V | `tgate1.csv` |
| Switching threshold (VM) | ~0.864 V (unity-gain crossing on grid) | `tgate1.csv` |
| Hold SNM (45° rotation) | **644.54 mV** (35.8% of VDD) | `tgate1.csv` |

> The report text states VM ≈ 0.90 V and gain ≈ 18.4 V/V; the 0.036 V sampling grid yields VM ≈ 0.864 V and a grid-limited max slope of ~12.8 V/V. Values requiring finer sampling or different extraction are marked as *reported / not independently re-derived at that resolution*.

## How to Reproduce the Plot/SNM

No Cadence license is required to reproduce the CSV-based plot and SNM calculation.

```bash
# Python 3.10+ with matplotlib installed
python -c "import matplotlib; print(matplotlib.__version__)"
python reproduce_snm.py
```

See [INSTALLATION.md](INSTALLATION.md) for full steps and [testing/TEST_RESULTS.md](testing/TEST_RESULTS.md) for details.

## Hardware / Software Requirements

This is a **simulation project** (no physical PCB/BOM components). Requirements are design tools:

- Cadence Virtuoso IC 6.1.8 (schematic capture) — *reported; license required*.
- Cadence Spectre (circuit simulation) — *reported; license required*.
- CMOS PDK (reported as 180 nm; actual schematic screenshots show gpdk045/gpdk090 labels — **To Be Confirmed**).
- Python 3.10+ and `matplotlib` (to regenerate plots from CSV).

## Limitations (known)

- Only DC hold-style VTC CSV exports are included; no transient/read/write/PVT/Monte Carlo raw data.
- The 6T vs TG-8T quantitative comparison (delay, energy, read/write SNM) in the report is **not fully verifiable** from included files.
- PDK/node/sizing labels in the report and schematic screenshots are inconsistent (see [PROJECT_REPORT.md](PROJECT_REPORT.md) §Limitations).
- Schematic screenshots are images; no Cadence library/cell/view files are included.

## Future Improvements

- Provide Cadence cell/library archives and the exact PDK name/version.
- Add transient (write/read) simulations with measured delays and waveforms.
- Add read-SNM and write-margin butterfly sweeps (separate testbenches).
- Run PVT corners and Monte Carlo mismatch analysis.
- Add layout (DRC/LVS/PEX) for post-layout comparison.
- Include a scripted testbench/netlist for reproducibility.

## Contributors

- **Madan Singh** — University Roll No. 202610101
- **Priyanshu Bahuguna** — University Roll No. 202610102
- **Mentor:** Prof. (Dr.) Abhay Sharma, Head, Dept. of ECE, Graphic Era (Deemed to be University)

## References

See [docs/references/REFERENCES.md](docs/references/REFERENCES.md).

## License

This repository is released under the MIT License (see [LICENSE](LICENSE)). Third-party tool names (Cadence, MATLAB, TSMC/PDK names) are property of their respective owners; no proprietary PDK or Cadence files are distributed.
