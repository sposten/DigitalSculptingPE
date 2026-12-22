"""Is this sculpt ready to print? A read-only mesh check that runs in Blender.

    blender --background --factory-startup --python code/check_print_ready.py -- \
        model.stl --height 100 --min-wall 1.0

It never changes your file. It reports size, triangle count, holes, flipped
faces, separate shells, volume, and an estimate of wall thickness, then exits
with code 0 (ready), 1 (needs work) or 2 (could not run).
STL and OBJ files don't store units; like most slicers, this reads 1 unit as 1 mm.
"""
import argparse
import json
import math
import random
import sys

import bmesh
import bpy
from mathutils.bvhtree import BVHTree


def load(path):
    """Import a file into an empty scene and return one bmesh in world space."""
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()
    ext = path.lower().rsplit(".", 1)[-1]
    if ext == "stl":
        bpy.ops.wm.stl_import(filepath=path)
    elif ext == "obj":
        bpy.ops.wm.obj_import(filepath=path)
    elif ext == "ply":
        bpy.ops.wm.ply_import(filepath=path)
    elif ext in ("glb", "gltf"):
        bpy.ops.import_scene.gltf(filepath=path)
    else:
        raise ValueError(f"unsupported file type: .{ext} (use stl, obj, ply, glb)")
    bm = bmesh.new()
    for ob in [o for o in bpy.context.scene.objects if o.type == "MESH"]:
        me = ob.data.copy()
        me.transform(ob.matrix_world)
        bm.from_mesh(me)
    if not bm.faces:
        raise ValueError("no faces found in that file")
    return bm


def shells(bm):
    """Group faces into connected pieces."""
    bm.faces.index_update()
    seen, groups = set(), []
    for f in bm.faces:
        if f.index in seen:
            continue
        seen.add(f.index)
        stack, group = [f], []
        while stack:
            g = stack.pop()
            group.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen:
                        seen.add(h.index)
                        stack.append(h)
        groups.append(group)
    return groups


def signed_volume(faces):
    return sum(f.verts[0].co.dot(f.verts[1].co.cross(f.verts[2].co)) for f in faces) / 6.0


def thickness(bm, samples, seed=1):
    """Shoot rays inward from random surface points; the first hit is the far wall."""
    tree = BVHTree.FromBMesh(bm)
    rng = random.Random(seed)
    faces = list(bm.faces)
    picks = rng.choices(faces, weights=[f.calc_area() for f in faces], k=samples)
    found = []
    for f in picks:
        a, b, c = (v.co for v in f.verts)
        r1, r2 = math.sqrt(rng.random()), rng.random()
        p = a * (1 - r1) + b * (r1 * (1 - r2)) + c * (r1 * r2)
        n = f.normal
        eps = 1e-4 * max(1.0, p.length)
        hit = tree.ray_cast(p - n * eps, -n)
        if hit[0] is not None:
            found.append(hit[3] + eps)
    return sorted(found)


