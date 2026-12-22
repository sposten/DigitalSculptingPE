"""A tiny clay renderer: sphere-traces an SDF into a shaded NumPy image."""
import numpy as np


def view_basis(yaw, pitch):
    a, b = np.radians(yaw), np.radians(pitch)
    f = np.array([np.sin(a) * np.cos(b), np.sin(b), np.cos(a) * np.cos(b)])   # toward viewer
    r = np.array([np.cos(a), 0, -np.sin(a)])
    return r, np.cross(f, r), f


def trace(sdf, yaw=30, pitch=5, center=(0, .15, 0), size=2.4, res=420, aspect=1.0, steps=110, relax=.72):
    r, u, f = view_basis(yaw, pitch)
    w, h = int(res * aspect), res
    xs = (np.arange(w) + .5) / h - .5 * aspect
    ys = .5 - (np.arange(h) + .5) / h
    X, Y = np.meshgrid(xs * size, ys * size)
    o = np.asarray(center) + X[..., None] * r + Y[..., None] * u + 2.2 * f
    o = o.reshape(-1, 3).astype(np.float32)
    f = f.astype(np.float32)
    t = np.zeros(len(o), np.float32)
    alive = np.arange(len(o))
    hit = np.zeros(len(o), bool)
    for _ in range(steps):
        d = sdf(o[alive] - t[alive, None] * f)
        t[alive] += d * relax
        done = d < .0012
        hit[alive[done]] = True
        alive = alive[~done & (t[alive] < 4.6)]
        if not len(alive):
            break
    P = o - t[:, None] * f
    N = np.zeros_like(P)
    idx = np.where(hit)[0]
    e = .0025
    for i in range(3):
        dv = np.zeros(3, np.float32); dv[i] = e
        N[idx, i] = sdf(P[idx] + dv) - sdf(P[idx] - dv)
    N[idx] /= np.maximum(np.linalg.norm(N[idx], axis=1, keepdims=True), 1e-9)
    ao = np.ones(len(o), np.float32)
    occ = np.zeros(len(idx), np.float32)
    for k, s in enumerate((.03, .07, .13, .22)):
        occ += np.maximum(s - sdf(P[idx] + N[idx] * s), 0) / s * (.6 ** k)
    ao[idx] = np.clip(1 - .55 * occ, .15, 1)
    return dict(P=P, N=N, hit=hit, ao=ao, shape=(h, w), basis=(r, u, f), sdf=sdf, t=t)


def shade(g, light=(-.5, .7, .6), key=.80, fill=.22, ambient=.20, spec=.12, shadow=True, camera_light=True):
    """Grayscale clay. `light` is in view space (right, up, toward viewer)."""
    r, u, f = g["basis"]
    L = np.asarray(light, float)
    if camera_light:
        L = L[0] * r + L[1] * u + L[2] * f
    L = (L / np.linalg.norm(L)).astype(np.float32)
    N, hit = g["N"], g["hit"]
    lam = np.clip(N @ L, 0, 1)
    idx = np.where(hit)[0]
    if shadow:
        sh = np.ones(len(idx), np.float32)
        t = np.full(len(idx), .03, np.float32)
        for _ in range(26):
            d = g["sdf"](g["P"][idx] + N[idx] * .008 + t[:, None] * L)
            sh = np.minimum(sh, np.clip(9 * d / t, 0, 1))
            t += np.clip(d, .015, .12)
        lam[idx] *= sh
    H = L + f; H = H / np.linalg.norm(H)
    sp = np.clip(N @ H, 0, 1) ** 36
    fl = np.clip(N @ (-.8 * r * np.sign(light[0] or 1) * -1 + .25 * u + .5 * f), 0, 1)
    rim = np.clip(1 - N @ f, 0, 1) ** 3
    img = (ambient + fill * fl) * g["ao"] + key * lam * (.45 + .55 * g["ao"]) + spec * sp + .05 * rim
    out = np.full(len(hit), np.nan, np.float32)
    out[hit] = np.clip(img[hit], 0, 1) ** .85
    return out.reshape(g["shape"])


def silhouette(g):
    return g["hit"].reshape(g["shape"])
