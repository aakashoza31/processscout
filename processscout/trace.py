"""Attribute each face of a built part to the program call that made it.

sand3d tags every face with provenance: the maker's name and cap (`plate.top`), the tool
of a boolean (`hole.side`), the edit that produced it (`plate.fillet`, `plate.cut`).
Tags decide first; the geometric first-seen attribution from the runner breaks ties and
covers faces the tags leave open.
"""
import re

MAKERS = {"extrude", "revolve", "sweep", "loft", "body", "wire", "box", "cylinder", "tube", "cone", "sphere",
          "wedge", "torus", "dome", "gear", "knurl", "thread"}
CUTTERS = {"cut", "shell", "pocket", "seat", "split", "intersect", "hole", "dent"}
EDGE_EDITS = {"fillet", "chamfer", "soften"}
CAPS = {"top", "bottom", "side", "rim", "seam", "start", "end"}


def base(name):
    return re.sub(r"\.\d{3}$", "", name or "")


class Tracer:
    def __init__(self, calls):
        self.calls = calls
        self.makers = {}
        self.edits = {}
        for cid in sorted(calls):
            c = calls[cid]
            if c.verb in MAKERS and c.name:
                self.makers.setdefault(c.name, cid)
            if c.target:
                self.edits.setdefault((base(c.target), c.verb), []).append(cid)
        self.by_verb = {}
        for cid in sorted(calls):
            self.by_verb.setdefault(calls[cid].verb, []).append(cid)
        self._cache = {}

    def face(self, tags, geo):
        key = (tags, geo)
        if key not in self._cache:
            self._cache[key] = self._face(tags, geo)
        return self._cache[key]

    def _face(self, tags, geo):
        qual = [t.split(".", 1) for t in sorted(tags) if "." in t]
        owners = {o for o, k in qual if k in {"cut", "fillet", "chamfer"} | CAPS}
        # 1. an edge edit: X.fillet / X.chamfer
        for o, k in qual:
            if k in EDGE_EDITS:
                c = self._edit(o, k)
                if c is not None:
                    return c
        # 2. a named tool's faces: hole.side, bore.side
        for o, k in qual:
            if o in owners and k == "cut":
                continue
            if k in CAPS and "cut" in tags:
                if o in ("hole", "pocket"):        # these tools are named after their verb
                    for owner in sorted(owners):
                        c = self._edit(owner, o)
                        if c is not None:
                            if geo in self.edits.get((owner, o), []):
                                return geo
                            return c
                    return self._last(o, geo)
                for owner in sorted(owners):
                    for v in sorted(CUTTERS):
                        for cid in reversed(self.edits.get((owner, v), [])):
                            if o in {base(x) for x in self.calls[cid].tools}:
                                return cid
                if o in self.makers:
                    return self.makers[o]
        # 3. X.cut with no tool: the cutting edits on X
        for o, k in qual:
            if k == "cut":
                cands = [cid for v in sorted(CUTTERS) for cid in self.edits.get((o, v), [])]
                if geo in cands:
                    return geo
                if cands:
                    return max(cands)
        # 4. a maker's cap
        for o, k in qual:
            if k in CAPS and o in self.makers:
                return self.makers[o]
        return geo if geo is not None and geo >= 0 else -1

    def _edit(self, owner, verb):
        c = self.edits.get((owner, verb))
        return c[-1] if c else None

    def _last(self, verb, geo):
        c = self.by_verb.get(verb)
        if not c:
            return -1
        return geo if geo in c else c[-1]
