"""harvest.py — run under the SKiDL venv: print the optical heads' parts, footprints and nets as JSON (pcbnew segfaults under that venv, so build_panel.py runs under the system Python)."""

import builtins
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "schematic"))
sys.path.insert(0, os.path.join(HERE, ".."))
os.environ.setdefault("KICAD9_SYMBOL_DIR", "/usr/share/kicad/symbols")

import heads  # noqa: E402

out = {}
for kind in ("led_head", "pd_head"):
    getattr(heads, kind)()
    parts = []
    for p in builtins.default_circuit.parts:
        lcsc = p.fields.get("LCSC")
        if not lcsc or lcsc == "C0":
            continue
        pins = [(str(pin.num), pin.net.name if pin.net is not None and len([q for q in pin.net.pins if q.part is not None]) > 1 else None) for pin in p.pins]
        parts.append({"lcsc": int(lcsc[1:]), "footprint": p.footprint.split(":")[1], "role": p.fields.get("Role", ""), "value": str(p.value), "pins": pins})
    out[kind] = parts
print("JSON:" + json.dumps(out))
