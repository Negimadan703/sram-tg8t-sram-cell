# Test & Verification Results

## Scope
This document records what is **actually verifiable** from the files included in this repository. No results are fabricated.

## 1. Data sources

| File | Description | Rows | Verified |
|---|---|---:|---|
| `testing/data/tgate1.csv` | DC sweep export (Cadence Spectre/ADE), V(Q) swept 0–1.8 V, V(QB) recorded | 52 (header + 51) | Yes |
| `testing/data/tgate2.csv` | DC sweep export (same sweep, columns swapped/mirrored representation) | 52 | Yes (content matches tgate1 curve) |
| `testing/data/tgates0.csv` | DC sweep export (near-duplicate of tgate1) | 52 | Yes (max diff vs tgate1 col4 ≈ 5.5e-7 V) |

**Note:** `tgate1.csv` and `tgate2.csv` represent the same VTC curve with column ordering swapped (max numeric difference 2e-15 V). They do not constitute two independent measurements.

## 2. Recomputed DC / Hold-SNM results (from `tgate1.csv`)

| Metric | Value | Method |
|---|---:|---|
| Supply (sweep endpoints) | 0.000 V to 1.800 V | CSV min/max |
| Sweep points | 51 | CSV row count |
| Step size | 0.036 V | CSV delta |
| VOH (max Vout) | 1.800000 V | max(V(QB)) |
| VOL (min Vout) | 0.000000 V (≈2.77e-7 V) | min(V(QB)) |
| Switching threshold VM (Vout=Vin crossing) | 0.86374 V | Linear interpolation on grid |
| Max |dVout/dVin| on grid | 12.76 V/V (at Vin ≈ 0.828 V) | Finite difference (0.036 V grid) |
| Hold SNM (45° rotation) | **644.54 mV** (35.81% of VDD) | Max vertical lobe gap / sqrt(2) |

Reproduction command:
```bash
python reproduce_snm.py
```

## 3. Reported values NOT independently verifiable (evidence missing)

| Reported metric | Reported value | Status | Evidence needed |
|---|---:|---|---|
| Inverter gain | 18.4 V/V | Not re-derived at that resolution | Finer-step DC sweep / Spectre derivative output |
| VM | 0.90 V | Grid gives 0.864 V | Finer sweep around 0.82–0.90 V |
| Hold SNM (6T baseline) | 620 mV | Not verified | 6T DC sweep CSV + same SNM extraction |
| Read SNM (6T) | 280 mV | Not verified | Read-mode butterfly sweep (WL=VDD, BL/BLB precharged) |
| Read SNM (TG-8T) | 375 mV | Not verified | Read-mode butterfly sweep |
| Write margin (6T) | 410 mV | Not verified | Write-N-curve / write butterfly |
| Write margin (TG-8T) | 530 mV | Not verified | Write-N-curve / write butterfly |
| Write delay (6T / TG) | 142 ps / 102 ps | Not verified | Transient simulation waveforms + measurement |
| Read delay (6T / TG) | 115 ps / 98 ps | Not verified | Transient simulation waveforms + measurement |
| Dynamic energy (6T / TG) | 18.5 fJ / 22.1 fJ | Not verified | Transient power integration |
| Cell area (1.32×) | 1.32× | Not verified | Layout (DRC/LVS) / area calculation |
| PVT / Monte Carlo | N/A | Not performed | Corner + Monte Carlo simulations |

## 4. Observations / consistency checks

- The DC VTC shows a clean, monotonic inverter transition with full rail-to-rail output (VOH ~ VDD, VOL ~ 0 V), consistent with a functioning bistable latch.
- The butterfly lobes are symmetric, giving a Hold SNM of 644.54 mV.
- The 6T-vs-TG comparison in the report text cannot be confirmed because no 6T baseline CSV is present.
- The report’s transient figure (Figure 4.2) is referenced but the image is missing from the DOCX package; no transient data file exists.

## 5. Test status summary

| Test | Status |
|---|---|
| DC sweep (TG cell, hold VTC) | **Pass (data present, reproducible)** |
| Hold SNM extraction | **Pass (644.54 mV, reproducible)** |
| Read SNM | Not performed / no data |
| Write margin | Not performed / no data |
| Transient write/read delay | Not performed / no data |
| Power/energy | Not performed / no data |
| DRC/LVS/PEX | Not performed / no data |
| PVT/Monte Carlo | Not performed / no data |
