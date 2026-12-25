# TODO — arcticoder

Things that need your hands, eyes or a purchasing decision for this experiment: ordering, printing, assembling, bench checks. File-creation work is not here; it is in
[TODO-agent.md](TODO-agent.md). The parts ledger is shared with the [`lab`](https://github.com/arcticoder/lab) repo (its `docs/inventory.md` and `docs/orders.md`), and the AliExpress
cart is one checkout across both repos. Done items move to [TODO-completed.md](TODO-completed.md).

---

## What I need from you

1. [ ] **Order 4-pin cables on AliExpress**: a pack of at least four JST-SH 1.0 mm 4-pin, both ends plugged, about 30 cm, sold as a Qwiic / STEMMA QT cable (wired pin 1 to pin 1). The January readout panel needs two, the later sensor heads the rest, and transit takes weeks. If the cart shows a shipping fee, stop and tell me.
2. [ ] **Saturday Dec 26, between 7:00 and 10:00: switch the printer on and tell me to start** (grey, already loaded): the new sensor bracket, then both vise plates; about 5 h in all, with a plate swap after each of the first two.
3. [ ] **Main board short check, `docs/bringup.md` section 0 step 2** (`mpremote run tools/rail_short_check.py`, then paste the summary), then section 1: the first power-up of the electronics already paid for.
4. [ ] **Swap the sensor bracket** (`docs/assembly.md` section 4, step 4): the new one carries the readout boards; after its print.
5. [ ] **Cut the ballast in the vise** (section 2): weigh and measure the first piece to get its grams per millimetre, then file to 10.0 g.
6. [ ] **Fit the moving parts and trim the arm** (sections 6 and 7): a spare copper pad stands in for the device card.
7. [ ] **Take down the lock-in build and put its parts back** (frees an 830-point board): the Pico, two LM358P and two CD4066BCN to `ICs & LCDs`; 10 kohm, 100 kohm and 1 Mohm resistors to `RESISTORS` / `10K-1M`, 5.1 kohm and 1 kohm to `1K-5.1K`; the capacitors to `TRANSISTORS / CAPACITORS`; the board to `BREADBOARDS`.

## En route

Nothing.
