"""
fixtures.py — printed jigs for cutting the balance's raw materials (no workshop tools needed beyond a hacksaw and a craft knife).

    ~/.venvs/lab-hw/bin/python hardware/balance/fixtures.py

  saw guide:   holds the 10 mm brass rod in a groove under a clamp plate (two M3 screws), with a stop so the hacksaw's kerf falls
               one ballast length (plus 0.5 mm to file off) from the rod's end.
  strip guide: a plate with a 0.8 mm knife slot exactly the strip width from a ridge the shim's straight edge butts against.
  gap gauge:   a 1.00 mm plate that sets the gap between the two calibration electrodes.
"""

import os

import cadquery as cq

import balance as B
import params as P

MM = 1e3
OUT = os.path.join(B.OUT)

ROD_D = 10.0  # mm, brass rod
KERF = 1.4  # mm, slot for a junior hacksaw blade (0.65 mm blade, set teeth)


def saw_guide(ballast_len):
    """Two printed pieces {name: solid}: the base block with a groove, and the clamp plate. x is along the rod."""
    cut_at = ballast_len + 0.5  # from the stop face to the kerf's near wall
    block_len = cut_at + KERF + 14.0  # stop + ballast piece + kerf + rod-side support
    base = B.box(0, block_len, 0, 30, 0, 18)
    base = base.cut(B.cyl_x(15, 18, -1, block_len + 1, ROD_D + 0.3))  # groove: the rod's axis in the block's top face
    # the stop: a wall closing the groove at x = 0 (the rod end butts against it)
    base = base.union(B.box(0, 3, 0, 30, 0, 18)).union(B.box(0, 3, 6, 24, 18, 24))
    stop = 3.0
    x_kerf = stop + cut_at
    base = base.cut(B.box(x_kerf, x_kerf + KERF, -1, 31, 4, 25))  # the saw slot, clear through the block above the floor
    for y in (4.5, 25.5):
        for x in (x_kerf + KERF + 5, stop + 4.0):  # two screws either side of the kerf
            base = base.cut(B.cyl_z(x, y, -1, 19, B.M3_PILOT))
    plate = B.box(stop, block_len, 0, 30, 18, 22).cut(B.box(x_kerf, x_kerf + KERF, -1, 31, 17, 23))
    plate = plate.cut(B.cyl_x(15, 18, -1, block_len + 1, ROD_D + 0.3))
    for y in (4.5, 25.5):
        for x in (x_kerf + KERF + 5, stop + 4.0):
            plate = plate.cut(B.cyl_z(x, y, 17, 23, B.M3_CLEAR))
    return {"fixture_saw_guide_base": base, "fixture_saw_guide_plate": plate}


BLADE_W = 6.0  # mm, the 2026-11-10 mini hacksaw blades, measured by the user 2026-11-22: 6 mm wide, ~0.8 mm thick, ~153.5 mm long, sawtooth
BLADE_T = 0.8
PIN_D = 1.0  # mm, a pin through the blade's thickness at each end (perpendicular to the blade face), 5 mm long overall (about 2.1 mm proud each side)
PIN_L = 5.0
PIN_FROM_END = 3.0  # mm from the blade's end to the pin's axis
BLADE_GROOVE_W = BLADE_W + 0.3
BLADE_GROOVE_D = BLADE_T + 0.1  # the blade lies in the groove (laid in from above); the pin holes locate it, the cover only closes the pocket
PIN_HOLE_D = PIN_D + 0.4
PIN_HOLE_DEPTH = (PIN_L - BLADE_T) / 2 + 0.5  # each pin end goes into a blind hole: below the groove floor (body) and in the cover's underside
HANDLE_CLAMP_L = 62.0  # mm of blade held (the end stop is 5 mm short of the cover's end)
HANDLE_L, HANDLE_W, HANDLE_H, COVER_T = 130.0, 24.0, 22.0, 6.0
HANDLE_SCREWS = [(12.0, -8.0), (12.0, 8.0), (48.0, -8.0), (48.0, 8.0)]  # x along the handle, y across; outside the blade groove


