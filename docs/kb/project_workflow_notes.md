# KB: how this repo and its sibling are worked

Audience: future LLM sessions. Facts about the repos, the Opus/Sonnet routine and the user's standing preferences, as of 2026-10-24. The user's own words are never quoted in files; decisions are paraphrased.

## The repos

- `~/Code/python/pico`: the user's Pico/RP2040 sandbox (the Claude Code memory directory is keyed to it).
- `~/Code/python/lab` (github.com/arcticoder/lab, public): reusable bench circuits (SPICE netlists, breadboard guides, pass/fail smoke tests, MicroPython) plus the shared parts ledger (`docs/inventory.md`,
  `docs/orders.md`, `docs/parts_reference.md`) and its own knowledge base (`docs/kb/`). Every circuit there is ephemeral on a breadboard; parts return to inventory.
- `~/Code/python/open-torsion-balance` (github.com/arcticoder/open-torsion-balance, public, split from `lab` on 2026-10-23 with history): the torsion-balance experiment: plan, CAD, noise model, FR4 boards for JLC,
  the fab-assembled electronics design. Experiment-specific work lives in its own repo; a circuit built for an experiment stays in `lab` if it is reusable (`optical_shadow_readout`, `lockin_amplifier`) and the experiment links to it.
  Cross-repo references are GitHub URLs, not relative paths. `lab/lab.code-workspace` lists all three folders; the user keeps that one workspace.
- Licenses (both repos): MIT for code, CERN-OHL-P v2 for hardware designs and their documentation (`LICENSE`, `LICENSE-HARDWARE`).
- Git identity in both: `Arcticoder <10162808+arcticoder@users.noreply.github.com>`. Never commit: the user stages and commits both repos after each chat. Only flag, in `TODO-arcticoder.md`, milestones at which `hardware/easyeda/open-torsion-balance.eprj2` is worth committing (decided 2026-10-30). Commit messages end with the attribution line the session's system reminder gives.

## The Opus plans / Sonnet actions routine

The user alternates models with `/model`. In Opus mode nothing is actioned: Opus analyzes, then writes lettered **Parts** at the top of `docs/TODO-agent.md` (A, D, F, G so far) with concrete, checkable tasks. In Sonnet mode the user
says to process the tasks and Sonnet works them top to bottom, recording what was done in `docs/TODO-completed.md` and replacing a finished Part's task list with a short summary. `docs/TODO-arcticoder.md` is the user's own
list (hands, eyes, purchases only; one-line justifications; "En route" after the actionable sections), and anything the user must do goes at the top ("What I need from you").

## The user's standing preferences that shape this repo

- Paraphrase decisions; never quote the user or describe how they said it.
- **Design to stock sizes:** whole acrylic sheets, standard pads and rods; exact listing sizes in order lines; every cut needs a printed jig and a listed tool; the user has no saw, vise or scale in inventory.
- Carts must not incur single-item or under-threshold shipping fees; lines come from designs. AliExpress is the source for stock parts; no local-store suggestions; no mains parts on AliExpress.
- No hand soldering by the user; fab boards use only JLC's machine-placed SMT parts (nothing mailed in); one consolidated order where possible; USB power; under 50 V DC / 30 V AC.
- **Home printing is PLA only** (the fumes of ABS, PETG and nylon are ruled out). JLC PCB-as-structure, JLC3DP and JLCCNC are in scope when they beat buying and hand-cutting on cost, time or measurement risk.
- Instrument framing: never describe a circuit "without a multimeter"; name what it does. Real smoke tests (pass/fail safety and functional checks), not decorative simulations.
- Safety answers name the specific hazard or control gap; don't reassure or refuse.
- Jumper wires are never inventoried. Flux is not bought from AliExpress.

## Tools available to a session

