# GitHub Readiness Checklist

## Documentation
- [x] README.md with overview, structure, reproduction steps, limitations, and evidence note
- [x] PROJECT_REPORT.md (structured academic report)
- [x] PROJECT_REPORT.pdf generated from report content
- [x] INSTALLATION.md (reproduction + Cadence workflow notes)
- [x] HARDWARE_DOCUMENTATION.md (circuit-level documentation; no physical PCB)
- [x] testing/TEST_RESULTS.md with verified vs. unverified values
- [x] docs/references/REFERENCES.md

## Evidence / integrity
- [x] Raw CSV data included (`testing/data/`)
- [x] SNM/plot reproducible via `reproduce_snm.py`
- [x] Unverified reported claims explicitly marked (no fabricated results)
- [x] Original submitted artifacts preserved under `resources/original-submission/`

## Source / files
- [x] No secrets/API keys/passwords present
- [x] .gitignore added (OS/IDE/Python/Cadence/MATLAB/Office temps)
- [x] LICENSE added (MIT, with third-party tool note)
- [x] No empty irrelevant folders (structure matches actual project)
- [x] Filenames are descriptive and consistent

## What still needs owner input (before public/academic final submission)
- [ ] Confirm canonical PDK/node (report says 180 nm; screenshots show gpdk045/gpdk090) and VDD.
- [ ] Provide transient simulation waveforms/data (write/read delay, energy).
- [ ] Provide read-SNM and write-margin simulations (and 6T baseline in same PDK).
- [ ] Confirm whether `withoutusingtransmissiongate.jpeg` (2024, "ADERS SRAM") is original work; replace/remove if not.
- [ ] Add Cadence library/cell/netlist (if allowed) for full reproducibility.
- [ ] Confirm author contact/GitHub profiles to add to README.
- [ ] Confirm license choice for final public release (MIT used as default).
- [ ] Faculty/university formatting requirements (cover page logo, signatures, margins) for final PDF submission.

## GitHub upload readiness
- [ ] Create repo and push (e.g., `git init`, `git add .`, `git commit -m "Initial project documentation"`)
- [ ] Add a short GitHub repo description and topics (`vlsi`, `sram`, `cadence`, `cmos`, `snm`, `transmission-gate`)
- [ ] Verify images render on GitHub
- [ ] Do not upload proprietary PDK files or Cadence license-bound materials
