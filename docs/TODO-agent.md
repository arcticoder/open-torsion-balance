# TODO-agent

Repository audit, 2026-12-29, commits `d481a48..1010505` (14 commits since the last audit: bring-up docs, the new `tools/rail_short_check.py`, print-state and TODO updates, `render_readout.py` docstring, two new pictures).
Verified: read the full diff of every changed text file and `tools/rail_short_check.py` in full; recomputed its thresholds (0.3 V through 10 kohm from 3.3 V is about 1 kohm, 0.05 V about 150 ohm) and the
new ballast ranges in `assembly.md` (15.2-15.8 mm at 9.8 mm; 14.6-16.4 mm at 9.6-10.0 mm, both correct); confirmed the previous audit's four items are closed; grepped the docs for leftovers of the dropped shunt cable;
ran `tools/run_all_smoke_tests.py` (system Python: 2 run, 0 failed; skidl/kiutils/CadQuery/KiCad checks skipped). Not verified: `rail_short_check.py` was not run (it needs MicroPython's `machine` on an RP2040), the
two new `.jxl` pictures were not opened, and `docs/history.md` (the user's transcript) was read only where grep pointed.

- [ ] **tools/rail_short_check.py:71 — a failed probe test does not stop the rail checks, and its limit is looser than bringup.md states.** The script prints `[FAIL]` for
  the tips-together test and goes straight on to points A-C, so a poor-contact rig (the user's first try read 0.23 V) can still print `[PASS]` for a shorted rail whose contact adds a few hundred ohm.
  `PROBES_BELOW = 0.05` (line 20) passes up to about 150 ohm, while `docs/bringup.md:26` and `kb/instrument_electronics_notes.md:86` give the pass limit as about 100 ohm. Steps: in `main()`, when the probe test
  fails, print "probe test failed: fix the leads, then touch the tips again" and repeat that point until it passes (or exit before the rails); pick one limit (0.033 V for 100 ohm, or keep 0.05 V and change both
  docs to "about 150 ohm").

- [ ] **tools/rail_short_check.py — no committed test for the settle/verdict logic.** `kb/instrument_electronics_notes.md:7` says the script was "tested only against a simulated probe on the host", but no such
  test is in the repo, and `main()` runs at import with `import machine`, so the logic cannot be exercised by `run_all_smoke_tests.py` or any host test. Steps: guard the call with
  `if __name__ == "__main__": main()` (mpremote run still sets `__main__`), add `hardware/instrument/firmware/test_rail_short_check.py` (or `tools/test_rail_short_check.py`) that injects a fake `machine` module
  whose `ADC.read_u16` replays scripted voltage sequences (tips 0.01 V, rail settling at 0.9 V, shorted rail 0.1 V, contact lost mid-reading), and assert the printed verdicts.

- [ ] **docs/kb/session_handoff.md:8,10 — the handoff still describes the pre-2026-12-26 state.** Line 10 lists "4 (soldered shunt cable) not done" although `bringup.md`'s preparation now has only steps 1-3 and
  the shunt cable was dropped (`TODO-BLOCKED.md:9`, `kb/instrument_electronics_notes.md:3` "do not propose building one again"), and says the next step is section 0 step 2, which passed on 2026-12-25; line 8 still
  plans the Dec 25 prints, which `TODO-completed.md:5` and `kb/printing_state.md` record as done on 2026-12-26. A new chat started from this handoff would be sent back to finished work. Steps: at the next
  handoff (the file is edited only when the user switches chats), state preparation 1-2 done and 3 not done, the rail check passed, first power-up (section 1) next on board A, board B unchecked, and the
  p27/p29/p30 prints complete; drop the shunt-cable mention.

- [ ] **docs/kb/build_dependency_graph.md:20,25 and docs/TODO-arcticoder.md:12 — print status is stale.** Line 20 ("Status 2026-12-23") says the bracket is "to be printed in the next window the user names" and
  line 25 says p30 needs "a later window", but `kb/printing_state.md` (CURRENT STATE 2026-12-26) and `TODO-completed.md:5` record p27, p29 and p30 complete. `TODO-arcticoder.md:12` still says the swap is "after
  its print". Steps: add a "Status 2026-12-26: the bracket (p27) and both vise plates (p29, p30) are printed" sentence to line 20, change line 25's cell to "printed mini vise (p29 body and p30 parts, printed
  2026-12-26)", and change "after its print" in `TODO-arcticoder.md:12` to "printed 2026-12-26".
