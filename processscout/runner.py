"""Build a Sand3D program and record, for every final face, the program call that made it.

Provenance is recorded geometrically: after every public sand3d verb called from the
program, the world-space faces of the objects it touched are keyed (centroid + normal,
rounded). A key seen for the first time is attributed to that call; a pure move
(`at`, `transform`, `copy`) passes each face's attribution on by face index, so a part
placed after it was built still traces to the verb that shaped it.
"""
from __future__ import annotations

import ast
import importlib.util
import inspect
import os
import sys
import types
from dataclasses import dataclass, field

import numpy as np

try:  # Sand3D (and Blender's bpy) are needed for .py programs only; CAD/mesh files work without them
    import bpy
    import sand3d as s3d
except ImportError:  # pragma: no cover
    bpy = s3d = None

MOVE_VERBS = {"at", "transform", "copy", "scale"}
NO_GEOMETRY = {"group", "assembly", "attach", "material", "joint", "pose", "units", "empty_scene",
               "fingerprint", "export", "bbox", "local", "grid", "ring", "along", "snap", "Frame", "Handle"}
PROFILE_VERBS = {"rect", "circle", "ellipse", "slot", "polygon", "poly", "arc", "tangent_arc", "spline",
                 "superellipse", "station", "text", "offset", "stroke", "wrap", "mirror", "helix"}


@dataclass
class Call:
    id: int
    verb: str
    line: int
    func: str          # enclosing program function
    file: str
    name: str | None   # the name a maker was given
    target: str | None  # the object an edit acted on
    tools: tuple = ()   # names of the other objects an edit took
    values: dict = field(default_factory=dict)   # numeric arguments as the call received them
    profile: dict | None = None                  # for pocket: the profile's maker and its values


@dataclass
class Part:
    name: str
    vertices: np.ndarray     # (n, 3) world, mm
    faces: np.ndarray        # (m, 3) triangles
    face_call: np.ndarray    # (m,) call id per triangle, -1 unknown
    face_tags: list          # per triangle: frozenset of sand3d provenance tags
    material: str | None
    matrix: np.ndarray


@dataclass
class Build:
    program: str
    entry: str
    parts: list
    calls: dict
    source: str
    error: str | None = None
    joints: int = 0
    meta: dict = field(default_factory=dict)


def _mesh_objects(value, out=None, depth=0):
    out = out if out is not None else []
    if depth > 6 or value is None:
        return out
    if isinstance(value, (list, tuple)):
        for v in value:
            _mesh_objects(v, out, depth + 1)
        return out
    if isinstance(value, s3d.Handle):
        return _mesh_objects(value.root, out, depth + 1)
    if isinstance(value, bpy.types.Object):
        try:
            if value.type == "MESH":
                out.append(value)
            for c in value.children_recursive:
                if c.type == "MESH":
                    out.append(c)
        except ReferenceError:
            pass
    return out


def _alive(ob):
    try:
        ob.name
        return True
    except ReferenceError:
        return False


def face_keys(ob):
    """World-space key per polygon: rounded centroid and normal."""
    me = ob.data
    n = len(me.polygons)
    if n == 0:
        return []
    c = np.empty(n * 3)
    nm = np.empty(n * 3)
    me.polygons.foreach_get("center", c)
    me.polygons.foreach_get("normal", nm)
    m = np.array(ob.matrix_world)
    c = c.reshape(n, 3) @ m[:3, :3].T + m[:3, 3]
    r = m[:3, :3]
    nm = nm.reshape(n, 3) @ np.linalg.inv(r).T
    nm /= np.maximum(np.linalg.norm(nm, axis=1, keepdims=True), 1e-12)
    kc = np.round(c / 0.01).astype(np.int64)
    kn = np.round(nm / 0.02).astype(np.int64)
    return [tuple(a) + tuple(b) for a, b in zip(kc, kn)]


VALUE_VERBS = {"hole", "pocket", "thread", "knurl", "fillet", "chamfer", "shell", "wire", "gear"}
PROFILE_KEEP = {"rect", "slot", "poly", "circle", "polygon", "ellipse", "superellipse"}


def _numbers(fn, args, kwargs):
    """The numeric (and None) arguments of a call, by parameter name."""
    import inspect
    try:
        bound = inspect.signature(getattr(fn, "__wrapped__", fn)).bind_partial(*args, **kwargs)
    except (TypeError, ValueError):
        return {}
    out = {}
    for k, v in bound.arguments.items():
        if v is None or (isinstance(v, (int, float)) and not isinstance(v, bool)):
            out[k] = v
        elif isinstance(v, (tuple, list)) and v and all(isinstance(x, (int, float)) for x in v) and len(v) <= 4:
            out[k] = list(v)
    return out


