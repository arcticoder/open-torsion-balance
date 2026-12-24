"""
render_readout.py — close-up views of the optical readout: the printed sensor bracket, the two readout boards on its prongs, the arm's flag finger
(the cable plugs are modelled as part of the boards), from balance.py's CAD (docs/img/readout_preview.jxl).

    ~/.venvs/lab-hw/bin/python hardware/balance/render_readout.py

Four views (oblique from outside, oblique from the flag side, side along y, top). Printed bracket grey, boards green, screws and nuts dark, the arm blue.
Part names and colours are in the figure title; the bracket is meant to touch the boards (each sits on its prong), nothing else touches the arm.
"""

import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

import cadquery as cq

import balance as B

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from to_jxl import to_jxl  # noqa: E402

SHOW = {"sensor_bracket": "#b9bcc2", "led_board": "#2e9e55", "pd_board": "#2e9e55", "hw_led_board": "#222222", "hw_pd_board": "#222222", "arm": "#2a7fff"}


def draw(ax, parts, box, elev, azim, title):
    (x0, x1), (y0, y1), (z0, z1) = box
    for name, col in SHOW.items():
        if name not in parts:
            continue
        wp = parts[name][0]
        if name == "arm":  # only the arm's end (the flag finger) is shown: the rest of the board would hide the prongs
            wp = wp.intersect(cq.Workplane("XY").box(60, 80, 200, centered=False).translate((x0, y0, 0)))
        verts, tris = wp.val().tessellate(0.1)
        v = np.array([(p.x, p.y, p.z) for p in verts])
        t = np.array(tris)
        n = np.cross(v[t][:, 1] - v[t][:, 0], v[t][:, 2] - v[t][:, 0])
        n = n / (np.linalg.norm(n, axis=1)[:, None] + 1e-12)
        shade = 0.55 + 0.45 * np.abs(n @ np.array([0.3, -0.5, 0.8]))
        base = np.array(matplotlib.colors.to_rgb(col))
        poly = Poly3DCollection(v[t], edgecolor="none")
        poly.set_facecolor([tuple(np.clip(base * s, 0, 1)) for s in shade])
        ax.add_collection3d(poly)
    ax.set_xlim(x0, x1), ax.set_ylim(y0, y1), ax.set_zlim(z0, z1)
    ax.set_box_aspect((x1 - x0, y1 - y0, z1 - z0))
    ax.view_init(elev=elev, azim=azim)
    ax.set_title(title, fontsize=9)
    ax.set_xlabel("x (mm)"), ax.set_ylabel("y (mm)")
    if elev < 89:
        ax.set_zlabel("z (mm)")
    else:
        ax.set_zticks([])


def main():
    bl, cl = B.balance_solve()
    parts = B.build(bl, cl)
    bb = parts["sensor_bracket"][0].val().BoundingBox()
    pad = 14
    box = ((bb.xmin - pad, bb.xmax + 30), (bb.ymin - 24, bb.ymax + 6), (bb.zmin - 4, bb.zmax + 6))
    fig = plt.figure(figsize=(15, 11))
    views = ((24, -50, "from outside (-x, -y side): cable plugs and board backs"), (24, 140, "from the flag side (+x, +y)"),
             (0, -90, "side along y: boards on the prong faces, finger between"), (90, -90, "top: boards, finger, cable plugs toward -x"))
    for i, (e, a, t) in enumerate(views):
        draw(fig.add_subplot(2, 2, i + 1, projection="3d"), parts, box, e, a, t)
    fig.suptitle("Readout close-up: sensor_bracket (grey) with led_board (top) and pd_board (bottom) in green, screws and nuts dark, arm blue", fontsize=11)
    out = os.path.join(os.path.dirname(B.OUT), "..", "..", "docs", "img", "readout_preview.png")
    fig.savefig(out, dpi=100, bbox_inches="tight")
    print("wrote", os.path.relpath(to_jxl(out)))


if __name__ == "__main__":
    main()
