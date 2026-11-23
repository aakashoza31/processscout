"""Validation parts: Sand3D programs written for a known manufacturing process.

LABELS gives each entry the process it was designed for (by the author, from the design
intent stated in its docstring) and the processes an engineer would also accept. Entries
ending in `_defect` are the same design with one seeded DfM defect, on the line marked
`# DEFECT: <rule>`; they test tracing, not ranking.
"""
import sand3d as s3d


# ------------------------------------------------------------------ turning

def stepped_shaft(d1=20, d2=30, d3=25, l1=40, l2=50, l3=30):
    """Steel drive shaft, three diameters with chamfered ends: turned."""
    prof = [(0, 0), (d1 / 2, 0), (d1 / 2, l1), (d2 / 2, l1), (d2 / 2, l1 + l2), (d3 / 2, l1 + l2),
            (d3 / 2, l1 + l2 + l3), (0, l1 + l2 + l3)]
    shaft = s3d.revolve("shaft", prof)
    s3d.material(shaft, "steel")
    return shaft


def bushing(d=30, d_in=20, h=25, flange_d=40, flange_t=4):
    """Brass flanged bushing: turned."""
    b = s3d.tube("bushing", d, d_in, h)
    f = s3d.tube("flange", flange_d, d_in, flange_t)
    s3d.join(b, f)
    s3d.material(b, "brass")
    return b


def vgroove_pulley(d=80, w=20, bore=12, groove=8):
    """Aluminium V-groove pulley: turned."""
    r = d / 2
    prof = [(bore / 2, 0), (r, 0), (r, w / 2 - groove / 2), (r - groove, w / 2), (r, w / 2 + groove / 2),
            (r, w), (bore / 2, w)]
    p = s3d.revolve("pulley", prof)
    s3d.material(p, "aluminium")
    return p


def wood_handle(d=32, l=120):
    """Turned birch tool handle with a bead: turned."""
    prof = [(0, 0), (d / 2 - 2, 0), (d / 2, 10), (d / 2 - 3, l * 0.6), (d / 2 + 1, l * 0.7),
            (d / 2 - 4, l - 5), (0, l)]
    h = s3d.revolve("handle", prof)
    s3d.material(h, "birch")
    return h


# ------------------------------------------------------------------ laser cutting

def gasket_plate(w=120, d=80, t=3, hole_d=8):
    """Steel gasket plate, 3 mm, with bolt holes and a central cutout: laser cut."""
    p = s3d.extrude("gasket", s3d.rect(w, d, r=6), t)
    s3d.hole(p, hole_d, on=s3d.grid(2, 2, w - 20, d - 20))
    s3d.pocket(p, s3d.rect(w / 2, d / 2, r=4))
    s3d.material(p, "steel")
    return p


def birch_sign(w=300, d=120, t=6):
    """Birch plywood panel with slots and hanging holes: laser cut."""
    p = s3d.extrude("panel", s3d.rect(w, d, r=10), t)
    s3d.pocket(p, s3d.slot(120, 12), on=s3d.Frame((0, 20, t)))
    s3d.pocket(p, s3d.slot(120, 12), on=s3d.Frame((0, -20, t)))
    s3d.hole(p, 5, on=s3d.grid(2, 1, w - 30, 0))
    s3d.material(p, "birch")
    return p


def alu_mount_plate(w=100, d=100, t=5):
    """Aluminium mounting plate, 5 mm, hole pattern: laser cut."""
    p = s3d.extrude("mount", s3d.rect(w, d, chamfer=8), t)
    s3d.hole(p, 4.5, on=s3d.grid(4, 4, 20, 20))
    s3d.material(p, "aluminium")
    return p


# ------------------------------------------------------------------ sheet metal

def l_bracket(t=2, w=40, leg_a=50, leg_b=35, r=3):
    """Steel L-bracket, 2 mm sheet bent 90 degrees: sheet metal."""
    path = [(0, leg_a), (0, r), s3d.arc((r, r), r, 180, 270), (leg_b, 0)]
    br = s3d.extrude("lbracket", s3d.stroke(path, t), w)
    s3d.material(br, "steel")
    return br


def u_channel(t=1.5, w=60, h=30, l=200, r=2.5):
    """Aluminium U-channel, 1.5 mm, two bends: sheet metal."""
    path = [(-w / 2, h), (-w / 2, r), s3d.arc((-w / 2 + r, r), r, 180, 270), (w / 2 - r, 0),
            s3d.arc((w / 2 - r, r), r, 270, 360), (w / 2, h)]
    ch = s3d.extrude("channel", s3d.stroke(path, t), l)
    s3d.material(ch, "aluminium")
    return ch


