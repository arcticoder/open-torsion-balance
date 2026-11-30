# TODO — agent, blocked

> Open items are in `docs/TODO-agent.md`; finished items in `docs/TODO-completed.md`.

These wait on the user's balance build (see `TODO-arcticoder.md`) or on the assembled board. The main board is no longer waiting on A5 (fab-assembled electronics, no breadboards); its JLC order is the user's task 1 in `TODO-arcticoder.md`.

## Design work waiting on the user
- [ ] Tell the user to hang the arm (assembly.md 5.2-5.3) with `fixture_arm_cradle`; then the strip-straight check and the ballast steps follow. Condition: the cradle is printed (Nov 30 window) and its fit is reported (slot 1.4 mm for the 1.2 mm board; redesign the slot if it binds or rocks).
- [ ] Remind the user when the LR44 cells for the calipers arrive (estimated 2026-12-04 08:30-12:30; AliExpress's latest promise is 2027-01-13): then measure the torsion strip's width and thickness, the ballast and the 20/10/5 g weight diameters (rider seat 10 mm; the ruler is not used for this); the calipers are unusable until then. Condition: the user reports the cells.
- [ ] Enclosure plates still to print: `fixture_arm_cradle` (grey, SLICED `balance_p22_arm_cradle_20261129.gcode`, 38 min, 18 g) then `py_b` (grey, SLICED `balance_p17_wall_py_b_20261127.gcode`, 45 min), both in the window Nov 30 19:30-22:00 (normal start for the first after the power-on, fast start for the second: about 105 min in all); four red lid tiles (124 x 150 x 2 mm, about 76 min each, one per plate: 248 mm does not fit the 220 mm bed; `lid_0_a` DONE 2026-11-29; slice the other three the day before a window and check each with `describe_plate`). Done: `nx_a`, `ny_a` (2026-11-22), `nx_b` + `ny_b` (2026-11-29, one plate, 88 min; one corner lifted slightly, both look good), `px_a`, `px_b` (2026-11-25), `py_a` (2026-11-28, with a 6 mm brim). Condition: the user says a print day starts (8 C or warmer).
- [ ] Printed enclosure (decided 2026-11-12: printed walls and lid, 1.2 mm plates with a 2 mm rim, no window; model `hardware/balance/enclosure_printed.py`, plan and estimates `kb/balance_design_notes.md`): print after the frame (posts, bars, base); slice each window-sized file the day before its window (runbook step A1), grey walls, red lid, black strips; update `assembly.md` and `fabrication.md` text from acrylic to printed when the first plate is printed (the CAD, params and smoke test already say printed).
- [ ] Multi-object plate settings (strips need no reprint: the H-strips' missing section is by design and none is torn; fine stringing remains from many travels between objects). Before slicing the first enclosure plate, try nozzle about 210 C and retraction about 1.0 mm and fewer objects per plate, and compare. Condition: the user says a print day starts at 8 C or warmer (slice the day before it).

## Written procedures that need data or hardware to finish
- [ ] Write the campaign writer (`hardware/instrument/host/campaign.py`): per run, apply the frozen gates to the manifest and logger CSV, call `slowdemod.demodulate`, write `result.json` and append the `runs.csv` row (gate values, drive-correlated witnesses); then the eight-gate checks of `docs/campaign_loop.md` section 3 with real thresholds. Condition: the first T0 record exists (the accelerometer and excursion thresholds and the first `gates_version` come from it).
- [ ] Measure the eddy vane's damping with a plain pad and a slit pad (`hardware/balance/eddy_vane_sim.py` predicts the slit pad at 0.67x the plain pad for one slit along y and 0.15x for a four-slit comb; the sketch also puts the plain pad at about 0.56x the field-integral value, i.e. zeta nearer 0.22 than the 0.40 assumed). Condition: the balance runs and A5 step 4 (decay test) is done.
- [ ] `hardware/instrument/firmware/bringup_analog.py`: scripted `[PASS]`/`[FAIL]` versions of the LED-sink, plate-driver, device-current and motor steps of `docs/bringup.md` section 4 (needs the board; the checks and limits are in that section).
- [ ] The slow-demodulation analysis script for the measurement campaign (`docs/procedures.md` section C, step 6): demodulate the logged deflection at the modulation frequency and report force per ampere or per watt with uncertainties; write it with the first real data.
- [ ] Fill the paper skeleton (`docs/paper/main.tex`): every `\todo{}` is a measurement or a figure; the results sections wait on A5 and the campaign.

## A5 — prototype noise measurement (needs the printed balance and the assembled main board with the sensor heads)
- [ ] Test the mechanics and the optical readout's displacement sensitivity on the bench: the printed/FR4 balance, the assembled main board (its optical readout and digital lock-in) and the sensor heads.
      Compare the measured resonance, Q and displacement noise, the optical photocurrent (Rf) and the trim procedure's real numbers with G2/G3; update `params.py`, rerun `tools/force_noise_budget.py`.
      A disagreement over a factor of a few sends the design back to G2/G3, not to the fab.

## WP8 remainder — needs the main board (after WP7) to test
- [ ] Device-side `hardware/instrument/firmware/main.py`: acquisition loop on DRDY, lock-in per period (`lockin.py`), sensor polling at 1 Hz, `protocol.py` packets over USB CDC (a 32-frame ADC packet every 4 ms), the safe
      start order (DAC 0 V, gates off, boost off, then enable) and a watchdog that turns the LED gates, device current and boost off if the host stops talking.
- [ ] LED modulation by PIO (a square wave on `LED1_MOD`/`LED2_MOD`, 1 kHz = 4 ADC samples on, 4 off at 8 kSPS, locked to the ADC frame count) and the DRDY-driven ADC read by PIO + DMA
      (`lab` `docs/kb/rp2040_performance_notes.md`); port `lockin.py` to viper with 16-bit input (`in_shift` 8) and compare it with the Python reference on the same samples.
- [ ] Run `bringup_adc.py` and `bringup_sensors.py` on the board and record where the real chips differ from the fakes (the lists of unverified assumptions are in the KB); verify the LIS2DW12 register values against
      ST's data sheet first (the download was blocked).
