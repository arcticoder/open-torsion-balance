# TODO-agent

Repository audit, 2026-12-08, commits `b0b4dc0..77e45ea` (19 commits since the last audit). Verified: read every changed `.py` and live `.md` file in that range
(history, printing and handoff logs skimmed), `docs/TODO-BLOCKED.md`, `docs/print_requirements.md` and the saw-guide code in `fixtures.py`; ran
`tools/run_all_smoke_tests.py` (system Python: both smoke tests pass, including the new provenance-checker self-test; the CadQuery, scipy, skidl, kiutils, ngspice
and jlcparts checks were skipped). Checked by hand that the new lid-strip notch in `enclosure_printed.py:97-101` sits 23.5-26.5 mm from the strip's outer end and
removes the 1.6 mm lip, matching `docs/assembly.md` section 9 step 1. Not verified: the new enclosure overlap smoke check (`balance/smoke_test.py:132-136`) and the
regenerated lid-mullion STLs (cadquery not installed here). The previous audit's seven items were checked and are fixed.

- [ ] **hardware/balance/fixtures.py:6-7 — the saw-guide docstring is wrong and does not say the guide is retired.** It says the rod is held "under a clamp plate
  (two M3 screws)", but `saw_guide()` (lines 43-49) drills four screw holes, and `docs/assembly.md:24` retired the guide on 2026-12-07 because the 10.3 mm bore
  never clamps the 10 mm rod. Steps: change the line to "saw guide: RETIRED 2026-12-07 (the 10.3 mm bore only locates the rod, it cannot clamp it; see
  docs/assembly.md section 2): base block and plate with four M3 screws, a stop and a kerf one ballast length plus 0.5 mm from the rod's end"; add the same
  sentence to the top of the `saw_guide()` docstring.

- [ ] **docs/TODO-BLOCKED.md:12 — contradicts line 10 on who cuts the ballast and with what.** Line 12 says the user does the brass cut with the Printables
  handle "(assembly.md section 2; user list)", while line 10 says the cut moved off the user's list on 2026-12-07 and waits on the printed vise, and
  `assembly.md` section 2 now gives the vise method. Steps: reword line 12's middle to "the user does the grip test; the ballast cut waits on the vise (line 10)",
  and change its condition to "the user reports the grip test or the cut".

- [ ] **docs/TODO-BLOCKED.md:5, :13, :15 — finished or stale items are still open.** Line 5 says the main board's "JLC order is the user's task 1 in
  `TODO-arcticoder.md`" (the board arrived 2026-11-30; task 1 is now the caliper measurements). Line 13 still lists `lid_0_b` as "SLICED ... window tonight Dec 1"
  although `TODO-completed.md` records it printed 2026-12-01, and every plate on that line is now done. Line 15 asks to update `assembly.md` and
  `fabrication.md` from acrylic to printed: `assembly.md` section 9 was rewritten 2026-12-07 and `fabrication.md:37` already says printed. Steps: change line 5 to
  "The main board arrived 2026-11-30; its bring-up is in `TODO-arcticoder.md`"; move lines 13 and 15 to `TODO-completed.md` as a dated "2026-12-05 — all
  enclosure plates printed; assembly.md section 9 rewritten 2026-12-07" entry and delete them here; check line 14 (pre-slice check naming `py_b`, `lid_1_a`,
  `lid_1_b`) and drop those three names, keeping the general check.

- [ ] **docs/kb/build_dependency_graph.md:23 — step 2b still depends on the saw guide and four M3x14 screws.** The row reads "printed saw guide and handle
  (done), blades, glasses, 4 x M3x14"; since 2026-12-07 the ballast is cut in the printed mini vise (Printables 165590, `TODO-BLOCKED.md:10-11`) and the guide
  is retired (`assembly.md:24`). Steps: change the inputs to "printed mini vise (not yet printed: STL from the user), Printables handle (done), blades,
  glasses" and the gate column to the vise print; add a "Status 2026-12-07" line under the existing status notes.

- [ ] **docs/print_requirements.md:25-26, :47, :77 — out of date with the CAD and the retired saw guide.** Line 25 counts `encl_shelf_*` as 3 and says the
  frame holds "2 mm acrylic sheets", but the CAD has four shelves (`cad/encl_shelf_{nx,px}_{0,1}.stl`) and the enclosure is printed PLA
  (`params.py:121`, `ENCL_PRINTED = True`); line 26 requires the saw guide's groove to "grip the rod without slop" (the 10.3 mm groove cannot, and the guide is
  retired), and lines 47 and 77 still ask for stronger saw-guide settings. Steps: change line 25 to "`encl_shelf_*` (4) ... enclosure frame holding the printed
  PLA wall plates"; add a row for the `encl_print_*` plates and strips (220 mm bed limit, flat); mark line 26 "retired 2026-12-07, not printed again" and drop
  the saw-guide request from lines 47 and 77 (or replace it with the vise).
