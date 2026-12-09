"""
build_panel.py — the readout panel for a JLC Economic-PCBA order: the LED head, the photodiode head and the device card.

    /usr/bin/python3 hardware/instrument/optics_panel/build_panel.py

Parts and nets of the two heads come from ../schematic/heads.py (through harvest.py in the SKiDL venv); positions are in board_spec.py.
Each board is routed on its own (Freerouting), then placed in one panel with 2 mm routed slots, one tab with mouse bites at each end,
5 mm rails, three tooling holes and three fiducials. Outputs in out/: the panel, DRC report, Gerbers + drill (zip), BOM, CPL, renders.
To check in JLC's preview before paying: the part rotations (LED and photodiode polarity above all) and the slot/mouse-bite drawing.
"""

import csv
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import board_spec as S  # noqa: E402

LIB = os.path.abspath(os.path.join(HERE, "..", "lib", "jlc.pretty"))
OUT = os.path.join(HERE, "out")
VENV_PY = os.path.expanduser("~/.venvs/lab-hw/bin/python")
FREEROUTING = os.path.expanduser("~/tools/freerouting/freerouting-2.5.0-linux-x64/bin/freerouting")
MM = pcbnew.FromMM

GAP, TAB, RAIL, WEB = 2.0, 3.0, 5.0, 1.5
PANEL_W = PANEL_H = 70.0  # JLC's minimum for Standard assembly, so either assembly type will take the panel
_x = (PANEL_W - S.HEAD_L) / 2
_y = [RAIL + GAP]
_y.append(_y[0] + S.HEAD_W + 2 * GAP + WEB)
_y.append(_y[1] + S.HEAD_W + 2 * GAP + WEB)
assert _y[2] + S.CARD_W + GAP + RAIL <= PANEL_H, "the three boards do not fit the panel"
BOARDS = {"LED": ("led_head", _x, _y[0], S.HEAD_L, S.HEAD_W), "PD": ("pd_head", _x, _y[1], S.HEAD_L, S.HEAD_W),
          "CARD": ("device_card", (PANEL_W - S.CARD_L) / 2, _y[2], S.CARD_L, S.CARD_W)}


def to_jxl(png):
    """Lossless .jxl through the venv (the system Python has no JXL plugin)."""
    tools = os.path.join(HERE, "..", "..", "..", "tools")
    subprocess.run([VENV_PY, "-c", "import sys; sys.path.insert(0, sys.argv[1]); from to_jxl import to_jxl; to_jxl(sys.argv[2])", tools, png], check=True, capture_output=True)


def vec(x, y):
    return pcbnew.VECTOR2I(MM(x), MM(y))


def netlist():
    with tempfile.TemporaryDirectory() as tmp:  # SKiDL writes .erc and .log files into the working directory
        raw = subprocess.run([VENV_PY, os.path.join(HERE, "harvest.py")], check=True, capture_output=True, text=True, cwd=tmp).stdout
    data = json.loads([ln for ln in raw.splitlines() if ln.startswith("JSON:")][0][5:])
    card = [{"lcsc": S.CARD_R_LCSC, "footprint": "R2512", "role": "device resistor, 10 ohm 1 W", "pins": [("1", "A"), ("2", "B")]}]
    data["device_card"] = card
    return data


def layout(kind, parts):
    """[(part, u, v, rotation)] for one board."""
    if kind == "device_card":
        return [(parts[0],) + S.CARD_R]
    out, k = [], 0
    for p in parts:
        if p["role"] in S.PLACE[kind]:
            out.append((p,) + S.PLACE[kind][p["role"]])
        else:
            out.append((p,) + S.PASSIVE_SLOTS[k])
            k += 1
    assert len([1 for p, *_ in out if p["role"] in S.PLACE[kind]]) == len(S.PLACE[kind]), "a placed role is missing from the netlist"
    return out


def segment(board, a, b):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(vec(*a))
    s.SetEnd(vec(*b))
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(MM(0.05))
    board.Add(s)


def loop(board, pts):
    for a, b in zip(pts, pts[1:] + pts[:1]):
        segment(board, a, b)


