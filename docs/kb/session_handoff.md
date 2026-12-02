# Session handoff — chat 21 final, 2026-11-30 night (replace at each handoff; do not append)

## State
- **Repo is now `open-torsion-balance`** (renamed from spurious-force-balance on 2026-11-23/25 by `gh repo rename`; fresh clone at `~/Code/python/open-torsion-balance`, in `lab/lab.code-workspace`; the user kept the old folder as `~/Code/python/spurious-force-balance.bak`; old name replaced in live text everywhere except the `history.md` files). Git identity set in the clone; commits 847c970 and 10ba3ad were rewritten to the user's identity and force-pushed (now 7886066, 2b7f93c). Scope: a general torsion balance for small forces in air with a measurement-to-metrology loop; the spurious-force study is the first campaign (`docs/scope_and_rename.md`, approved by the user; second acceptance claim fixed: non-air terms below the measured floor and floor within 1/3-3 x the model, plus a lid-lifted air test).
- **Campaign loop (`docs/campaign_loop.md`, approved):** run purposes calibration/control/claim, per-run-type gates, rule D (drive-correlated witnesses dropped from gates and regression, set fixed in advance and checked on pooled controls), rule F (gates frozen per epoch after its T0), rule P, epochs = hardware states, lead geometry gets its own kappa/zeta run, provenance tables in `hardware/balance/campaign/` (empty; `config.json`: raw files `~/data/open-torsion-balance/raw`, backup `/mnt/d/open-torsion-balance-data/raw_backup`). Implemented: `hardware/instrument/host/slowdemod.py` (+ `test_slowdemod.py`, in the instrument smoke test; high-pass cut-off is f_mod/3), the logger's `--manifest`/`--bench` check, provenance smoke checks. Waits on the first T0 record (TODO-BLOCKED): the campaign writer and gate thresholds.
- **Upgrade study:** `hardware/balance/material_study.py --terms` (air is 98 % of the total in air; frame path PLA to FR4 halves the total only in vacuum; then floor tilt/acceleration via `COM_OFFSET` limit) and `eddy_vane_sim.py` (sheet-current solver: plain pad c = 5.2e-2 N s/m, 0.56x the no-return-path value so zeta may be about 0.22, not 0.40; slits only lower damping; `DAMPING_RATIO` unchanged until A5 step 4). Details in `kb/balance_design_notes.md`.
- **Orders and arrivals:** JLC `main_board` (placed 2026-11-18, Economic PCBA, U7 not placed, US$150.32) ARRIVED 2026-11-30: 2 assembled boards and 3 bare PCBs (photos looked at: nothing visibly wrong; details in `kb/fab_ordering_notes.md`; one photo kept as `docs/img/main_board_pcba_front_2026-11-30.jxl`; filed by the user in `BALANCE MATERIALS` / `FAB BOARDS`); import charges CA$32.97 were paid 2026-11-27. All fab boards are now in hand. Next for the electronics: `docs/bringup.md` sections 0-1 (user's list). Safety glasses (`CUT + FILE`) and the 1/2/5/10/20 g set (`CALIBRATION`, away from the N42 discs; weighed 2026-11-27, nominal at 0.1 g; diameters wait for the digital calipers, not the ruler) arrived 2026-11-26. LR44 cells estimated 2026-12-04 08:30-12:30, promised no later than 2027-01-13 (remind the user to measure the strip, ballast and weight diameters then). No purchases proposed (spend-shy).
- **Printing, state 2026-11-30:** printed overall: plate 1, small plate, gantry, four posts with bars, strip guide, two riders, four wall strips, two lid strips, first (obsolete) handle and the 2026-11-29 handle (both bodies kept in `BUILDS IN PROGRESS`, now meant for the arm cradle), four feet, the base, red `lid_0_a`, grey `nx_a`, `ny_a`, `nx_b`, `ny_b` (together, one corner lifted slightly, both fine), `px_a`, `px_b`, `py_a`. The Nov 30 window was cancelled (power cut). Booked (user; re-planned 2026-12-01): Dec 1 19:30-22:00 red: `fixture_arm_cradle_floor` p22 (8 min), Printables thumbscrews p23b (19 min), red `lid_0_b` p24 (76 min); Dec 2 19:30-22:00 red: Printables handle p23a (119 min, narrowed blade channel); Dec 3 red `lid_1_a` (slice Dec 2). Not scheduled: grey `py_b` (p17), `lid_1_a`, `lid_1_b` (slice the day before a window). Every window starts after a power-on: the first upload is a NORMAL start (a fast start crashes Klipper into Shutdown; wsl runbook sections K and L); a plate that was lifted needs a warm re-mesh before a fast start; a mesh that repeats odd after a nozzle wipe means debris under the plate. Moonraker may be silent for about a minute after power-on. After an OrcaSlicer relaunch the presets are stock: re-apply the overrides in `kb/printing_state.md` (2026-11-30 entry) before slicing.
- **Hacksaw blade:** pinned, 6 x 0.8 x 153.5 mm, sawtooth; the teeth face whichever way it is laid (a choice, not an unknown: push cut = teeth away from the handle).
- **Torsion strip:** one cut and bagged `TORSION STRIP`; a spare is cut just in time. Damper discs seated.
- **Photos and zips from the user:** look at every one once, write findings to the KB, delete the zip and loose files; never ask. **Previews:** name objects, say whether they touch, leave previewable STLs. Do not announce "nothing is committed".
- **Assembly (user's list and blocked list):** Dec 2: floor strip printed, then the user glues the arm cradle (two printed handle bodies from `BUILDS IN PROGRESS` around the strip, assembly.md 5.2) and hangs the arm (5.2-5.3); Dec 3: the Printables handle (pins already pulled out by the user), then its grip test, the brass cut (assembly.md 2) and step 6 (ballast, vane holder, device card). Done: ground wire (logged in lab/docs/inventory.md, installed, not bagged; home on disassembly `BALANCE MATERIALS` / `CABLES`) and the upper clamp (5.1): the photo `docs/img/strip_hung_ground_wire_2026-11-29.jxl` shows the strip hanging loose with no arm. A user's step reference (e.g. assembly.md:49-51) means exactly those lines; do not widen it. Frame (step 4) is done (base on four taped feet, no rocking, bracket edge crack pre-existing). The user's soldering tip is oxidised (re-tin item on their list; buy nothing). Never design hacksaw handles (rejected twice); reuse printed parts only when they would otherwise be wasted or are disposable, and adapt third-party models; no throwaway prints.

## Files that carry the state

`docs/TODO-arcticoder.md` (user tasks: the Dec 2 and Dec 3 print windows, main board bring-up, re-tin the soldering tip, plus the en-route list), `docs/TODO-agent.md` (0 lines), `docs/TODO-BLOCKED.md` (print remainder, caliper reminder, base CAD fixes, firmware/analysis items), `docs/TODO-backlog.md`, `docs/TODO-completed.md` (newest first).

## Standing rules (see `kb/project_workflow_notes.md`)

TODO-agent.md must be 0 lines at the end of every chat (do startable work; truly blocked items go to TODO-BLOCKED.md with the condition). Never commit; propose no purchases; never add a Claude co-author in lab/open-torsion-balance commits. No quotes of the user, no tone descriptions. No tracking numbers, long order numbers, card digits, names or addresses in files or chat; never print secrets. Never state a JLC price that is not from the user, a capture or a page read through the app. Say only what the transcript shows. One order per day is the user's own limit (the agent cannot enforce it, only read order dates in the JLC list). No hand-built electronics; never EasyEDA/Spark. JLC: the BOM/CPL page of a draft is not an order (the agent may read it and upload there); Save to cart, Secure Checkout and claiming coupons are done only when the user says so in that message (done for the main-board order and the Black Friday coupons); never submit, pay or accept terms. Coupons: one per order; read the payment page, not the cart, before judging them. No printing below 8 C outdoors (the user decides print days); heat and print only on the user's explicit request in that message ("go", "begin the load sequence", "start the print" count). Clock-time visual checks only (no camera, door shut, user cannot hear it). Slicing and print prep only on Sonnet or better. Monitor notices that arrive as system events are not the user's messages. Spools live in a sealed freezer bag on a roller (no humidity advice). Park the head at about X200 Y110 for loading. The earlier rule about not asking obvious questions in print windows was removed by the user: ask when something is unclear.

## Context block for the next chat (paste this)

    I'm building a small experimental-physics lab across two repos, both open in this workspace.
      - lab (github.com/arcticoder/lab): reusable bench instruments — Raspberry Pi Pico/RP2040 circuits with
        SPICE netlists, breadboard guides and pass/fail smoke tests — plus the shared parts inventory and
        order ledger (docs/inventory.md, docs/orders.md), my filament stock and tools (docs/inventory.md,
        "Filament" and "Tools", including a Dremel 3000), the storage-bag filing plan (docs/inventory.md,
        "Filing plan"; photos in docs/img/tools_bags_2026-11-20/) and my JLC account notes (docs/jlc/:
        coupons read from my account, captures and reads of JLC's quote pages,
        docs/kb/jlc_account_and_quotes.md).
      - open-torsion-balance (github.com/arcticoder/open-torsion-balance, renamed from spurious-force-balance;
        the old folder survives as spurious-force-balance.bak, ignore it): an open, low-cost torsion balance for
        measuring small forces in air, with a documented loop that feeds each campaign's calibration data back
        into the instrument's metrology (docs/campaign_loop.md, docs/scope_and_rename.md; both approved). The
        first campaign quantifies the spurious forces (supply-lead Lorentz forces, heating, convection) that
        dominate small-thrust measurements; the next ones are materials and geometry for the frame and damper,
        chosen by simulation (hardware/balance/material_study.py --terms, eddy_vane_sim.py) and checked by
        injected-signal transfer coefficients. Printable mechanics (CadQuery), FR4 fab boards for the arm and
        electrodes, a force-noise model, and JLCPCB-assembled RP2040 electronics (KiCad 9, SKiDL, ngspice,
        MicroPython firmware tested on the host). KiCad/SKiDL is the design source: I dropped the EasyEDA/Spark
        route on 2026-11-01 (shelved; never offer EasyEDA, Spark, its MCP or the validator again). No more
        hand-built electronics: the instrument is fab-assembled boards.
        State (2026-11-30, chat 21): the main board (WP5, 120 x 90 mm, 4 layers; 5 PCBs + 2 Economic PCBA boards,
        LIS2DW12 (U7) left off the BOM and CPL; total US$150.32) ARRIVED 2026-11-30 (import charges CA$32.97 paid
        2026-11-27): 2 assembled boards and 3 bare PCBs, filed by the user in `BALANCE MATERIALS` / `FAB BOARDS`; photos
        looked at (nothing visibly wrong). JLC takes ONE coupon per order; unused flash coupons ran to 2026-12-03
        (lab/docs/jlc/coupons.md). All fab boards are in hand (arm, elec_board, clamp_ground, clamp_plate, main
        board). Next for the electronics: docs/bringup.md sections 0-1 on one assembled board (skip the LIS2DW12
        check). The device card (16 x 24 mm FR4, 10 ohm, only for the lead-current runs) has no design and is not
        in the main order; a spare elec_board stands in as dummy mass (TODO-backlog). The safety glasses and the
        1/2/5/10/20 g weight set arrived 2026-11-26 (glasses in CUT + FILE, set in CALIBRATION, away from the
        damper magnets; weighed 2026-11-27: all nominal at 0.1 g; I measure the diameters with the digital
        calipers later). The LR44 cells for the calipers are estimated 2026-12-04 08:30-12:30 (promised no later
        than 2027-01-13; remind me to measure the strip, ballast and weight diameters then). I cut one torsion
        strip (a spare is cut just in time), seated the damper discs, prepared the ground wire and clamped the
        strip in the head's upper clamp (assembly.md 5.1; the arm is not hung). The arm cradle is two of my
        printed handle bodies (bag `BUILDS IN PROGRESS`) glued around a printed 14 x 1.4 mm floor strip; the brass
        ballast waits on the Printables hacksaw handle (narrowed blade channel; I pulled the blade pins out with
        pliers). I rejected the handles you designed twice: never design handles, never propose throwaway prints.
        The enclosure is decided: printed PLA plates (1.2 mm plate flush with the outside face, 2 mm rim, no
        window; grey walls, red lid, black strips). The assembly gates are in docs/kb/build_dependency_graph.md
        (tell me when assembly can start). Campaign design (approved): calibration/control/claim runs,
        per-run-type gates, epochs for hardware states, provenance tables in hardware/balance/campaign/ (raw files
        ~/data/open-torsion-balance/raw, backup on D:); slowdemod.py and the logger's manifest check exist; the
        campaign writer waits on the first noise record. I am spend-shy: propose no purchases or carts; work with
        stock and printed parts. Git: my commits are under my identity; never put a Claude co-author trailer on
        any commit.
      - Printing: the K1-FA35 is on my balcony with the door shut and I work in the office: there is no camera
        and I cannot hear it, so give me clock-time visual checks, never audible ones (on the normal start the
        first layer is about 9-11 min after the upload, on the fast start 3-5 min). At the first-layer, corner and halfway looks I message you only if something goes wrong; read Moonraker
        at those times yourself. I will not print below 8 C
        outdoors and I watch the weather myself: I tell you when a print day starts (do not track or ask for
        temperatures). I plug it in, switch it on and feed the filament you advise (spools live in a large
        sealed freezer bag on a separate holder, not on the printer); you run heating, homing and starting only
        when I say so in that message. Slicing only on Sonnet or better. The agent drives OrcaSlicer (2.5.0
        flatpak, API on 13130) and the K1 through MCP and Moonraker (wsl workspace: connection notes,
        docs/print-session-runbook.md sections E-L, the K1 note). Printed so far: plate 1, the small plate, the gantry, all four posts with their bars, the strip guide, two
        calibration riders, the four wall strips, two lid strips, the base, two hacksaw handle bodies (now the arm
        cradle's cheeks), four base feet, red lid tile lid_0_a and the grey wall plates nx_a, ny_a, nx_b, ny_b,
        px_a, px_b and py_a. My windows: Dec 2 19:30-22:00 (red: cradle floor strip p22, Printables thumbscrews
        p23b, lid tile lid_0_b p24, all sliced) and Dec 3 19:30-22:00 (red: Printables handle p23a, sliced); py_b
        (grey) and the lid tiles lid_1_a and lid_1_b have no window yet. Every window starts with a power-on, so
        the first print is always the normal start (the fast start crashes the K1 after a power-on); a warm
        re-mesh is for a second print or a mesh I doubt. If a mesh looks odd after a nozzle wipe, I will lift the
        plate and check under it. After an OrcaSlicer relaunch (for example after a power cut) its presets are
        stock again: re-apply the overrides recorded in docs/kb/printing_state.md before slicing.
      - Inventory: my bags are `ELECTRONICS` (inner labelled bags), `BALANCE MATERIALS`, `HAND TOOLS`,
        `BENCH + FASTENERS` and `BUILDS IN PROGRESS` (assemblies under construction: the two printed handle bodies), each with named sub-bags (filing plan in lab/docs/inventory.md; sorted). When
        something arrives, tell me the sub-bag, name parts by their STL/3MF object names (not shorthand) and
        quote photo items by file name plus mat coordinates. Ordinary jumpers are never
        inventoried, but the jumper I converted into the ground wire (assembly.md 5.0) is logged: it is installed on the
        balance, and if I take the balance apart it goes in `BALANCE MATERIALS` / `CABLES`. My tool photos are not a full tool list: ask me
        when a tool is not listed.
    Constraints: no hand-built instrument electronics (I do tin the ends of wires); fab boards use only JLC's machine-placed SMT parts; USB power, under
    50 V DC / 30 V AC; PLA only on my Creality K1; AliExpress for stock parts when I decide to buy (no
    single-item shipping fees), JLC PCB/PCBA/3DP/CNC when fabrication beats buying and cutting by hand; design to
    stock sizes. I'm in Canada and JLC prices on my account are in CAD on the cart and in USD on order pages. I
    will not pay a shipping premium for a tiny order, and I dislike courier customs fees.
    JLC quote, BOM/CPL, cart, message, coupon and order pages can be read and driven through my JLCONE desktop app
    when I launch it with --remote-debugging-port=9222 (recipe and gotchas in lab/docs/kb/jlc_account_and_quotes.md:
    only trust a dialog with a visible bounding box, click with Input.dispatchMouseEvent and check with a
    screenshot; an already open orders tab shows stale text until it is reloaded): text reads, paced clicks,
    uploads of this repo's own Gerber, BOM and CPL files (a draft's BOM/CPL page is not an order). Never call
    JLC's API, never touch the cookies, never accept terms for me, never submit or pay; Save to cart, Secure
    Checkout and claiming coupons only when I say so in that message: I approve and pay, and I place at most one
    order per day. Treat any JLC price not from my words, my captures or a page read through the app as an
    estimate. Never put parcel tracking numbers, long JLC order numbers, card digits, my name or address, or
    secrets in chat or files (they are redacted in the markdown files). Only say you did something if the
    transcript shows it (do not say notes are written before they are).
    docs/history.md is my chat transcript: never append to it (I paste the full summary myself), don't edit
    existing text, and don't use it as an analysis source unless I name lines to read. Pictures are lossless
    .jxl (keep them small, about 0.5-0.7 MB; the large tool-bag JPEGs are git-ignored); .jxl and .eprj2 are Git
    LFS (the .eprj2 is leftover from the dropped route; I decide whether to keep it). Photos and zips I send
    are for you: look at each, record what matters in the KB, then delete or convert them yourself, and never
    leave them lying in a repo or ask me what to do with them. When you slice, tell me which object is which
    and whether parts are meant to touch, and leave previewable STL files. Don't commit anything in these repos:
    I stage and commit everything after each chat, and you don't need to tell me nothing is committed.
    Workflow: docs/TODO-agent.md is the agent's own list and must be empty (0 lines) at the end of every chat:
    do startable items, move truly blocked ones to TODO-BLOCKED.md with the exact condition (TODO-backlog.md and
    TODO-completed.md sit beside it). My hands-on tasks live in docs/TODO-arcticoder.md as separately numbered
    tasks for me only (actions only, one-line justifications; internal notes go in docs/kb); any task or decision
    you give me in chat goes there too. Keep docs/kb/*.md (LLM-only notes) up to date with discoveries. Don't
    quote me or describe how I said things in files or chat. Watch for deals only; buy nothing unless I ask.
    Start by reading docs/kb/README.md and docs/kb/session_handoff.md in open-torsion-balance, then
    lab/docs/kb/README.md and lab/docs/kb/jlc_account_and_quotes.md. Then continue from
    docs/TODO-arcticoder.md, docs/TODO-BLOCKED.md and my feedback below.

    ## Read first

    Both `docs/kb/README.md` files, `lab/docs/kb/jlc_account_and_quotes.md` (last sections), `docs/kb/printing_state.md`, `docs/kb/build_dependency_graph.md`, `docs/campaign_loop.md`, `hardware/instrument/fab/ORDER.md`, `docs/TODO-arcticoder.md`, `docs/TODO-BLOCKED.md`, `~/Code/sysadmin/wsl/docs/kb/apps/k1-moonraker.md` and `~/Code/sysadmin/wsl/docs/print-session-runbook.md` for the printer side.
