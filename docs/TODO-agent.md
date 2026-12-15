# TODO-agent

Repository audit, 2026-12-15, commits `77e45ea..c3ae06c` (3 commits since the last audit: `8458d7d` optics panel, `482023b` audit fixes, `c3ae06c` handoff).
Verified: read the `.py`, `.spice`, `.md` and `.gitignore` diffs of `8458d7d` and `482023b` in full, and the `c3ae06c` doc diff; read
`optics_panel/board_spec.py`, `harvest.py`, the head of `build_panel.py` and `out/bom.csv`; ran `tools/run_all_smoke_tests.py` (system Python: 2 run, 0 failed;
the CadQuery, skidl, kiutils, ngspice and jlcparts checks were skipped, so the new sensor-bracket and enclosure-clearance checks in `balance/smoke_test.py:121-128`
and the 47 kohm / 220 pF TIA simulation were not run); recomputed `model.displacement_noise_readout()` (282 pm/sqrt(Hz): shot 212, ADC 170, TIA 59, RIN 47) and
the TIA numbers by hand (47 kV/A = 93.44 dB, corner 1/(2 pi 47k 220p) = 15.4 kHz, 14 uA x 47k = 0.66 V). Checked that the optics-panel BOM carries C25819
(47 k) and C1603 (220 p) on both heads and that `parts.py`/`parts.md` quantities moved consistently (10 k 10 to 8, 47 k 1 to 3, 1 nF 6 to 4, 220 pF +2).
Not verified: the regenerated STEP/STL files and the optics-panel Gerbers (binary or generated; no KiCad here). The previous audit's five items are fixed.

- [ ] **hardware/instrument/schematic/out/pd_head.net, led_head.net — committed netlists still have the old 10 kohm / 1 nF TIA.** `heads.py:55-56` now
  builds Rf 47 k (C25819) and Cf 220 p (C1603), but `pd_head.net` still lists C25804 (10 k, line 320) and C1588 (1 nF, line 182); the `out/` directory was last
  written in `bb29ef3`. `docs/bringup.md:35` tells the user to compare the board against `schematic/out/*.net`, so the stale files would flag the right parts as
  wrong. Steps: run `~/.venvs/lab-hw/bin/python hardware/instrument/schematic/heads.py` (and `main_board.py` if it writes the heads too), confirm both `.net`
  files show C25819/C1603 on the TIA, rerun `schematic_test.py`, and commit the regenerated `out/` files.

- [ ] **hardware/instrument/requirements.md:12, :42, :68 — TIA and readout numbers predate the 2026-12-08 change.** Line 42 still specifies "10 kΩ and 1 nF ...
  79.98 dB (10 kV/A) ... corner 16.8 kHz ... A 100 µA photocurrent"; line 68 says "assumed 100 µA"; line 12 quotes the readout as 146 pm/√Hz, while
  `params.py:67-69` now has 14 uA and 47 kohm and the model gives 282 pm/√Hz (as `docs/plan.md:116` already says). Steps: change line 42 to "47 kΩ and 220 pF
  with the VBPW34S's 70 pF: 93.4 dB (47 kV/A) at 1 kHz, no peaking, corner about 15 kHz; 14 µA at mid-flag (bracket-geometry estimate) is 0.66 V, twice that
  with the beam open, inside the ADC's ±2.44 V"; change line 68 to "estimated 14 µA at mid-flag from the bracket geometry: bring-up measures it"; change line 12's
  146 to 282.

- [ ] **docs/kb/instrument_electronics_notes.md:13, :59 — same stale TIA values.** Line 13 says "TIA (10 kohm, 1 nF, 80 dB at 1 kHz)" and line 59 "assumed
  100 uA at mid-flag". Steps: change line 13 to "TIA (47 kohm, 220 pF, 93 dB at 1 kHz; was 10 kohm / 1 nF until 2026-12-08)" and line 59 to "The real
  photocurrent (estimated 14 uA at mid-flag from the bracket geometry): bring-up measures it, and Rf may change."

- [ ] **docs/kb/balance_design_notes.md:16 and docs/bringup.md:70 — readout noise still quoted as 146 pm/sqrt(Hz).** `balance_design_notes.md:16` gives
  "readout 0.006 (146 pm/sqrt(Hz))" and `bringup.md:70` says "The readout's budget is 146 pm/rtHz"; the model now gives 282 pm/sqrt(Hz) and `docs/plan.md:116`
  lists the readout term as 0.012 nN/sqrt(Hz). A bring-up comparison against 146 would call a correct board twice too noisy. Steps: run
  `tools/force_noise_budget.py`, take the readout term and displacement noise from its output, and put those numbers (expected 0.012 and 282) on both lines.