def sheet_cover(w=200, d=150, h=60, t=1.2):
    """Steel electronics cover, 1.2 mm, folded box open at the bottom: sheet metal."""
    c = s3d.box("cover", w, d, h)
    s3d.shell(c, t, open="bottom")
    s3d.material(c, "steel")
    return c


# ------------------------------------------------------------------ CNC milling

def pocketed_block(w=80, d=60, h=25, pocket_r=6):
    """Aluminium fixture block with two corner-radiused pockets and holes: CNC milled."""
    b = s3d.box("block", w, d, h)
    s3d.pocket(b, s3d.rect(30, 40, r=pocket_r), 12, on=b.face("top").move(x=-18))
    s3d.pocket(b, s3d.rect(20, 40, r=pocket_r), 8, on=b.face("top").move(x=22))
    s3d.hole(b, 6.6, on=s3d.grid(2, 1, w - 12, 0, on=b.face("bottom").move(y=d / 2 - 8)))
    s3d.material(b, "aluminium")
    return b


def pillow_block(shaft_d=25, base_w=120, base_d=40, base_t=15, h=50):
    """Steel pillow-block housing machined from bar: CNC milled."""
    base = s3d.box("base", base_w, base_d, base_t)
    boss = s3d.at(s3d.cylinder("boss", 60, base_d), rx=90, y=base_d / 2, z=h)
    web = s3d.box("web", 50, base_d, h)
    s3d.join(base, web, boss)
    s3d.hole(base, shaft_d, on=s3d.Frame((0, base_d / 2, h), normal=(0, 1, 0)))
    s3d.hole(base, 11, on=s3d.grid(2, 1, base_w - 24, 0, on=base.face("bottom")))
    s3d.material(base, "steel")
    return base


def manifold_block(w=60, d=40, h=40, port=8):
    """Aluminium hydraulic manifold: straight drilled crossing ports: CNC milled."""
    b = s3d.box("manifold", w, d, h)
    s3d.hole(b, port, on=b.face("+X").move(y=h / 2), depth=w * 0.75)
    s3d.hole(b, port, on=b.face("top"), depth=h * 0.6)
    s3d.hole(b, port, on=b.face("-Y").move(y=h / 2, x=10), depth=d * 0.8)
    s3d.hole(b, 5, on=s3d.grid(2, 2, w - 12, d - 12, on=b.face("top")), depth=10)
    s3d.material(b, "aluminium")
    return b


def stepped_cover(w=90, d=70, t=8, boss_d=24, boss_h=10):
    """Aluminium gearbox cover: plate with a machined boss and a counterbored bore: CNC milled."""
    p = s3d.extrude("cover", s3d.rect(w, d, r=8), t)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=t)
    s3d.join(p, boss)
    s3d.hole(p, 10, cbore=(16, 4))
    s3d.hole(p, 5.5, on=s3d.grid(2, 2, w - 14, d - 14))
    s3d.material(p, "aluminium")
    return p


# ------------------------------------------------------------------ injection molding

def molded_enclosure(w=80, d=50, h=30, wall=2.0, draft=1.5):
    """ABS enclosure base, drafted 2 mm walls widening to the open top: injection molded."""
    e = s3d.extrude("enclosure", s3d.rect(w, d, r=4), h, taper=-draft)
    s3d.shell(e, wall, open="top")
    s3d.material(e, "plastic")
    return e


def molded_cup(d=70, h=80, wall=1.6, draft=2.0):
    """Polypropylene cup, thin drafted wall: injection molded."""
    c = s3d.extrude("cup", s3d.circle(d), h, taper=-draft)
    s3d.shell(c, wall, open="top")
    s3d.material(c, "glossy_plastic")
    return c


def molded_lid(w=60, d=60, h=12, wall=1.8, draft=2.0):
    """Plastic snap lid, shallow drafted tray: injection molded."""
    lid = s3d.extrude("lid", s3d.rect(w, d, r=6), h, taper=draft)
    s3d.shell(lid, wall, open="bottom")
    s3d.material(lid, "plastic")
    return lid


# ------------------------------------------------------------------ casting

