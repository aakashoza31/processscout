"""Held-out validation parts, written after ProcessScout's rules were frozen.

Nothing in proscout/ was changed after these were first run (see validation/README.md).
Same conventions as suite.py: ACCEPT gives the intended process and the processes also
accepted; DEFECTS mark one seeded defect per part on its `# DEFECT:` line.
"""
import sand3d as s3d


def threaded_stud(d=12, length=60, pitch=1.75):
    """Steel threaded stud, M12: turned (thread cut or rolled on the lathe)."""
    s = s3d.thread("stud", d, length, pitch)
    s3d.material(s, "steel")
    return s


def nozzle(d_in=8, d_out=30, l=60):
    """Aluminium nozzle, converging bore, turned outside and bored inside."""
    prof = [(d_in / 2, 0), (d_out / 2, 0), (d_out / 2, l * 0.4), (d_out / 2 - 6, l), (d_in / 2 - 1, l),
            (d_in / 2 + 4, l * 0.4)]
    n = s3d.revolve("nozzle", prof)
    s3d.material(n, "aluminium")
    return n


def flat_washer(d=40, d_in=17, t=2):
    """Steel flat washer, 2 mm: laser cut (or stamped)."""
    w = s3d.tube("washer", d, d_in, t)
    s3d.material(w, "steel")
    return w


def nameplate(w=160, d=50, t=4):
    """Plastic nameplate, 4 mm, with lettering cut through: laser cut."""
    p = s3d.extrude("nameplate", s3d.rect(w, d, r=5), t)
    s3d.pocket(p, s3d.text("CMU", 30))
    s3d.hole(p, 4, on=s3d.grid(2, 1, w - 14, 0))
    s3d.material(p, "plastic")
    return p


def z_bracket(t=2.5, w=50, a=40, b=30, c=40, r=4):
    """Steel Z-bracket, 2.5 mm, two opposite bends: sheet metal."""
    path = [(0, a), (0, r), s3d.arc((r, r), r, 180, 270), (b - r, 0), s3d.arc((b - r, -r), r, 90, 0),
            (b, -c)]
    z = s3d.extrude("zbracket", s3d.stroke(path, t), w)
    s3d.material(z, "steel")
    return z


def folded_tray(w=250, d=180, h=35, t=1.5):
    """Aluminium tray, 1.5 mm, folded up on four sides: sheet metal."""
    tr = s3d.box("tray", w, d, h)
    s3d.shell(tr, t, open="top")
    s3d.material(tr, "aluminium")
    return tr


def clevis(w=40, d=30, h=50, gap=14, pin=10):
    """Steel clevis: a slot milled into a block and a cross-drilled pin hole: CNC milled."""
    c = s3d.box("clevis", w, d, h)
    s3d.pocket(c, s3d.rect(gap, d + 2), 30, on=c.face("top"))
    s3d.hole(c, pin, on=c.face("+X").move(y=h - 15))
    s3d.hole(c, 8, on=c.face("bottom"), depth=20)
    s3d.material(c, "steel")
    return c


def motor_plate(w=120, d=90, t=10):
    """Aluminium motor plate, 10 mm, with a blind relief pocket and counterbores: CNC milled."""
    p = s3d.extrude("motorplate", s3d.rect(w, d, r=6), t)
    s3d.pocket(p, s3d.rect(60, 40, r=5), 4, on=p.face("top").move(x=-15))
    s3d.hole(p, 22, on=s3d.Frame((35, 0, t)))
    s3d.hole(p, 5.5, on=s3d.grid(2, 2, w - 16, d - 16), cbore=(10, 5.5))
    s3d.material(p, "aluminium")
    return p


def bottle_cap(d=32, h=16, wall=1.4, draft=1.5):
    """Plastic bottle cap, thin drafted skirt open at the bottom: injection molded."""
    c = s3d.extrude("cap", s3d.circle(d), h, taper=draft)
    s3d.shell(c, wall, open="bottom")
    s3d.material(c, "plastic")
    return c


def ribbed_housing(w=90, d=60, h=25, wall=2.0, draft=1.5, rib=1.2):
    """Plastic housing, drafted walls open at the bottom, two drafted stiffening ribs: injection molded."""
    hs = s3d.extrude("housing", s3d.rect(w, d, r=5), h, taper=draft)
    s3d.shell(hs, wall, open="bottom")
    for x in (-20, 20):
        r = s3d.at(s3d.extrude("rib", s3d.rect(rib + 0.8, d - 6), h - wall, taper=2), x=x)
        s3d.join(hs, r)
    s3d.material(hs, "plastic")
    return hs


def heat_sink(w=80, d=60, base=6, fin_h=30, fin_t=2.5, n=7, draft=1.0):
    """Aluminium heat sink, base with drafted fins: die cast."""
    hs = s3d.extrude("heatsink", s3d.rect(w, d), base)
    pitch = (w - fin_t) / (n - 1)
    for i in range(n):
        f = s3d.at(s3d.extrude("fin", s3d.rect(fin_t, d), fin_h, taper=draft), x=-w / 2 + fin_t / 2 + i * pitch,
                   z=base)
        s3d.join(hs, f)
    s3d.material(hs, "aluminium")
    return hs


def flywheel(d=520, hub_d=120, bore=50, rim_w=80, web_t=20, h=80):
    """Cast-iron flywheel, 520 mm: rim, web and hub drafted: sand cast."""
    r, rh = d / 2, hub_d / 2
    prof = [(bore / 2, 0), (rh, 0), (rh - 2, h / 2 - web_t / 2), (r - 22, h / 2 - web_t / 2),
            (r - 20, 0), (r, 0), (r - 3, h), (r - 20, h), (r - 22, h / 2 + web_t / 2),
            (rh - 2, h / 2 + web_t / 2), (rh, h), (bore / 2, h)]
    f = s3d.revolve("flywheel", prof)
    s3d.material(f, "steel")
    return f


