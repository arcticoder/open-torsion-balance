# TODO-agent

Repository audit, 2026-12-01, commits `2b7f93c..d6f350a` (30 commits since the last audit). Verified: read every changed `.py`, `.json`, `.csv` and live `.md` file in that
range (history and printing logs skimmed); ran `tools/run_all_smoke_tests.py` (system Python plus numpy/scipy/magpylib: both pass, CAD, DXF, skidl, kiutils, ngspice and
jlcparts checks skipped), `host/test_slowdemod.py` (5/5 pass, 95/100 realizations within 2 sigma) and `host/test_host.py` (pass, the new manifest checks included).
Not verified: the CadQuery parts (`base_foot`, `arm_cradle_floor`) and the new base-feet smoke check (cadquery not installed here), the KiCad layout, and the
statistics of `slowdemod.py` beyond its synthetic tests. The previous audit's six items were checked and are fixed.

- [ ] **README.md:26 and docs/plan.md:4 — stale main-board status.** Both say the main-board order is "in production at JLC", but
  `docs/kb/build_dependency_graph.md` (G-MB) records it ARRIVED 2026-11-30 (2 assembled + 3 bare) and `docs/fabrication.md` row 1c says shipped by 2026-11-26.
  Steps: change the README cell to "placed 2026-11-18, arrived 2026-11-30 (2 assembled, LIS2DW12 not placed); bring-up next (`docs/bringup.md`)" and the plan.md
  sentence to match; update `fabrication.md` row 1c to "arrived 2026-11-30"; grep live docs for "in production" and fix any other current-status mention.

- [ ] **docs/campaign_loop.md:4 — status line says the logger check and provenance checks are still to do.** Both exist: `hardware/instrument/host/logger.py:119`
  (`check_manifest`, enforced in `main()` unless `--bench`) and `hardware/balance/smoke_test.py:294-310` (provenance, claim/control leak and epoch checks).
  Steps: replace the parenthesis with "(implemented: the logger's manifest/epoch check in `host/logger.py`, the provenance smoke checks in `balance/smoke_test.py`)".

- [ ] **docs/campaign_loop.md:83 — the manifest is documented as written by the logger, but the logger only reads it.** The doc says `manifest.json` is "written by
  the logger at the start of a run, completed at its end" with `start`, `end` and `raw {path, sha256, samples, fs_Hz}`; `logger.py` only validates a user-written
  manifest (`check_manifest`, line 119) and never writes start/end times, the raw path or its SHA-256.
  Steps: either (a) after `run()` returns in `logger.py:main()`, load the manifest, add `start`, `end`, `raw` (output CSV paths, `hashlib.sha256` of each, sample
  count, `a.fs`) and write it back, with a test in `test_host.py`; or (b) reword the doc to "written by the operator before the run, validated by the logger;
  `start`, `end` and `raw` are filled in by the analysis script".

- [ ] **docs/kb/instrument_electronics_notes.md:76 — the documented logger command now fails.** It gives `logger.py --port /dev/ttyACM0 --out run1`, which
  `logger.py:main()` (lines 138-145) now rejects with "a campaign run needs --manifest (or --bench for bring-up)".
  Steps: change it to `logger.py --port /dev/ttyACM0 --out run1 --bench` and add "(campaign runs: `--manifest runNNN/manifest.json`, see `docs/procedures.md`)".

- [ ] **hardware/balance/smoke_test.py:305-306 — leftover code and a missing spec'd check.** `_src = open(...params.py).read()` is never used (and the file is not
  closed), and `* abs(1)` at the end of the tolerance expression is a no-op. `docs/campaign_loop.md:89` specifies "every `[meas]` tag in params.py has a provenance
  row", which is not implemented (the code only checks the reverse direction: every row agrees with params.py); `_src` looks like the start of it.
  Steps: read `params.py` with `with open(...)`, collect names whose line contains `[meas` (regex `^(\w+)\s*=.*\[meas`), and add a check that each appears as a
  `param` in `provenance.csv`; drop `* abs(1)`; if the `[meas]` check is deferred, delete `_src` instead.

- [ ] **hardware/balance/smoke_test.py:306-308 — provenance checks crash or pass silently on bad rows, and are untested.** A row with an empty or non-numeric
  `value`/`sig_figs`, or a `param` that is not a number in `params.py`, raises `ValueError`/`TypeError` and aborts the whole smoke test; a `run_ids` entry that is not
  in `runs.csv` gets `_purpose.get(i) is None` and passes the claim/control leak check. The tables are empty today, so all three checks pass vacuously.
  Steps: wrap the per-row tolerance in a helper that returns a failure reason instead of raising; add a check "every run id in provenance.csv exists in runs.csv"
  (ignoring empty strings); move the three checks into a function taking the three paths and exercise it from a small test with temporary CSVs (one good row,
  one claim-run leak, one unknown epoch, one malformed value).

- [ ] **hardware/balance/fixtures.py:1-9 and :62-64 — docstrings describe the hacksaw handle as the blade handle with four M3x14 screws.** `docs/assembly.md:6,25`
  now uses the Printables handle (model 24406, no screws) for the ballast cut, and the printed `fixture_hacksaw_handle_body` parts are reused as the arm-cradle
  walls (`arm_cradle_floor`, assembly.md 5.2); the module docstring also omits the hacksaw handle, cal rider, base foot and cradle floor it builds.
  Steps: add one line each for `hacksaw handle` (superseded for cutting by the Printables handle; bodies reused as the arm-cradle walls), `cal rider`,
  `base foot` and `arm cradle floor` to the module docstring, and add a sentence to `hacksaw_handle()`'s docstring saying it is no longer used for the ballast cut.
