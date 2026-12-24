# Building the balance

Steps for the first (A5) prototype, in order. The arm, the clamp plates and the fixed electrode are FR4 boards from JLCPCB
([fabrication.md](fabrication.md), [boards/fab/ORDER.md](../hardware/balance/boards/fab/ORDER.md)); everything fixed is printed in PLA. Numbers come from
`hardware/balance/` (`python balance.py` prints the ones that depend on the design). Fasteners, from the holes in the CAD: 8 × M3×12, 8 × M3×14 and 8 × M3×10 pan head
screws; 18 carbon-steel M3 nuts and 10 stainless (304) ones (the stainless ones are on the moving arm); 24 washers. The hacksaw handle takes none (its two thumbscrews are printed).

Terms: the arm board stands on edge. Its **+y face** has the strip contact and the moving electrode (the faces of the board are marked on the silkscreen); its **−y face** carries the device card.

## 1. Print

All of these from `hardware/balance/cad/`, PLA, 3 walls, about 30% infill, 0.2 mm layers: `base`, `gantry`, `head`, `sensor_bracket`, `damper_holder`, `elec_bracket`,
`vane_holder`, the four `encl_post_*` with their `encl_post_*_bar` corner bars, the four `encl_shelf_*`, the enclosure plates and strips (`encl_print_*`), the vise for the ballast cut (Printables model 165590), and the jigs `fixture_strip_guide`, `fixture_gap_gauge`, and two `fixture_cal_rider` clips for the calibration (procedures.md B.1).
The slicer settings (and the faults to fix in the loaded `balance.3mf`) are in [print_requirements.md](print_requirements.md).
Largest part: the gantry, 132 × 102 × 50 mm. Lay the gantry on its side. The only moving printed part is `vane_holder` (about 0.6 g); no other printed part is in the
strip's clamping loop, so print variations don't shift the balance.

## 2. Cut the materials

**Strip (4 mm × 58 mm from the 0.05 mm sheet).** Lay the sheet on a flat board, butt a straight (factory) edge against the ridge under `fixture_strip_guide`, hold the guide
down with your free hand, and scribe the cut line with a sharp craft-knife blade down the slot, its side against the slot's far wall: the guide only marks the line 4.00 mm from the ridge (one light pass). Then remove the guide and cut along the line, either with the knife and the steel rule pressed on the line, or with scissors after the knife scoring (the user cut the 58 mm length that way: scoring first keeps the scissors on the line; cut so the strip stays flat and the waste is the piece that curls). The 50 µm stainless sheet takes many passes (about 50 on the first strip, on the cutting mat); a fresh blade, light pressure and a hard flat board under the foil (a soft mat lets the foil dimple under the blade) help, and the blade must not wander off the rule: a stray scored line along the strip is a flaw. Then cut across at 58 mm the same way. Run a fine file lightly along both long edges (kinked or burred edges add friction in the strip), and
handle it by the ends: a crease ruins it. Hold each finished strip against a light and check that no groove runs along its length. Cut two strips; the second is a spare.

**Saw guide: retired (2026-12-07).** `fixture_saw_guide_base` and `fixture_saw_guide_plate` do not clamp the rod and are not used: the rod sits in the bore with clearance all round and nothing pushes on it, so the guide cannot react a hacksaw's push and pull. The ballast is cut in a vise (below).

**Ballast (brass, 10 mm rod).** Before the first stroke, three checks on the rod (it is unbranded marketplace stock: the alloy is unverified). (1) **Magnet check:** touch a spare N42 disc from `MISC` (not one of the seated damper discs) to the rod: solid brass does not attract it; if it sticks, the rod is brass-plated steel, which dulls the blade and needs slower strokes (and is magnetic, so it would pull on the damper discs: stop and tell me). (2) **Wipe it down:** machining oil or an anti-tarnish lacquer is common; wipe the rod with a paper towel and dish soap or rubbing alcohol so it does not slip in the vise. (3) **Lead:** free-machining brass often holds 1-3.5 % lead. Sawing makes coarse shavings, not fumes, so cutting indoors is fine: work over a sheet of paper so every shaving is caught and binned, wash your hands afterwards, and file the sawn face slowly over the paper (filing makes finer dust than sawing; a dust mask is the answer if you have one, otherwise file with short strokes and wipe the dust up with a damp paper towel, never blow it off). The ballast stays inside the instrument and touches nothing you drink or eat from. Wear safety glasses for the whole cut and the filing; brass chips fly. **The rod measures 9.8 mm, so the ballast is made to mass, not length: 10.0 g on the 0.1 g scale** (about 15.6 mm of this rod). Step 7's trim takes up what is left over; with the real device card it may later come down to about 9.3 g (14.6 mm).

