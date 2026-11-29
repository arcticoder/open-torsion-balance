# KB: the torsion balance — design findings, numbers, and the checks that guard them

Audience: future LLM sessions. State of 2026-10-24. Everything is in `hardware/balance/` (`params.py` holds the numbers, `balance.py` the CAD, `boards.py` the FR4 boards, `fixtures.py` the
printed jigs, `smoke_test.py` the checks, `model.py` + `tools/force_noise_budget.py` the physics). User-facing build steps: `docs/assembly.md`; the fabrication decisions: `docs/fabrication.md`.

## What it is

A torsion balance whose arm swings in a horizontal plane: a 200 x 60 x 1.2 mm FR4 board stands on edge and hangs from its top edge by a taut 4 mm x 50 um x 30 mm stainless strip. Goal (G1, confirmed
2026-10-23): quantify, on an open low-cost balance in air, the spurious forces that dominate small-thrust measurements: the Lorentz force of supply-lead currents in the ambient field and the
thermal and convective forces of a dissipating device, with the noise floor, calibration constant and drift characterized; claim: resolve 0.4 nN or better (5 sigma on 20 nN) in 1000 s.

## Numbers (from `params.py`/`model.py`; rerun `python3 tools/force_noise_budget.py`)

- Torsion constant 450 uN*m/rad (thin strip plus the tension term), moving mass 51.5 g, inertia 2.47e-4 kg*m^2, resonance 0.215 Hz, k_eff = kappa/l^2 = 0.045 N/m (1 uN moves the flag 22 um).
- Measured at 0.05 Hz with a lock-in; one 1000 s measurement resolves 0.108 nN (1 sigma): conditional GO. Terms (nN/sqrt(Hz)): air currents 4.80 (assumed 1 mm/s fluctuation; the verdict flips at 4 mm/s),
  PLA frame to sensor 0.63, floor acceleration 0.21 and tilt 0.20 through a 0.2 mm centre-of-mass offset, FR4 arm expansion 0.13, damper Brownian 0.021, stray magnetic 0.020, readout 0.006 (146 pm/sqrt(Hz)).
- Anchors the model reproduces (checked in `force_noise_budget.py anchors()`): Soni & Roy, Rev. Sci. Instrum. 84, 095103 (2013) torsion constant, 5 nm to 0.012 uN, 1.5 um drift to 3.6 uN; the
  cryogenic balance of arXiv:2206.02890 (resonance 7.05 mHz, decay 16.7 to 24.6 days, Eq. 1 thermal torque).
- Arm length barely moves the resolution (0.108 / 0.109 / 0.112 nN at 100 / 75 / 50 mm half-length), but shortening is not free: the damper weakens to zeta 0.10 per pad at 75 mm.

## Findings that shaped the design (each is guarded by a smoke check)

1. **No permanent magnet on the arm.** One N42 6 x 3 mm disc is 0.089 A*m^2: about 7 nN/sqrt(Hz) of field-noise force. Masses on the arm are brass, 304 stainless or plastic; steel would carry an induced moment above the allowed 1e-4 A*m^2.
2. **Damper.** The ten N42 discs are radially magnetized (poles on the curved side) per the listing; the user's phone-compass test was inconclusive (see handoff), so the CAD holds both layouts
   (`MAGNET_MAGNETIZATION`). Eddy damping is c = sigma t integral(Bz^2 dA) over the vane [assume low magnetic Reynolds number; good to about a factor of two] with the magpylib field; the earlier
   analytic estimate (on-axis field uniform over the disc) overstated damping about 1.6x. One 20 x 20 x 0.3 mm copper pad gives zeta 0.40 (diametric, four discs on edge, 1.4 mm to the vane
   mid-plane); two pads 0.81; the axial layout 0.43 / 0.86. Pads stack to tune. Damping rises with (vane radius / arm length)^2.
3. **Centre-of-mass tilt.** The arm tilts by (centre-of-mass offset) / (hang below the strip's lower end). The printed 20 mm arm hung 15 mm (66 mrad per mm); the 60 mm board hangs 32 mm (31 mrad
   per mm). Clearances (vane to disc 1.1 mm over 55 mm, flag to prong 3 mm over 108 mm) allow about 20 mrad, so offset must be trimmed below about 0.6 mm; the budget assumes 0.2 mm. Untrimmed errors reach
   about 2.7 mm worst case (ballast length +-0.5 mm: 0.58; device card +-1 g: 1.96; printed holder +-15%: 0.16), so a bench trim is required: spare copper pads on the board's face (1.9 mm each at the
   end) and sliding the ballast rod along y.
