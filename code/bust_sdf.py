"""The Mosk: the guide's practice creature, described as a signed distance field.

A signed distance field (SDF) is a function that returns how far a point is from
a surface: negative inside, positive outside. The guide's clay figures and the
sample print mesh both come from this file, so everything can be rebuilt.
It was written for this guide. It is a teaching model, not a Nomad file.

Axes: X = the creature's left/right, Y = up, Z = toward the viewer (front).
"""
import numpy as np

STAGES = ("primary", "secondary", "tertiary")


# ---- small SDF toolkit -------------------------------------------------------
def length(v):
    return np.sqrt(np.einsum("...i,...i->...", v, v))


def ellipsoid(p, c, r):
    q = p - np.asarray(c, np.float32)
    r = np.asarray(r, np.float32)
    k0 = length(q / r)
    k1 = length(q / (r * r))
    return k0 * (k0 - 1.0) / np.maximum(k1, 1e-6)


def rotated(p, c, rx=0.0, ry=0.0, rz=0.0):
    """Move p into the frame of an object at c, rotated by degrees about X, Y, Z."""
    q = p - np.asarray(c, np.float32)
    for ax, deg in ((2, rz), (1, ry), (0, rx)):
        if deg:
            a = np.radians(-deg)
            i, j = [(1, 2), (2, 0), (0, 1)][ax]
            ci, cj = q[..., i].copy(), q[..., j].copy()
            q = q.copy()
            q[..., i] = np.cos(a) * ci - np.sin(a) * cj
            q[..., j] = np.sin(a) * ci + np.cos(a) * cj
    return q


def cone_capsule(p, a, b, ra, rb):
    a, b = np.asarray(a, np.float32), np.asarray(b, np.float32)
    ab = b - a
    t = np.clip(((p - a) @ ab) / float(ab @ ab), 0, 1)
    return length(p - a - t[..., None] * ab) - (ra + t * (rb - ra))


def smin(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * k * 0.25


def smax(a, b, k):
    return -smin(-a, -b, k)


def polyline(p, pts, radii):
    """Distance to a tapered tube along points, plus the 0..1 position along it."""
    best, where = None, None
    n = len(pts) - 1
    for i in range(n):
        a, b = np.asarray(pts[i], np.float32), np.asarray(pts[i + 1], np.float32)
        ab = b - a
        t = np.clip(((p - a) @ ab) / float(ab @ ab), 0, 1)
        d = length(p - a - t[..., None] * ab) - (radii[i] + t * (radii[i + 1] - radii[i]))
        s = (i + t) / n
        if best is None:
            best, where = d, s
        else:
            m = d < best
            best, where = np.where(m, d, best), np.where(m, s, where)
    return best, where


def curve(ctrl, n=22):
    """Catmull-Rom samples through control points."""
    c = np.asarray(ctrl, float)
    c = np.vstack([2 * c[0] - c[1], c, 2 * c[-1] - c[-2]])
    out = []
    segs = len(c) - 3
    for s in np.linspace(0, segs, n):
        i = min(int(s), segs - 1)
        t = s - i
        a, b, d, e = c[i:i + 4]
        out.append(0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t**2
                          + (-a + 3 * b - 3 * d + e) * t**3))
    return np.array(out)


# ---- the creature ------------------------------------------------------------
HORN = curve([(.22, .93, .10), (.44, 1.14, -.06), (.66, 1.12, -.34),
              (.76, .88, -.50), (.80, .70, -.42)])
HORN_R = np.linspace(.135, .022, len(HORN))
MOUTH = curve([(0, .165, .735), (.13, .160, .690), (.235, .175, .560), (.315, .235, .42)], 12)
BASE_Y = -.86          # flat bottom of the plinth


EYE = np.array([.195, .468, .425], np.float32)