def check(bm, height=None, min_wall=1.0, max_tris=2_000_000, samples=20000, weld=1e-5):
    zs = [v.co.z for v in bm.verts]
    if height:
        s = height / (max(zs) - min(zs))
        bmesh.ops.scale(bm, vec=(s, s, s), verts=bm.verts)
    size = [max(v.co[i] for v in bm.verts) - min(v.co[i] for v in bm.verts) for i in range(3)]
    # STL stores every triangle's corners separately, so weld them first.
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=weld * max(size))
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.normal_update()

    open_edges = sum(1 for e in bm.edges if len(e.link_faces) == 1)
    crowded = sum(1 for e in bm.edges if len(e.link_faces) > 2)
    flipped = sum(1 for e in bm.edges if len(e.link_faces) == 2 and not e.is_contiguous)
    slivers = sum(1 for f in bm.faces if f.calc_area() < 1e-10 * max(size) ** 2)
    groups = shells(bm)
    volumes = [signed_volume(g) for g in groups]
    watertight = open_edges == 0 and crowded == 0
    r = {
        "size_mm": [round(s, 2) for s in size],
        "triangles": len(bm.faces),
        "open_edges": open_edges,
        "edges_shared_by_3_or_more": crowded,
        "flipped_edges": flipped,
        "sliver_faces": slivers,
        "outer_shells": sum(1 for v in volumes if v > 0),
        "inner_cavities": sum(1 for v in volumes if v < 0),
        "watertight": watertight,
        "volume_ml": round(sum(volumes) / 1000, 2) if watertight and not flipped else None,
        "area_cm2": round(sum(f.calc_area() for f in bm.faces) / 100, 1),
    }
    t = thickness(bm, samples) if watertight and not flipped else []
    if t:
        r["wall_mm"] = {"p01": round(t[int(.01 * len(t))], 2), "p05": round(t[int(.05 * len(t))], 2),
                        "median": round(t[len(t) // 2], 2)}
        r["percent_below_min_wall"] = round(100 * sum(1 for d in t if d < min_wall) / len(t), 2)

    fails, warns = [], []
    if open_edges:
        fails.append(f"{open_edges} open edges: the surface has holes")
    if crowded:
        fails.append(f"{crowded} edges shared by 3+ faces: overlapping or internal geometry")
    if flipped:
        fails.append(f"{flipped} edges where neighboring faces point opposite ways")
    inverted = watertight and not flipped and sum(volumes) < 0
    if inverted:
        fails.append("the whole mesh is inside out")
    if r["outer_shells"] > 1:
        warns.append(f"{r['outer_shells']} separate outer shells: merge them, or print them as parts")
    if r["inner_cavities"] and not inverted:
        warns.append(f"{r['inner_cavities']} sealed cavity(ies): resin and air can't get out without holes")
    if t and r["percent_below_min_wall"] > 1:
        warns.append(f"about {r['percent_below_min_wall']}% of the surface is thinner than {min_wall} mm")
    if len(bm.faces) > max_tris:
        warns.append(f"{len(bm.faces):,} triangles: decimate for an easier slice")
    if slivers:
        warns.append(f"{slivers} sliver faces with almost no area")
    r["fail"], r["warn"] = fails, warns
    return r


def main(argv):
    ap = argparse.ArgumentParser(prog="check_print_ready.py")
    ap.add_argument("file")
    ap.add_argument("--height", type=float, help="scale a copy to this height in mm before checking (Z up)")
    ap.add_argument("--min-wall", type=float, default=1.0, help="thinnest wall you'll accept, in mm")
    ap.add_argument("--max-tris", type=int, default=2_000_000)
    ap.add_argument("--samples", type=int, default=20000, help="thickness rays")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    r = check(load(a.file), a.height, a.min_wall, a.max_tris, a.samples)
    if a.json:
        print(json.dumps(r))
        return 1 if r["fail"] else 0
    print(f"\nPRINT CHECK  {a.file.rsplit('/', 1)[-1]}")
    print(f"  size        {' x '.join(f'{s:.1f}' for s in r['size_mm'])} mm")
    print(f"  triangles   {r['triangles']:,}")
    print(f"  watertight  {'yes' if r['watertight'] else 'NO'}")
    print(f"  shells      {r['outer_shells']} outer, {r['inner_cavities']} sealed inside")
    if r["volume_ml"] is not None:
        print(f"  volume      {r['volume_ml']:.1f} mL of material, {r['area_cm2']:.0f} cm2 of surface")
    if "wall_mm" in r:
        w = r["wall_mm"]
        print(f"  thickness   1% of surface under {w['p01']} mm, 5% under {w['p05']} mm, median {w['median']} mm")
    for m in r["fail"]:
        print(f"  [FAIL] {m}")
    for m in r["warn"]:
        print(f"  [WARN] {m}")
    print(f"  RESULT      {'NEEDS WORK' if r['fail'] else 'READY (read the warnings)' if r['warn'] else 'READY'}\n")
    return 1 if r["fail"] else 0


if __name__ == "__main__":
    try:
        code = main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["-h"])
    except SystemExit as e:
        code = 2 if e.code else 0
    except Exception as e:
        print(f"could not check that file: {e}")
        code = 2
    sys.stdout.flush()
    sys.exit(code)