class Recorder:
    def __init__(self, program_file):
        self.program_file = os.path.abspath(program_file)
        self.calls = {}
        self.attrib = {}
        self.depth = 0
        self._orig = {}
        self.profiles = {}       # id(profile object) -> its maker, line and values
        self._keep = []          # profiles stay alive while recorded, so ids are not reused

    def _caller(self):
        f = sys._getframe(2)
        while f is not None:
            if os.path.abspath(f.f_code.co_filename) == self.program_file:
                return f
            f = f.f_back
        return None

    def wrap(self, name, fn):
        rec = self

        def wrapped(*args, **kwargs):
            if rec.depth > 0:
                return fn(*args, **kwargs)
            if name in PROFILE_VERBS:
                result = fn(*args, **kwargs)
                caller = rec._caller()
                if caller is not None and name in PROFILE_KEEP:
                    rec.profiles[id(result)] = dict(verb=name, line=caller.f_lineno, values=_numbers(fn, args, kwargs))
                    rec._keep.append(result)
                return result
            caller = rec._caller()
            if caller is None:
                return fn(*args, **kwargs)
            cid = len(rec.calls)
            label = args[0] if args and isinstance(args[0], str) else kwargs.get("name")
            tgt = None
            if args and isinstance(args[0], bpy.types.Object):
                try:
                    tgt = args[0].name
                except ReferenceError:
                    tgt = None
            tools = []
            for o in _mesh_objects(list(args[1:])):
                try:
                    tools.append(o.get("s3d_name") or o.name)
                except ReferenceError:
                    pass
            rec.calls[cid] = Call(cid, name, caller.f_lineno, caller.f_code.co_name,
                                  caller.f_code.co_filename, label, tgt, tuple(tools))
            if name in VALUE_VERBS:
                rec.calls[cid].values = _numbers(fn, args, kwargs)
            if name == "pocket" and len(args) > 1:
                rec.calls[cid].profile = rec.profiles.get(id(args[1]))
            if name == "pocket" and "profile" in kwargs:
                rec.calls[cid].profile = rec.profiles.get(id(kwargs["profile"]))
            ins = [o for o in _mesh_objects(list(args) + list(kwargs.values())) if _alive(o)]
            before = {o.name: face_keys(o) for o in ins} if name in MOVE_VERBS else {}
            rec.depth += 1
            try:
                result = fn(*args, **kwargs)
            finally:
                rec.depth -= 1
            if args and id(args[0]) in rec.profiles and name in MOVE_VERBS | {"at"}:
                for r_ in (result if isinstance(result, list) else [result]):
                    rec.profiles[id(r_)] = rec.profiles[id(args[0])]
                    rec._keep.append(r_)
            if name in NO_GEOMETRY:
                return result
            outs = [o for o in _mesh_objects(result) + ins if _alive(o)]
            seen = set()
            for o in outs:
                if o.name in seen:
                    continue
                seen.add(o.name)
                keys = face_keys(o)
                src = None
                if name in MOVE_VERBS:
                    src = before.get(o.name)
                    if src is None or len(src) != len(keys):
                        src = next((b for b in before.values() if len(b) == len(keys)), None)
                for i, k in enumerate(keys):
                    if k in rec.attrib:
                        continue
                    if src is not None and src[i] in rec.attrib:
                        rec.attrib[k] = rec.attrib[src[i]]
                    else:
                        rec.attrib[k] = cid
            return result
        wrapped.__wrapped__ = fn
        return wrapped

    def install(self):
        for name in s3d.__all__:
            fn = getattr(s3d, name)
            if isinstance(fn, type) or not callable(fn):
                continue
            self._orig[name] = fn
            setattr(s3d, name, self.wrap(name, fn))

    def uninstall(self):
        for name, fn in self._orig.items():
            setattr(s3d, name, fn)
        self._orig.clear()


def _load(path):
    name = "s3dprog_" + os.path.splitext(os.path.basename(path))[0]
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _tags_per_polygon(me):
    names = [a.name for a in me.attributes if a.name.startswith("s3d_face:")]
    n = len(me.polygons)
    tags = [set() for _ in range(n)]
    for a in names:
        vals = np.zeros(n, dtype=bool)
        me.attributes[a].data.foreach_get("value", vals)
        t = a[len("s3d_face:"):]
        for i in np.nonzero(vals)[0]:
            tags[i].add(t)
    return [frozenset(t) for t in tags]


def _material_of(ob):
    for slot in ob.material_slots:
        if slot.material is not None:
            return slot.material.name
    return None


