# TODO — agent, blocked

> Open items are in `docs/TODO-agent.md`; finished items in `docs/TODO-completed.md`.

These wait on the user's balance build (see `TODO-arcticoder.md`), the next month's budget, or hardware not yet here.

## Orders (one a month, about C$100; user, 2026-12-08)
- [ ] Lead lengths: the owned 2-pin cables are 10 cm single-head pigtails and the main board sits outside the enclosure, so the plate-drive, device-card and motor leads probably need extensions (soldered or Dupont; the user cannot strip very thin wire, so check that the pigtail ends come bare). Write the joint into `assembly.md`. Condition: the main board's place beside the box is fixed (readout panel fitted).
- [ ] Board current draw is unmeasured (the home-made shunt cable was dropped 2026-12-26: thin wires could not be stripped). An inline USB current meter would do it (no listing or price checked). Condition: `docs/bringup.md` section 4 step 5 (power budget) is next, or a rail or heat check looks wrong; then put it to the user.
- [ ] 4-pin JST-SH cables, a plug on BOTH ends (the main board and both panel heads have sockets). The 5-pack in the user's AliExpress cart on 2026-12-25 (C$1.23 + C$2.92 shipping) has loose wires on one end: wrong part, not to be bought. Condition: the readout panel is being ordered, or other needed items are going into a cart; then put a double-ended 4-pin SH1.0 (Qwiic / STEMMA QT style, pin 1 to pin 1) listing on the user's list, not padding the cart for free shipping.
- [ ] January 2027: put the readout panel (`hardware/instrument/optics_panel/ORDER.md`) on the user's list, one order a day. It needs the 4-pin cables above. Do not upload, cart or claim anything until the user says so. Condition: January's budget and coupons (the user says so, or it is 2027-01).
- [ ] February 2027 or later: the sensor-head panel (`hardware/instrument/heads_panel/ORDER.md`; its recipe was written 2026-10-27, so re-read it and re-check the parts snapshot first). Condition: the readout panel has arrived and works.

## Design work waiting on the user
- [ ] Pre-slice settings check (agent task): before any slice after a power cut or an OrcaSlicer relaunch, `get_config` for `nozzle_temperature` (220), `nozzle_temperature_initial_layer` (225), `hot_plate_temp*` and `textured_plate_temp*` (60), `wall_loops` (3), `sparse_infill_density`, `enable_prime_tower` (off), `filament_max_volumetric_speed` (12) and the speeds (100-120); `set_config` whatever reverted, then read the saved G-code's `START_PRINT EXTRUDER_TEMP=225 BED_TEMP=60` line (same list in `kb/printing_state.md`). Condition: the next slice.
- [ ] Printables hacksaw handle (printed 2026-12-02, one thumbscrew holds the blade): do not design a new handle; if the blade slips during the ballast cut or the grip is poor, ask what the user sees first. Condition: the user reports the cut.
- [ ] Ballast and card masses: put the cut ballast's mass and length, and (in January) the device card's weighed mass, into `balance.py`/`params.py` and rerun the smoke tests. Condition: the user reports them.

## Written procedures that need data or hardware to finish
- [ ] Write the campaign writer (`hardware/instrument/host/campaign.py`): per run, apply the frozen gates to the manifest and logger CSV, call `slowdemod.demodulate`, write `result.json` and append the `runs.csv` row (gate values, drive-correlated witnesses); then the eight-gate checks of `docs/campaign_loop.md` section 3 with real thresholds. Condition: the first T0 record exists (the accelerometer and excursion thresholds and the first `gates_version` come from it).
- [ ] Measure the eddy vane's damping with a plain pad and a slit pad (`hardware/balance/eddy_vane_sim.py` predicts the slit pad at 0.67x the plain pad for one slit along y and 0.15x for a four-slit comb; the sketch also puts the plain pad at about 0.56x the field-integral value, i.e. zeta nearer 0.22 than the 0.40 assumed). Condition: the balance runs and A5 step 4 (decay test) is done.
- [ ] `hardware/instrument/firmware/bringup_analog.py`: scripted `[PASS]`/`[FAIL]` versions of the LED-sink, plate-driver, device-current and motor steps of `docs/bringup.md` section 4 (needs the board; the checks and limits are in that section).
- [ ] The slow-demodulation analysis script for the measurement campaign (`docs/procedures.md` section C, step 6): demodulate the logged deflection at the modulation frequency and report force per ampere or per watt with uncertainties; write it with the first real data.
- [ ] Fill the paper skeleton (`docs/paper/main.tex`): every `\todo{}` is a measurement or a figure; the results sections wait on A5 and the campaign.

## A5 — prototype noise measurement (needs the printed balance, the assembled main board and the readout panel; January 2027 order)
- [ ] Test the mechanics and the optical readout's displacement sensitivity on the bench: the printed/FR4 balance, the assembled main board (digital lock-in) and the two readout boards.
      Compare the measured resonance, Q and displacement noise, the optical photocurrent (Rf) and the trim procedure's real numbers with G2/G3; update `params.py`, rerun `tools/force_noise_budget.py`.
      A disagreement over a factor of a few sends the design back to G2/G3, not to the fab.

## WP8 remainder — needs the main board (after WP7) to test
- [ ] Device-side `hardware/instrument/firmware/main.py`: acquisition loop on DRDY, lock-in per period (`lockin.py`), sensor polling at 1 Hz, `protocol.py` packets over USB CDC (a 32-frame ADC packet every 4 ms), the safe
      start order (DAC 0 V, gates off, boost off, then enable) and a watchdog that turns the LED gates, device current and boost off if the host stops talking.
- [ ] LED modulation by PIO (a square wave on `LED1_MOD`/`LED2_MOD`, 1 kHz = 4 ADC samples on, 4 off at 8 kSPS, locked to the ADC frame count) and the DRDY-driven ADC read by PIO + DMA
      (`lab` `docs/kb/rp2040_performance_notes.md`); port `lockin.py` to viper with 16-bit input (`in_shift` 8) and compare it with the Python reference on the same samples.
- [ ] Run `bringup_adc.py` and `bringup_sensors.py` on the board and record where the real chips differ from the fakes (the lists of unverified assumptions are in the KB); verify the LIS2DW12 register values against
      ST's data sheet first (the download was blocked).
