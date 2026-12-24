# Session handoff — chat 24, 2026-12-20 (replace at each handoff; do not append)

## State
- **2026-12-23 (chat 24; newest):** soldering is available again (new tinned tip); RP2040-Zero headers soldered (done). Next for the user: bring-up `docs/bringup.md` 0-1 (preparation rewritten for the Zero), then the print (bracket approved, then vise; heat/start only when the user says so). The Dec 23 07:00-14:30 window passed with no print started by the agent; the next window is the user's to name.
- **2026-12-20 (chat 24; overrides the Dec 12 print plan below):** the Dec 12 window did not happen; the next is Dec 23 07:00-14:30. The user looked at `docs/img/readout_preview.jxl` (made by `hardware/balance/render_readout.py`) and `docs/img/apparatus.jxl` and APPROVED the new `sensor_bracket` print (2026-12-21 message). All other printed STLs match the model; only the bracket needs a reprint. If the bracket is declined or changed, the vise needs a NORMAL-start re-slice (`kb/printing_state.md`). Saw guide: binned by the user, its screws were never fitted. Tips and the tip cleaner arrived: tips fit, the cleaner is plated iron wire (no magnet test; the user spares tips instead); filed in `SOLDERING`. Pencil and yellow multi-tool pen moved to the blue tool box (lab/docs/inventory.md, 'Blue box'). The 2026-12-15 audit's four items are closed (netlists regenerated, 282 pm/rtHz and 47 kohm figures propagated). Ballast: weigh-and-measure method in assembly.md 2.
- **2026-12-08 (chat 23 final; read first, overrides older lines below):** Electronics policy: circuits of this complexity go to JLC PCBA, about C$100 a month, nothing bought before January 2027; simple breadboard or soldering work is fine. Readout designed on fab boards: `hardware/instrument/optics_panel/` (70 x 70 mm panel, LED head, photodiode head, device card; DRC clean; recipe `ORDER.md`; estimate C$65-85 is not a quote; January order plus a pack of at least four 4-pin JST-SH cables from AliExpress; the sensor-head panel `heads_panel/` follows later). TIA is 47 kohm / 220 pF (C1603), 14 uA photocurrent is a geometry estimate, readout 282 pm/rtHz, total unchanged at 0.108 nN per 1000 s. New `sensor_bracket` (same foot holes; the November one cannot take the boards; swap procedure in assembly.md 4.4-4.5). Card is 1.35 g by estimate, so `params.py` moving mass 50.0 g, I 2.347e-4, ballast solves to 9.3 g; the rod is 9.8 mm, so the ballast is filed to 10.0 g (assembly.md section 2, vise method). The breadboard lock-in/optical readout are shelved (lab Deferred). The −x wall goes in end for end (assembly.md 9.4). Calipers read 0.1 mm +/-0.2 (measurements in `kb/project_workflow_notes.md` 2026-12-08). Saw guide retired (bin it). PRINT WINDOW (moved: see the 2026-12-20 line) was Sat Dec 12 07:00-12:30: `balance_p27_sensor_bracket_20261208.gcode` (24 min, normal start about 07:05) then `balance_p28_mini_vise_20261208.gcode` (3 h 33, fast start after plate swap and warm re-mesh about 08:05; done about 11:40); grey is loaded; heat/start only when the user says so; clock-time looks in `kb/printing_state.md`. Vise STLs in `third_party/mini_vise/` (gitignored, CC BY-NC). Repository audit of 2026-12-08 closed. User's list: RP2040-Zero headers, bring-up, the print, bracket swap, ballast to 10.0 g, trim, bin the saw guide.
- **Repo is now `open-torsion-balance`** (renamed from spurious-force-balance on 2026-11-23/25 by `gh repo rename`; fresh clone at `~/Code/python/open-torsion-balance`, in `lab/lab.code-workspace`; the user kept the old folder as `~/Code/python/spurious-force-balance.bak`; old name replaced in live text everywhere except the `history.md` files). Git identity set in the clone; commits 847c970 and 10ba3ad were rewritten to the user's identity and force-pushed (now 7886066, 2b7f93c). Scope: a general torsion balance for small forces in air with a measurement-to-metrology loop; the spurious-force study is the first campaign (`docs/scope_and_rename.md`, approved by the user; second acceptance claim fixed: non-air terms below the measured floor and floor within 1/3-3 x the model, plus a lid-lifted air test).
- **Campaign loop (`docs/campaign_loop.md`, approved):** run purposes calibration/control/claim, per-run-type gates, rule D (drive-correlated witnesses dropped from gates and regression, set fixed in advance and checked on pooled controls), rule F (gates frozen per epoch after its T0), rule P, epochs = hardware states, lead geometry gets its own kappa/zeta run, provenance tables in `hardware/balance/campaign/` (empty; `config.json`: raw files `~/data/open-torsion-balance/raw`, backup `/mnt/d/open-torsion-balance-data/raw_backup`). Implemented: `hardware/instrument/host/slowdemod.py` (+ `test_slowdemod.py`, in the instrument smoke test; high-pass cut-off is f_mod/3), the logger's `--manifest`/`--bench` check, provenance smoke checks. Waits on the first T0 record (TODO-BLOCKED): the campaign writer and gate thresholds.
- **Upgrade study:** `hardware/balance/material_study.py --terms` (air is 98 % of the total in air; frame path PLA to FR4 halves the total only in vacuum; then floor tilt/acceleration via `COM_OFFSET` limit) and `eddy_vane_sim.py` (sheet-current solver: plain pad c = 5.2e-2 N s/m, 0.56x the no-return-path value so zeta may be about 0.22, not 0.40; slits only lower damping; `DAMPING_RATIO` unchanged until A5 step 4). Details in `kb/balance_design_notes.md`.
- **Orders and arrivals:** JLC `main_board` (placed 2026-11-18, Economic PCBA, U7 not placed, US$150.32) ARRIVED 2026-11-30: 2 assembled boards and 3 bare PCBs (photos looked at: nothing visibly wrong; details in `kb/fab_ordering_notes.md`; one photo kept as `docs/img/main_board_pcba_front_2026-11-30.jxl`; filed by the user in `BALANCE MATERIALS` / `FAB BOARDS`); import charges CA$32.97 were paid 2026-11-27. All MECHANICAL fab boards are in hand; the optical readout boards are now the January `optics_panel` order (TODO-BLOCKED). Next for the electronics: `docs/bringup.md` sections 0-1 (user's list). Safety glasses (`CUT + FILE`) and the 1/2/5/10/20 g set (`CALIBRATION`, away from the N42 discs; weighed 2026-11-27, nominal at 0.1 g; diameters wait for the digital calipers, not the ruler) arrived 2026-11-26. LR44 cells estimated 2026-12-04 08:30-12:30, promised no later than 2027-01-13 (remind the user to measure the strip, ballast and weight diameters then). No purchases proposed (spend-shy).
- **Printing, state 2026-12-08:** all enclosure plates are printed and stored; Saturday's two plates are sliced (see above). The printer is off. The K1 (Moonraker 192.168.1.73, the router reassigns it: scan the subnet if silent) needs a power-on at the start of any future window: the first print is a NORMAL start (a fast start crashes Klipper into Shutdown; wsl runbook sections K and L); a colour swap purge is documented in the runbook (G28 sets the target to 135 C: send `M109 S225` after homing ends, raise Z to 60 mm so the user can see the strand). After an OrcaSlicer relaunch the presets are stock: re-apply the overrides in `kb/printing_state.md` before slicing.
- **Hacksaw blade:** pinned, 6 x 0.8 x 153.5 mm, sawtooth; the teeth face whichever way it is laid (a choice, not an unknown: push cut = teeth away from the handle).
- **Torsion strip:** one cut and bagged `TORSION STRIP`; a spare is cut just in time. Damper discs seated.
- **Photos and zips from the user:** look at every one once, write findings to the KB, delete the zip and loose files; never ask. **Previews:** name objects, say whether they touch, leave previewable STLs. Do not announce "nothing is committed".
- **Assembly (user's list and blocked list):** DONE by the user: ground wire (logged in lab/docs/inventory.md, installed), upper clamp (5.1), arm cradle and lower clamp (5.2-5.3, 2026-12-05; cradle taped, stored in `JIGS`; the fault was the strip's orientation, now spelled out in assembly.md 5.2: wide 14 mm faces against the bodies). The arm hangs on the bare board; it touches the top prong (cause unmeasured: see the 2026-12-05 entry in `kb/project_workflow_notes.md`). NEXT for the user: after the Saturday print, swap the bracket (4.4), cut the ballast in the vise to 10.0 g with the Printables handle (assembly.md 2; report mass, length, thumbscrew hold, tooth direction), then step 6 (a spare copper pad stands in for the device card until January), then the trim (step 7); main board bring-up (`docs/bringup.md` sections 0-1) needs the RP2040-Zero headers soldered first. A user's step reference (e.g. assembly.md:49-51) means exactly those lines; do not widen it. Frame (step 4) is done (base on four taped feet, no rocking, bracket edge crack pre-existing). Never design hacksaw handles (rejected twice); reuse printed parts only when they would otherwise be wasted or are disposable, and adapt third-party models; no throwaway prints. Write assembly orientations as face-against-face, never "on its edge" (that wording caused the cradle fault).

## Files that carry the state

`docs/TODO-arcticoder.md` (user tasks: RP2040-Zero headers, bring-up, Saturday print, bracket swap, ballast cut, trim, bin the saw guide, plus the en-route list), `docs/TODO-agent.md` (0 lines), `docs/TODO-BLOCKED.md` (January and later orders, ballast/card mass entry, campaign writer/firmware/analysis items), `docs/TODO-backlog.md`, `docs/TODO-completed.md` (newest first; add dated entries at the top of the list).

## Standing rules (see `kb/project_workflow_notes.md`)

TODO-agent.md must be 0 lines at the end of every chat (do startable work; truly blocked items go to TODO-BLOCKED.md with the condition). Never commit; propose no purchases; never add a Claude co-author in lab/open-torsion-balance commits. No quotes of the user, no tone descriptions. No tracking numbers, long order numbers, card digits, names or addresses in files or chat; never print secrets. Never state a JLC price that is not from the user, a capture or a page read through the app. Say only what the transcript shows. One order per day is the user's own limit (the agent cannot enforce it, only read order dates in the JLC list). Electronics of any complexity go to JLC PCBA, about C$100 a month (2026-12-08); never EasyEDA/Spark. JLC: the BOM/CPL page of a draft is not an order (the agent may read it and upload there); Save to cart, Secure Checkout and claiming coupons are done only when the user says so in that message (done for the main-board order and the Black Friday coupons); never submit, pay or accept terms. Coupons: one per order; read the payment page, not the cart, before judging them. No printing below 8 C outdoors (the user decides print days); heat and print only on the user's explicit request in that message ("go", "begin the load sequence", "start the print" count). Clock-time visual checks only (no camera, door shut, user cannot hear it). Slicing and print prep only on Sonnet or better. Monitor notices that arrive as system events are not the user's messages. Spools live in a sealed freezer bag on a roller (no humidity advice). Park the head at about X200 Y110 for loading. The earlier rule about not asking obvious questions in print windows was removed by the user: ask when something is unclear.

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
        route on 2026-11-01 (shelved; never offer EasyEDA, Spark, its MCP or the validator again). From 2026-12-08 about C$100 a month on
        orders, none before January 2027: circuits of the readout's complexity go to JLC PCBA.
        State (2026-12-08, chat 23; the 2026-12-05 detail below stands unless this sentence overrides it: the readout is now the January optics_panel order with a new sensor_bracket, Saturday Dec 12 07:00-12:30 prints the bracket then the mini vise, the ballast is filed to 10.0 g in the vise, calipers read 0.1 mm, and the saw guide is retired): the main board (WP5, 120 x 90 mm, 4 layers; 5 PCBs + 2 Economic PCBA boards,
        LIS2DW12 (U7) left off the BOM and CPL; total US$150.32) ARRIVED 2026-11-30 (import charges CA$32.97 paid
        2026-11-27): 2 assembled boards and 3 bare PCBs, filed by the user in `BALANCE MATERIALS` / `FAB BOARDS`; photos
        looked at (nothing visibly wrong). JLC takes ONE coupon per order; unused flash coupons ran to 2026-12-03
        (lab/docs/jlc/coupons.md). All fab boards are in hand (arm, elec_board, clamp_ground, clamp_plate, main
        board). Next for the electronics: docs/bringup.md sections 0-1 on one assembled board (skip the LIS2DW12
        check). The device card (24 x 16 mm FR4, 10 ohm 1 W) is on the January optics_panel; a spare copper pad stands in until then. The safety glasses and the
        1/2/5/10/20 g weight set arrived 2026-11-26 (glasses in CUT + FILE, set in CALIBRATION, away from the
        damper magnets; weighed 2026-11-27: all nominal at 0.1 g; I measure the diameters with the digital
        calipers later). The calipers work (LR44 cells arrived 2026-12-07; 0.1 mm resolution, so ask for one decimal). I cut one torsion
        strip (a spare is cut just in time), seated the damper discs, prepared the ground wire and clamped the
        strip in the head's upper clamp (assembly.md 5.1) and, on 2026-12-05, hung the arm (5.2-5.3) with the bare board (no
        ballast, vane holder or device card). The arm cradle (two printed handle bodies taped, not glued, around the
        printed 14 x 1.4 mm floor strip stood upright with its wide faces against the bodies) is finished and stored in `JIGS`.
        The bare board still touches the sensor bracket's top prong after careful re-hangs: unmeasured, possibly tilt (an
        unbalanced centre of mass) or yaw (torsion head); judge clearances only after step 6 and the trim in step 7. The brass
        ballast cut waits on me (Printables hacksaw handle, printed vise from Saturday's print). I rejected the
        handles you designed twice: never design handles, never propose throwaway prints.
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
        docs/print-session-runbook.md sections E-L, the K1 note). Printing: every enclosure plate is printed
        (the last two, red lid_1_b and grey py_b, on 2026-12-05; py_b was the fast start after lid_1_b's normal start in the
        same boot; the colour-swap purge notes are in the runbook and the K1 note). Printed overall: plate 1, the small plate,
        the gantry, all four posts with bars, the strip guide, two calibration riders, the four wall strips, two lid strips,
        the base, two hacksaw handle bodies (now the arm cradle's cheeks), the cradle floor strip, the Printables handle
        and thumbscrews, four base feet, the four red lid tiles and the grey wall plates (nx, ny, px, py, a and b each).
        The next print window, which the user names (Dec 12 did not happen and Dec 23 07:00-14:30 passed with no print started by the agent; the user approved the bracket on 2026-12-21 after seeing docs/img/readout_preview.jxl), prints balance_p27 (sensor bracket, normal start) then balance_p28 (mini vise, fast start after a plate swap and warm re-mesh); the printer is off until then. Every window starts with a power-on, so the first print is always
        the normal start (the fast start crashes the K1 after a power-on). After an OrcaSlicer relaunch (for example after a power cut) its
        presets are stock again: re-apply the overrides recorded in docs/kb/printing_state.md before slicing.
      - Inventory: my bags are `ELECTRONICS` (inner labelled bags), `BALANCE MATERIALS`, `HAND TOOLS`,
        `BENCH + FASTENERS` and `BUILDS IN PROGRESS` (assemblies under construction; empty of the cradle parts now), each with named sub-bags (filing plan in lab/docs/inventory.md; sorted). The finished arm cradle is in `JIGS`, the grey `py_b` and the other plates in `ENCLOSURE PRINTS`. When
        something arrives, tell me the sub-bag, name parts by their STL/3MF object names (not shorthand) and
        quote photo items by file name plus mat coordinates. Ordinary jumpers are never
        inventoried, but the jumper I converted into the ground wire (assembly.md 5.0) is logged: it is installed on the
        balance, and if I take the balance apart it goes in `BALANCE MATERIALS` / `CABLES`. My tool photos are not a full tool list: ask me
        when a tool is not listed.
    Constraints: simple breadboard or soldering work is fine, circuits of any complexity go to JLC PCBA (2026-12-08); I do tin the ends of wires; fab boards use only JLC's machine-placed SMT parts; USB power, under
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