def build(program, entry, kwargs=None):
    """Run `entry(**kwargs)` from `program` in a fresh scene; return the parts with provenance."""
    if s3d is None:
        return Build(program, entry, [], {}, "", "Sand3D is not installed: pip install sand3d (needed for .py programs)")
    s3d.empty_scene()
    rec = Recorder(program)
    rec.install()
    src = open(program).read()
    err = None
    try:
        mod = _load(program)                 # a module-level program builds on import
        if entry:
            getattr(mod, entry)(**(kwargs or {}))
    except Exception as e:  # noqa: BLE001
        err = f"{type(e).__name__}: {e}"
    finally:
        rec.uninstall()
    try:
        from sand3d import _core
        if hasattr(_core, "dressed") and _core.dressed:
            from sand3d.materials import resolve
            resolve()
    except Exception:
        pass
    parts = []
    joints = 0
    for ob in bpy.data.objects:
        if ob.type != "MESH" or len(ob.data.polygons) == 0:
            continue
        if ob.get("s3d_joints") or any(k.startswith("s3d_joint") for k in ob.keys()):
            joints += 1
        me = ob.data
        me.calc_loop_triangles()
        nt = len(me.loop_triangles)
        tri = np.empty(nt * 3, dtype=np.int64)
        me.loop_triangles.foreach_get("vertices", tri)
        poly = np.empty(nt, dtype=np.int64)
        me.loop_triangles.foreach_get("polygon_index", poly)
        nv = len(me.vertices)
        co = np.empty(nv * 3)
        me.vertices.foreach_get("co", co)
        m = np.array(ob.matrix_world)
        v = co.reshape(nv, 3) @ m[:3, :3].T + m[:3, 3]
        keys = face_keys(ob)
        pcall = np.array([rec.attrib.get(k, -1) for k in keys], dtype=np.int64)
        ptags = _tags_per_polygon(me)
        parts.append(Part(ob.name, v, tri.reshape(nt, 3), pcall[poly], [ptags[i] for i in poly],
                          _material_of(ob), m))
    return Build(program, entry, parts, rec.calls, src, err, joints)


# ------------------------------------------------------------ parameters of a call

def call_parameters(source, line, func):
    """Names a call on `line` reads that are parameters of `func` (directly, or through one
    local assignment), with their defaults."""
    tree = ast.parse(source)
    fdef = None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == func:
            fdef = node
            break
    params = {}
    if fdef is not None:
        a = fdef.args
        pos = a.args
        defs = [None] * (len(pos) - len(a.defaults)) + list(a.defaults)
        for arg, d in zip(pos, defs):
            params[arg.arg] = ast.literal_eval(d) if d is not None and _literal(d) else None
        for arg, d in zip(a.kwonlyargs, a.kw_defaults):
            params[arg.arg] = ast.literal_eval(d) if d is not None and _literal(d) else None
    if fdef is None:
        # a module-level program: its parameters are the module's literal constants
        for node in tree.body:
            if isinstance(node, ast.Assign) and _literal(node.value):
                for t in node.targets:
                    if isinstance(t, ast.Name):
                        params[t.id] = ast.literal_eval(node.value)
    scope = fdef if fdef is not None else tree
    local = {}
    for node in ast.walk(scope):
        if isinstance(node, ast.Assign):
            names = [n.id for n in ast.walk(node.value) if isinstance(n, ast.Name)]
            for t in node.targets:
                for n in ast.walk(t):
                    if isinstance(n, ast.Name):
                        d = local.setdefault(n.id, {})
                        for x in names:
                            d.setdefault(x, None)          # ordered set: first appearance first
    used = {}
    literals = []
    for node in ast.walk(scope):
        if isinstance(node, ast.Call) and getattr(node, "lineno", None) == line:
            for sub in list(node.args) + [k.value for k in node.keywords]:
                for n in ast.walk(sub):
                    if isinstance(n, ast.Name):
                        used.setdefault(n.id, None)
                    elif isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) \
                            and not isinstance(n.value, bool):
                        literals.append(n.value)
    found = {}
    # deterministic order: parameters the call reads directly (in source order), then those it
    # reads through a local variable
    for u in used:
        if u in params:
            found[u] = params[u]
    for u in used:
        for v in local.get(u, ()):
            if v in params and v not in found:
                found[v] = params[v]
    return found, literals


def _literal(node):
    try:
        ast.literal_eval(node)
        return True
    except Exception:
        return False


def source_line(source, line):
    lines = source.splitlines()
    return lines[line - 1].strip() if 0 < line <= len(lines) else ""
