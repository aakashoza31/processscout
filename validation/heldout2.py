"""Second held-out suite (written after the v0.7.0 rules freeze, commit 5a422a33).

Written by the AI coding assistant under the first author's direction, like the first two suites:
NOT an independent test. It targets the harder tracing cases an external review asked for:
nested helper functions, features made in loops, parameters shared by several features, several
boolean cuts on the same faces, a multi-part program, a feature the tracer is known not to check
(a sharp corner made by `cut` with a box), and defects no single parameter can fix.

Each defect is labelled before the suite is run: (process, rule, planted parameter or None).
A `# DEFECT: <rule>` comment marks the responsible line; `for=<entry>` names the entry function
when the line sits inside a helper. DEFECT_PART names the part to check in multi-part programs.
"""
import sand3d as s3d


# --- clean parts: intended process and the processes an engineer would also accept ---------------

def turned_pin(d=12, l=60, head_d=18, head_l=6):
    """Steel pin with a head: turned."""
    prof = s3d.poly([(0, 0), (head_d / 2, 0), (head_d / 2, head_l), (d / 2, head_l), (d / 2, l), (0, l)])
    p = s3d.revolve("pin", prof)
    s3d.material(p, "steel")
    return p


def laser_gusset(w=80, h=60, t=4, hole_d=6):
    """Triangular steel gusset plate with two holes: laser cut."""
    g = s3d.extrude("gusset", s3d.poly([(0, 0), (w, 0), (0, h)]), t)
    s3d.hole(g, hole_d, on=s3d.Frame((12, 12, t)))
    s3d.hole(g, hole_d, on=s3d.Frame((40, 8, t)))
    s3d.material(g, "steel")
    return g


def molded_tray(w=120, d=80, h=20, wall=2.0, draft=2.0):
    """ABS tray, drafted, open on top: injection molded."""
    t = s3d.extrude("tray", s3d.rect(w, d, r=6), h, taper=-draft)
    s3d.shell(t, wall, open="top")
    s3d.material(t, "plastic")
    return t


def milled_spacer(w=50, d=30, h=20, bore=10.5):
    """Aluminium spacer block with a through bore: CNC milled."""
    b = s3d.box("spacer", w, d, h)
    s3d.hole(b, bore, on=s3d.Frame((0, 0, h)))
    s3d.material(b, "aluminium")
    return b


ACCEPT = {
    "turned_pin": ("turning", {"turning"}),
    "laser_gusset": ("laser_cutting", {"laser_cutting", "sheet_metal"}),
    "molded_tray": ("injection_molding", {"injection_molding"}),
    "milled_spacer": ("cnc_milling", {"cnc_milling"}),
}


# --- defects --------------------------------------------------------------------------------------

def _thin_shell(name, w, d, h, t):
    e = s3d.extrude(name, s3d.rect(w, d, r=4), h, taper=-1.5)
    s3d.shell(e, t, open="top")  # DEFECT: min_wall for=nested_helper_thin_wall
    return e


def nested_helper_thin_wall(w=70, d=50, h=25, wall=0.5):
    """ABS cup whose shell is made inside a helper function; the wall parameter is passed through."""
    e = _thin_shell("cup", w, d, h, wall)
    s3d.material(e, "plastic")
    return e


def looped_thin_fins(w=80, d=50, base=6, fin_h=25, fin_t=0.6, n=6):
    """Die-cast aluminium heat sink whose fins are made in a loop, each 0.6 mm thick."""
    hs = s3d.extrude("sink", s3d.rect(w, d), base)
    pitch = (w - 10) / (n - 1)
    for i in range(n):
        f = s3d.at(s3d.extrude("fin", s3d.rect(fin_t, d - 4), fin_h, taper=1.0), x=-w / 2 + 5 + i * pitch, z=base)  # DEFECT: min_wall
        s3d.join(hs, f)
    s3d.material(hs, "aluminium")
    return hs