def helical_nozzle(d=30, h=40, ch=3):
    """Steel nozzle with an internal helical cooling channel: LPBF."""
    b = s3d.cylinder("hnozzle", d, h)
    s3d.hole(b, 8)
    coil = s3d.sweep("coil", s3d.circle(ch), s3d.helix(d - 12, 8, h - 10))
    s3d.cut(b, s3d.at(coil, z=5))
    s3d.material(b, "steel")
    return b


def sealed_float(d=60, wall=2):
    """Plastic float, a sealed hollow sphere: printed (FDM); SLA would trap resin."""
    f = s3d.sphere("float", d)
    s3d.shell(f, wall)
    s3d.material(f, "plastic")
    return f


# ------------------------------------------------------------------ seeded defects

def bottle_cap_nodraft_defect(d=32, h=16, wall=1.4):
    """bottle_cap without draft."""
    c = s3d.extrude("cap", s3d.circle(d), h)  # DEFECT: draft
    s3d.shell(c, wall, open="bottom")
    s3d.material(c, "plastic")
    return c


def ribbed_housing_thick_rib_defect(w=90, d=60, h=25, wall=2.0, draft=1.5, rib=8.0):
    """ribbed_housing with 8 mm ribs on 2 mm walls: sinks."""
    hs = s3d.extrude("housing", s3d.rect(w, d, r=5), h, taper=draft)
    s3d.shell(hs, wall, open="bottom")
    for x in (-20, 20):
        r = s3d.at(s3d.extrude("rib", s3d.rect(rib + 0.8, d - 6), h - wall, taper=2), x=x)  # DEFECT: max_wall
        s3d.join(hs, r)
    s3d.material(hs, "plastic")
    return hs


def heat_sink_thin_fin_defect(w=80, d=60, base=6, fin_h=30, fin_t=0.6, n=7, draft=1.0):
    """heat_sink with 0.6 mm fins: below die casting's minimum wall."""
    hs = s3d.extrude("heatsink", s3d.rect(w, d), base)
    pitch = (w - 2.5) / (n - 1)
    for i in range(n):
        f = s3d.at(s3d.extrude("fin", s3d.rect(fin_t, d), fin_h, taper=draft),  # DEFECT: min_wall
                   x=-w / 2 + 1.25 + i * pitch, z=base)
        s3d.join(hs, f)
    s3d.material(hs, "aluminium")
    return hs


def clevis_hidden_groove_defect(w=40, d=30, h=50, gap=14, pin=10):
    """clevis with a circlip groove inside the pin bore: no straight tool reaches it."""
    c = s3d.box("clevis", w, d, h)
    s3d.pocket(c, s3d.rect(gap, d + 2), 30, on=c.face("top"))
    s3d.hole(c, pin, on=c.face("+X").move(y=h - 15))
    groove = s3d.at(s3d.cylinder("groove", pin + 3, 1.5), ry=90, x=w / 2 - 6, z=h - 15)
    s3d.cut(c, groove)  # DEFECT: tool_access
    s3d.material(c, "steel")
    return c


def flywheel_thin_web_defect(d=520, hub_d=120, bore=50, rim_w=80, web_t=2.0, h=80):
    """flywheel with a 2 mm web: below sand casting's minimum wall."""
    r, rh = d / 2, hub_d / 2
    prof = [(bore / 2, 0), (rh, 0), (rh - 2, h / 2 - web_t / 2), (r - 22, h / 2 - web_t / 2),
            (r - 20, 0), (r, 0), (r - 3, h), (r - 20, h), (r - 22, h / 2 + web_t / 2),
            (rh - 2, h / 2 + web_t / 2), (rh, h), (bore / 2, h)]
    f = s3d.revolve("flywheel", prof)  # DEFECT: min_wall
    s3d.material(f, "steel")
    return f


ACCEPT = {
    "threaded_stud": ("turning", {"turning"}),
    "nozzle": ("turning", {"turning"}),
    "flat_washer": ("laser_cutting", {"laser_cutting", "turning", "sheet_metal"}),
    "nameplate": ("laser_cutting", {"laser_cutting"}),
    "z_bracket": ("sheet_metal", {"sheet_metal"}),
    "folded_tray": ("sheet_metal", {"sheet_metal"}),
    "clevis": ("cnc_milling", {"cnc_milling"}),
    "motor_plate": ("cnc_milling", {"cnc_milling"}),
    "bottle_cap": ("injection_molding", {"injection_molding"}),
    "ribbed_housing": ("injection_molding", {"injection_molding"}),
    "heat_sink": ("die_casting", {"die_casting", "cnc_milling"}),
    "flywheel": ("sand_casting", {"sand_casting"}),
    "helical_nozzle": ("lpbf", {"lpbf"}),
    "sealed_float": ("fdm", {"fdm"}),
}
DEFECTS = {
    "bottle_cap_nodraft_defect": ("injection_molding", "draft", "taper"),
    "ribbed_housing_thick_rib_defect": ("injection_molding", "max_wall", "rib"),
    "heat_sink_thin_fin_defect": ("die_casting", "min_wall", "fin_t"),
    "clevis_hidden_groove_defect": ("cnc_milling", "tool_access", "pin"),
    "flywheel_thin_web_defect": ("sand_casting", "min_wall", "web_t"),
}