def hole(board, x, y, d, ref):
    fp = pcbnew.FOOTPRINT(board)
    fp.SetReference(ref)
    fp.Reference().SetVisible(False)
    fp.SetPosition(vec(x, y))
    pad = pcbnew.PAD(fp)
    pad.SetAttribute(pcbnew.PAD_ATTRIB_NPTH)
    pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    pad.SetSize(vec(d, d))
    pad.SetDrillSize(vec(d, d))
    pad.SetLayerSet(pcbnew.LSET.AllCuMask())
    pad.SetPosition(vec(x, y))
    fp.Add(pad)
    board.Add(fp)


def wire_pad(board, x, y, ref, net):
    fp = pcbnew.FOOTPRINT(board)
    fp.SetReference(ref)
    fp.Reference().SetVisible(False)
    fp.SetPosition(vec(x, y))
    pad = pcbnew.PAD(fp)
    pad.SetNumber("1")
    pad.SetAttribute(pcbnew.PAD_ATTRIB_PTH)
    pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    pad.SetSize(vec(S.CARD_WIRE_PAD, S.CARD_WIRE_PAD))
    pad.SetDrillSize(vec(S.CARD_WIRE_DRILL, S.CARD_WIRE_DRILL))
    pad.SetLayerSet(pad.PTHMask())
    pad.SetPosition(vec(x, y))
    pad.SetNet(net)
    fp.Add(pad)
    board.Add(fp)


def fiducial(board, x, y, ref):
    fp = pcbnew.FOOTPRINT(board)
    fp.SetReference(ref)
    fp.Reference().SetVisible(False)
    fp.SetPosition(vec(x, y))
    pad = pcbnew.PAD(fp)
    pad.SetAttribute(pcbnew.PAD_ATTRIB_SMD)
    pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    pad.SetSize(vec(1.0, 1.0))
    ls = pcbnew.LSET()
    ls.AddLayer(pcbnew.F_Cu)
    ls.AddLayer(pcbnew.F_Mask)
    pad.SetLayerSet(ls)
    pad.SetLocalSolderMaskMargin(MM(0.5))
    pad.SetPosition(vec(x, y))
    fp.Add(pad)
    board.Add(fp)


def keepout(board, x, y, r):
    """No tracks, vias or pour under a screw head and washer, on either face."""
    z = pcbnew.ZONE(board)
    z.SetIsRuleArea(True)
    ls = pcbnew.LSET()
    ls.AddLayer(pcbnew.F_Cu)
    ls.AddLayer(pcbnew.B_Cu)
    z.SetLayerSet(ls)
    z.SetDoNotAllowTracks(True)
    z.SetDoNotAllowVias(True)
    z.SetDoNotAllowZoneFills(True) if hasattr(z, "SetDoNotAllowZoneFills") else z.SetDoNotAllowCopperPour(True)
    z.SetDoNotAllowPads(False)
    z.SetDoNotAllowFootprints(False)
    o = z.Outline()
    o.NewOutline()
    import math
    for k in range(16):
        a = 2 * math.pi * k / 16
        o.Append(MM(x + r * math.cos(a)), MM(y + r * math.sin(a)))
    board.Add(z)


def new_board():
    board = pcbnew.BOARD()
    board.SetCopperLayerCount(2)
    ds = board.GetDesignSettings()
    ds.SetBoardThickness(MM(S.HEAD_T))
    nc = ds.m_NetSettings.GetDefaultNetclass()
    nc.SetTrackWidth(MM(0.25))
    nc.SetClearance(MM(0.2))
    nc.SetViaDiameter(MM(0.6))
    nc.SetViaDrill(MM(0.3))
    return board