def mosk(p, stage="tertiary"):
    """Signed distance from points p (..., 3) to the bust."""
    level = STAGES.index(stage)
    raw = p
    p = p.copy()
    p[..., 0] = np.abs(p[..., 0])            # symmetry: sculpt one side only
    x, y, z = p[..., 0], p[..., 1], p[..., 2]

    # Primary forms: the big masses.
    skull = ellipsoid(p, (0, .58, -.02), (.42, .43, .48))
    muzzle = ellipsoid(p, (0, .27, .43), (.27, .20, .31))
    jaw = ellipsoid(p, (0, .13, .20), (.33, .20, .37))
    k = .16 if level == 0 else .20
    d = smin(smin(skull, muzzle, k), jaw, k)
    neck = cone_capsule(p, (0, .15, -.12), (0, -.42, -.14), .29, .36)
    d = smin(d, neck, .14)
    chest = ellipsoid(p, (0, -.52, -.10), (.74, .27, .40))
    d = smin(d, chest, .20)
    horn, along = polyline(p, HORN, HORN_R)
    q = rotated(p, (.55, .50, -.06), ry=-22, rz=-28)
    ear = ellipsoid(q, (0, 0, 0), (.24, .105, .062))

    if level >= 1:
        # Secondary forms: brow, cheeks, sockets, eyes, nose, lids, neck muscles.
        socket = ellipsoid(p, (.205, .475, .47), (.135, .105, .13))
        d = smax(d, -socket, .09)
        brow = cone_capsule(p, (.045, .555, .520), (.335, .680, .325), .070, .078)
        d = smin(d, brow, .085)
        cheek = ellipsoid(p, (.285, .315, .30), (.125, .10, .16))
        d = smin(d, cheek, .10)
        bridge = cone_capsule(p, (0, .52, .47), (0, .375, .66), .070, .080)
        d = smin(d, bridge, .09)
        nose = ellipsoid(p, (0, .345, .715), (.150, .090, .095))
        d = smin(d, nose, .035)
        chin = ellipsoid(p, (0, .035, .50), (.115, .085, .10))
        d = smin(d, chin, .10)
        ball = length(p - EYE)
        # Lids: a slightly larger ball with an almond-shaped opening cut out.
        gap = np.abs(y - .470 + .22 * (x - .195)) - .062 + 4.2 * (x - .195) ** 2
        lid = smax(ball - .114, -gap * .8, .012)
        d = smin(d, lid, .030)
        d = np.minimum(d, ball - .101)
        strap = cone_capsule(p, (.31, .28, -.10), (.07, -.36, .20), .062, .050)
        d = smin(d, strap, .07)
        collar = cone_capsule(p, (.06, -.385, .235), (.56, -.36, .06), .040, .045)
        d = smin(d, collar, .07)
        cup = ellipsoid(rotated(p, (.57, .495, -.015), ry=-22, rz=-28),
                        (0, 0, .03), (.185, .062, .048))
        ear = smax(ear, -cup, .03)

    if level >= 1:
        nostril = ellipsoid(p, (.070, .335, .805), (.036, .024, .050))
        d = smax(d, -nostril, .016)
        lips, _ = polyline(p, MOUTH, np.linspace(.013, .010, len(MOUTH)))
        d = smax(d, -lips, .040)

    if level >= 2:
        # Tertiary forms: horn rings, wrinkles, warts, a little skin noise.
        horn = horn - .010 * np.sin(along * 95.0) * np.clip(1.15 - along, 0, 1)
        fore = np.exp(-(((x - .02) / .22) ** 2 + ((y - .77) / .10) ** 2)) * (z > .1)
        d = d - .0062 * np.sin((y + .16 * x * x) * 118.0) * fore
        top = np.exp(-(((x) / .10) ** 2 + ((y - .455) / .055) ** 2)) * (z > .4)
        d = d - .006 * np.sin((y + 1.2 * x * x) * 190.0) * top
        for c, r in WARTS:
            d = smin(d, length(p - np.asarray(c, np.float32)) - r, .022)
        face = np.clip((y + .30) * 3, 0, 1)
        n = sum(np.sin(p @ k + ph) for k, ph in zip(NOISE_K, NOISE_P)) / 3.0
        eye_guard = np.clip((length(p - EYE) - .12) * 25, 0, 1)
        d = d - .0030 * n * face * eye_guard

    # Cut the shoulders to a clean bust shape, then add horns, ears and plinth.
    cut = ellipsoid(raw, (0, .10, -.08), (.72, .80, .80))
    d = smax(d, np.where(y > .1, -1.0, cut), .05)
    d = smin(d, ear, .06)
    d = smin(d, horn, .055)
    r = np.sqrt(raw[..., 0] ** 2 + (raw[..., 2] + .10) ** 2)
    ply = np.maximum(r - (.37 + .05 * (y < -.80)), np.abs(y + .74) - .12)
    d = smin(d, ply, .02)
    return np.maximum(d, BASE_Y - y).astype(np.float32)


WARTS = [((.345, .400, .335), .020), ((.372, .345, .300), .026), ((.352, .285, .335), .017),
         ((.390, .285, .235), .021), ((.250, .240, .495), .015), ((.215, .275, .565), .013),
         ((.300, .735, .270), .020), ((.345, .770, .190), .026), ((.255, .800, .270), .014),
         ((.210, .060, .440), .020), ((.265, .085, .375), .016), ((.150, .010, .470), .014)]


_rng = np.random.default_rng(7)
NOISE_K = _rng.normal(size=(16, 3)).astype(np.float32)
NOISE_K *= (_rng.uniform(35, 75, 16) / np.linalg.norm(NOISE_K, axis=1))[:, None].astype(np.float32)
NOISE_P = _rng.uniform(0, 6.28, 16).astype(np.float32)


# ---- mesh export -------------------------------------------------------------
def to_mesh(stage="tertiary", step=.02, offset=0.0, fn=None):
    """March the field into triangles. `offset` moves the surface along its normal."""
    from skimage.measure import marching_cubes
    f = fn or (lambda q: mosk(q, stage))
    lo, hi = np.array([-1.0, -.95, -.85]), np.array([1.0, 1.45, 1.0])
    axes = [np.arange(l, h, step, dtype=np.float32) for l, h in zip(lo, hi)]
    vol = np.empty([len(a) for a in axes], np.float32)
    yy, zz = np.meshgrid(axes[1], axes[2], indexing="ij")
    for i, xv in enumerate(axes[0]):
        vol[i] = f(np.stack([np.full_like(yy, xv), yy, zz], -1))
    v, t, _, _ = marching_cubes(vol, level=offset, spacing=(step,) * 3)
    return v + lo, t                         # triangles wound to face outward


def write_stl(path, v, t):
    """Binary STL, no dependencies beyond NumPy."""
    tri = v[t].astype("<f4")
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-20)
    rec = np.zeros(len(t), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"], rec["v"] = n, tri
    with open(path, "wb") as fh:
        fh.write(b"Pro Enough Mosk bust".ljust(80, b" "))
        fh.write(np.uint32(len(t)).tobytes())
        fh.write(rec.tobytes())