def diecast_housing(w=120, d=80, h=40, wall=3.0, draft=1.5):
    """Aluminium die-cast housing, drafted 3 mm walls, open bottom: die cast."""
    hsg = s3d.extrude("housing", s3d.rect(w, d, r=8), h, taper=draft)
    s3d.shell(hsg, wall, open="bottom")
    s3d.material(hsg, "aluminium")
    return hsg


def sand_cast_body(w=420, d=300, h=220, wall=10, draft=2.0):
    """Cast-iron pump body, 10 mm drafted walls, 420 mm: sand cast."""
    b = s3d.extrude("pump_body", s3d.rect(w, d, r=30), h, taper=draft)
    s3d.shell(b, wall, open="bottom")
    s3d.material(b, "steel")
    return b


# ------------------------------------------------------------------ additive

def channel_bracket(w=60, d=40, h=40, ch=6):
    """Plastic block with a curved internal channel no tool can reach: 3D printed."""
    b = s3d.box("chbracket", w, d, h)
    path = s3d.spline([(-w / 2 - 1, 0, 10), (-10, 0, 14), (0, 0, 28), (10, 0, 14), (w / 2 + 1, 0, 10)])
    tool = s3d.sweep("channel", s3d.circle(ch), path)
    s3d.cut(b, tool)
    s3d.material(b, "plastic")
    return b


def cooled_insert(w=50, d=50, h=40, ch=5):
    """Tool-steel mould insert with a conformal curved cooling channel: LPBF."""
    b = s3d.box("insert", w, d, h)
    path = s3d.spline([(-w / 2 - 1, -12, 8), (-12, -12, 30), (0, 0, 32), (12, 12, 30), (w / 2 + 1, 12, 8)])
    s3d.cut(b, s3d.sweep("cooling", s3d.circle(ch), path))
    s3d.material(b, "steel")
    return b


def _twisted_vase(d=80, h=150, wall=2.0, twist=90):
    """Plastic decorative vase, polygon twisted 90 degrees: 3D printed."""
    v = s3d.extrude("vase", s3d.polygon(6, d), h, twist=twist)
    s3d.shell(v, wall, open="top")
    s3d.material(v, "plastic")
    return v


def lattice_knot(d=50, wire_d=6):
    """Plastic trefoil-like wire knot: 3D printed."""
    import math
    pts = []
    for i in range(48):
        u = 2 * math.pi * i / 48
        pts.append((d / 4 * (math.sin(u) + 2 * math.sin(2 * u)), d / 4 * (math.cos(u) - 2 * math.cos(2 * u)),
                    d / 4 * (-math.sin(3 * u)) + d / 2))
    k = s3d.wire("knot", s3d.spline(pts, loop=True), wire_d)
    s3d.material(k, "plastic")
    return k


# ------------------------------------------------------------------ seeded defects

def molded_enclosure_nodraft_defect(w=80, d=50, h=30, wall=2.0):
    """molded_enclosure without draft."""
    e = s3d.extrude("enclosure", s3d.rect(w, d, r=4), h)  # DEFECT: draft
    s3d.shell(e, wall, open="top")
    s3d.material(e, "plastic")
    return e


def molded_enclosure_window_defect(w=80, d=50, h=30, wall=2.0, draft=1.5, win=20):
    """molded_enclosure with a side window: an undercut for a top-opening mould."""
    e = s3d.extrude("enclosure", s3d.rect(w, d, r=4), h, taper=-draft)
    s3d.shell(e, wall, open="top")
    s3d.pocket(e, s3d.rect(win, 10), wall + 1, on=s3d.bbox(e, "+X"))  # DEFECT: undercut
    s3d.material(e, "plastic")
    return e


def molded_enclosure_thin_defect(w=80, d=50, h=30, wall=0.5, draft=1.5):
    """molded_enclosure with 0.5 mm walls."""
    e = s3d.extrude("enclosure", s3d.rect(w, d, r=4), h, taper=-draft)
    s3d.shell(e, wall, open="top")  # DEFECT: min_wall
    s3d.material(e, "plastic")
    return e


def molded_lid_boss_defect(w=60, d=60, h=12, wall=1.8, draft=2.0, boss_d=14):
    """molded_lid with a solid screw boss: a thick section that sinks."""
    lid = s3d.extrude("lid", s3d.rect(w, d, r=6), h, taper=draft)
    s3d.shell(lid, wall, open="bottom")
    boss = s3d.at(s3d.cone("boss", boss_d - 1, h - wall, d2=boss_d), z=0)  # DEFECT: max_wall
    s3d.join(lid, boss)
    s3d.material(lid, "plastic")
    return lid