def populate(board, name, kind, parts, ox, oy, nets, refs, bom, cpl):
    def net(n):
        full = "%s/%s" % (name, n)
        if full not in nets:
            nets[full] = pcbnew.NETINFO_ITEM(board, full)
            board.Add(nets[full])
        return nets[full]

    for p, u, v, rot in layout(kind, parts):
        fp = pcbnew.FootprintLoad(LIB, p["footprint"])
        letter = {160404: "J", 398355: "U", 131280: "D", 145262: "D"}.get(p["lcsc"], "R" if p["footprint"].startswith("R") else "C")
        refs[letter] = refs.get(letter, 0) + 1
        des = "%s%d" % (letter, refs[letter])
        fp.SetReference(des)
        fp.SetValue(p["footprint"])
        fp.Reference().SetVisible(False)
        fp.Value().SetVisible(False)
        fp.SetPosition(vec(ox + u, oy + v))
        fp.SetOrientationDegrees(rot)
        for pad in fp.Pads():
            for num, nname in p["pins"]:
                if pad.GetNumber() == num and nname:
                    pad.SetNet(net(nname))
        board.Add(fp)
        bom.setdefault((p["lcsc"], p["footprint"]), []).append(des)
        cpl.append((des, ox + u, oy + v, rot))
    if kind == "device_card":
        for k, ((u, v), n) in enumerate(zip(S.CARD_WIRE_HOLES, ("A", "B"))):
            wire_pad(board, ox + u, oy + v, "W%d" % (k + 1), net(n))
        bolts = S.CARD_BOLTS
    else:
        bolts = S.HEAD_BOLTS
    for k, (u, v) in enumerate(bolts):
        hole(board, ox + u, oy + v, S.BOLT_HOLE_D, "%s_H%d" % (name, k + 1))
        keepout(board, ox + u, oy + v, S.BOLT_KEEPOUT_R)
    return [net]


def label(board, text, x, y, size=1.0, layer=pcbnew.B_SilkS):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(text)
    t.SetPosition(vec(x, y))
    t.SetLayer(layer)
    t.SetTextSize(vec(size, size))
    t.SetTextThickness(MM(0.15))
    if layer == pcbnew.B_SilkS:
        t.SetMirrored(True)
    board.Add(t)


def import_ses(board, ses, dx, dy):
    """Add Freerouting's wires and vias, shifted by (dx, dy) mm (units in the session file are 0.1 um, y negated)."""
    text = open(ses).read()
    text = text[text.index("(network_out"):]
    layers = {"F.Cu": pcbnew.F_Cu, "B.Cu": pcbnew.B_Cu}
    at = lambda x, y: pcbnew.VECTOR2I(int(x) * 100 + MM(dx), -int(y) * 100 + MM(dy))  # noqa: E731
    for m in re.finditer(r'\(net "?([^"\s]+)"?(.*?)\n      \)', text, re.S):
        ni = board.FindNet(m.group(1))
        assert ni is not None, "unknown net in session file: " + m.group(1)
        for w in re.finditer(r'\(path (\S+) (\d+)\s+([-\d\s]+)\)', m.group(2)):
            nums = list(map(int, w.group(3).split()))
            pts = [(nums[i], nums[i + 1]) for i in range(0, len(nums), 2)]
            for a, b in zip(pts, pts[1:]):
                t = pcbnew.PCB_TRACK(board)
                t.SetStart(at(*a))
                t.SetEnd(at(*b))
                t.SetWidth(int(w.group(2)) * 100)
                t.SetLayer(layers[w.group(1)])
                t.SetNet(ni)
                board.Add(t)
        for v in re.finditer(r'\(via "?[^"\s]*"?\s+(-?\d+) (-?\d+)', m.group(2)):
            via = pcbnew.PCB_VIA(board)
            via.SetPosition(at(int(v.group(1)), int(v.group(2))))
            via.SetWidth(MM(0.6))
            via.SetDrill(MM(0.3))
            via.SetViaType(pcbnew.VIATYPE_THROUGH)
            via.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            via.SetNet(ni)
            board.Add(via)


