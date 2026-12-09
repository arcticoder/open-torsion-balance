"""
smoke_test.py — hardware/instrument: the pin map and the USB power budget (WP1).

Safety: every operating mode, with the biggest loads at their worst case, stays under the 500 mA a USB
host guarantees, and under the input polyfuse's hold current with margin, so neither a host current limit
nor the fuse trips in normal use; no 3.3 V GPIO is asked to be an analog input anywhere but GP26-GP29.

Functional: no GPIO is used twice; every peripheral function asked of a pin exists on that pin in the
RP2040 datasheet's function table; the ADC SPI uses SPI0 on GP16-GP19 and the I2C bus I2C0 on GP4/GP5; the
two motor PWM pins are one PWM slice's A and B outputs; all four RP2040 ADC inputs are accounted for.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pins as P  # noqa: E402

failures = []


def check(label, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {label}: {detail}")
    if not ok:
        failures.append(label)


gp = [v[0] for v in P.PINS.values()]
dup = sorted({g for g in gp if gp.count(g) > 1})
check("functional — no GPIO is used twice", not dup, f"{len(gp)} signals on {len(set(gp))} pins" + (f", duplicated: {dup}" if dup else ""))
bad = [(n, g, f) for n, (g, f, _) in P.PINS.items() if f and f not in P.FUNCTIONS[g]]
check("functional — every requested peripheral function exists on its pin (RP2040 Table 2)", not bad, f"{bad}" if bad else f"{sum(1 for v in P.PINS.values() if v[1])} functions checked")
check("functional — all 30 GPIOs are accounted for", set(gp) == set(range(30)), f"missing {sorted(set(range(30)) - set(gp))}")
adc = {n: g for n, (g, _, _) in P.PINS.items() if n.startswith("MON_")}
check("safety — analog monitors sit only on GP26-GP29 (the ADC inputs)", all(g in P.ADC_PINS for g in adc.values()) and len(adc) == 4, f"{adc}")
slice_of = lambda g: (g >> 1) & 7  # noqa: E731
m1, m2 = P.PINS["MOTOR1_PWM"][0], P.PINS["MOTOR2_PWM"][0]
check("functional — the two motor PWM pins are one slice's A and B outputs", slice_of(m1) == slice_of(m2) and m1 % 2 == 0 and m2 == m1 + 1, f"GP{m1} and GP{m2}, slice {slice_of(m1)}")
check("functional — ADC SPI is SPI0 on GP16-GP19", [P.PINS[n][0] for n in ("ADC_MISO", "ADC_CS", "ADC_SCK", "ADC_MOSI")] == [16, 17, 18, 19], "RX, CSn, SCK, TX")
check("functional — I2C is I2C0 on GP4 and GP5", (P.PINS["I2C_SDA"][0], P.PINS["I2C_SCL"][0]) == (4, 5), "")

for mode in P.MODES:
    i = P.mode_current(mode)
    check(f"safety — {mode} mode stays under USB's 500 mA and the fuse's hold current with 15% margin", i <= P.USB_LIMIT_MA * 0.9 and i * 1.15 <= P.PTC_HOLD_MA, f"{i:.0f} mA (USB {P.USB_LIMIT_MA:.0f}, fuse hold {P.PTC_HOLD_MA:.0f})")
for mode in P.MODES:
    for rail in ("3V3_D", "3V3_A"):
        i = P.rail_current(mode, rail)
        check(f"safety — {mode}: the {rail} regulator stays under 60% of its 250 mA rating", i <= 0.6 * P.LDO_MAX_MA, f"{i:.0f} mA")
check("safety — the coin motors run from 5 V with their duty capped so the average is their 3 V rating", abs(P.MOTOR_DUTY_MAX * 5.0 - 3.0) < 1e-9 and P.RAIL["coin motor 1 at stall"] == "5V", f"{P.MOTOR_DUTY_MAX*100:.0f}% of 5 V = {P.MOTOR_DUTY_MAX*5:.1f} V")
check("functional — the device-under-test current is set by the budget: 300 mA fits, 400 mA does not", P.mode_current("lead-current run") <= 450 and P.mode_current("lead-current run") + 100 > 450, f"{P.mode_current('lead-current run'):.0f} mA with 300 mA; 400 mA would be {P.mode_current('lead-current run') + 100:.0f} mA")

# ---- the candidate parts against the live JLC snapshot (skipped if the snapshot is not on this machine) ----
import parts  # noqa: E402

if not os.path.exists(os.path.expanduser("~/jlcparts/cache.sqlite3")):
    print("[SKIP] parts checks: ~/jlcparts/cache.sqlite3 is not on this machine (see hardware/README.md)")
else:
    rows = parts.check()
    missing = [(l, r) for g, role, l, q, w, r in rows if r is None]
    check("functional — every candidate part is in the JLC snapshot", not missing, f"{len(rows)} part numbers" + (f", missing {missing}" if missing else ""))
    thin = [(role, r["stock"], q * parts.BOARDS_PER_ORDER) for g, role, l, q, w, r in rows if r and r["stock"] < parts.STOCK_FACTOR * q * parts.BOARDS_PER_ORDER]
    check(f"functional — stock covers {parts.STOCK_FACTOR}x the order's need (2 assembled boards of the 5 bare) for every part", not thin, f"{thin}" if thin else "all parts")
    tht = [role for g, role, l, q, w, r in rows if r and not parts.machine_placed(l)]
    check("safety — every part is machine-placed SMT, none is hand-soldered through-hole", not tht, f"{tht}" if tht else "44 parts" if len(rows) == 44 else f"{len(rows)} parts")
    ext = {l for g, role, l, q, w, r in rows if r and r["type"] == "extended"}
    # budget 27 (was 25): the exact RP2040 reference crystal (ABM8-272-T3, extended) and the 50 V boost capacitor (extended) were added at WP4
    check("functional — the extended-part count (each carries a setup fee) is at most 27", len(ext) <= 27, f"{len(ext)} extended of {len(rows)}")

# ---- the analog blocks in ngspice (WP3) -------------------------------------------------------------------
import shutil  # noqa: E402

if shutil.which("ngspice") is None:
    print("[SKIP] analog block simulations: ngspice is not installed")
else:
    import analog_sims as A  # noqa: E402

    t = A.tia()
    check("functional — TIA: 47 kV/A at 1 kHz, no peaking, corner near 15 kHz (70 pF photodiode, 47 kohm with 220 pF)", abs(t["gain_1k_db"] - 93.44) < 0.1 and t["peak_db"] < 0.5 and 13e3 < t["f3_hz"] < 18e3, f"{t['gain_1k_db']:.2f} dB, peak {t['peak_db']:.2f} dB, -3 dB at {t['f3_hz']/1e3:.1f} kHz")
    led = A.led_sink()
    check("functional — LED sink: 20 mA at a 1.02 V reference, zero when gated off, 1 V of headroom on 3.3 V", abs(led["on_mA"] - 20) < 0.1 and abs(led["off_uA"]) < 1 and led["headroom_V"] > 0.5, f"{led['on_mA']:.2f} mA on, {led['off_uA']:.2f} uA off, headroom {led['headroom_V']:.2f} V")
    check("functional — LED sink: the gated edge settles to 1% in under 2 us (a 1-2 kHz carrier has 250 us half-periods)", led["settle_us"] < 2.0, f"{led['settle_us']:.2f} us")
    corners = [(kp, cgs, rl) for kp in (90, 274, 820) for cgs in ("1.0n", "1.7n") for rl in (0.5, 10.0)]
    worst = (0.0, 0.0)
    err = 0.0
    for kp, cgs, rl in corners:
        r = A.dut(kp=kp, cgs=cgs, rload=rl)
        worst = (max(worst[0], r["overshoot_pct"]), max(worst[1], r["settle_us"]))
        err = max(err, abs(r["final_A"] - 0.30) / 0.30)
    check("functional — device current sink: no overshoot and 300 mA to 0.5% for gFS x0.33 to x3, Ciss 1.0 to 1.7 nF, loads 0.5 to 10 ohm", worst[0] < 2.0 and err < 0.005, f"{len(corners)} corners: worst overshoot {worst[0]:.2f}%, worst error {err*100:.3f}%, worst settling {worst[1]:.0f} us")
    # dissipation at the worst load (leads only): 5 V supply, 0.5 ohm of leads, 4.7 ohm ballast, 1 ohm shunt, 300 mA
    i_dut = 0.30
    v_ds = 5.0 - i_dut * (0.5 + 4.7 + 1.0)
    p_fet, p_bal = v_ds * i_dut, i_dut**2 * 4.7
    check("safety — device current sink: junction rise at 300 mA under 60 K (AOD4184A, 55 K/W steady state on its test footprint) and the 4.7 ohm ballast under half its 1 W rating", p_fet * 55 < 60 and p_bal < 0.5, f"FET {p_fet:.2f} W -> {p_fet*55:.0f} K; ballast {p_bal:.2f} W")
    pl = A.plate()
    check("functional — plate driver: linear to 0.1% from 2.9 V to 22.8 V, overshoot under 5%, settles in under 5 us with 300 pF of cable", pl["gain_err_pct"] < 0.1 and pl["overshoot_pct"] < 5 and pl["settle_us"] < 5, f"gain error {pl['gain_err_pct']:.4f}%, overshoot {pl['overshoot_pct']:.1f}%, settles {pl['settle_us']:.1f} us")
    check("functional — the plate driver stays linear to 0.1% over the DAC's real range (0.5 to 3.3 V: the MCP4728 runs from 3.3 V), full scale 18.8 V", pl["gain_err_3v3_pct"] < 0.1, f"gain error {pl['gain_err_3v3_pct']:.4f}%, 5.7 x 3.3 V = {5.7 * 3.3:.1f} V")
    bo = A.boost()
    # supply ripple to force: OPA197 PSRR taken as 80 dB at the burst frequency (about 1 kHz; the data sheet's DC figure is far better); force on the plates 7.08e-10 N/V^2
    # (20 x 8 mm, 1 mm gap), dF = 2 k V dV at the 18.8 V full scale; the budget is 0.108 nN and the pendulum (0.2 Hz) filters a 1 kHz force by a further factor of about 1e7
    dF_pN = 2 * 7.08e-10 * 18.8 * bo["v24_pp"] * 1e-4 * 1e12
    check("functional — boost (worst case, hysteretic pulse skipping): the filtered 24 V rail stays near 24 V and under 0.5 V peak to peak", 23.5 < bo["v24_avg"] < 24.5 and bo["v24_pp"] < 0.5, f"mean {bo['v24_avg']:.2f} V, {bo['v24_pp']:.2f} V p-p after the filter ({bo['vr_pp']:.2f} V at the boost output)")
    check("safety — boost ripple through the plate driver is under 1% of the 0.108 nN force-noise budget (1 pN) before the pendulum's filtering", dF_pN < 1.0, f"{dF_pN:.2f} pN at the burst frequency (PSRR 80 dB assumed)")
    check("safety — the plate voltage never exceeds the repo's 50 V DC line, with the driver at its worst", pl["max_V"] < 50, f"peak {pl['max_V']:.1f} V on a 24 V rail")

# the schematic: pin accounting, data-sheet nets, footprints, BOM against parts.py, design numbers (schematic/schematic_test.py)
import subprocess  # noqa: E402


def _detail(proc, fail_lines, ok_text="all pass"):
    """Why a sub-test failed: its [FAIL] lines, else the last line of stderr (a crash such as a missing module); 'all pass' only for a zero return code."""
    if fail_lines:
        return "; ".join(fail_lines)
    if proc.returncode == 0:
        return ok_text
    err = [ln for ln in proc.stderr.splitlines() if ln.strip()]
    return "exit code %d: %s" % (proc.returncode, err[-1] if err else "no output")


def check_run(label, proc, fail_lines, ok_text="all pass"):
    """check() for a sub-test process; a missing module (not installed here) is a [SKIP], not a failure."""
    if proc.returncode != 0 and not fail_lines and "ModuleNotFoundError" in proc.stderr:
        print("[SKIP] %s: %s" % (label, [ln for ln in proc.stderr.splitlines() if ln.strip()][-1]))
        return
    check(label, proc.returncode == 0, _detail(proc, fail_lines, ok_text))


_sch = subprocess.run([sys.executable, "-I", os.path.join(HERE, "schematic", "schematic_test.py")], capture_output=True, text=True, cwd=os.path.join(HERE, "schematic"))  # SKiDL writes .erc/.log files into the working directory
_tail = [ln for ln in _sch.stdout.splitlines() if ln.startswith(("FAIL", "schematic checks passed"))]
check_run("functional — the schematic's pin accounting, data-sheet nets, footprints, BOM and design numbers all pass", _sch, _tail[:3], "schematic checks passed")

# the firmware layer on the host: the ADS131A04 driver against a simulated device (firmware/test_ads131a04.py)
_fw = subprocess.run([sys.executable, "-I", os.path.join(HERE, "firmware", "test_ads131a04.py")], capture_output=True, text=True, cwd=os.path.join(HERE, "firmware"))
_fw_fail = [ln for ln in _fw.stdout.splitlines() if ln.startswith("[FAIL]")]
check_run("functional — the ADS131A04 driver passes its host tests against the simulated device (CRC vector, 8 kSPS setting, bring-up, decode, CRC and frame faults)", _fw, _fw_fail[:2])

_dac = subprocess.run([sys.executable, "-I", os.path.join(HERE, "firmware", "test_mcp4728.py")], capture_output=True, text=True, cwd=os.path.join(HERE, "firmware"))
_dac_fail = [ln for ln in _dac.stdout.splitlines() if ln.startswith("[FAIL]")]
check_run("safety — the MCP4728 driver enforces the LED (20 mA), plate (18.8 V) and device-current (300 mA) limits, never programs the EEPROM, and powers up at 0 V", _dac, _dac_fail[:2])

_fwdir = os.path.join(HERE, "firmware")
_runs = [subprocess.run([sys.executable, "-I", os.path.join(_fwdir, n)], capture_output=True, text=True, cwd=_fwdir) for n in ("test_sensors.py", "test_lockin.py", "bringup_adc.py", "bringup_sensors.py")]
check("functional — the sensor drivers and the fixed-point lock-in pass their host tests (TMP117 Table 7-1 codes, MMC5983MA SET/RESET, LIS2DW12 scaling; lock-in DC, mains, phase, linearity, 32-bit headroom) and both bring-up scripts run clean against simulated chips", all(r.returncode == 0 for r in _runs), "; ".join(_detail(r, [ln for ln in r.stdout.splitlines() if ln.startswith("[FAIL]")][:2]) for r in _runs if r.returncode != 0)[:300] or "all pass")

_host = subprocess.run([sys.executable, "-I", os.path.join(HERE, "host", "test_host.py")], capture_output=True, text=True, cwd=os.path.join(HERE, "host"))
_host_fail = [ln for ln in _host.stdout.splitlines() if ln.startswith("[FAIL]")]
check_run("functional — the streaming protocol resynchronizes after garbage, damage and false sync patterns, the logger writes correct CSV, and the noise analysis recovers known ASD, tone amplitude and Allan slopes", _host, _host_fail[:2])

_sd = subprocess.run([sys.executable, "-I", os.path.join(HERE, "host", "test_slowdemod.py")], capture_output=True, text=True, cwd=os.path.join(HERE, "host"))
_sd_fail = [ln for ln in _sd.stdout.splitlines() if ln.startswith("[FAIL]")]
check_run("functional — the slow demodulation recovers a known step within its stated uncertainty on synthetic runs, removes a leaked witness, drops a drive-correlated witness (rule D) without reducing the signal, and flips sign with the polarity", _sd, _sd_fail)

_panel = subprocess.run([sys.executable, "-I", os.path.join(HERE, "heads_panel", "check_panel.py")], capture_output=True, text=True, cwd=os.path.join(HERE, "heads_panel"))
_panel_fail = [ln for ln in _panel.stdout.splitlines() if ln.startswith("[FAIL]")]
check_run("functional — the sensor-head panel for the early PCBA order: BOM equals two head-1 and two head-2 circuits, DRC has no unconnected nets or clearance errors, the panel meets Standard PCBA's 70 x 70 mm minimum", _panel, _panel_fail[:2])

# the layout trace-shape checker's own test (needs kiutils; skipped without it)
try:
    import kiutils  # noqa: F401
    _lay = subprocess.run([sys.executable, "-I", os.path.join(HERE, "layout", "test_mainboard_geometry.py")], capture_output=True, text=True, cwd=os.path.join(HERE, "layout"))
    _lay_fail = [ln for ln in _lay.stdout.splitlines() if "FAIL" in ln]
    check_run("functional — the main-board trace-shape checker catches an off-45 segment and an acute joint and passes a clean board (layout/test_mainboard_geometry.py)", _lay, _lay_fail[:2])
except ImportError:
    print("[SKIP] the layout trace-shape test needs kiutils")

# the fab files against the order route (Economic PCBA: U7 is not placed on the first articles)
import csv  # noqa: E402

sys.path.insert(0, os.path.join(HERE, "layout"))
from fab_route import DNP_FIRST_ARTICLES  # noqa: E402

with open(os.path.join(HERE, "fab", "bom.csv")) as _f:
    _bom = {d.strip() for r in csv.DictReader(_f) for d in r["Designator"].split(",")}
with open(os.path.join(HERE, "fab", "cpl.csv")) as _f:
    _cpl = {r["Designator"].strip() for r in csv.DictReader(_f)}
check("functional — the committed BOM and CPL leave out every part of DNP_FIRST_ARTICLES (a U7 in either file brings back the Standard-only unselected-parts prompt on an Economic order)", not (DNP_FIRST_ARTICLES & (_bom | _cpl)), f"left out: {sorted(DNP_FIRST_ARTICLES)}; BOM {len(_bom)} designators, CPL {len(_cpl)} rows")
check("functional — every BOM designator has a CPL row (nothing the assembler must place is missing from the placement file)", _bom <= _cpl, f"missing from the CPL: {sorted(_bom - _cpl)}" if not _bom <= _cpl else "all present")

# the readout panel (LED head, photodiode head, device card): the committed order files
import json  # noqa: E402

_op = os.path.join(HERE, "optics_panel", "out")
with open(os.path.join(_op, "drc.json")) as _f:
    _d = json.load(_f)
_err = [v for v in _d.get("violations", []) if v.get("severity") == "error"]
check("functional — the readout panel's committed board passes KiCad's design rules with every net connected", not _err and not _d.get("unconnected_items"),
      f"{len(_err)} errors, {len(_d.get('unconnected_items', []))} unconnected")
with open(os.path.join(_op, "bom.csv")) as _f:
    _ob = {d.strip(): r["LCSC Part #"] for r in csv.DictReader(_f) for d in r["Designator"].split(",")}
with open(os.path.join(_op, "cpl.csv")) as _f:
    _oc = {r["Designator"].strip() for r in csv.DictReader(_f)}
check("functional — the readout panel's BOM and CPL list the same 22 placements, including the LED, two photodiodes, two connectors and the card's 10 ohm resistor",
      set(_ob) == _oc and len(_oc) == 22 and sorted(_ob.values()).count("C145262") == 2 and "C131280" in _ob.values() and "C47019" in _ob.values() and list(_ob.values()).count("C160404") == 2,
      f"BOM {len(_ob)}, CPL {len(_oc)}")

if failures:
    print(f"\n{len(failures)} check(s) failed: {failures}")
    sys.exit(1)
print("\nAll checks passed.")
