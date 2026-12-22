"""Build the four topologies in the resolution figure and save them as JSON.

    blender --background --factory-startup --python figures/make_wire_data.py
"""
import json
import math
import os

import bmesh
import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()


def pull(co, strength=1.75):
    """Pull a horn out of the sphere the way one big Move stroke would."""
    d = math.dist(co, (.38, .82, .42)) / .62
    w = max(0, 1 - d * d) ** 2
    co.x += .62 * strength * w * .8
    co.y += 1.0 * strength * w * .8


def new(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    return ob


def quad_sphere(cuts):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=2)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    for v in bm.verts:
        v.co = [math.tan(c * math.pi / 4) for c in v.co]
        v.co.normalize()
    return bm


def evaluated(ob):
    return bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))


def dump(me):
    return {"v": [[round(c, 4) for c in v.co] for v in me.vertices], "f": [list(p.vertices) for p in me.polygons]}


out = {}
coarse = quad_sphere(9)
for v in coarse.verts:
    pull(v.co)
out["stretched"] = dump(new("a", coarse).data)

fine = quad_sphere(47)
for v in fine.verts:
    pull(v.co)
hi = new("hi", fine)
m = hi.modifiers.new("r", "REMESH")
m.mode, m.voxel_size = "VOXEL", .125
out["voxel"] = dump(evaluated(hi))
hi.modifiers.clear()

# Stand-in for dynamic topology: triangles, split only where the "stroke" went.
bm = bmesh.new()
bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
for v in bm.verts:
    pull(v.co)
for _ in range(9):
    long = []
    for e in bm.edges:
        c = (e.verts[0].co + e.verts[1].co) / 2
        near = max(0, min(1, (c.y - .55) / .7)) if c.x > -.1 else 0
        if e.calc_length() > .30 - .21 * near:
            long.append(e)
    if not long:
        break
    long.sort(key=lambda e: -e.calc_length())
    bmesh.ops.subdivide_edges(bm, edges=long[:max(1, len(long) // 2)], cuts=1)
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bmesh.ops.beautify_fill(bm, faces=bm.faces[:], edges=bm.edges[:])
    bmesh.ops.smooth_vert(bm, verts=bm.verts[:], factor=.12, use_axis_x=True, use_axis_y=True, use_axis_z=True)
out["dynamic"] = dump(new("c", bm).data)

bpy.context.view_layer.objects.active = hi
hi.select_set(True)
bpy.ops.object.quadriflow_remesh(target_faces=620, seed=1)
out["quad"] = dump(hi.data)

for k, m in out.items():
    print(k, len(m["f"]), "faces")
with open(os.path.join(HERE, "wire_data.json"), "w") as fh:
    json.dump(out, fh)