def route_one(name, kind, parts, w, h):
    """Route one board on its own; returns the session file."""
    board = new_board()
    e = 0.35  # the router's outline is inset so its tracks end up 0.5 mm or more from the real board edge
    for p0, p1 in (((e, e), (w - e, e)), ((w - e, e), (w - e, h - e)), ((w - e, h - e), (e, h - e)), ((e, h - e), (e, e))):
        segment(board, p0, p1)
    populate(board, name, kind, parts, 0.0, 0.0, {}, {}, {}, [])
    pour(board, name, 0.0, 0.0, w, h, (pcbnew.B_Cu,))  # a ground plane on the back, so the router drops vias to it instead of threading ground
    base = os.path.join(OUT, "route_" + name.lower())
    board.Save(base + ".kicad_pcb")
    board = pcbnew.LoadBoard(base + ".kicad_pcb")
    pcbnew.ExportSpecctraDSN(board, base + ".dsn")
    subprocess.run([FREEROUTING, "-de", base + ".dsn", "-do", base + ".ses", "-mp", "30"], check=True, capture_output=True, timeout=600)
    return base + ".ses"


def slots(board, x0, y0, w, h):
    """The routed slot round a board: two closed C shapes, leaving one TAB at the middle of each end, with mouse bites on the board edge."""
    mid = y0 + h / 2
    a, b = mid - TAB / 2, mid + TAB / 2
    loop(board, [(x0 - GAP, a), (x0 - GAP, y0 - GAP), (x0 + w + GAP, y0 - GAP), (x0 + w + GAP, a), (x0 + w, a), (x0 + w, y0), (x0, y0), (x0, a)])
    loop(board, [(x0 - GAP, b), (x0, b), (x0, y0 + h), (x0 + w, y0 + h), (x0 + w, b), (x0 + w + GAP, b), (x0 + w + GAP, y0 + h + GAP), (x0 - GAP, y0 + h + GAP)])
    for x in (x0, x0 + w):
        for k in range(4):
            hole(board, x, mid - 1.2 + 0.8 * k, 0.5, "MB")


def pour(board, name, x0, y0, w, h, layers=(pcbnew.F_Cu, pcbnew.B_Cu)):
    gnd = board.FindNet(name + "/GND")
    if gnd is None:
        return
    for layer in layers:
        z = pcbnew.ZONE(board)
        z.SetLayer(layer)
        z.SetNet(gnd)
        z.SetLocalClearance(MM(0.25))
        z.SetMinThickness(MM(0.2))
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL)
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        o = z.Outline()
        o.NewOutline()
        for x, y in ((x0 + 0.4, y0 + 0.4), (x0 + w - 0.4, y0 + 0.4), (x0 + w - 0.4, y0 + h - 0.4), (x0 + 0.4, y0 + h - 0.4)):
            o.Append(MM(x), MM(y))
        board.Add(z)


def drop_stray_vias(board):
    """The router sometimes leaves a signal via with copper on one face only: remove any non-ground via with no back-face track ending on it."""
    ends = {(p.x, p.y) for t in board.GetTracks() if t.GetClass() == "PCB_TRACK" and t.GetLayer() == pcbnew.B_Cu for p in (t.GetStart(), t.GetEnd())}
    for v in [t for t in board.GetTracks() if t.GetClass() == "PCB_VIA"]:
        pos = v.GetPosition()
        if not v.GetNetname().endswith("/GND") and not any(abs(pos.x - x) < MM(0.01) and abs(pos.y - y) < MM(0.01) for x, y in ends):
            board.Remove(v)