4. **Zero adjustment.** The electrodes' 1 mm gap allows only +-0.4 degrees; a hand-clamped strip sits several degrees off. A torsion head (printed disc in the gantry bore carrying the upper clamp; two M3
   push-push screws on a 26 mm lever, 1.1 degrees per turn, +-5 degrees reachable) zeroes the arm before the fixed electrode is set with a 1.00 mm gauge.
5. **No PLA in the strip's clamping loop.** Self-tapped screws in PLA relax; every clamp part is FR4 or steel, with through-bolts and nuts. A smoke check fails if a printed part enters the loop.
6. **Device heating.** A 16 x 24 mm FR4 card in still air (10 W/m^2/K) rises 65 K/0.5 W (130 K/W). FR4 Tg is about 130 C [verify at order]; the rule is card temperature at most Tg minus 40 K, so the device power is capped at
   0.5 W (224 mA through the 10 ohm card; 300 mA through 2.2 ohm is only 0.2 W). PLA near a hot device would creep with its power, the very effect being measured.
7. **Electrostatic calibration plates.** 20 x 8 mm ENIG pads, 1.0 mm gap at 80 mm; F = eps0 A V^2 / (2 d^2): 5.7 uN at 40 V; around a 40 V bias 283 nN/V (1 mV = 0.28 nN). The moving pad is grounded through the strip (no lead
   on the arm, no moment); the fixed pad sits in a grounded ENIG guard so the effective area is the pad's. The absolute scale is transferred from known weights (1 mg is 9.8 uN). The plate driver is limited to under 23 V here
   (50 V DC repo line). The gap is an effective parameter fitted in calibration.
8. **Enclosure** (the biggest noise lever): six uncut 2 mm 150 x 250 mm acrylic sheets, four identical pinwheel walls (inner span 248 mm, 150 mm tall) plus a two-sheet lid on printed shelves; slots shimmed with 0.3 mm foam tape.
   Printed clear PETG was rejected (panels exceed the 220 mm bed; the home printer is PLA only).
9. **Strip.** Hand-cut with a printed guide; stiffness is calibrated from the measured period. The quality factor and drift are measured in A5; fallback is a photo-etched strip.

## Collision/geometry checks (all in `balance.py`/`smoke_test.py`)

Nothing collides over +-1.5 degrees of arm swing (+-0.4 degrees at the electrode pair; the head +-5 degrees in the gantry); no unintended fixed or moving overlaps; enclosure clearance 12 mm
(rule: at least 10); the strip's lower clamp, upper clamp and arm board are FR4/steel; every fastener is owned except washers and stainless nuts; the board outlines and hole positions equal the CAD's.
Past defects found by these checks: counterweight pocket vs bracket, vane tip vs holder, arm edge vs fixed electrode, a nut at the vane's height, a 6.0 mm nut ring larger than a hex pocket's inscribed circle.

## Superseded (do not reintroduce)

The printed 20 mm arm, flag tab, vane holder with a copper foil route, steel ballast, 3 mm acrylic panels, a 1 mm copper vane, the 0.3 mm vane at ZETA 0.6, printed clamp halves with self-tapped
screws, and the foil-tape plates.

## Added 2026-10-28

- The magnets are axial (twist test 2026-10-26): the damper uses flat round pockets, damping 0.43 per pad (0.86 with two); `balance_design_notes` text above that mentions the on-edge cradles describes the unused diametric option.
- The arm's first bending mode with its loads is about 36 Hz (`hardware/balance/material_study.py`); FR4 stays (decided 2026-10-28 on the user's quote), thickness 1.2 mm, finish HASL.
- A labelled picture of the whole apparatus (arm 208 mm, 250 x 250 x 200 mm acrylic box) is `docs/img/apparatus.jxl` (`render_labeled.py`). The user asked why the arm is so long compared with pictures of torsion balances: see the open question in `session_handoff.md`.


