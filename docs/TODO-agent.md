# TODO-agent

Repository audit, 2026-12-22, commits `f9fa539..9d29d3a` (2 commits since the last audit: `e4436ee` handoff and `render_readout.py`, `9d29d3a` print-window and assembly docs).
Verified: read the full diff of both commits (docs, `hardware/instrument/requirements.md`, the two regenerated head netlists) and `hardware/balance/render_readout.py`
in full; checked its calls against `balance.py` (`balance_solve()` returns `(bl, by)`, `build(ballast_len, ballast_y)`, the part names `sensor_bracket`,
`led_board`, `pd_board`, `hw_led_board`, `hw_pd_board`, `arm` exist, `B.OUT` is `hardware/balance/cad` so the PNG lands in `docs/img/`) and against
`tools/to_jxl.py`; confirmed both `.net` files now carry C25819/C1603 (the remaining C1588 is only the datasheet URL of the 1 nF symbol that `main_board._ALIAS`
reuses for 220 pF, as documented); confirmed the previous audit's four items are closed; recomputed the ballast arithmetic in `assembly.md`; ran
`tools/run_all_smoke_tests.py` (system Python: 2 run, 0 failed). Not verified: `render_readout.py` was not run (no CadQuery here), and the regenerated
`docs/img/apparatus.jxl` / `readout_preview.jxl` were not inspected; the CadQuery, skidl, ngspice and KiCad smoke checks were skipped.

- [ ] **docs/kb/session_handoff.md:87 — the paste-forward context block contradicts the State section on the bracket approval.** Line 87 says the Dec 23
  window prints the bracket but "the bracket needs the user's approval from docs/img/readout_preview.jxl", while line 4 of the same file and
  `kb/printing_state.md:137` record that the user APPROVED it on 2026-12-21. The context block is what the next chat is given, so it would ask the user to
  approve again (or hold the print). Steps: replace that parenthesis with "(the Dec 12 one did not happen; the user approved the bracket on 2026-12-21 after
  seeing docs/img/readout_preview.jxl)".

- [ ] **hardware/balance/render_readout.py:8 — docstring promises a legend that the script does not draw.** The docstring says "Part names are in the
  legend", but `main()` adds only a `suptitle` with colours (line 71) and `draw()` never calls `legend()`. The docstring (lines 2-3, 7) also mentions "cable
  plugs", which are not separate parts: they are unioned into `led_board`/`pd_board` (`balance.py:187`). Steps: either change line 8 to "Part names and
  colours are in the figure title" and say the cable plugs are part of the green boards, or add proxy `matplotlib.patches.Patch` handles for each `SHOW`
  entry and call `fig.legend(...)` before `savefig`; regenerate `docs/img/readout_preview.jxl` only if the image changes.

- [ ] **docs/assembly.md:33 — the stated ballast length range does not follow from the stated inputs.** The step says "brass is 8.4-8.7 g/cm³ and the rod
  9.8 mm, so 10.0 g is 15.0-15.9 mm"; those inputs give 15.24-15.78 mm (0.634-0.656 g/mm). The 15.0-15.9 range only holds if the rod diameter is also
  uncertain (history.md's chat-24 reply says so), and the conclusion ("at least 0.5 mm to file") still holds either way. Steps: either change the range to
  "15.2-15.8 mm" or say "brass 8.4-8.7 g/cm³ and a rod of about 9.8 mm (calipers ±0.2), so 10.0 g is roughly 15.0-15.9 mm"; mirror the same wording in
  `docs/kb/project_workflow_notes.md:135`.

- [ ] **docs/kb/build_dependency_graph.md:20 — status line dated 2026-12-08 now carries 2026-12-20/21 facts.** The line still begins "Status 2026-12-08"
  but now states the Dec 23 window and the user's 2026-12-21 approval, so a reader cannot tell which facts are current as of which date. Steps: change the
  prefix to "Status 2026-12-21" (or add a separate "Status 2026-12-21:" sentence holding the print-window and approval facts and restore the 2026-12-08
  sentence to its original content).