**The vise** (Printables model 165590): body, sliding jaw carrier, screw, U-shaped clip and two jaws; put it together as the pictures on the model's page show. Load path: the screw gives the clamping force, friction on the two jaw faces holds the rod against the stroke, and the vise rests on the bench under your free hand (it has no bench clamp). If the rod turns or slides under a light stroke, stop and tighten; do not carry on with a loose rod.

1. Mark a line all the way round the rod 16.5 mm from one end (calipers and a fine marker): the extra is for the kerf and filing.
2. Clamp the long part of the rod between the jaws, with the 16.5 mm end sticking out past the jaws' side and the line 3-5 mm clear of them.
3. Saw just on the long-rod side of the line, with the blade in the Printables handle (teeth away from the handle; light pressure on the push, none on the return). At about a third of the way through, loosen, turn the rod a quarter turn, tighten and carry on, so the cut stays straight.
4. Weigh the sawn piece and measure its length: the ratio is the rod's grams per millimetre (the estimate is 0.64 g/mm; brass is 8.4-8.7 g/cm³ and the rod 9.8 mm, so 10.0 g is 15.2-15.8 mm; even a diameter off by the calipers' ±0.2 mm gives only 14.6-16.4 mm, inside the 16.5 mm mark). The target length is 10.0 g divided by that ratio. File the sawn face flat, weighing as you go, until the piece reads 10.0 g. It must pass through the arm board's 10.2 mm hole.

**Vane.** The 20 × 20 × 0.3 mm copper pad is used uncut: it lies in the vane holder's slot (a second pad on top doubles the damping); a 3 × 6 mm piece of foam tape on its
inner end holds it flat.

## 3. The damper

The four N42 discs go flat in the round pockets, two above and two below the vane's slot (the twist test of 2026-10-26 showed they are magnetized through the flat faces: `MAGNET_MAGNETIZATION = "axial"`).
Each pocket is open on the face away from the vane and has a 0.6 mm lip with a 4.6 mm window on the vane side, so a disc dropped in from the open face rests on the lip. The discs are magnetized through their two flat faces, which are equivalent: there is no "flat" side and either face may go toward the vane. Put the two discs on the same side of the slot in the same way and orient the upper and lower disc of each pair so they attract each other across the slot (you feel it as they go in). Push each disc all the way in until it rests on the lip. The foam-tape cap over the open face is optional insurance: a snug disc held onto its lip by the attraction to its partner across the slot will not fall out, and the tape only matters if a steel object or a magnet comes near the open face (keep the nickel-plated weight set away). Keep steel tools away from loose discs. (If another batch of discs turns out to be
magnetized across the diameter, set `MAGNET_MAGNETIZATION = "diametric"` and rerun `balance.py` for the on-edge cradles.)

## 4. Frame

