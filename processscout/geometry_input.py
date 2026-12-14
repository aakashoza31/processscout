"""Parts from CAD and mesh files (no program): STEP through OpenCascade (OCP), meshes through
trimesh. There is no code to trace to, so a violation is traced to the B-rep faces it covers
(STEP), each with its surface type and, for cylinders, its radius.
"""
from __future__ import annotations

import os

import numpy as np

from .runner import Build, Part

MESH_EXT = {".stl", ".obj", ".ply", ".off", ".glb", ".gltf", ".3mf"}
STEP_EXT = {".step", ".stp"}


def supported(path):
    ext = os.path.splitext(path)[1].lower()
    return ext in MESH_EXT or ext in STEP_EXT


def _step_parts(path, tol=0.05):
    from OCP.BRep import BRep_Tool
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.GeomAbs import GeomAbs_Cone, GeomAbs_Cylinder, GeomAbs_Plane, GeomAbs_Sphere, GeomAbs_Torus
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.STEPControl import STEPControl_Reader
    from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED, TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer
    from OCP.TopLoc import TopLoc_Location
    from OCP.TopoDS import TopoDS

    rd = STEPControl_Reader()
    if rd.ReadFile(path) != IFSelect_RetDone:
        raise ValueError(f"could not read STEP file {path}")
    rd.TransferRoots()
    shape = rd.OneShape()
    BRepMesh_IncrementalMesh(shape, tol, False, 0.3, True)
    kinds = {GeomAbs_Plane: "plane", GeomAbs_Cylinder: "cylinder", GeomAbs_Cone: "cone",
             GeomAbs_Sphere: "sphere", GeomAbs_Torus: "torus"}
    solids = []
    ex = TopExp_Explorer(shape, TopAbs_SOLID)
    while ex.More():
        solids.append(TopoDS.Solid(ex.Current()))
        ex.Next()
    if not solids:
        solids = [shape]
    parts = []
    for si, solid in enumerate(solids):
        V, F, tags = [], [], []
        fx = TopExp_Explorer(solid, TopAbs_FACE)
        fid = 0
        while fx.More():
            face = TopoDS.Face(fx.Current())
            loc = TopLoc_Location()
            tri = BRep_Tool.Triangulation_s(face, loc)
            if tri is not None:
                trsf = loc.Transformation()
                base = len(V)
                for i in range(1, tri.NbNodes() + 1):
                    p = tri.Node(i).Transformed(trsf)
                    V.append((p.X(), p.Y(), p.Z()))
                rev = face.Orientation() == TopAbs_REVERSED
                surf = BRepAdaptor_Surface(face)
                kind = kinds.get(surf.GetType(), "freeform")
                tag = {f"brep_face:{fid}", f"surface:{kind}"}
                if kind == "cylinder":
                    tag.add(f"radius:{surf.Cylinder().Radius():.4g}")
                ft = frozenset(tag)
                for i in range(1, tri.NbTriangles() + 1):
                    a, b, c = tri.Triangle(i).Get()
                    F.append((base + a - 1, base + c - 1, base + b - 1) if rev else (base + a - 1, base + b - 1, base + c - 1))
                    tags.append(ft)
            fid += 1
            fx.Next()
        if not F:
            continue
        v = np.asarray(V, dtype=float)
        f = np.asarray(F, dtype=np.int64)
        # weld the per-face node copies so the surface is closed
        key = np.round(v / 1e-6).astype(np.int64)
        _, inv = np.unique(key, axis=0, return_inverse=True)
        inv = inv.reshape(-1)
        uniq = np.zeros((inv.max() + 1, 3))
        uniq[inv] = v
        f = inv[f]
        keep = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])
        name = f"{os.path.splitext(os.path.basename(path))[0]}" + (f"_{si}" if len(solids) > 1 else "")
        parts.append(Part(name, uniq, f[keep], np.full(int(keep.sum()), -1), [t for t, k in zip(tags, keep) if k],
                          None, np.eye(4)))
    return parts


MAX_TRIS = 250_000   # larger meshes are simplified before measuring, to fit a 4 GB machine


def _simplify(mesh, note):
    """Quadric decimation to MAX_TRIS (keeps shape and closedness; thinnest walls may shift slightly)."""
    n = len(mesh.faces)
    if n <= MAX_TRIS:
        return mesh
    try:
        d = mesh.simplify_quadric_decimation(face_count=MAX_TRIS)
    except Exception:  # fast-simplification not installed
        return mesh
    note.append((n, len(d.faces)))
    return d


def _mesh_parts(path, split=False, scale=1.0, note=None):
    import trimesh
    m = trimesh.load(path, force="mesh", process=True)
    m.merge_vertices()
    if scale != 1.0:
        m.apply_scale(scale)
    bodies = m.split(only_watertight=False) if split else [m]
    stem = os.path.splitext(os.path.basename(path))[0]
    out = []
    for i, b in enumerate(bodies):
        b = _simplify(b, note if note is not None else [])
        out.append(Part(stem + (f"_{i}" if len(bodies) > 1 else ""), np.asarray(b.vertices, float),
                        np.asarray(b.faces, np.int64), np.full(len(b.faces), -1),
                        [frozenset()] * len(b.faces), None, np.eye(4)))
    return out


def load(path, split=False, scale=1.0, material=None):
    """A Build (no calls, no source) holding the parts of a STEP or mesh file, in mm.
    STEP files carry their own units (converted to mm); `scale` applies to meshes only."""
    ext = os.path.splitext(path)[1].lower()
    err = None
    note = []
    try:
        parts = _step_parts(path) if ext in STEP_EXT else _mesh_parts(path, split, scale, note)
    except Exception as e:  # noqa: BLE001
        parts, err = [], f"{type(e).__name__}: {e}"
    if material:
        for p in parts:
            p.material = material
    b = Build(path, None, parts, {}, "", err)
    if note:
        b.meta["simplified"] = [dict(from_tris=a, to_tris=c) for a, c in note]
    return b