def stitch(board, boards, step=1.3, r=0.55):
    """Ground vias wherever both faces' pours cover a whole disc of radius r, so every front pour island reaches the back plane."""
    import math
    zones = [z for z in board.Zones() if not z.GetIsRuleArea()]
    n = 0
    for name, (_, ox, oy, w, h) in boards.items():
        front = [z for z in zones if z.GetNetname() == name + "/GND" and z.GetLayer() == pcbnew.F_Cu]
        back = [z for z in zones if z.GetNetname() == name + "/GND" and z.GetLayer() == pcbnew.B_Cu]
        if not front or not back:
            continue
        y = oy + 1.0
        while y < oy + h - 0.9:
            x = ox + 1.0
            while x < ox + w - 0.9:
                pts = [vec(x, y)] + [vec(x + r * math.cos(k * math.pi / 4), y + r * math.sin(k * math.pi / 4)) for k in range(8)]
                if all(front[0].HitTestFilledArea(pcbnew.F_Cu, p) and back[0].HitTestFilledArea(pcbnew.B_Cu, p) for p in pts):
                    via = pcbnew.PCB_VIA(board)
                    via.SetPosition(vec(x, y))
                    via.SetWidth(MM(0.6))
                    via.SetDrill(MM(0.3))
                    via.SetViaType(pcbnew.VIATYPE_THROUGH)
                    via.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
                    via.SetNet(front[0].GetNet())
                    board.Add(via)
                    n += 1
                x += step
            y += step
        # any front island still without a via (a pocket beside one pad): search it finely with a smaller clear disc
        polys = front[0].GetFilledPolysList(pcbnew.F_Cu)
        for i in range(polys.OutlineCount()):
            o = polys.Outline(i)
            if any(t.GetClass() == "PCB_VIA" and t.GetNetname() == name + "/GND" and o.PointInside(t.GetPosition()) for t in board.GetTracks()):
                continue
            bb = o.BBox()
            grid = [(bb.GetLeft() + MM(0.05) * a, bb.GetTop() + MM(0.05) * c) for a in range(bb.GetWidth() // MM(0.05)) for c in range(bb.GetHeight() // MM(0.05))]
            pads = [pd.GetBoundingBox() for f in board.GetFootprints() for pd in f.Pads()]
            for x, y in grid:
                pts = [pcbnew.VECTOR2I(x, y)] + [pcbnew.VECTOR2I(int(x + MM(0.32) * math.cos(k * math.pi / 4)), int(y + MM(0.32) * math.sin(k * math.pi / 4))) for k in range(8)]
                near_pad = any(pb.GetLeft() - MM(0.35) < x < pb.GetRight() + MM(0.35) and pb.GetTop() - MM(0.35) < y < pb.GetBottom() + MM(0.35) for pb in pads)
                if not near_pad and all(o.PointInside(q) and back[0].HitTestFilledArea(pcbnew.B_Cu, q) for q in pts):
                    via = pcbnew.PCB_VIA(board)
                    via.SetPosition(pcbnew.VECTOR2I(x, y))
                    via.SetWidth(MM(0.6))
                    via.SetDrill(MM(0.3))
                    via.SetViaType(pcbnew.VIATYPE_THROUGH)
                    via.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
                    via.SetNet(front[0].GetNet())
                    board.Add(via)
                    n += 1
                    break
            else:
                pass  # left open: the connectivity check rejects this routing
    return n


def routes_clean(name, kind, parts, w, h, ses):
    """Finish one routed board by itself exactly as in the panel and ask KiCad whether every net is connected."""
    board = new_board()
    loop(board, [(0, 0), (w, 0), (w, h), (0, h)])
    populate(board, name, kind, parts, 0.0, 0.0, {}, {}, {}, [])
    import_ses(board, ses, 0.0, 0.0)
    pour(board, name, 0.0, 0.0, w, h)
    path = os.path.join(OUT, "route_check_%s.kicad_pcb" % name.lower())
    board.Save(path)
    board = pcbnew.LoadBoard(path)
    drop_stray_vias(board)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    stitch(board, {name: (kind, 0.0, 0.0, w, h)})
    board.Save(path)
    board = pcbnew.LoadBoard(path)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    board.Save(path)
    report = path[:-10] + ".json"
    subprocess.run(["kicad-cli", "pcb", "drc", "--format", "json", "--severity-error", "--output", report, path], capture_output=True)
    d = json.load(open(report))
    return not d.get("unconnected_items") and not d.get("violations")


def route_until_clean(name, kind, parts, w, h, attempts=20):
    """Freerouting is not deterministic: route again until the board is fully connected and passes DRC."""
    for k in range(1, attempts + 1):
        ses = route_one(name, kind, parts, w, h)
        if routes_clean(name, kind, parts, w, h, ses):
            print("%s routed clean on attempt %d" % (name, k))
            return ses
    raise SystemExit("%s: no clean routing in %d attempts" % (name, attempts))


def main():
    os.makedirs(OUT, exist_ok=True)
    data = netlist()
    sessions = {name: route_until_clean(name, kind, data[kind], w, h) for name, (kind, _, _, w, h) in BOARDS.items()}

    board = new_board()
    loop(board, [(0, 0), (PANEL_W, 0), (PANEL_W, PANEL_H), (0, PANEL_H)])
    for i, (x, y) in enumerate(((2.5, 2.5), (PANEL_W - 2.5, 2.5), (2.5, PANEL_H - 2.5))):
        hole(board, x, y, 2.0, "TH%d" % (i + 1))
    for i, (x, y) in enumerate(((8.0, 2.5), (PANEL_W - 8.0, 2.5), (PANEL_W - 8.0, PANEL_H - 2.5))):
        fiducial(board, x, y, "FID%d" % (i + 1))
    nets, refs, bom, cpl = {}, {}, {}, []
    for name, (kind, ox, oy, w, h) in BOARDS.items():
        populate(board, name, kind, data[kind], ox, oy, nets, refs, bom, cpl)
        import_ses(board, sessions[name], ox, oy)
        slots(board, ox, oy, w, h)
        pour(board, name, ox, oy, w, h)
    label(board, "LED HEAD", BOARDS["LED"][1] + 11.0, BOARDS["LED"][2] + 11.7)
    label(board, "PD HEAD", BOARDS["PD"][1] + 11.0, BOARDS["PD"][2] + 11.7)
    for name in ("LED", "PD"):
        label(board, "FLAG", BOARDS[name][1] + 3.2, BOARDS[name][2] + 2.0)
    label(board, "CARD 10R", BOARDS["CARD"][1] + 12.0, BOARDS["CARD"][2] + 14.2)
    path = os.path.join(OUT, "optics_panel.kicad_pcb")
    board.Save(path)
    board = pcbnew.LoadBoard(path)  # the zone filler segfaults on a board that has not been through a save and load
    drop_stray_vias(board)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    stitch(board, BOARDS)
    board.Save(path)
    board = pcbnew.LoadBoard(path)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    board.Save(path)

    with open(os.path.join(OUT, "bom.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
        for (lcsc, name), des in sorted(bom.items(), key=lambda kv: kv[1][0]):
            w.writerow([name, ",".join(des), name, "C%d" % lcsc])
    with open(os.path.join(OUT, "cpl.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
        for des, x, y, rot in cpl:
            w.writerow([des, "%.3fmm" % x, "%.3fmm" % -y, "Top", "%d" % rot])
    g = os.path.join(OUT, "gerbers")
    os.makedirs(g, exist_ok=True)
    cli = lambda *a, **k: subprocess.run(["kicad-cli", "pcb"] + list(a), capture_output=True, **k)  # noqa: E731
    cli("export", "gerbers", "--output", g + "/", "--layers", "F.Cu,B.Cu,F.Paste,F.Mask,B.Mask,F.SilkS,B.SilkS,Edge.Cuts", path, check=True)
    cli("export", "drill", "--output", g + "/", "--format", "excellon", "--drill-origin", "absolute", "--excellon-separate-th", path, check=True)
    z = os.path.join(OUT, "optics_panel_gerbers.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for fn in sorted(os.listdir(g)):
            zf.write(os.path.join(g, fn), fn)
    cli("drc", "--format", "json", "--severity-all", "--output", os.path.join(OUT, "drc.json"), path)
    for side in ("top", "bottom"):
        png = os.path.join(OUT, "optics_panel_%s.png" % side)
        cli("render", "--output", png, "--side", side, "--width", "1100", "--height", "1400", path)
        if os.path.exists(png):
            to_jxl(png)
    for fn in os.listdir(OUT):  # per-board routing files and KiCad's local state are intermediates
        if fn.startswith("route_") or fn.endswith(".kicad_prl"):
            os.remove(os.path.join(OUT, fn))
    d = json.load(open(os.path.join(OUT, "drc.json")))
    errs = [v for v in d.get("violations", []) if v.get("severity") == "error"]
    print("panel %.1f x %.1f mm; DRC errors %d, unconnected %d, warnings %d" % (PANEL_W, PANEL_H, len(errs), len(d.get("unconnected_items", [])),
                                                                              len(d.get("violations", [])) - len(errs)))
    return 1 if errs or d.get("unconnected_items") else 0


if __name__ == "__main__":
    sys.exit(main())
