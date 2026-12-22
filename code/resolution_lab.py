"""Real numbers for the resolution and decimation sections, measured in Blender.

    blender --background --factory-startup --python code/resolution_lab.py -- code/out/mosk_solid.stl
"""
import json
import os
import sys

import bpy
from mathutils.bvhtree import BVHTree

path = sys.argv[sys.argv.index("--") + 1]
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()
bpy.ops.wm.stl_import(filepath=path)
src = bpy.context.object
bpy.context.view_layer.objects.active = src


def tris(me):
    me.calc_loop_triangles()
    return len(me.loop_triangles)


def evaluated(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    return bpy.data.meshes.new_from_object(ob.evaluated_get(dg))


def deviation(me, tree):
    d = sorted(tree.find_nearest(v.co)[3] for v in me.vertices)
    return d[len(d) // 2], d[int(.99 * len(d))]


def tree_of(me):
    me.calc_loop_triangles()
    return BVHTree.FromPolygons([v.co[:] for v in me.vertices], [t.vertices[:] for t in me.loop_triangles])


out = {"remesh": [], "decimate": []}
verts = [v.co.copy() for v in src.data.vertices]


def missed(me):
    """How far the ORIGINAL surface sits from the new one: 99th percentile, mm."""
    t = tree_of(me)
    d = sorted(t.find_nearest(c)[3] for c in verts)
    return round(d[int(.99 * len(d))], 3)


print("\nVoxel remesh of a 100 mm bust")
for size in (4, 2, 1, .5):
    m = src.modifiers.new("r", "REMESH")
    m.mode, m.voxel_size = "VOXEL", size
    me = evaluated(src)
    row = {"voxel_mm": size, "faces": len(me.polygons), "miss_mm": missed(me)}
    out["remesh"].append(row)
    print(f"  voxel {size:>4} mm  {row['faces']:>8,} quads   99% of detail within {row['miss_mm']} mm")
    src.modifiers.clear()

print("Decimate")
for ratio in (1.0, .5, .25, .1, .05, .02, .01):
    m = src.modifiers.new("d", "DECIMATE")
    m.ratio = ratio
    me = evaluated(src)
    row = {"ratio": ratio, "tris": tris(me), "miss_mm": missed(me), "stl_mb": round((84 + 50 * tris(me)) / 1e6, 2)}
    out["decimate"].append(row)
    print(f"  {ratio:>5.0%}  {row['tris']:>8,} triangles  {row['stl_mb']:>6} MB   99% within {row['miss_mm']} mm")
    src.modifiers.clear()

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "resolution_lab.json"), "w") as fh:
    json.dump(out, fh, indent=1)
