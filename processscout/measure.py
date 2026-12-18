"""Geometric measurements of one part, for manufacturing rules.

Every measurement that flags faces returns the triangle indices it flagged, so a rule
violation can be traced back to the program through the face provenance.
All lengths in mm, angles in degrees.
"""
from __future__ import annotations

import numpy as np
import trimesh

AXES = np.eye(3)
DIRS6 = np.vstack([AXES, -AXES])
DIR_NAMES = ["+X", "+Y", "+Z", "-X", "-Y", "-Z"]


def to_trimesh(part):
    return trimesh.Trimesh(part.vertices, part.faces, process=False)


def _sample(mesh, n, seed=0):
    rng = np.random.default_rng(seed)
    area = mesh.area_faces
    p = area / area.sum() if area.sum() > 0 else None
    fi = rng.choice(len(mesh.faces), size=n, p=p)
    tri = mesh.triangles[fi]
    r1, r2 = rng.random(n), rng.random(n)
    s = np.sqrt(r1)
    pts = (1 - s)[:, None] * tri[:, 0] + (s * (1 - r2))[:, None] * tri[:, 1] + (s * r2)[:, None] * tri[:, 2]
    return pts, fi


def _blocked(mesh, origins, dirs):
    """Whether a ray from each origin along its dir hits the mesh."""
    if len(origins) == 0:
        return np.zeros(0, dtype=bool)
    return mesh.ray.intersects_any(origins, dirs)


def _sharp_edge_distance(mesh, pts, angle=30.0):
    """Distance from each point to the nearest sharp edge (dihedral angle above `angle`)."""
    sharp = mesh.face_adjacency_angles > np.radians(angle)
    if not sharp.any():
        return np.full(len(pts), np.inf)
    e = mesh.face_adjacency_edges[sharp]
    a, b = mesh.vertices[e[:, 0]], mesh.vertices[e[:, 1]]
    ab = b - a
    L2 = np.maximum((ab * ab).sum(1), 1e-18)
    out = np.empty(len(pts))
    for i in range(0, len(pts), 256):
        p = pts[i:i + 256, None, :]
        t = np.clip(((p - a) * ab).sum(-1) / L2, 0, 1)
        d = np.linalg.norm(p - (a + t[..., None] * ab), axis=-1)
        out[i:i + 256] = d.min(1)
    return out


def thickness(mesh, n=2000, seed=0):
    """Wall thickness by inward rays (the shape diameter, one ray per sample).

    A sample's ray leaves the surface inward along the face normal; its first hit is the
    opposite wall. Three things make ray thickness lie, and are dropped: grazing hits,
    rays that escape, and samples close to a sharp edge -- there the ray runs along the
    neighbouring wall (a rim, the edge of a flange) and reads the wall's height, or the
    sample sits on the edge itself. A thin wall's own faces are wide, so it is still seen.
    """
    if len(mesh.faces) == 0:
        return dict(t=np.zeros(0), faces=np.zeros(0, int), hit=np.zeros(0, int))
    pts, fi = _sample(mesh, n, seed)
    nrm = mesh.face_normals[fi]
    scale = max(mesh.scale, 1e-6)
    near_edge = _sharp_edge_distance(mesh, pts) < min(1.0, 0.02 * scale)
    origins = pts - nrm * 1e-4 * scale
    loc, ray_idx, tri_idx = mesh.ray.intersects_location(origins, -nrm, multiple_hits=False)
    t = np.full(n, np.nan)
    hit = np.full(n, -1, dtype=np.int64)
    if len(ray_idx):
        d = np.linalg.norm(loc - pts[ray_idx], axis=1)
        cos = np.abs(np.einsum("ij,ij->i", mesh.face_normals[tri_idx], nrm[ray_idx]))
        ok = (cos > 0.3) & ~near_edge[ray_idx]
        t[ray_idx[ok]] = d[ok]
        hit[ray_idx[ok]] = tri_idx[ok]
    keep = ~np.isnan(t)
    return dict(t=t[keep], faces=fi[keep], hit=hit[keep], area_w=mesh.area_faces[fi[keep]])


