# Bringing up the electronics

For the day the JLC-assembled boards arrive (the main board with its two heads, or first the sensor-head panel). Each step says what to do, the `[PASS]` line to expect, and what a `[FAIL]` means. Nothing here has
been run on real hardware yet: the drivers were tested against simulated chips, and the lists of assumptions that only the real chips can confirm are in `docs/kb/instrument_electronics_notes.md`. Record every
surprise in the test log, because the surprises are the point of this procedure.

## What you are doing

Sections 0 and 1 are the board's first inspection and first power-up. You prepare nothing on the board: you look at it, check that nothing is shorted, then plug it into USB with nothing else attached and measure its supply.
The board's own RP2040 has no firmware yet and does nothing at this stage; that is expected. Sections 2 to 4 (later) load firmware onto that RP2040 and test the chips one at a time.

The measurements are made by the RP2040-Zero from your stock (a second RP2040), running a `lab/measurement_tools` circuit; its pins are named on the board (`5V`, `3V3`, `GND`, `GP26`, `GP28`), not numbered like the Pico's. It is only the measuring tool and is never connected to the board's RP2040. Its ground wire goes to the board's ground,
and it has its own USB cable to the host. You need, for sections 0 and 1: the assembled board, a USB-A to USB-C cable you can cut (for the current reading), the RP2040-Zero with its headers soldered on, off the breadboard (see the preparation), the MB-102 400-point breadboard for the parts, male-to-female jumpers, and the resistors listed below
(all in your stock: 10 kohm, 100 kohm, 1 kohm, the 1 ohm 1 W, one TL431A).

## Preparation: set up the measuring tool (before section 0)

Do these once, with the board not yet involved. The `lab` circuits' own pages are written for a Pico: on the Zero use the same GPIO numbers and find each pin by its silkscreen name (`3V3`, `5V`, `GND`, `GPn`), not by a Pico pin number.
The Zero cannot be seated in a breadboard (its header pins run along three sides, so some always land on the center channel): lay it on the mat with the pins up and reach each pin with a male-to-female jumper, female end on the Zero, male end
in the breadboard row. Wherever a step below says `3V3`, `GP28` and so on, it means the row that pin's jumper goes to.

1. **MicroPython on the Zero** (skip if `mpremote devs` already lists it): follow `lab/docs/parts_reference.md`, "RP2040-Zero", "First power-up" steps 2 to 4 (hold `BOOT`, plug in, copy the `.uf2`, attach to WSL). With the Pico also plugged in,
   put `connect id:<serial>` after `mpremote` in every command below so it cannot pick the Pico.
2. **Resistance (used in section 0):** on the MB-102 wire `3V3` → 10 kohm → `GP28` → probe lead `R_x` → (the thing measured) → probe lead to `GND`. `lab/measurement_tools/resistance_measurement/main.py` needs no edit (it reads
   `ADC(28)` with `R_REF = 10000.0`). From that folder run `mpremote run main.py` and hold the two probe tips together, or plug both into the same row, for a few seconds: it must settle on "Short to GND or 0 Ohms" or a steady value under about 100 ohm (a single odd value at the moment of touching is the average of open and closed samples). The 10 kohm reference resolves about 500 ohm to 200 kohm.
3. **Voltage calibration (used in section 1):** `lab/measurement_tools/raw_voltage_probe` reads GP26 only, and the Zero's ADC is good to about 1 to 2 % against its own 3.3 V. Calibrate it: the Zero's `5V` pin to 1 kohm to a
   TL431A cathode, REF tied to the cathode, anode to ground (TO-92, flat face toward you, leads down: cathode, anode, REF; `lab/docs/parts_reference.md`). GP26 on the cathode should read 2.495 V +-1 %. Divide 2.495 by what it
   printed: that factor corrects every later reading. Then build the dividers for the rails: 10 kohm + 10 kohm for the 5 V and 3.3 V rails (the Zero sees half: multiply by 2), 100 kohm + 10 kohm only for the 24 V rail
   (multiply by 11). Never put the 10 + 10 divider on the 24 V rail. A reading within 1 % of a limit is a marginal pass: write the number down rather than rounding it.