def shared_param_thin_web(w=60, d=40, h=20, slot=39):
    """ABS block with a slot whose width also sets the side walls: (d - slot)/2 = 0.5 mm webs."""
    b = s3d.box("block", w, d, h)
    s3d.pocket(b, s3d.rect(w + 2, slot), h - 4, on=b.face("top"))  # DEFECT: min_wall
    s3d.material(b, "plastic")
    return b


def two_pockets_thin_wall(w=80, d=40, h=20, pocket=30, gap=0.6):
    """Aluminium block with two pockets separated by a 0.6 mm wall; the later pocket closes the wall."""
    b = s3d.box("block", w, d, h)
    s3d.pocket(b, s3d.rect(pocket, d - 8, r=3), 12, on=b.face("top").move(x=-(pocket + gap) / 2))
    s3d.pocket(b, s3d.rect(pocket, d - 8, r=3), 12, on=b.face("top").move(x=(pocket + gap) / 2))  # DEFECT: min_wall
    s3d.material(b, "aluminium")
    return b


def deep_small_hole(w=40, d=40, h=70, hole=2.5, depth=65):
    """Steel block with a 2.5 mm blind hole 65 mm deep (L/D 26)."""
    b = s3d.box("block", w, d, h)
    s3d.hole(b, hole, on=s3d.Frame((0, 0, h)), depth=depth)  # DEFECT: hole_depth
    s3d.material(b, "steel")
    return b


def boxcut_sharp_pocket(w=80, d=60, h=30, pw=30, pd=20, depth=15):
    """Aluminium block with a pocket made by cutting a box: sharp inside corners (known gap: not checked)."""
    b = s3d.box("block", w, d, h)
    tool = s3d.at(s3d.box("pocket_tool", pw, pd, depth + 1), z=h - depth)  # DEFECT: corner_radius
    s3d.cut(b, tool)
    s3d.material(b, "aluminium")
    return b


def molded_side_hole(w=70, d=50, h=30, wall=2.0, hole_d=6):
    """ABS housing with a hole through one side wall: a mold undercut no single number removes."""
    e = s3d.extrude("housing", s3d.rect(w, d, r=4), h, taper=-1.5)
    s3d.shell(e, wall, open="bottom")
    tool = s3d.transform(s3d.cylinder("side_hole", hole_d, 20), x=w / 2, z=h / 2, ry=90)
    s3d.cut(e, tool)  # DEFECT: undercut
    s3d.material(e, "plastic")
    return e


def sealed_turned_float(d=40, l=80, wall=3):
    """Aluminium float: a shelled cylinder with a sealed cavity (no single number removes it)."""
    c = s3d.cylinder("float", d, l)
    s3d.shell(c, wall)  # DEFECT: enclosed_void
    s3d.material(c, "aluminium")
    return c


def printed_pair_thin_flange(w=40, d=30, h=20, flange_t=0.5):
    """Two printed PLA parts; the second (a cap) has a 0.5 mm flange."""
    base = s3d.box("base", w, d, h)
    s3d.material(base, "plastic")
    cap = s3d.at(s3d.box("cap", w, d, 4), z=h + 10)
    flange = s3d.at(s3d.box("flange", w + 10, d + 10, flange_t), z=h + 10)  # DEFECT: min_wall
    s3d.join(cap, flange)
    s3d.material(cap, "plastic")
    return s3d.group("pair", base, cap)


DEFECTS = {
    "nested_helper_thin_wall": ("injection_molding", "min_wall", "wall"),
    "looped_thin_fins": ("die_casting", "min_wall", "fin_t"),
    "shared_param_thin_web": ("injection_molding", "min_wall", "slot"),
    "two_pockets_thin_wall": ("cnc_milling", "min_wall", "gap"),
    "deep_small_hole": ("cnc_milling", "hole_depth", "depth"),
    "boxcut_sharp_pocket": ("cnc_milling", "corner_radius", None),
    "molded_side_hole": ("injection_molding", "undercut", None),
    "sealed_turned_float": ("turning", "enclosed_void", None),
    "printed_pair_thin_flange": ("fdm", "min_wall", "flange_t"),
}

DEFECT_PART = {"printed_pair_thin_flange": "cap"}