def diecast_housing_thick_defect(w=120, d=80, h=40, wall=12.0, draft=1.5):
    """diecast_housing with 12 mm walls."""
    hsg = s3d.extrude("housing", s3d.rect(w, d, r=8), h, taper=draft)
    s3d.shell(hsg, wall, open="bottom")  # DEFECT: max_wall
    s3d.material(hsg, "aluminium")
    return hsg


def sand_cast_thin_defect(w=420, d=300, h=220, wall=2.0, draft=2.0):
    """sand_cast_body with 2 mm walls."""
    b = s3d.extrude("pump_body", s3d.rect(w, d, r=30), h, taper=draft)
    s3d.shell(b, wall, open="bottom")  # DEFECT: min_wall
    s3d.material(b, "steel")
    return b


def pocketed_block_tslot_defect(w=80, d=60, h=25):
    """pocketed_block with a closed internal cross channel (T-slot-like): no straight tool reaches it."""
    b = s3d.box("block", w, d, h)
    s3d.pocket(b, s3d.rect(30, 40, r=6), 12, on=b.face("top").move(x=-18))
    slot = s3d.at(s3d.box("tslot", 40, 12, 6), x=-18, z=8)  # DEFECT: tool_access
    s3d.cut(b, slot)
    s3d.material(b, "aluminium")
    return b


def printed_bracket_thin_defect(w=60, d=40, h=40, ch=6, rib=0.4):
    """channel_bracket with a 0.4 mm fin."""
    b = s3d.box("chbracket", w, d, h)
    path = s3d.spline([(-w / 2 - 1, 0, 10), (-10, 0, 14), (0, 0, 28), (10, 0, 14), (w / 2 + 1, 0, 10)])
    s3d.cut(b, s3d.sweep("channel", s3d.circle(ch), path))
    fin = s3d.at(s3d.box("fin", rib, d * 0.8, 15), x=w / 2 - 10, z=h)  # DEFECT: min_wall
    s3d.join(b, fin)
    s3d.material(b, "plastic")
    return b


ACCEPT = {
    "stepped_shaft": ("turning", {"turning"}),
    "bushing": ("turning", {"turning"}),
    "vgroove_pulley": ("turning", {"turning"}),
    "wood_handle": ("turning", {"turning"}),
    "gasket_plate": ("laser_cutting", {"laser_cutting"}),
    "birch_sign": ("laser_cutting", {"laser_cutting"}),
    "alu_mount_plate": ("laser_cutting", {"laser_cutting"}),
    "l_bracket": ("sheet_metal", {"sheet_metal"}),
    "u_channel": ("sheet_metal", {"sheet_metal"}),
    "sheet_cover": ("sheet_metal", {"sheet_metal"}),
    "pocketed_block": ("cnc_milling", {"cnc_milling"}),
    "pillow_block": ("cnc_milling", {"cnc_milling", "sand_casting"}),
    "manifold_block": ("cnc_milling", {"cnc_milling"}),
    "stepped_cover": ("cnc_milling", {"cnc_milling"}),
    "molded_enclosure": ("injection_molding", {"injection_molding"}),
    "molded_cup": ("injection_molding", {"injection_molding"}),
    "molded_lid": ("injection_molding", {"injection_molding"}),
    "diecast_housing": ("die_casting", {"die_casting"}),
    "sand_cast_body": ("sand_casting", {"sand_casting"}),
    "channel_bracket": ("fdm", {"fdm", "sla"}),
    "cooled_insert": ("lpbf", {"lpbf"}),
    "lattice_knot": ("fdm", {"fdm", "sla"}),
}
DEFECTS = {
    "molded_enclosure_nodraft_defect": ("injection_molding", "draft", "taper"),
    "molded_enclosure_window_defect": ("injection_molding", "undercut", "win"),
    "molded_enclosure_thin_defect": ("injection_molding", "min_wall", "wall"),
    "molded_lid_boss_defect": ("injection_molding", "max_wall", "boss_d"),
    "diecast_housing_thick_defect": ("die_casting", "max_wall", "wall"),
    "sand_cast_thin_defect": ("sand_casting", "min_wall", "wall"),
    "pocketed_block_tslot_defect": ("cnc_milling", "tool_access", None),
    "printed_bracket_thin_defect": ("fdm", "min_wall", "rib"),
}