4. **Current (used in section 1):** build the shunt cable from a USB-A to USB-C cable (a USB-C to USB-C cable has several ground wires). The 1 ohm resistor goes in series with the ground wire, so that all the board's current runs through it.
   - Cut the cable right through and strip the jacket back on both halves. Cut the braid and foil back to the jacket on both and tape over them: they are ground too and would bypass the resistor if the halves touched.
   - **Find the ground wire by measuring, not by colour** (some cables have no black one). Before taping the C half, bare 3 mm of each thin wire (too thin for the 18-in-1 stripper: lay the wire on the mat, roll it under the X-acto blade with light pressure to score the insulation all round, and pull the end off with your fingernails), run `resistance_measurement`, hold one probe on that half's braid and touch each wire with
     the other. The ground wire reads as a short (under 100 ohm); the others read open. Use the same colour on the A half. If none reads short, stop and report it.
   - Solder the A half's ground wire to one leg of the resistor and the C half's ground wire to the other leg, close to the body. Leave the leg tips free.
   - Rejoin red to red (solder, then tape). The two data colours are not needed: tape each end separately.
   - Push the resistor's two leg tips into two empty rows of the breadboard. In the row of the **A-half (host) leg** put a jumper to the Zero's `GND`; in the row of the **C-half (board) leg** put a jumper to `GP26`.
   - Run `lab/measurement_tools/ammeter_1ohm/main.py`. The voltage across the resistor is the current (1 mV = 1 mA); the board's ground sits up to 0.1 V above the host's, which is fine with no data connection.

## 0. Before power

1. Look at the board, nothing plugged in and no cables fitted (the head cables are not needed until section 2): the USB-C receptacle's solder joints (its shell tabs and the pins at the board edge flat on the pads, no bridge,
   no lifted body), the ten JST-SH connectors (six 4-pin along the top edge, one of them the debug serial; four 2-pin on the left edge: soldered, straight, flush with the board edge), the five 2.54 mm headers on the right edge, and no part visibly rotated or missing
   (compare with `hardware/instrument/schematic/out/*.net` and the CPL; U7 is empty on purpose). JLC's placement preview was approved at order time; this is the physical check.
   **Done for the first board** (photo, 2026-12-24): nothing wrong visible.
2. With nothing plugged in, check that no rail is shorted. Wire the resistance rig (preparation 2) and, from this repo's folder, run `mpremote run tools/rail_short_check.py`. It asks for one touch at a time: the two
   probe tips together (must say `[PASS]`, which proves the leads work), then points A, B and C of `docs/img/main_board_probe_points.jxl` (5 V, 3V3_D, 3V3_A) with the ground probe held on point G (the USB-C socket's
   metal shell). Hold each touch until it prints a verdict, a few seconds; it starts over if the contact breaks.
   - `[PASS]`: the rail holds at least 0.3 V, so there is no hard short. The "acts like" ohms figure is only for the log: with no power, the chips on a rail conduct like diodes, so it differs from rail to rail and a few kohm is normal.
   - `[FAIL] SHORT`: the rail stays near 0 V. Do not power the board; look for a solder bridge or a damaged capacitor on that rail.
   - Do not swap the probes: with the polarity reversed the chips' protection diodes conduct and a good board reads low.

## 1. First power and the rails

1. Plug the board in through the shunt cable and run `ammeter_1ohm`. Expect under 100 mA: the measurement mode budget is 89 mA (`pins.py`). The polyfuse holds 0.75 A, so a short shows as a hot board and a hot fuse:
   unplug at once (a reading above 200 mA with nothing connected is also a stop).