def hacksaw_handle():
    """A pad-saw handle for the pinned 153.5 x 6 x 0.8 mm blades (a pin through the blade's thickness 3 mm from each end): the blade's end lies in a groove
    under a 6 mm cover held by four M3 x 14 screws (self-tapped pilots in the body; same pattern as the saw guide). The pin's two ends sit in blind holes
    (one in the body below the groove, one in the cover), so the pin hooks the handle and the push and pull strokes load the pin, not friction. The blade sticks out of the front (x = 0) by about 95 mm and runs in the saw guide's 1.4 mm kerf slot, which keeps it straight.
    Print the body as modelled (cover recess up) and the cover flat: no supports. Local frame: x along the blade, z up."""
    body = B.box(0, HANDLE_L, -HANDLE_W / 2, HANDLE_W / 2, 0, HANDLE_H)
    z_seat = HANDLE_H - COVER_T
    body = body.cut(B.box(-1, HANDLE_CLAMP_L, -HANDLE_W / 2 - 1, HANDLE_W / 2 + 1, z_seat, HANDLE_H + 1))  # recess the cover sits in
    stop_x = HANDLE_CLAMP_L - 5.0
    body = body.cut(B.box(-1, stop_x, -BLADE_GROOVE_W / 2, BLADE_GROOVE_W / 2, z_seat - BLADE_GROOVE_D, z_seat + 0.01))  # the blade groove, ends at the stop
    pin_x = stop_x - PIN_FROM_END
    gz = z_seat - BLADE_GROOVE_D
    body = body.cut(B.cyl_z(pin_x, 0, gz - PIN_HOLE_DEPTH, gz + 0.1, PIN_HOLE_D))  # lower pin end
    for x, y in HANDLE_SCREWS:
        body = body.cut(B.cyl_z(x, y, z_seat - 9.5, z_seat + 0.1, B.M3_PILOT))
    cover = B.box(0, HANDLE_CLAMP_L, -HANDLE_W / 2, HANDLE_W / 2, z_seat, HANDLE_H)
    for x, y in HANDLE_SCREWS:
        cover = cover.cut(B.cyl_z(x, y, z_seat - 1, HANDLE_H + 1, B.M3_CLEAR)).cut(B.cyl_z(x, y, HANDLE_H - 3.0, HANDLE_H + 1, B.M3_HEAD + 0.4))
    cover = cover.cut(B.cyl_z(pin_x, 0, z_seat - 0.1, z_seat + (PIN_L - BLADE_T) / 2 + 0.5 - (BLADE_GROOVE_D - BLADE_T), PIN_HOLE_D))  # upper pin end (the blade's top face is 0.1 mm below the seat)
    return {"fixture_hacksaw_handle_body": body, "fixture_hacksaw_handle_cover": cover}


def strip_guide(width_mm):
    """One plate lying on the shim: a ridge underneath for the shim's straight edge, a knife slot width_mm behind it."""
    fence = 2.0  # mm, ridge thickness
    slot_w = 0.8
    plate = B.box(0, 110, 0, 36, 0.5, 5.5)  # the plate's underside sits 0.5 mm above the board on the ridge
    ridge = B.box(0, 110, 0, fence, 0, 0.5)
    y_far = fence + width_mm  # the slot's far wall: the blade is pressed against it, so the cut falls exactly width_mm from the ridge
    plate = plate.cut(B.box(5, 105, y_far - slot_w, y_far, 0, 6))
    return {"fixture_strip_guide": plate.union(ridge)}, y_far


def gap_gauge():
    """A flat 1.00 mm (PLATE_GAP) gauge with a handle, to set the electrode gap between the arm board and the fixed electrode board."""
    return {"fixture_gap_gauge": B.box(0, 30, 0, P.PLATE_GAP * MM, 0, 20).union(B.box(10, 20, 0, P.PLATE_GAP * MM, 20, 45))}


CAL_WEIGHT_D = 10.0  # mm, the seat for the 1 g calibration weight [assume: check the weight when it arrives; filament pieces are bent into the same seat]
CAL_SLOT = 1.4  # mm, the saddle's slot for the 1.2 mm arm board (rib crush 0.25 mm on one wall brings the fit to about 1.15 mm)


def cal_rider():
    """The calibration rider (procedures.md B.1, added-inertia method): a saddle that clips over the arm board's top edge with a flat tray on top for the
    1 g weight or a bent filament piece. Printed in twos (one at +r, one at -r); a centre mark along y shows the radius to measure with calipers. Local frame:
    the board's top edge is z = 0, the board lies in y = 0 .. BOARD_T, x along the arm. Printed platform-down (slot opening up): no supports."""
    bt = P.BOARD_T * MM
    y0 = -(CAL_SLOT - bt) / 2  # slot centred on the board
    wall = 3.0
    body = B.box(-7, 7, y0 - wall, y0 + CAL_SLOT + wall, -8, 2.0)
    body = body.cut(B.box(-8, 8, y0, y0 + CAL_SLOT, -9, 0))  # the slot; its ceiling at z = 0 rests on the board's top edge
    body = body.union(B.box(-7, 7, y0 + 0.0, y0 + 0.25, -8, 0).translate((0, 0, 0)).intersect(B.box(-5.5, -4, -10, 10, -8, 0)))  # crush ribs on the y0 wall
    body = body.union(B.box(-7, 7, y0 + 0.0, y0 + 0.25, -8, 0).intersect(B.box(4, 5.5, -10, 10, -8, 0)))
    ymid = y0 + CAL_SLOT / 2
    plat = B.box(-8, 8, ymid - CAL_WEIGHT_D / 2 - 1.5, ymid + CAL_WEIGHT_D / 2 + 1.5, 2.0, 4.5)
    plat = plat.cut(B.cyl_z(0, ymid, 3.0, 5.0, CAL_WEIGHT_D + 0.4))  # the seat, 1.5 mm deep
    plat = plat.cut(B.box(-0.3, 0.3, ymid - CAL_WEIGHT_D / 2 - 2, ymid + CAL_WEIGHT_D / 2 + 2, 4.0, 5.0))  # centre mark: a 0.6 mm groove across the seat
    return {"fixture_cal_rider": body.union(plat)}