1. Bolt `gantry` (4 screws), `sensor_bracket` (2) and `damper_holder` (2) to the base with M3×12 screws from below into the nuts captured in each foot's flange (a washer under each head). The heads and washers stand 2.5 mm proud of the base's underside (photo `docs/img/base_underside_screw_heads_2026-11-28.jxl`), so the base must not rest on them: tape one printed `fixture_base_foot` disc (22 x 5 mm, one piece of double-sided foam tape per disc: one adhesive face on the disc, the other on the base; never stack two pieces) under each corner region (80 mm from the centre in x and y, 29 mm in from each corner) and stand the base on the four discs. Do the screws first, the discs after.
2. Lay the `head` disc into the gantry's bore (its carrier block goes down through the ledge hole, its lever tab into the pocket on the +x side). Fit an M3×14 screw with a washer
   into each side of the gantry's +x extension, threaded through the nut captured there, and wind both until their tips just touch the tab. Zero is where the two screws hold the tab midway.
   (Close-up of the head's holes and these screws: `docs/img/fasteners.jxl`; the head's two holes take the upper clamp bolts' tips, not nuts.)
3. Leave `elec_bracket` off for now.
4. **Replacing the first sensor bracket** (the version printed in November is a plain column with two prongs: it was drawn before the readout boards existed, so it has no board seats, nut pockets or light apertures; the new one uses the same two holes; the close-up `docs/img/readout_preview.jxl` shows the new bracket with both boards). Press a carbon-steel M3 nut into each of the four hex pockets on the prongs' inner faces and hold the two upper ones in with a small piece of tape. Slide the base until its −x edge overhangs the table by about 2 cm, hold the old bracket, take out its two screws from below, and draw it straight out toward +y, keeping the arm's finger in the middle of the gap. Slide the new bracket in the same way and refit the screws. Do not tip the base with the arm hung.
5. **Readout boards** (when the panel arrives). Snap the boards off the panel. `LED HEAD` goes on top of the upper prong and `PD HEAD` under the lower one, components facing the finger, the LED/photodiode end at the prong tips and the cable socket opening toward −x (outward). Each takes two M3×10 screws with a washer under the head, into the nuts already in the prongs; snug, not tight.

## 5. Hang the strip and the arm

0. **Ground wire (prepare first).** Take the longest Dupont male-to-male jumper (white wire, about 24 cm pin to pin; it must run from the upper clamp down the 132 mm gantry leg to the base and on to the plate driver's ground lead). Cut one Dupont housing off at the clamp end, strip 5 mm, twist the strands and tin them. Leave the other end's Dupont pin untouched for now (step 8.3 decides how it joins the plate driver's ground lead). Check that the insulation (about 1.3 mm) slides into the 1.6 mm plated hole of a `clamp_ground` tab. It goes straight into step 5.1 (no bag needed). Home if the balance is ever taken apart: label it `GROUND WIRE` and file it in `BALANCE MATERIALS`, sub-bag `CABLES` (it is a dedicated part, logged in the inventory).

1. **Upper clamp.** Lay a clamp plate (`clamp_plate`, either) and the ground plate (`clamp_ground`) on the strip's two faces with the ground plate on the +y side, its copper pad against the
   strip and its tab down. Thread the clamp end of the prepared ground wire (see 5.0) through the tab's plated hole and bend it flat. Bolt the stack with two M3×10 screws (head and washer on the +y
   side, a carbon-steel nut on the −y side). The strip's top end should sit 14 mm up inside the stack. Slide the stack up into the head's slot from below so the bolt tips enter the −y wall's holes.
2. **Lower clamp.** Use the arm cradle, built from two of the printed hacksaw-handle bodies (`fixture_hacksaw_handle_body`) and the 1.4 mm floor strip `fixture_arm_cradle_floor`. Build it once, on a flat surface (the cutting mat): stand the two bodies on their 130 × 22 faces (the long faces that show the cover's step in profile) with their plain flat 130 × 24 faces (the side opposite the cover recess) facing each other, stand the strip upright between them with its wide 14 mm faces (not its 1.4 mm edge) against the two bodies' plain flat faces, ends flush with the bodies, so the strip's 1.4 mm top edge is the floor the arm board's bottom edge rests on, and hold the three together with tape across the joints (tape was enough on the 2026-12-06 build; no glue is needed; the covers are not used). The result is a 130 mm block with a 1.4 mm slot 10 mm deep above a 14 mm floor; stand it on the base's top face under the arm, between the gantry legs (its width, about 45 mm, clears the sensor bracket and damper holder, which start at y = 26 mm; fit it before the vane holder goes on). It holds the arm board upright, level and at its hanging height (the board's bottom edge 14 mm above the base's top face, the top edge 74 mm above it) so both hands are free for the nuts. Tape the cradle to the base and the arm board to the cradle so neither moves while you screw on the lower clamp (peel the tape off before lifting the cradle away). If the lower clamp is already bolted, loosen and remove it and lift the arm board off the strip first. Lower the board's bottom edge into the slot and slide the cradle along y until the strip hangs straight from the upper clamp down to the board's top edge (check from two sides). Lay the strip's lower end on the arm board's +y face over the copper strip pad
   (the last 14 mm), cover it with the other `clamp_plate`, and bolt it with two M3×10 screws, head and washer on the plate's +y side, a **stainless** nut on the board's −y face (a magnetized driver bit is fine for these stainless screws if kept off the strip). Tighten, then lift the cradle off along y; the arm hangs by the strip alone.
3. The strip must hang straight with the free length between the two clamps (30 mm). Check it from two sides. If the bare board (before step 6: no ballast, vane holder or device card) touches the sensor bracket's top prong after hanging, that is expected: its centre of mass is not balanced yet, and a yaw offset is removed by the torsion head in step 7.3. Judge the prong clearances only after step 6 and the trim in step 7.

## 6. Everything else that moves

1. **Ballast.** Pass the rod through the arm board's hole at −90 mm, centred about 1 mm toward +y (its position along y levels the arm: `balance.py` prints the starting value).
2. **Vane holder.** Bolt the holder to the +y face at 55 mm with two M3×14 screws from the −y side through the board (head and washer on the −y face), nuts captured in the holder's +y face (stainless).
   Slip the copper pad into the slot.
3. **Device card.** Stack two stainless nuts on each of the two bolts through the arm board's −y face at the +x end, the card on those, a washer and a head outside; another
   stainless nut on the +y side. Solder the two leads of a 2-pin flying-lead cable into the card's two holes before fitting it.
   Until the card arrives (January), fit the bolts and nuts without it and tape one spare copper pad (1.1 g) to the −y face right beside them; repeat step 7 once the card is on.

## 7. Trim and zero (required)

The arm hangs 32 mm below the strip's lower end, so every millimetre of centre-of-mass offset tilts it by 31 mrad, and the vane and the flag clearances allow about 20 mrad. Aim for under 6 mrad.

1. Remove drafts (enclosure panels in place, lid off). Put the base on a table, levelled with a bubble level on the base (shim the base's corners with folded card if the table is not flat).
2. Look at the arm from the side, along y, at table height. The flag finger must sit centred between the sensor bracket's two prongs (3.0 mm clear each side), and the vane must sit
   centred between the cradles' discs (the discs' edges are visible through the cradle windows; at least 1.0 mm above and below). If the +x end is low, tape a piece of a spare 20 × 20 copper pad
   (1.1 g; foil tape is 0.04 g per cm²) to the board's face near −x (the board's faces are flat and need no seat); the reverse if the −x end is low. Each pad piece moves the centre of
   mass about 1.9 mm at the arm's end. If the arm leans across (one side low), slide the ballast rod along y within its hole.
3. Zero with the torsion head: with the arm trimmed level, turn the two adjusting screws (a tenth of a turn is 0.1 degree at the arm's flag) until the finger's +y face sits over the middle of the narrow slit in the lower prong.
4. Write the final trim (what was added, and where) in the test log; the A5 noise measurement uses the balance as it is.

## 8. The calibration electrodes (after zeroing)

1. Stick the fixed `elec_board` into the bracket's pocket with a strip of foam tape on its back face, pad forward (the −y face), the two wire holes up.
2. Set the bracket on the base with its feet over the slack holes (the screws come from above through 6.6 mm holes into nuts captured in the base's underside, with a washer under each head),
   leaving the screws loose. Slide the `fixture_gap_gauge` between the two electrodes, press the bracket until the gauge is held lightly, and tighten. Pull the gauge out.
3. The plate driver's cable (JST-SH, flying leads): the signal lead through the wire hole marked SIG; the ground lead to the guard hole (GUARD), with a short second wire from it to the upper clamp's
   ground wire (threaded through the ground plate's tab hole). Route both leads down the gantry leg to the base and tie them there, so they exert no torque on the arm.

## 9. The enclosure (printed PLA plates)

Pieces, all from `ENCLOSURE PRINTS` and the posts and shelves: 4 long wall plates (148 mm wide), 4 short wall plates (100 mm), 4 black wall strips, 4 corner posts with their 4 corner bars, 4 lid shelves, 4 red lid tiles, 2 black lid strips. All long plates are the same shape, as are all short ones, so the `nx`/`ny`/`px`/`py` names don't matter for the plates. Nothing is screwed or glued: the posts' and strips' slots hold the walls upright and the walls carry the lid.

1. **File the two lid strips first.** As printed, each rests on a wall top and holds the lid 1.6 mm open (a CAD error of mine, now fixed in the model). Pick one end of a strip and, on the side that will face down into the box (the thinner lip, 1.2 mm against 2.5 mm), mark a band from 23 to 27 mm in from that end, across the full width (calipers). File the band until, with a lid tile pushed into the slot, nothing in the band sticks out below the tile's underside (about 1.6 mm to remove). Do both strips.
2. **Foam shim.** Use the 3 mm wide double-sided foam tape and leave its backing paper on the outer face, so it slides. Put a 150 mm length on each face of every plate edge that goes into a post or a strip slot (about 5 m of the 10 m roll; another metre seals the wall tops). If a slot is too tight, shim one face only.
3. **Make four walls.** Each is long plate + wall strip + short plate: the plates' flat faces on the outside, their raised edge rims inside; the strip's thinner lip inside. Two strips have the inner lip cut short at one end (the notch for the shelves): they make the two walls that run along y (the ±x walls), notch up. The other two make the walls that run along x.
4. **Stand the box** around the balance, on the table. Seen from above, going clockwise, every wall reads long plate, strip, short plate, except the −x wall beside the sensor bracket: turn that one end for end, so its strip sits toward the prong tips' side, away from the readout cables' plugs (bend those cables downward right at the plug). At each corner one wall's end runs through to the outside and the next wall's end butts against it, the same way round at all four. Fit each post's L piece over the corner from outside (the four are the same shape turned a quarter turn each), drop the corner bar inside, and tape the bar's top to the post. Let the leads out under the bottom edge of one wall and tape over the gap.
5. **Shelves.** Tape the four lid shelves (`encl_shelf_*`) inside the two ±x walls, two per wall, one each side of the middle, top flush with the wall top. The plate faces are recessed 0.8 mm between the rims, so pack a shelf that does not touch a rim with foam tape. The shelves only widen the lid's seat.
6. **Lid.** Join two red tiles with a lid strip (thinner lip down, filed bands toward the outer end), twice. Run foam tape along the wall tops, then lay each half on the walls with its filed band over the wall it crosses, the two halves meeting in the middle, and tape the seam from above. The lid should sit flat with no daylight along the wall tops. Lift it only to adjust the balance.
