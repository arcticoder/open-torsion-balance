# TODO — arcticoder

Things that need your hands, eyes or a purchasing decision for this experiment: ordering, printing, assembling, bench checks. File-creation work is not here; it is in
[TODO-agent.md](TODO-agent.md). The parts ledger is shared with the [`lab`](https://github.com/arcticoder/lab) repo (its `docs/inventory.md` and `docs/orders.md`), and the AliExpress
cart is one checkout across both repos. Done items move to [TODO-completed.md](TODO-completed.md).

---

## What I need from you

1. [ ] **Decide whether the build continues, after reading the audit (`docs/kb/project_workflow_notes.md`, 2026-12-07 entry):** if it does, my next job is the layout of the two optical readout boards (LED head and photodiode head), which have never been laid out or ordered; the JLC order for them goes to the top of this list once their files pass DRC.
2. [ ] **Solder the headers onto the RP2040-Zero** (they came with it): it becomes the measuring tool for bring-up, so your Pico stays on the lock-in build.
3. [ ] **Main board bring-up, `docs/bringup.md` sections 0 and 1** (first look at the board and first USB power, with the RP2040-Zero as the measuring tool, its dividers and a cut USB-A to USB-C cable set up as the document's preparation section says): the first real test of the electronics.

## En route

- AliExpress (2026-12-03 order): 5 pointed 30 W soldering tips, a steel-wool tip cleaner and 2 CR927 cells (one stays in inventory); details in `lab/docs/orders.md`.
- AliExpress: the LR44 cells for the calipers (2026-11-10 order; estimated delivery 2026-12-04 08:30-12:30, AliExpress's latest promise 2027-01-13; the calipers stay without a cell until then, then the digital calipers measure the strip, the ballast and the weight diameters).
