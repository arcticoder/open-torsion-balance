# TODO — arcticoder

Things that need your hands, eyes or a purchasing decision for this experiment: ordering, printing, assembling, bench checks. File-creation work is not here; it is in
[TODO-agent.md](TODO-agent.md). The parts ledger is shared with the [`lab`](https://github.com/arcticoder/lab) repo (its `docs/inventory.md` and `docs/orders.md`), and the AliExpress
cart is one checkout across both repos. Done items move to [TODO-completed.md](TODO-completed.md).

---

## What I need from you

1. [ ] **First power-up** (`docs/bringup.md` section 1): the first board shows the `RPI-RP2` drive; touch the six parts in `docs/img/main_board_heat_check.jxl`, then preparation 3 (voltage calibration) and the rail voltages. Put a tape label `A` on its back. Before plugging in the second board, run the short check on it and label it `B`.
2. [ ] **Swap the sensor bracket** (`docs/assembly.md` section 4, step 4): the new one carries the readout boards; after its print.
3. [ ] **Cut the ballast in the vise** (section 2): weigh and measure the first piece to get its grams per millimetre, then file to 10.0 g.
4. [ ] **Fit the moving parts and trim the arm** (sections 6 and 7): a spare copper pad stands in for the device card.
5. [ ] **Take down the lock-in build and put its parts back** (frees an 830-point board): the Pico, two LM358P and two CD4066BCN to `ICs & LCDs`; 10 kohm, 100 kohm and 1 Mohm resistors to `RESISTORS` / `10K-1M`, 5.1 kohm and 1 kohm to `1K-5.1K`; the capacitors to `TRANSISTORS / CAPACITORS`; the board to `BREADBOARDS`.

6. [ ] **Give the listing details of the 2026-12-29 AliExpress order** so it can be tracked (order date, order number, the item URLs and variants, prices, shipping, expected arrival): (a) double-ended 4-pin JST-SH 1.0 mm cables (for the readout panel and sensor heads, `optics_panel/ORDER.md`), (b) inline USB-C current meter (`bringup.md` section 4 step 5, power budget). The agent then logs them in `lab/docs/orders.md` and `lab/docs/inventory.md`.

## En route

The 2026-12-29 AliExpress order (placed by the user): double-ended 4-pin JST-SH cables and an inline USB-C current meter. Listing details not yet given (item 6 above).
