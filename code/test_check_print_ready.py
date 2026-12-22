"""Tests for check_print_ready.py on shapes whose answers are known.

    blender --background --factory-startup --python code/test_check_print_ready.py
"""
import math
import os
import sys

import bmesh
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_print_ready import check  # noqa: E402

results = []


def expect(name, ok):
    results.append(bool(ok))
    print(f"  {'ok  ' if ok else 'FAIL'}  {name}")


def cube(size, bm=None, at=(0, 0, 0), inside_out=False):
    bm = bm or bmesh.new()
    before = set(bm.faces)
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation(at) @ Matrix.Diagonal((*size, 1)))
    if inside_out:
        bmesh.ops.reverse_faces(bm, faces=[f for f in bm.faces if f not in before])
    return bm


print("\ncheck_print_ready tests")
r = check(cube((20, 20, 20)))
expect("20 mm cube is watertight with no fails", r["watertight"] and not r["fail"] and not r["warn"])
expect("20 mm cube is 8 mL", abs(r["volume_ml"] - 8.0) < .01)
expect("20 mm cube is 20 mm thick", abs(r["wall_mm"]["median"] - 20) < .05)
expect("20 mm cube is 12 triangles", r["triangles"] == 12)

r = check(cube((40, 40, .5)))
expect("0.5 mm plate warns about thin walls", any("thinner" in w for w in r["warn"]))

bm = cube((20, 20, 20)); bm.faces.ensure_lookup_table()
bmesh.ops.delete(bm, geom=[bm.faces[0]], context="FACES")
r = check(bm)
expect("open box fails with 4 open edges", r["open_edges"] == 4 and r["fail"])

bm = cube((20, 20, 20)); bm.faces.ensure_lookup_table()
bmesh.ops.reverse_faces(bm, faces=[bm.faces[0]])
expect("one flipped side is caught", check(bm)["flipped_edges"] == 4)

expect("inside-out cube fails", any("inside out" in f for f in check(cube((20, 20, 20), inside_out=True))["fail"]))

r = check(cube((10, 10, 10), cube((10, 10, 10)), at=(30, 0, 0)))
expect("two cubes are two outer shells", r["outer_shells"] == 2)

r = check(cube((16, 16, 16), cube((20, 20, 20)), inside_out=True))
expect("sealed hollow box: one cavity", r["inner_cavities"] == 1)
expect("sealed hollow box: 2 mm walls", abs(r["wall_mm"]["p05"] - 2) < .05)
expect("sealed hollow box: 8 - 4.096 = 3.904 mL", abs(r["volume_ml"] - 3.904) < .01)

bm = bmesh.new()
bmesh.ops.create_icosphere(bm, subdivisions=5, radius=10)
r = check(bm)
expect("10 mm sphere volume within 1%", abs(r["volume_ml"] - 4 / 3 * math.pi) < .042)

expect("--height scales the copy", abs(check(cube((1, 1, 2)), height=80)["size_mm"][2] - 80) < .01)

print(f"\n{sum(results)} of {len(results)} passed")
sys.exit(0 if all(results) else 1)
