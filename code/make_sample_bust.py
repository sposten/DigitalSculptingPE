"""Write the guide's sample creature bust as an STL, so you have something to check.

    uv run --no-project --with numpy --with scipy --with scikit-image python code/make_sample_bust.py

Writes to code/out/: a solid bust, a hollow one with two drain holes, and a
deliberately broken one. Everything is scaled to a chosen height in millimeters.
"""
import argparse
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from bust_sdf import BASE_Y, EYE, cone_capsule, length, mosk, to_mesh, write_stl

ap = argparse.ArgumentParser()
ap.add_argument("--height", type=float, default=100.0, help="finished height in mm")
ap.add_argument("--wall", type=float, default=2.5, help="shell wall in mm for the hollow version")
ap.add_argument("--step", type=float, default=.012, help="sampling step in model units")
args = ap.parse_args()
out = Path(__file__).parent / "out"
out.mkdir(exist_ok=True)

v, t = to_mesh(step=args.step)
scale = args.height / (v[:, 1].max() - v[:, 1].min())


def save(name, v, t):
    # Y-up model units -> Z-up millimeters, base on the bed
    w = np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1) * scale
    w[:, 2] -= w[:, 2].min()
    write_stl(out / name, w, t)
    print(f"{name:22s} {len(t):8,d} triangles")


save("mosk_solid.stl", v, t)

wall = args.wall / scale
hole_r = 2.0 / scale                              # 4 mm holes


def hollow(p):
    d = mosk(p)
    inner = mosk(p, "secondary") + wall           # smooth inside, detailed outside
    # keep the thin horns and ears solid: only hollow the core
    core = np.sqrt((p[..., 0] / .47) ** 2 + ((p[..., 1] - .05) / .92) ** 2 + ((p[..., 2] - .05) / .75) ** 2) - 1
    inner = np.maximum(inner, core * .5)
    inner = np.maximum(inner, p[..., 1] - .80)    # stop below the horn roots
    q = np.concatenate([np.abs(p[..., :1]), p[..., 1:]], -1)
    inner = np.maximum(inner, .17 - length(q - EYE))   # keep the eyes solid
    d = np.maximum(d, -inner)
    for z in (-.32, .12):                         # vent and drain, through the base
        d = np.maximum(d, -cone_capsule(p, (0, BASE_Y - .1, z), (0, BASE_Y + .40, z), hole_r, hole_r))
    return d


hv, ht = to_mesh(step=args.step, fn=hollow)
# Hollowing leaves a few tiny bubbles sealed inside the cheeks. Fill them by
# dropping every connected piece except the biggest.
edges = np.vstack([ht[:, [0, 1]], ht[:, [1, 2]]])
graph = coo_matrix((np.ones(len(edges)), edges.T), shape=(len(hv), len(hv)))
_, label = connected_components(graph, directed=False)
face_label = label[ht[:, 0]]
ht = ht[face_label == np.bincount(face_label).argmax()]
save("mosk_hollow.stl", hv, ht)

# Broken on purpose: a hole in the scalp and a few flipped triangles.
c = v[t].mean(axis=1)
keep = ~((c[:, 1] > .98) & (np.abs(c[:, 0]) < .08))
bt = t[keep].copy()
bt[1000:1040] = bt[1000:1040][:, ::-1]
save("mosk_broken.stl", v, bt)
