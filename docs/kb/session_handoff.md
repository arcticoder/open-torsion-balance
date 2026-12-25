# Session handoff — chat 24 final, 2026-12-24 (replace at each handoff; do not append)

Edit this file only when the user is switching chats and asks.

## State

- **Balance mechanics:** frame built; strip hung with the bare arm board (2026-12-05), which touches the sensor bracket's top prong (cause unmeasured; judge clearances after `assembly.md` step 6 and the trim). Every enclosure plate is printed. The arm cradle is in `JIGS`.
- **Printing:** Dec 25 13:30-16:30: `balance_p27_sensor_bracket_20261208.gcode` (normal start) then `balance_p29_vise_body_20261224.gcode` (fast start). `balance_p30_vise_small_parts_20261224.gcode` (2 h 4) needs a later window. The user approved the new bracket after seeing `docs/img/readout_preview.jxl`. Whether the Dec 25 prints happened is for the user to say. Grey is loaded. The K1's Moonraker is at 192.168.1.73 (the router reassigns it: scan the subnet if silent).
- **After the prints:** swap the bracket (`assembly.md` 4.4), cut the ballast in the vise to 10.0 g (needs both vise plates; 15.2-15.8 mm of the 9.8 mm rod), fit the moving parts with a spare copper pad as the device card, trim.
- **Main board bring-up (`docs/bringup.md`):** preparation 1 (MicroPython on the RP2040-Zero) and 2 (resistance rig, short reads about 29 ohm) done; 3 (TL431A voltage calibration) and 4 (soldered shunt cable) not done. Section 0 step 1 (visual) passed; next is step 2: points A, B, C to G of `docs/img/main_board_probe_points.jxl`.
- **Electronics orders:** nothing en route. January 2027: the readout panel `hardware/instrument/optics_panel/ORDER.md` plus at least four 4-pin JST-SH cables (TODO-BLOCKED); sensor-head panel February or later. Nothing goes on the user's order list before the user says so.
- **Soldering** works again (new tinned tip). The GY-521 and ADS1115 header bridges can be cleared when a build needs them.
- **Repo audits:** cloud Opus instances push findings into `docs/TODO-agent.md`. All items up to the `f9fa539..9d29d3a` audit are closed.

## Files that carry the state

`docs/TODO-arcticoder.md` (user tasks: bring-up 0-1, Dec 25 print, bracket swap, ballast, trim, lock-in teardown), `docs/TODO-agent.md` (0 lines at the end of chat 24), `docs/TODO-BLOCKED.md`, `docs/TODO-backlog.md`, `docs/TODO-completed.md` (newest first).

## Standing rules