def _points(mesh, cap=20000, seed=1):
    """Every triangle's centroid (area-weighted), or an area-weighted sample of a large mesh."""
    if len(mesh.faces) <= cap:
        fi = np.arange(len(mesh.faces))
        return mesh.triangles_center, fi, mesh.area_faces
    pts, fi = _sample(mesh, cap, seed)
    return pts, fi, np.full(len(fi), mesh.area / len(fi))


def pull_analysis(mesh, axes, n=None, seed=1):
    """Draft and undercut for a two-part tool opening along each axis; the best axis.
    Fractions are of surface area; `undercut_area` in mm^2."""
    pts, fi, w = _points(mesh, seed=seed)
    n = len(fi)
    W = w.sum()
    nrm = mesh.face_normals[fi]
    eps = 1e-4 * max(mesh.scale, 1e-6)
    best = None
    for a in axes:
        a = a / np.linalg.norm(a)
        s = nrm @ a
        draft = np.degrees(np.arcsin(np.clip(np.abs(s), 0, 1)))
        up = np.where(s >= 0, 1.0, -1.0)[:, None] * a
        b_up = _blocked(mesh, pts + nrm * eps, up)
        side = np.abs(s) < 1e-3
        b_dn = np.ones(n, dtype=bool)
        if side.any():
            b_dn[side] = _blocked(mesh, pts[side] + nrm[side] * eps, -up[side])
        under = b_up & (b_dn | ~side)
        res = dict(axis=a, undercut=w[under].sum() / W, undercut_area=w[under].sum(),
                   undercut_faces=np.unique(fi[under]), draft=draft, faces=fi, weights=w,
                   zero_draft=lambda lim, draft=draft: float(w[draft < lim].sum() / W))
        key = (res["undercut"], w[draft < 0.5].sum() / W)
        if best is None or key < best[0]:
            best = (key, res)
    return best[1]


def cnc_access(mesh, n=None, seed=2):
    """Which faces a tool can reach along each of the six axis directions; setups."""
    pts, fi, w = _points(mesh, seed=seed)
    n = len(fi)
    nrm = mesh.face_normals[fi]
    eps = 1e-4 * max(mesh.scale, 1e-6)
    reach = np.zeros((6, n), dtype=bool)
    for k, d in enumerate(DIRS6):
        facing = nrm @ d > -1e-3
        idx = np.nonzero(facing)[0]
        if len(idx):
            hit = _blocked(mesh, pts[idx] + nrm[idx] * eps, np.repeat(d[None], len(idx), 0))
            reach[k, idx[~hit]] = True
    any_reach = reach.any(axis=0)
    W = w.sum()
    covered = np.zeros(n, dtype=bool)
    setups = []
    reach_frac = w[any_reach].sum() / W
    while w[covered].sum() / W < 0.99 * max(reach_frac, 1e-9) and len(setups) < 6:
        gain = [w[reach[k] & ~covered].sum() for k in range(6)]
        k = int(np.argmax(gain))
        if gain[k] == 0:
            break
        setups.append(DIR_NAMES[k])
        covered |= reach[k]
    return dict(inaccessible=1 - reach_frac, inaccessible_area=w[~any_reach].sum(),
                inaccessible_faces=np.unique(fi[~any_reach]), setups=setups)


def overhang(mesh, angle=45.0):
    """Support-needing area for the best of six build directions."""
    nrm = mesh.face_normals
    area = mesh.area_faces
    cen = mesh.triangles_center
    best = None
    for k, b in enumerate(DIRS6):
        s = nrm @ b
        h = cen @ b
        on_plate = h < h.min() + 0.2
        need = (s < -np.cos(np.radians(90 - angle))) & ~on_plate
        frac = area[need].sum() / max(area.sum(), 1e-9)
        if best is None or frac < best[0]:
            best = (frac, DIR_NAMES[k], np.nonzero(need)[0])
    return dict(support_frac=best[0], build_dir=best[1], overhang_faces=best[2])