2. Bridge the shunt (a jumper between the resistor's two rows), then measure with `raw_voltage_probe` (calibrated): (points A to D and G of the same picture; the other end of each of those capacitors is ground, so a probe that slips across a capacitor shorts its rail: put the tip on the outer end of the pad and hold it still)
   5 V rail 4.75 to 5.25 V, 3V3_D and 3V3_A 3.23 to 3.37 V (LP5907-3.3, +-2%), and the 24 V rail 0 V (the boost is off until `BOOST_EN` goes high, with its
   100 k pulldown; use the 100 kohm + 10 kohm divider for this one). Read 3V3_A and 3V3_D back to back through the same divider and subtract: more than 30 mV apart means the ferrite bead is carrying more current than
   expected.
3. Unplug the shunt cable (it carries no data). With an ordinary cable, hold BOOTSEL while plugging in: the RP2040 should appear as a USB drive. If it does not, the 12 MHz crystal circuit (ABM8-272-T3, 15 pF capacitors, the 1 kohm on XOUT) or the flash is at fault.

## 2. Sensors and DAC: `bringup_sensors.py`

Before this section (it is the first one that needs firmware): plug the board's USB-C into the host with an ordinary cable (no shunt), attach it to WSL with `usbipd attach`, load MicroPython onto the board's own RP2040
(hold BOOTSEL while plugging in, copy the RP2040 MicroPython `.uf2` onto the drive that appears), and the serial port then appears as `/dev/ttyACM0`. Copy the firmware to the board with
`mpremote cp hardware/instrument/firmware/*.py hardware/instrument/pins.py :`. The lab Pico is not used for this: the firmware belongs on the board's RP2040. (A bare sensor-head panel has no RP2040 of its own: it
is driven by a Pico over a JST-SH cable; that is the only case where a Pico runs these scripts.)

