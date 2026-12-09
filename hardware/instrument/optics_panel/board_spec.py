"""
board_spec.py — the optical readout boards and the device card: sizes, bolt holes and part positions. One source for the panel builder
(build_panel.py) and for the CAD (hardware/balance/balance.py puts the boards in the sensor bracket from these numbers).

Board coordinates (mm): u along the board's length, v across its width, from one corner, seen from the component side.
For a readout head u = y_balance + OPTIC_U (the flag end is u = 0) and v = x_balance - HEAD_X0.
"""

HEAD_L, HEAD_W, HEAD_T = 40.0, 13.6, 1.6
OPTIC_U, OPTIC_V = 5.0, 8.9  # the LED (or signal photodiode) centre
HEAD_BOLTS = ((18.0, 6.9), (36.0, 6.9))  # M3 clearance holes
BOLT_HOLE_D, BOLT_KEEPOUT_R = 3.2, 3.7  # no copper under the screw head and washer
HEAD_X0 = -115.4  # balance x of the v = 0 edge (the connector edge faces -x, away from the arm)

# (role in heads.py) -> (u, v, rotation in degrees, KiCad convention: counter-clockwise, y down)
PLACE = {
    "led_head": {"LED head cable": (26.0, 3.4, 180), "940 nm IR LED": (OPTIC_U, OPTIC_V, 0), "REF photodiode": (10.8, 6.9, 90), "REF transimpedance amplifier": (27.0, 9.7, 90)},
    "pd_head": {"photodiode head cable": (26.0, 3.4, 180), "PD photodiode": (OPTIC_U, OPTIC_V, 0), "PD transimpedance amplifier": (27.0, 9.7, 90)},
}
# in the order heads.py creates them: supply 100n and 1u (by pin 8), bias divider top and bottom, bias 100n (by pin 3), Rf and Cf (by pins 1-2)
PASSIVE_SLOTS = [(23.2, 12.6, 0), (26.4, 12.6, 0), (23.2, 6.8, 0), (26.4, 6.8, 0), (29.6, 6.8, 0), (31.8, 10.6, 90), (29.6, 12.6, 0)]

# the device card: 16 (v, along the arm) x 24 (u, vertical); bolt holes where the arm board has them
CARD_L, CARD_W = 24.0, 16.0
CARD_BOLTS = ((6.0, 9.0), (18.0, 9.0))
CARD_R = (12.0, 3.0, 0)  # 10 ohm 1 W 2512
CARD_R_LCSC = 47019
CARD_WIRE_HOLES = ((2.6, 3.0), (21.4, 3.0))
CARD_WIRE_DRILL, CARD_WIRE_PAD = 1.2, 2.4

# component heights above the board face, mm [footprint/datasheet class; the pocket in the bracket is POCKET deep]
HEIGHT = {"LED": 1.1, "photodiode": 1.2, "connector": 3.0, "soic": 1.75, "passive": 1.0}