AXI_MAX_TRIS = 50_000


def axisymmetry(mesh, n=300, seed=3):
    """Fraction of surface samples that stay on the surface when the part turns about its
    best axis: 1 for a turned part, lower for one with flats or cross holes."""
    pts, _ = _sample(mesh, n, seed)
    if len(mesh.faces) > AXI_MAX_TRIS:
        # closest-point queries on a very large mesh can exhaust memory; a coarser copy is
        # enough for this 1%-tolerance score (Sand3D parts are far below this size)
        try:
            mesh = mesh.simplify_quadric_decimation(face_count=AXI_MAX_TRIS)
        except Exception:
            pass
    try:
        obb = mesh.bounding_box_oriented
        rot = obb.primitive.transform[:3, :3]
        cands = [rot[:, i] for i in range(3)] + list(AXES)
    except Exception:
        cands = list(AXES)
    center = mesh.bounds.mean(axis=0)
    best = (0.0, None, 0.0, 0.0)
    pq = trimesh.proximity.ProximityQuery(mesh)
    for a in cands:
        a = a / np.linalg.norm(a)
        rel = pts - center
        r = np.linalg.norm(rel - np.outer(rel @ a, a), axis=1)
        rmax = r.max() if len(r) else 0
        if rmax <= 0:
            continue
        # centre the axis on the circle the samples lie about: the bbox centre in the plane
        ok_all = np.ones(n, dtype=bool)
        tol = 0.01 * rmax + 0.05
        for ang in (37.0, 113.0, 211.0):
            R = trimesh.transformations.rotation_matrix(np.radians(ang), a, center)[:3]
            q = pts @ R[:, :3].T + R[:, 3]
            _, d, _ = pq.on_surface(q)
            ok_all &= d < tol
        score = ok_all.mean()
        length = np.ptp(pts @ a)
        if score > best[0]:
            best = (score, a, length, 2 * rmax)
    return dict(score=best[0], axis=best[1], length=best[2], diameter=best[3])


def prism(mesh, tol=1e-3):
    """Through-profile prism along an axis (a part cut from plate): the axis and thickness."""
    nrm = mesh.face_normals
    area = mesh.area_faces
    cen = mesh.triangles_center
    best = None
    obb_axes = []
    try:
        rot = mesh.bounding_box_oriented.primitive.transform[:3, :3]
        obb_axes = [rot[:, i] for i in range(3)]
    except Exception:
        pass
    for a in list(AXES) + obb_axes:
        s = nrm @ a
        cap = np.abs(s) > 1 - tol
        wall = np.abs(s) < tol
        if not (cap | wall).all() and area[~(cap | wall)].sum() > 0.005 * area.sum():
            continue
        h = cen[cap] @ a
        if len(h) == 0:
            continue
        lo, hi = h.min(), h.max()
        levels_ok = np.all((np.abs(h - lo) < 0.05) | (np.abs(h - hi) < 0.05))
        if levels_ok:
            t = hi - lo
            if best is None or t < best[1]:
                best = (a, t)
    return dict(is_prism=best is not None, axis=None if best is None else best[0],
                thickness=None if best is None else float(best[1]))


def voids(mesh):
    """Number of enclosed internal voids (inward shells): trapped powder or resin."""
    try:
        comps = mesh.split(only_watertight=False)
    except Exception:
        return 0, 1
    inner = 0
    for c in comps:
        try:
            if c.is_watertight and c.volume < 0:
                inner += 1
        except Exception:
            pass
    return inner, len(comps)