## Printed enclosure proposal (2026-11-12, `hardware/balance/enclosure_printed.py`, not yet in `balance.py`)
- The user prefers printing to six acrylic sheets (cost). Same posts and slots; each 250 mm wall = 148 mm plate + printed H strip (2 mm web, 4 mm insertion, cheeks 1.2 mm inside / 2.5 mm outside to keep the 10 mm clearance) + 100 mm plate (a stock 100 x 150 x 2 mm acrylic window on the -y wall if wanted). On the x walls the strip's inner cheek and web stop below the lid shelves (they collided). Lid: four 124 x 150 tiles and two flat strips. No overlaps with the balance (checked). PLA 455 cm3 if every plate is 2 mm solid.
- Infill does not help a 2 mm plate (see `kb/printing_state.md`); thickness does: 1.2 mm skins with a 2 mm rim on the slot edges is the recommended form (to be added after the user's go-ahead). Opaque walls also keep room light off the optical readout.
- Colours: one colour per plate; grey walls (about 930 g on the grey spool), red lid (about 840 g), black strips.

## Printed enclosure: DECIDED 2026-11-12 (user: printed, 1.2 mm plates with a 2 mm rim, no window)
- `params.ENCL_PRINTED = True`; `balance.panel_cut_list` is empty; `smoke_test.py` checks the printed set (18 pieces: 8 wall plates, 4 wall strips, 4 lid tiles, 2 lid strips; every piece fits the 220 mm bed; solid volume 377 cm3). Geometry in `enclosure_printed.py`: wall plate 1.2 mm with a 2.0 mm x 6 mm rim on both vertical edges (fills the 2.8 mm post slot with the foam shim and the strip's slot); lid tiles stay 2.0 mm. Estimated print (from slices of a 124 x 150 plate: 1.2 mm 39 min / 21.5 g, 2 mm 57-63 min / 28-32 g): wall plates 148 x 150 about 46 min / 26 g x4, 100 x 150 about 31 min / 17 g x4, strips about 12 min / 5 g x6, lid tiles about 58 min / 30 g x4: about 10 h and 320 g in total, about 9 windows of 75 min. Colours: grey walls (about 930 g spool), red lid (about 840 g), black strips and the rest.
- To do when the frame is printed: slice per window (one plate may hold an A wall plate plus two strips, about 70 min; two 100 mm plates about 62 min), then `assembly.md`/`fabrication.md` wording.

- SHELVED 2026-11-13: the ballast is cut with a junior hacksaw in the saw guide (brass rod, 15 mm plus 0.5 mm), not with the Dremel cut-off wheel, so the Dremel chop stand is not designed. Kept for reference only: Dremel 3000 nose (photo `docs/img/dremel_nose_threads.jxl`): housing thread 19 mm OD, 3 turns at about 2.1 mm pitch (3/4 in - 12 UN), 10 mm tall; spindle thread 8 mm with about 0.56 mm pitch under the collet.
- Hacksaw handle (2026-11-13, `fixtures.hacksaw_handle`, approved by the user over a Printables frame): pad-saw handle for the 150 x 6 x 0.4 mm 24T blades (hole positions unknown): the blade's end lies in a 6.3 x 0.30 mm groove (shallower than the 0.4 mm blade, so the 6 mm cover crushes it 0.1 mm), an end stop takes the push stroke, four M3 x 14 screws self-tap pilots in the body (8 mm of thread), about 95 mm of blade runs in the saw guide's 1.4 mm kerf slot. No bow frame because PLA creeps under tension. Body 130 x 24 x 22 mm, cover 62 x 24 x 6 mm; smoke checks pass; sliced as `balance_p9` (72 min, 39.5 g). Untested with a real blade: first check that the blade holds under hand pressure.
- Ballast decision 2026-11-13: the 10 x 100 mm brass rod (non-magnetic, the balance's requirement) stays the ballast; a ready-made 10 g stainless weight was not pursued (fit and magnetism would both need checking, and the rod is already owned).

- 2026-11-22 hacksaw handle FAILED its blade check: the 2026-11-10 blades are pinned (a permanent cross pin at each end, about 5 mm long and about 1.3 mm thick judged from a photo against a 10 mm mat grid; no hole in the blade), which the AliExpress listing photos showed but its text did not; the flat-blade clamp design (`fixtures.hacksaw_handle`: groove under a 6 mm cover, four M3x14) leaves the cover propped open by the pin, the blade gives about 1 mm along its length and wiggles sideways. The blade looks only about 1-2 mm wide in the photo, not the 6 mm assumed. Lesson: ask the user for photos or the blade style before designing around a bought part; a dimension taken from a listing's text alone is a guess. Next: the user measures a blade (TODO-arcticoder task 3), then a hook-pocket handle; the brass cut stays blocked until it holds the blade. The photo was looked at and deleted.

- 2026-11-23 hacksaw handle REDESIGNED from the user's measurements (photos looked at and deleted): blade 6 mm wide, about 0.8 mm thick (not 0.4), about 153.5 mm long, sawtooth, a pin of about 1 mm diameter and 5 mm overall length through the blade's thickness (perpendicular to the blade face, about 2.1 mm proud each side) 3 mm from each end, no holes, a slightly bowed blade. `fixtures.hacksaw_handle`: groove 6.3 x 0.9 mm (blade laid in from above), a 1.4 mm blind hole under the groove in the body and one in the cover for the pin's two ends, so the pin hooks the handle (the first design clamped a flat 0.4 mm blade by crush and was propped open by the pin). STLs regenerated by a one-off export of `hacksaw_handle()` (running `balance.py` deletes the printed-enclosure STLs). Untested: pin bearing in PLA (about 2.5 mm2 per side, expect fine for hand sawing), the 1.4 mm kerf slot against the tooth set (unknown; the blade is 0.8 mm), blade bow. Tooth direction is NOT an open question: the blade is symmetric along its length, so the teeth face whichever way the handle is laid (user's correction 2026-11-23; do not list it as unknown). Choose push-cut: teeth away from the handle. The saw guide's 6.x mm groove is unchanged. Torsion strip: one cut and hung later; a spare is cut just in time (user's choice: sheet stays in stock, no reason to cut early).

## 2026-11-23 upgrade study (chat 19)

- `hardware/balance/material_study.py --terms` recomputes `model.force_terms()` per stage (it restores params afterwards; smoke-checked). Results at the params.py assumptions: air 4.80 nN/rtHz is 98 % of the total in air; a frame-path swap (PLA 70 ppm/K to FR4 14) changes the total by under 1 % in air but halves it in vacuum (0.705 to 0.340); after vacuum plus an FR4 frame the limits are floor acceleration 0.206 and floor tilt 0.202 (both through `COM_OFFSET`, a trim/geometry lever, not a material one), then arm and frame temperature 0.126 each. Arm material alone only moves the 0.126 term (Al 0.207, PLA 0.612). Vacuum row = air term set to 0 (residual gas, radiometer force not modelled: a lower bound). Air term is linear in `AIR_AREA` in the model (flag plus device mount, 20 cm2); the linearity is the model's assumption, unverified. Transfer coefficients now: frame 315 nN/K, arm 63 nN/K, tilt 1.0 nN/urad, floor 103 nN per mm/s^2, magnetic 1 nN/uT: the injected-signal tests measure these.
- `hardware/balance/eddy_vane_sim.py`: sheet-current (resistor network) solver on the magpylib Bz of the real discs, vane moving along y. Plain 0.3 mm pad: c = 5.2e-2 N s/m, 0.56x of the no-return-path value (9.3e-2) that `model.eddy_damping_field` uses, so zeta may be about 0.22, not 0.40, if the sketch is right (assumptions: low magnetic Reynolds number, no back-action, grid converged to 0.2 %). Relative results: one slit along y 0.67x, one across 0.91x, 1 mm holes at 3 mm pitch 0.78x, four-slit combs 0.13-0.15x (the pad is the maximum: slits only lower damping, a tuning knob downward; pads stack upward). A 35 um copper layer is 0.12x the 0.3 mm pad. Not validated: A5 step 4 measures zeta with the plain pad first. `params.DAMPING_RATIO` is NOT changed.
- Ideas judged: PCB metamaterials do not apply at 0.05 Hz (wavelength and eddy-shielding arguments); the vane pattern is the one simulable, testable idea; perforated or heavy-copper enclosure panels need a thermal/flow model first (no model exists; the air term's 1 mm/s is an assumption A5 measures). Details of the loop that tests them: `docs/campaign_loop.md`.
- Hacksaw blade teeth: the blade is symmetric along its length, so the teeth face whichever way the handle is laid; it is a choice (push cut: teeth away from the handle), not an unknown. Do not list it as one.

- 2026-11-28 base screw heads: `balance.py`'s feet take M3x12 screws from below through the base (clearance holes, no counterbore), so heads (2 mm) and washers (0.5 mm) stand 2.5 mm below the base underside, clustered within about 50 mm of the centre; found by the user at assembly step 4. Fix without reprinting the base: four `fixture_base_foot` discs (22 x 5 mm) taped at (+-80, +-80) mm (clear of every hole and of the rear corners that lifted 2 mm in the print), foam tape on both faces. A later CAD revision could counterbore the base's underside (6 mm thick: 3 mm deep, 6 mm wide pockets) instead.

- 2026-11-28 sensor bracket overhang (user, assembly step 4): `sensor_bracket`'s foot flange spans x = -112..-102 mm but the base edge is at x = -109 (BASE_HALF 109, arm half-length L = 100, bracket at -L-12..-L-2), so the flange hangs 3 mm over the -x edge and its two screw holes (x = -107, y = 31 and 49) sit only 2.0 mm from the edge: a 0.3 mm skin between each 3.4 mm hole and the edge (less than one printed perimeter; the holes are effectively open notches). Photo `docs/img/sensor_bracket_overhang_2026-11-28.jxl`. It works mechanically (the 7 mm washer still bears on 5.5 mm of base, the load is two small boards) but the edge can crack. Position is fixed by the arm length, so the bracket cannot move inboard. Future CAD fix: extend the flange inboard (x = -112..-88) with holes at about x = -95 and drill two 3.4 mm holes in the printed base there, or make the base 220 x 220 (only 1 mm more). The gantry's first fitting was turned the wrong way and was rotated 90 degrees by the user; the `damper_holder` went on without a problem.