BASE_FOOT_D = 22.0  # mm, one of four feet taped under the base
BASE_FOOT_H = 5.0  # mm: taller than the M3 head and washer stack (5.5 mm head 2.0 mm high + 0.5 mm washer) that stands out under the base
BASE_FOOT_XY = [(sx * 80.0, sy * 80.0) for sx in (-1, 1) for sy in (-1, 1)]  # mm from the base centre: 29 mm in from each corner, clear of every base hole and of the rear corners that lifted slightly in the print


def base_foot():
    """A plain 22 x 5 mm disc (print four, flat). The base's M3 screws go in from below with their heads and washers standing 2.5 mm proud of its
    underside, so the base would rest on four screw heads clustered near its centre. Tape one disc (foam tape, both faces) under each of the base's
    four corner regions at BASE_FOOT_XY and the base stands on the discs with the heads clear of the table."""
    return {"fixture_base_foot": B.cyl_z(0, 0, 0, BASE_FOOT_H, BASE_FOOT_D)}


ARM_CRADLE_LEN = 80.0  # mm, rail length along x (x = -40 .. 40; the vane holder starts at x = 47 and the electrode at x = 68)
ARM_CRADLE_FLOOR = 14.0  # mm above the base's top face: the arm board's bottom edge is at z = 20 above the base's underside, the base is 6 mm thick


def arm_cradle():
    """The arm cradle (assembly.md 5.2): a flat-footed rail with one long slot that holds the arm board upright, level and at its hanging height while the
    lower strip clamp is bolted. Stands on the base's top face (nothing is bolted); local frame: x along the arm, y = 0 on the slot's centre line, z = 0
    on the base top. The slot floor is ARM_CRADLE_FLOOR mm up, so the board's bottom edge is where the strip's 30 mm free length puts it; the slot is
    14 mm deep (the board's lowest 14 mm; nothing is mounted on the board there for |x| < 40) with a 1.4 mm gap and 0.25 mm crush ribs on one wall,
    like the calibration rider's. Print foot down, slot up, no supports."""
    half = ARM_CRADLE_LEN / 2
    rail_h = ARM_CRADLE_FLOOR + 14.0
    wall = 3.5
    foot = B.box(-half, half, -15, 15, 0, 3.0)
    rail = B.box(-half, half, -(CAL_SLOT / 2 + wall), CAL_SLOT / 2 + wall, 0, rail_h)
    slot = B.box(-half - 1, half + 1, -CAL_SLOT / 2, CAL_SLOT / 2, ARM_CRADLE_FLOOR, rail_h + 1)
    body = foot.union(rail).cut(slot)
    for x in (-25.0, 25.0):  # crush ribs on the -y wall
        body = body.union(B.box(x - 1.5, x + 1.5, -CAL_SLOT / 2, -CAL_SLOT / 2 + 0.25, ARM_CRADLE_FLOOR, rail_h))
    # lead-in chamfer on both slot lips (the board is lowered into the slot from above): a V-shaped cut along the whole rail
    c = CAL_SLOT / 2
    vee = cq.Workplane("YZ").polyline([(-c - 0.8, rail_h + 0.01), (c + 0.8, rail_h + 0.01), (c, rail_h - 0.8), (-c, rail_h - 0.8)]).close().extrude(ARM_CRADLE_LEN + 2).translate((-half - 1, 0, 0))
    body = body.cut(vee)
    # centre mark on the rail's top: a 0.6 mm groove across at x = 0 (the strip's line)
    body = body.cut(B.box(-0.3, 0.3, -(CAL_SLOT / 2 + wall) - 1, -(CAL_SLOT / 2) - 0.8, rail_h - 0.6, rail_h + 1))
    body = body.cut(B.box(-0.3, 0.3, CAL_SLOT / 2 + 0.8, CAL_SLOT / 2 + wall + 1, rail_h - 0.6, rail_h + 1))
    return {"fixture_arm_cradle": body}


def build_all():
    bl, by = B.balance_solve()
    parts = {}
    parts.update(saw_guide(bl))
    parts.update(hacksaw_handle())
    parts.update(gap_gauge())
    parts.update(cal_rider())
    parts.update(base_foot())
    parts.update(arm_cradle())
    g, y_far = strip_guide(P.STRIP_WIDTH * MM)
    parts.update(g)
    return parts, bl, y_far


def main():
    parts, bl, y_far = build_all()
    os.makedirs(OUT, exist_ok=True)
    for n, solid in parts.items():
        bb = solid.val().BoundingBox()
        cq.exporters.export(solid, os.path.join(OUT, n + ".stl"))
        print(f"  {n:28s} {bb.xlen:.0f} x {bb.ylen:.0f} x {bb.zlen:.0f} mm")
    print(f"saw guide for a {bl:.1f} mm ballast; strip guide: slot wall {y_far - 2.0:.2f} mm from the ridge face")


if __name__ == "__main__":
    main()