def measure(part):
    m = to_trimesh(part)
    out = {"name": part.name, "n_tris": int(len(m.faces))}
    out["watertight"] = bool(m.is_watertight)
    out["winding"] = bool(m.is_winding_consistent)
    ext = m.extents
    out["bbox"] = [float(x) for x in sorted(ext, reverse=True)]
    out["area"] = float(m.area)
    try:
        vol = float(abs(m.volume))
    except Exception:
        vol = 0.0
    out["volume"] = vol
    nv, nb = voids(m)
    out["voids"], out["bodies"] = nv, nb - nv
    th = thickness(m)
    t = th["t"]
    if len(t):
        out["t_min"] = float(np.percentile(t, 5))
        out["t_med"] = float(np.median(t))
        med = np.median(t)
        out["t_cv"] = float(1.4826 * np.median(np.abs(t - med)) / max(med, 1e-9))   # robust (MAD) spread
    else:
        out["t_min"] = out["t_med"] = out["t_cv"] = None
    out["_thick"] = th
    pull = pull_analysis(m, list(AXES))
    out["pull_axis"] = [float(x) for x in pull["axis"]]
    out["undercut"] = float(pull["undercut"])
    out["undercut_area"] = float(pull["undercut_area"])
    out["_pull"] = pull
    cnc = cnc_access(m)
    out["inaccessible"] = float(cnc["inaccessible"])
    out["inaccessible_area"] = float(cnc["inaccessible_area"])
    out["setups"] = cnc["setups"]
    out["_cnc"] = cnc
    oh = overhang(m)
    out["support_frac"] = float(oh["support_frac"])
    out["build_dir"] = oh["build_dir"]
    out["_overhang"] = oh
    ax = axisymmetry(m)
    out["axisym"] = float(ax["score"])
    out["turn_LD"] = float(ax["length"] / ax["diameter"]) if ax["diameter"] else None
    out["turn_D"] = float(ax["diameter"])
    # a part over 500 mm whose every extent is a whole number of eighth-inches was
    # probably drawn in inches and read as mm
    inch = [e / 25.4 * 8 for e in ext]
    out["units_suspect"] = bool(max(ext) > 500 and all(abs(x - round(x)) < 0.05 for x in inch))
    # share of surface that runs along (walls) or faces (caps) its best axis: a profile
    # a straight wire could cut, with side features allowed
    best = (0.0, None, None)
    for a in AXES:
        s_ = np.abs(m.face_normals @ a)
        frac = float(m.area_faces[(s_ > 0.999) | (s_ < 0.001)].sum() / max(m.area, 1e-9))
        if frac > best[0]:
            best = (frac, float(np.ptp(m.vertices @ a)), a)
    out["straight_frac"], out["straight_t"] = best[0], best[1]
    out["_straight_axis"] = best[2]
    # a wire cuts one profile through the whole height: caps (faces across the axis) must sit at
    # the two ends, apart from small side features; a stepped shaft has caps at every step
    out["wire_through"] = False
    if best[2] is not None:
        s_ = m.face_normals @ best[2]
        cap = np.abs(s_) > 0.999
        if cap.any():
            h = m.triangles_center[cap] @ best[2]
            a_ = m.area_faces[cap]
            ends = (np.abs(h - h.min()) < 0.05) | (np.abs(h - h.max()) < 0.05)
            out["wire_through"] = bool(a_[~ends].sum() <= 0.1 * a_.sum())
    # unreachable faces a straight wire along that axis cannot cut either (not parallel to it)
    if best[2] is not None and len(cnc["inaccessible_faces"]):
        f = cnc["inaccessible_faces"]
        off = np.abs(m.face_normals[f] @ best[2]) > 0.001
        out["wire_blocked_area"] = float(m.area_faces[f[off]].sum())
        out["_wire_blocked_faces"] = f[off]
    else:
        out["wire_blocked_area"] = 0.0
        out["_wire_blocked_faces"] = np.zeros(0, int)
    pr = prism(m)
    out["prism"] = pr["is_prism"]
    out["_prism_axis"] = pr["axis"]
    out["prism_t"] = pr["thickness"]
    # sheet: thin, near-constant wall, volume ~ area/2 * t
    if out["t_med"]:
        out["sheet_ratio"] = float(vol / max(m.area / 2 * out["t_med"], 1e-9))
    else:
        out["sheet_ratio"] = None
    out["_mesh"] = m
    return out
