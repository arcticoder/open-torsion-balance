# TODO — arcticoder

Things that need your hands, eyes or a purchasing decision for this experiment: ordering, printing, assembling, bench checks. File-creation work is not here; it is in
[TODO-agent.md](TODO-agent.md). The parts ledger is shared with the [`lab`](https://github.com/arcticoder/lab) repo (its `docs/inventory.md` and `docs/orders.md`), and the AliExpress
cart is one checkout across both repos. Done items move to [TODO-completed.md](TODO-completed.md).

---

## What I need from you

1. [ ] **Measure with the calipers** (mm, two decimals): the brass rod's diameter; the 20, 10 and 5 g weights' diameters; the torsion sheet's thickness at a corner of the stock roll (not the hung strip); the body diameter, rim diameter and body length of one red LED and one PT334-6C. The LED and photodiode figures set the sensor bracket's seats.
2. [ ] **Run the lock-in** (`lab/signal_conditioning/lockin_amplifier`): pull the `GP28` jumper, `mpremote run main.py`; if `VA`/`VB` are not near 1.1 V at `floor`, `mpremote mount . run diagnose_demod.py` and send me the output. It is the readout's demodulator.
3. [ ] **Build the optical readout on it** (`lab/signal_conditioning/optical_shadow_readout/breadboard.md`, parts on hand), then `mpremote run main.py`: this is the balance's position sensor.
4. [ ] **Download the vise's STL files** (Printables model 165590) into this repo's folder, and tell me when you have a print day: the ballast cut waits on the vise.
5. [ ] **Solder the headers onto the RP2040-Zero** (they came with it): it is the measuring tool for the main board.
6. [ ] **Main board bring-up, `docs/bringup.md` sections 0 and 1**: the first test of the electronics already paid for.

## En route

- AliExpress (2026-12-03 order): 5 pointed 30 W soldering tips, a steel-wool tip cleaner and 2 CR927 cells (one stays in inventory); details in `lab/docs/orders.md`.