- Start with `git fetch` and `git status -sb` in open-torsion-balance and lab. `docs/TODO-agent.md` must be 0 lines at the end of every chat: do startable items, move blocked ones to TODO-BLOCKED.md with the condition.
- Never commit or push. Never add a Claude co-author in lab or open-torsion-balance commits.
- `TODO-arcticoder.md` holds only the user's actions, numbered, with one-line reasons; any task or decision the user gives in chat goes there.
- No quotes of the user and no tone descriptions in files or chat. No tracking numbers, long order numbers, card digits, names or addresses; never print secrets.
- Report only what the transcript or the user shows. Check a photo, file or board before guessing. Never state a JLC price that is not from the user, a capture or a page read.
- Propose no purchases. About C$100 a month on orders, nothing before January 2027; one order per day (the user's limit). Never submit or pay; Save to cart, checkout and coupons only when told in that message. EasyEDA/Spark is never offered.
- Circuits of the readout's complexity go to JLC PCBA; breadboard and simple soldering are fine.
- Printing: not below 8 C (the user picks the days); heat and print only on the user's word in that message; clock-time visual checks only; slicing only on Sonnet or better; before a revised part is printed, show it in place (`render_readout.py` is the pattern).
- `docs/history.md` is the user's transcript: never append or edit; read only lines the user names.
- Photos and zips: look, record in the KB, delete or convert to `.jxl`; never ask what to do with them.

## Context block for the next chat (paste this)

    I'm building a small experimental-physics lab across two repos, both open in this workspace.
      - lab (github.com/arcticoder/lab): reusable bench instruments (Raspberry Pi Pico/RP2040 circuits with
        SPICE netlists, breadboard guides and pass/fail smoke tests) plus the shared parts inventory and order
        ledger (docs/inventory.md, docs/orders.md, docs/parts_reference.md), filament and tools, the storage-bag
        filing plan and my JLC account notes (docs/jlc/, docs/kb/jlc_account_and_quotes.md).
      - open-torsion-balance (github.com/arcticoder/open-torsion-balance, formerly spurious-force-balance; ignore
        the old .bak folder): an open, low-cost torsion balance for small forces in air with a
        measurement-to-metrology loop (docs/campaign_loop.md, docs/scope_and_rename.md, both approved). First
        campaign: the spurious forces that dominate small-thrust measurements. Printable mechanics (CadQuery),
        FR4 fab boards, a force-noise model, JLCPCB-assembled RP2040 electronics (KiCad 9, SKiDL, ngspice,
        MicroPython).
    Where things stand (end of chat 24, 2026-12-24): the frame is built and the bare arm hangs. Dec 25
    13:30-16:30 prints the new sensor bracket then the mini vise's large body; the other five vise parts need a
    later window. Then: bracket swap, ballast filed to 10.0 g in the vise, moving parts, trim. The main board
    (arrived, visual check passed) is at docs/bringup.md section 0 step 2; my measuring tool is the RP2040-Zero
    (headers soldered, kept off the breadboard with male-to-female jumpers). Nothing is en route; the next order
    is the readout panel in January 2027.
    Constraints: USB power, under 50 V DC / 30 V AC; breadboard and simple soldering are fine (I solder and
    desolder), circuits of any complexity go to JLC PCBA with machine-placed SMT parts; PLA only on my Creality
    K1; AliExpress for stock parts when I decide to buy (no single-item shipping fees); design to stock sizes;
    about C$100 a month on orders, none before January 2027; I am spend-shy, so propose no purchases or carts.
    I'm in Canada; JLC cart prices are CAD, order pages USD. I will not pay a shipping premium for a tiny order
    and I dislike courier customs fees. JLC pages can be read and driven through my JLCONE app when I launch it
    with --remote-debugging-port=9222 (lab/docs/kb/jlc_account_and_quotes.md): never call the API, touch cookies,
    accept terms, submit or pay; Save to cart, checkout and coupons only when I say so in that message; at most
    one order a day. I dropped EasyEDA/Spark for good: never offer it.
    Printing: the K1 is on my balcony with the door shut and I work in the office: no camera and I cannot hear
    it, so give me clock-time visual checks. I will not print below 8 C and I watch the weather: I tell you the
    print day. I plug it in and switch it on; you heat, home and start only when I say so in that message, and
    you read Moonraker at the check times (I message you only if something looks wrong). The first print after
    power-on uses the normal start (a fast start crashes it). Slicing only on Sonnet or better; say which object
    is which and whether parts touch, and show me a revised part in place before I print it. The agent drives
    OrcaSlicer and the K1 (~/Code/sysadmin/wsl: docs/print-session-runbook.md, docs/kb/apps/); Orca presets are
    stock after a relaunch.
    Inventory: bags ELECTRONICS, BALANCE MATERIALS, HAND TOOLS, BENCH + FASTENERS, BUILDS IN PROGRESS, each with
    sub-bags, some also with loose parts (PRINTER), plus my blue tool box. Jumper wires are never inventoried.
    Tell me the sub-bag when something arrives and name printed parts by their STL names. Ask when a tool is not
    listed.
    Working rules: git fetch first (cloud Opus audits add items to docs/TODO-agent.md). TODO-agent.md must be
    empty (0 lines) at the end of every chat: do what is startable, move blocked items to TODO-BLOCKED.md with
    the condition. My hands-on tasks live in docs/TODO-arcticoder.md, numbered, actions with one-line reasons;
    put my tasks and decisions there. Keep docs/kb/*.md (notes for you, not for me) current; user-facing docs go
    in docs/ and README.md. Update docs/kb/session_handoff.md only when I am switching chats and ask. Don't
    commit; my commits are under my identity with no Claude co-author. Don't quote me or describe how I said
    things. No tracking numbers, long order numbers, card digits, names or addresses anywhere. docs/history.md is
    my chat transcript: never edit it, and read only lines I name. Pictures are lossless .jxl (about 0.5-0.8 MB);
    photos I send are for you: record what matters, then delete or convert them. Only say you did something if
    you did it.
    Start by reading docs/kb/README.md and docs/kb/session_handoff.md in open-torsion-balance, then
    lab/docs/kb/README.md. Then continue from docs/TODO-arcticoder.md, docs/TODO-BLOCKED.md and my feedback
    below.

## Read first (next session)

Both `docs/kb/README.md` files, `docs/kb/printing_state.md` (top), `docs/kb/build_dependency_graph.md`, `docs/bringup.md`, `docs/TODO-arcticoder.md`, `docs/TODO-BLOCKED.md`; for printing also `~/Code/sysadmin/wsl/docs/print-session-runbook.md` and `docs/kb/apps/`; for JLC, `lab/docs/kb/jlc_account_and_quotes.md`.