`~/.venvs/lab-hw/bin/python` (CadQuery, magpylib, kiutils, SKiDL, numpy/scipy/matplotlib), KiCad 9.0.9 `kicad-cli`, ngspice, Freerouting (see `pcb_toolchain_notes.md`), `jlc` (live JLC stock/PCBA-type lookups; see `pcb_toolchain_notes.md`), `gh` (logged in as arcticoder), `git-filter-repo`,
`WebSearch`/`WebFetch` for vendor help pages, and read-only Pico probes through `mpremote` when the user leaves a rig plugged in (see `lab` `docs/kb/live_bench_measurement_notes.md`).
- **TODO-agent.md holds open items only** (the format of `aqei-bridge/docs/TODO.md`): a header pointing to `TODO-completed.md` (dated entries), `TODO-BLOCKED.md` (waiting on the user's build or A5) and `TODO-backlog.md`; finished work leaves the file the same session, and long notes go to `docs/kb/`. The old Part A planning text is in `kb/part_a_planning_archive.md`.
- **Mode:** on 2026-10-27 the user said there is no analysis-only mode for the agent: whichever model is running actions what needs actioning. The Opus/Sonnet split above describes how the user alternates, not a rule that blocks work.
- **JLC quote pages are unreadable from a session** and the `jlc` tool has no quotes: never present an estimated JLC price as fact, and do not send the user clicking through the quote UI for numbers that can be computed; ask for specific numbers only. The user's captures of the pages are in `lab/docs/jlc/`.
- `docs/history.md` is the user's chat transcript: never edit it unprompted and never use it as an analysis source.


## TODO-arcticoder.md hygiene (user's rule, 2026-11-01)
Only separately numbered tasks for the user's hands, eyes or decisions: no notes to self, no status reports, no placeholder "nothing needed" item. Explanations, EasyEDA recipes, the bridge-reconnect reminder (Advanced > MCP Bridge > Connect after sleep), the Spark registration timing (closes 2026-11-30; register only after the design exists) and the next `.eprj2` milestone belong in `kb/` (`session_handoff.md`, `easyeda_spark_notes.md`). A task I give in chat must also be in this file. Each action is its own numbered item.

## JLCONE desktop app access (2026-11-04)

The user launches the JLCONE app with `--remote-debugging-port=9222` when they want a quote or coupon read; the recipe, the gotchas and the permissions are in `lab/docs/kb/jlc_account_and_quotes.md`. Rules: read-only text reads, a few paced mouse clicks, uploads of this repo's own Gerber zips for quotes, never JLC's API, never the cookies, never "Submit"/"Save to cart"/payment (the user approves and pays), one order per task and at most one per day. Leave the page configured and tell the user what to approve.

## Standing rules added 2026-11-10

- **No tracking numbers** in chat or in any file (the user redacts them in `history.md` themselves; do not touch those). Say "tracking number in the JLC app".
- **Never state that I read a page unless the transcript shows the call; when asked, check the transcript and answer from it.** Order-page reads drive the JLCONE account tab through the debug port; the user does not need the tab left on the order list (they only need to know which page it was last on if they look at it), so just say what I read.

## Standing rules added 2026-11-11/12 (chat 13)
- **TODO-agent.md must be at 0 lines at the end of every chat** (`wc -l`): startable items are done in the same chat; items that truly wait (printer power, the user's decision or photo, the JLC app, a running computation) go to `TODO-BLOCKED.md` with the exact condition; user decisions also become numbered tasks in `TODO-arcticoder.md` (a decision that exists only in chat is a miss: the calibration-physics confirmation was one). Staged orders and standing duties live in `TODO-backlog.md`.
- **Never append to `docs/history.md`**; the user pastes the full chat summary there.
- **Long computations:** run them in the background (`run_in_background`) and write the plan to the TODO files before waiting; never poll or sleep. Keep a copy of the last good board/state before a new run. Do not mix the user's request for one thing with an extra experiment in the same background chain without a log file per run.
- **Photos:** the user drops a JPG in the repo root; convert to lossless `.jxl` in `docs/img/` with a descriptive name (via `tools/to_jxl.py` or Pillow with `pillow-jxl-plugin`, applying EXIF orientation), delete the original and its `:Zone.Identifier`, and parse what is in it against the CAD or inventory before relying on it.
- **Estimates vs facts:** label slicer-based print times, masses and price guesses as estimates in user-facing text; never state JLC prices; say when a check was not run.
- **Layout work:** read `kb/main_board_assessment.md` first (why it was slow: generic placement, all-at-once autorouting, planes, rebuilding KiCad in Python); change one thing per routing run and note the result in `kb/main_board_layout_notes.md`.

## Standing preferences added 2026-11-20

- No purchases or staged carts are proposed (spend-shy after the UPS order; JLC shipping scales about linearly, so bundling saves nothing). Needs go in `TODO-backlog.md` with a revisit condition.
- `TODO-arcticoder.md` holds actions only: no internal notes, arrival logs or histories (those go in `docs/kb` or `TODO-completed.md`).
- Inventory answers name the sub-bag, use the STL/3MF object names with a plain description, and cite photos by file name and mat coordinates; keep the storage table, the filing plan and the item rows consistent.

## Photos and zips from the user (standing rule, 2026-11-21)
- The user takes photos for the agent's reference; Google Photos bundles them in zips. Process them autonomously, never ask what to do with them: look at every photo at least once (extract in the scratchpad, never in the repo), write what they show into the relevant `kb/` note, then delete the zip and the loose files. Keep a photo only when it documents the build for the end user: convert to a small lossless `.jxl` (about 0.5-0.7 MB) in `docs/img/` with a dated descriptive name and reference it from a doc. No `inbox/` folders, nothing left in the repo root.

## Previews of printed parts (standing rule, 2026-11-21)
- When slicing, state for every plate which object is which and whether objects are meant to touch or stay separate; leave a previewable file for each part or plate (STL is fine, the final format must be named per part) so the user can see what the print should look like before assembly. Before saving each G-code, compare the `EXCLUDE_OBJECT_DEFINE` polygons for overlaps (objects meant to be separate must not overlap: the 2026-11-21 rider pair did) and fix the arrangement with spacing of at least 3 mm.

## Chat endings (2026-11-22)
- Do not say that nothing is committed at the end of a reply (the user knows; he commits himself).

## Assembly-step realism (2026-11-22)
- The 50 um stainless strip: the first real cut took about 50 knife passes with a ruler against a scribed line, not the 3-4 passes the docs had claimed; the strip guide is only a scribing aid. The strip came out about 58 mm x 4.2 mm with a shallow lengthwise knife groove (from his photos); only one strip was cut (the user cuts the spare when needed). Judge such tolerances from the user's photos and say what the photo cannot show. Check wording in `assembly.md` against the CAD (`balance.py`) before telling the user how to do a step: the old damper text said 'flat face toward the vane' for a disc that has two equivalent faces; the pockets are open on the far face with a 0.6 mm lip on the vane side and a foam-tape cap holds the disc.

## Strip, damper and handle facts (2026-11-22)
- Scissors work for the 50 um strip after scoring the line with the knife (the user cut the 58 mm length that way); damper discs sit snug against the 0.6 mm lip and attract their partner across the slot, so the foam-tape cap is optional. The hacksaw handle takes four M3x14 pan-head screws (stainless GB818, 50 in stock, `SCREWS + NUTS`) into 3 mm pilots in the body, no nuts or washers (fixtures.py HANDLE_SCREWS). Do not insist on a photo to prove the discs are in: the user's word is enough.
- Lesson (2026-11-28): convert photos with pillow_jxl imported (the lab-hw venv has it; plain Pillow has no JXL) and delete the zip only after the .jxl exists (check the file, do not chain with ';').
- 2026-11-29: photos of the user's own build state go to `docs/img/*.jxl` (cropped, lossless); `docs/img/k1_nozzle_residue_2026-11-28.jxl` is tracked in git like the other images but only `kb/printing_state.md` refers to it (printer diagnostics, not assembly); the user decides whether to keep it tracked.
- 2026-11-29: the user ran `git rm --cached` on `docs/img/k1_nozzle_residue_2026-11-28.jxl` (printer diagnostic only; the file stays on disk and is referenced by `kb/printing_state.md`, so it shows as untracked until the user deletes it or git-ignores it; do not touch). New photo conversions: `docs/img/base_feet_taped_2026-11-29.jxl` (feet under the base, 461 KB) and `docs/img/ground_wire_candidate_2026-11-29.jxl` (the Dupont jumper on the cutting mat beside the ruler, 642 KB; pin to pin about 24.5 cm, white insulated stranded-looking wire, male pins both ends; the 1.3 mm insulation fit is still to be checked by the user).
- 2026-11-29 (night): the user's soldering iron tip is oxidised (no tip tinner or brass wool in stock; the advice is solder-load and wipe on the sponge, then solder wick, then the spare tip). A tip-clean line sits on `TODO-arcticoder.md`; drop it once they report it done. Photo downscaling: a 3695 x 3070 JPEG cropped to the subject and reduced to one third stays lossless at about 0.7 MB.
- 2026-11-29: assembly.md 5.2's 'two blocks' were never specified; they are unprinted bench items. Model z origin is the base underside (base 6 mm thick), arm board z 20-80 (so its bottom edge is 14 mm above the base top face, top edge 74 mm above it), the upper clamp stack's bottom edge at z 110, flag at z 50 (`balance.py` ZA0/ZA1, Z_UP0).
- 2026-11-29 (night): the user could not align the arm by hand while tightening the lower clamp (two hands needed for the nuts; photo showed the arm hanging but the strip and board not lined up, upper-clamp nuts on the board's -y face). Fix: printed `fixture_arm_cradle` (fixtures.py), assembly.md 5.2 rewritten around it; the earlier 'two blocks of bench items' advice is superseded. Cradle assumptions to verify on first use: slot 1.4 mm fits the 1.2 mm board (ribs 0.25), floor 14 mm = natural hanging height (strip free length 30 mm), cradle clear of the vane holder (x 47-63) and electrode bracket (x 68-92).
- 2026-11-29 (night): the user rejected my printed hacksaw handle (`fixture_hacksaw_handle_*`) and supplied the Printables model 24406 (3MF files; downloaded files live outside the repo in `~/.orcaslicer-mcp/models/printables_24406/`, originals and Zone.Identifier stubs removed from the repo root). Do not design hacksaw handles. Model facts read from the mesh: handle 151.3 x 40 x 20 mm, one blade slot 14 mm wide x 1.6 mm thick through its length (made for 12.7 mm x 0.65 mm blades; our 6 x 0.8 mm blade sits loose in it and is held only by the thumbscrews' clamping force: slide it to sit under both screws), two threaded vertical bores (about 8 mm) near each end taking the thumbscrews; screws 27.8 x 25 x 19.5 mm with a three-lobe knob. The 3MF's own orientation prints the handle upright (slot vertical, so no bridging); Orca keeps that orientation on import. Sliced in the same session: handle + two screws on one plate, spaced apart (the arrange step put a screw's bounding box over the handle's). If the clamp does not hold the 0.8 mm blade, ask the user before adding any shim.
- 2026-11-30 (planned): user feedback: the printed handles were wasted filament; reuse them. The arm cradle is now two `fixture_hacksaw_handle_body` parts (the first and the 2026-11-29 one; assumed both exist) glued around a 130 x 14 x 1.4 mm printed floor strip (fixtures.py `arm_cradle_floor`; the earlier standalone `arm_cradle` and its STL are deleted). Geometry: bodies stand on their old y faces (130 x 22), flat old undersides (130 x 24, vertical walls 24 tall) face each other; the strip fills the gap to 14 mm, so the slot is 1.4 mm wide, 10 mm deep, floor 14 mm above the base top; footprint about 130 x 45 mm centred under the arm (x -65..65; the vane holder, mounted later in step 6, would collide with the +y cheek at x 47-63 only if fitted first, and its damper holder y >= 26 clears the cheeks' y <= 23). The Printables handle's slot was narrowed by adding three overlapping filler boxes to its mesh (mesh union left to the slicer); the blade pins (1 mm x 5 mm, 3 mm from the ends) cannot enter the 0.95 mm channel, so the clamped end's pin must be clipped. The thumbscrews' tips are about 7.2 mm across; the channel is 7.6 mm wide so they can reach the blade.
- 2026-11-30: the user keeps the two printed handle bodies in the bag `BUILDS IN PROGRESS` (a top-level bag for assemblies under construction; also logged in lab/docs/inventory.md). The blade pins pull out with needle-nose pliers (they were seated loosely), so the old 'pin hooks into the handle' design idea was never load-bearing; the narrowed Printables channel (0.95 mm) works only with the pin of the clamped end removed. Never design hacksaw handles again; reuse printed parts only when they would otherwise be wasted or are disposable (never take one the user may still need), and adapt third-party models. Split long prints into plates that fit one evening window (150 min minus about 9-13 min of start-up, 10 % margin). After a power cut check that OrcaSlicer's presets have not reverted (`get_config` with a `keys` list, not the full dump). Zone.Identifier stubs next to downloaded files are named `file:Zone.Identifier` (a colon), so `*.Zone.Identifier` globs miss them.

- 2026-12-04: the user's arm-cradle preview (photo `docs/img/arm_cradle_unglued_preview_2026-12-04.jxl`, original deleted): two red handle bodies and the black arm board with the sensor bracket's prongs at upper left; I could not read the flag finger's height or the gap between the bodies from it, so I asked for numbers (TODO-BLOCKED). Two AliExpress manuals (tip cleaner, CR927) were generic text with no new data; deleted. Soldering: the oxidised tip is retired in a bag (oxidation at room temperature in a closed bag is slow: leaving it is harmless), the spare is in the iron, 5 tips are on order.
