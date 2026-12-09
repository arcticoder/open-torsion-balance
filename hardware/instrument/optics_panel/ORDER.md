# Readout panel: JLCPCB order recipe

**Not to be ordered before January 2027** (next month's budget and coupons).

One 70 × 70 mm, 2-layer panel with three boards, joined by tabs you snap off:

| Board | Size | What it is |
|-------|------|------------|
| `LED HEAD` | 40 × 13.6 mm | IR LED, reference photodiode and amplifier; bolts on top of the sensor bracket |
| `PD HEAD` | 40 × 13.6 mm | signal photodiode and amplifier; bolts under the sensor bracket. **The arm's position readout** |
| `CARD 10R` | 24 × 16 mm | the device card: 10 Ω, 1 W, with two wire holes; bolts to the arm for the lead-current runs |

Two assembled panels give two of each (one set is the spare).

## Files (`out/`)

`optics_panel_gerbers.zip`, `bom.csv`, `cpl.csv`; previews `optics_panel_top.jxl` and `optics_panel_bottom.jxl`. Rebuild with `/usr/bin/python3 hardware/instrument/optics_panel/build_panel.py`.

## Order fields

| Field | Choice |
|-------|--------|
| Layers / dimensions | 2 layers, 70 × 70 mm, 1.6 mm |
| Delivery format | Panel by Customer, 3 different designs |
| PCB quantity | 5 (the minimum) |
| Surface finish / colour | HASL / any |
| PCBA | on, Economic if the page accepts the panel (otherwise Standard), top side, quantity 2 |
| Confirm parts placement | **Yes** |
| Depanel before delivery | No |

## Check in the placement preview before paying

- LED and both photodiodes: polarity matches the silkscreen diode marks.
- Both 4-pin connectors: the opening faces off the board's long edge.
- The op-amps' pin 1 dot matches the silkscreen.
- The BOM page shows all 11 part lines as available (stock and assembly type were last read from a parts snapshot of 2026-10-22).

## Expected cost (an estimate, not a quote)

About **C$65–85** before coupons and any import charge, built from the fees recorded on the main-board and small-board orders (setup, stencil, five extended part lines, panel design fee, parts, light shipping). Read the real figure on the cart page.

## Also needed with it

4-pin JST-SH 1.0 mm cables, both ends terminated, pin 1 to pin 1 ("Qwiic / STEMMA QT" style), about 30 cm. Two join these heads to the main board's `photodiode head` and `LED head 1` sockets; buy a pack of at least four so the sensor heads have theirs later. An AliExpress line; only 2-pin cables are on hand. The device card uses one of the 2-pin flying-lead cables already on hand.
