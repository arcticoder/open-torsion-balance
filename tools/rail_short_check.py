"""Unpowered short check of the main board's power rails (docs/bringup.md section 0, step 2).

Runs on the RP2040-Zero wired as a resistance rig: 3V3 -> 10 kohm -> GP28 -> signal probe; ground probe -> Zero GND.

    mpremote run tools/rail_short_check.py

It asks for one touch at a time, waits for a steady reading and gives one verdict per point. An unpowered rail is full of
chips that conduct from about 1 V up and capacitors that charge for a while, so the number is not a resistance. The check
only asks whether the rail can hold a voltage: a solder bridge or a shorted capacitor pins it near 0 V.
"""
import time

import machine

V_IN = 3.3
R_REF = 10000.0
TOUCHING_BELOW = 3.0   # volts: something is connected
LIFTED_ABOVE = 3.2     # volts: probe in the air
SHORT_BELOW = 0.3      # volts: about 1 kohm through the 10 kohm reference
PROBES_BELOW = 0.05    # volts: tips together, about 150 ohm
PERIOD_S = 0.25
WINDOW = 10            # readings that must agree (2.5 s)
SPAN = 0.03            # volts
TIMEOUT_S = 30

POINTS = (
    ("probe test: touch the two probe tips together", True),
    ("point A, 5 V (ground probe on the USB shell)", False),
    ("point B, 3V3_D", False),
    ("point C, 3V3_A", False),
)


def volts(adc):
    total = 0
    for _ in range(50):
        total += adc.read_u16()
        time.sleep(0.001)
    return total / 50 / 65535 * V_IN


def measure(adc):
    """One steady reading in volts, holding through lifted probes until it gets one."""
    while True:
        while volts(adc) >= TOUCHING_BELOW:
            time.sleep(0.05)
        print("  contact, hold still")
        window = []
        for n in range(int(TIMEOUT_S / PERIOD_S)):
            v = volts(adc)
            if v >= LIFTED_ABOVE and not (window and window[-1] > 2.8):
                print("  lost contact, touch again")
                break
            window = (window + [v])[-WINDOW:]
            if n % 4 == 0:
                print("    %.2f V" % v)
            if len(window) == WINDOW and max(window) - min(window) < SPAN:
                return v
            time.sleep(PERIOD_S)
        else:
            print("  still drifting after %d s, using the last reading" % TIMEOUT_S)
            return window[-1]


def main():
    adc = machine.ADC(28)
    results = []
    for label, expect_short in POINTS:
        print("\nNEXT: " + label)
        v = measure(adc)
        short = v < (PROBES_BELOW if expect_short else SHORT_BELOW)
        ohms = R_REF * v / (V_IN - v) if v < V_IN - 0.01 else float("inf")
        verdict = ("[PASS]" if short else "[FAIL]") if expect_short else ("[FAIL] SHORT, do not power" if short else "[PASS]")
        line = "%s %s: %.2f V (acts like %.0f ohm)" % (verdict, label.split(":")[0].split(" (")[0], v, ohms)
        print(line)
        results.append(line)
        print("  lift the probe")
        while volts(adc) < LIFTED_ABOVE and v < LIFTED_ABOVE:
            time.sleep(0.1)
        time.sleep(1)
    print("\nSUMMARY (paste this)")
    for line in results:
        print(line)


main()