Run `mpremote run hardware/instrument/firmware/bringup_sensors.py`. Expected: a scan with 0x60, 0x49 and 0x18 (and 0x48, 0x30, 0x4A if the heads are plugged in), then `[PASS]` for the DAC at 0 V, each TMP117 between 5 and 45 C,
the LIS2DW12 (U7: not populated on the first articles, see `hardware/instrument/fab/ORDER.md`; skip this check on them) at 1 g within 10% when the board rests, and the magnetometer's field between 0.05 and 1.5 G.
- A missing address: check the head's cable and that the board has 2.2 kohm pull-ups to 3V3_D (they are on the main board; on a bare head add two 2 kohm resistors on a breadboard: the 2.2 kohm value is not in stock, and 2 kohm sinks 1.7 mA at 3.3 V, within the I2C limit).
- The LIS2DW12 fails first if its register values (from memory, unverified) are wrong: read its WHO_AM_I and the data sheet before trusting any acceleration.
- |B| far above 0.65 G: a magnet or steel is near the head; move it away (the damper's 6 mm N42 discs are fixed to the base, away from the heads).

## 3. The ADC: `bringup_adc.py`

Run it with the photodiode head and the shunt connected as in the experiment, or with the inputs shorted for a noise floor. Expected: the READY word, `RESET, READY, UNLOCK, configuration, ADC enable and WAKEUP all acknowledged`,
the five registers read back (charge pump on, internal reference, fixed frame with CRC, the clock settings), STAT_1 and STAT_S zero, DRDY at 8 kHz within 10%, and four channels that are neither stuck nor at full scale.
- No READY word: the RESET line, the 16.384 MHz crystal (it needs 5 ms or more to start), or SPI mode (CPOL 0, CPHA 1).
- CRC errors on the data frames: the CRC coverage in 32-bit words is the first thing in the unverified list; try CRC_MODE 0 in `ads131a04.py` (`D_SYS_CFG_VALUE`) and write down which one works.
- A DRDY rate of half or double: CLK1/CLK2 or the crystal frequency.
- A channel at full scale with nothing connected: the input is floating; the 1 kohm legs should hold it near ground: check the leg resistors and the solder.
- Noise: write the rms counts per channel in the log; `host/analyze.py` gives the spectrum from a logged run. The readout's budget is 282 pm/rtHz (`tools/force_noise_budget.py`); a much higher floor is a layout or grounding
  problem, not a firmware one.

## 4. The analog blocks, one at a time (each with the load that cannot hurt)

These steps use the drivers directly from the REPL (`mpremote repl`); a script (`bringup_analog.py`) is a blocked task, to be written once the board exists. Always start from `mcp4728.MCP4728(i2c).power_up()` (all channels 0 V) and
end with `all_off()`.
1. **LED sink:** the LED head connected. Set `set_led_current(CH_LED1, 0.005)`, drive `LED1_MOD` high. Expect 5 mA (the sense node, GP28 `MON_LED`, reads 0.255 V); step to 0.010 then 0.020 A. At 20 mA GP28 reads 1.02 V.
   Drive `LED1_MOD` low: the current must fall to zero. If the current does not follow, the op-amp loop is oscillating (look at the node with the ADC at full speed).
2. **Plate driver:** with nothing on the plate connector, set `BOOST_EN` high: the 24 V rail rises to about 24.1 V (GP26 `MON_24V` reads about 2.19 V). Set `set_plate_voltage(5.0)`; ADS131A04 channel 4 should read 0.4545 V
   (the divider is 1/11), within 3%. Step to 10, 15, 18.8 V and fit a line: gain 5.7 within 1%, offset under 20 mV. Then `all_off()` and `BOOST_EN` low.
3. **Device-current sink:** connect a 10 ohm 1 W load between the device connector's two pins: ten of the 1 ohm 1 W metal-film resistors in series (there is no 10 ohm 1 W part in stock; the 10 ohm ones are 1/4 W, and ten 1 ohm parts share the 0.9 W of the 300 mA step at
   0.09 W each), its resistance read first with `resistance_measurement` (swap the 10 kohm reference for 100 ohm and set `R_REF = 100.0`; put it back to 10 kohm afterwards). `DUT_EN` high, `set_dut_current(0.1)`: the shunt (ADS131A04 channel 3) reads 0.100 V (1 ohm shunt) within 3%, and the voltage across the load, read as two
   `raw_voltage_probe` readings (each end against board ground, through the 10 + 10 kohm divider, subtracted) divided by the load's resistance gives 100 mA. Step to 0.2 and 0.3 A (at 300 mA the MOSFET dissipates about 0.9 W and the 4.7 ohm ballast 0.4 W: the MOSFET rises about 50 K over ambient, so do not hold it, and keep 300 mA runs to a minute). With `DUT_EN` low the current must be zero whatever the DAC says.
4. **Motors:** each coin motor on its connector, PWM duty 30% then 60% (the cap): it spins; a duty above 60% is refused in firmware (the device-side `main.py` is blocked; until then keep the duty at or under 60% by hand).
5. **Power budget:** repeat step 1's USB current reading with all of the above on: measurement mode 89 mA, lead-current run 389 mA, disturbance run 329 mA (`pins.py`). More than 450 mA: stop and measure each load.

## 5. Sign-off

Fill this table in the test log before the board goes near the balance.

| Check | Expected | Measured |
|---|---|---|
| USB current idle | < 100 mA | |
| 5 V / 3V3_D / 3V3_A | 4.75-5.25 / 3.23-3.37 / 3.23-3.37 V | |
| ADC registers read back; STAT_1, STAT_S | as written; 0 | |
| DRDY rate | 8 kHz +-10% | |
| ADC noise (shorted inputs) | write it down | |
| LED current 20 mA | 1.02 V on GP28 | |
| 24 V rail; plate gain | 24.1 V; 5.7 +-1% | |
| Device current 100/200/300 mA | +-3% | |
| TMP117 vs a second thermometer | +-0.3 C | |
| Field |B| | 0.25-0.65 G typical | |

Then continue with `docs/procedures.md`.
