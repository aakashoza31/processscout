import math
import sand3d as s3d


def drill_press():
    fixed_mount = fixed_mount_body()
    pivoting_bracket = bracket(fixed_mount, "pivoting_bracket", x=0.23, y=0.21, z=61.78, rx=180, rz=-45)
    screw_shaft = shaft(fixed_mount, "screw_shaft", x=-9.7, y=-9.72, z=100.03)
    sliding_collar = collar(screw_shaft, "sliding_collar")
    return s3d.assembly("drill_press", fixed_mount, pivoting_bracket, screw_shaft, sliding_collar)


def fixed_mount_body():
    piece = flanged_hub("flanged_hub")
    piece = s3d.transform(piece, x=-9.7, y=-9.72, z=70.78, rx=90, rz=-90)
    return s3d.group("fixed_mount", piece)


def bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.move(y=14.04)
    body = s3d.at(pivoting_bracket_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-14, 0))
    s3d.joint(f"{name}_spin", body, frame_2, kind="continuous")
    return body


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(screw_shaft_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-20, 20))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def collar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_collar_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 185))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def pivoting_bracket_body(name):
    piece = support_bracket(f"{name}_piece")
    piece = s3d.transform(piece, y=-13.76, z=20, rx=-90)
    return s3d.group(name, piece)


def screw_shaft_body(name):
    piece = lead_screw(f"{name}_piece")
    piece = s3d.transform(piece, rx=90)
    return s3d.group(name, piece)


def sliding_collar_body(name):
    piece = guide_bushing(f"{name}_piece")
    piece = s3d.transform(piece, z=-92.5, rz=-8.46)
    return s3d.group(name, piece)


def flanged_hub(name, d=42, depth=30, boss_d=21, bore_d=12):
    flange = s3d.extrude(name, s3d.circle(d), 6, both=True)
    flange = s3d.at(flange, rx=90, y=-12)
    boss = s3d.extrude("boss", s3d.circle(boss_d), 24, both=True)
    boss = s3d.at(boss, rx=90, y=3)
    body = s3d.join(flange, boss)
    axial = s3d.extrude("boretool", s3d.circle(bore_d), depth, both=True)
    axial = s3d.at(axial, rx=90)
    body = s3d.cut(body, axial)
    s3d.hole(body, 8, on=s3d.Frame((0, -12.8, 16), normal=(0, 1, 0)), depth=4.4)
    s3d.hole(body, 8, on=s3d.Frame((16, -12.8, 0), normal=(0, 1, 0)), depth=4.4)
    s3d.hole(body, 8, on=s3d.Frame((0, -12.8, -16), normal=(0, 1, 0)), depth=4.4)
    s3d.hole(body, 8, on=s3d.Frame((-16, -12.8, 0), normal=(0, 1, 0)), depth=4.4)
    s3d.hole(body, 4.5, on=s3d.Frame((-16, -9.8, 0), normal=(0, 1, 0)), depth=1.6)
    s3d.hole(body, 4.5, on=s3d.Frame((16, -9.8, 0), normal=(0, 1, 0)), depth=1.6)
    s3d.hole(body, 4, on=s3d.Frame((0, -9.8, -16), normal=(0, 1, 0)), depth=1.6)
    s3d.hole(body, 4.5, on=s3d.Frame((0, -9.8, 16), normal=(0, 1, 0)), depth=1.6)
    return body


def guide_bushing(name):
    ob = s3d.extrude(name, s3d.circle(25.0), 15.0, both=True)
    s3d.hole(ob, 12.0)
    return s3d.at(ob)


def support_bracket(
    name,
    width=60,
    depth=60,
    height=90,
    plate=10,
    foot=7,
    web=6,
    edge_radius=2.5,
    bore=22,
    fixing=4.5,
    bolt=5.5,
    pitch=41.5,
    row_pitch=35,
    bolt_circle=16,
):
    bottom = -height / 2
    crown = height / 2 - width / 2
    back = depth / 2
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, crown),
            s3d.arc(center=(0, crown), r=width / 2, start=0, end=180),
            (-width / 2, bottom),
        ]
    )
    upright = s3d.at(s3d.extrude(name, profile, plate), rx=90, y=back)
    base = s3d.at(s3d.box("foot", width, depth, foot), z=bottom)
    base = round_edges(base, edge_radius)
    upright = round_edges(upright, edge_radius)
    gusset = make_web(web, bottom + foot, -depth / 6, back - plate, crown - width / 2)
    part = s3d.join(upright, base, gusset)
    part = drill_upright(part, bore, fixing, bolt_circle, back, crown, plate)
    part = s3d.hole(
        part, bolt, on=s3d.grid(2, 2, pitch, row_pitch, on=s3d.Frame((0, -plate / 2, bottom + foot))), depth=foot
    )
    return part


def round_edges(ob, r):
    return s3d.fillet(ob, r)


def make_web(thickness, z, front, back, top):
    profile = s3d.poly([(front, z), (back, z), (back, top)])
    return s3d.at(s3d.extrude("gusset", profile, thickness, both=True), rx=90, rz=90)


def drill_upright(ob, bore, fixing, radius, y, z, thickness):
    frame = s3d.Frame((0, y, z), (0, 1, 0), up=(0, 0, 1))
    ob = s3d.hole(ob, bore, on=frame, depth=thickness)
    return s3d.hole(ob, fixing, on=s3d.ring(4, radius, start=45, on=frame), depth=thickness)


def lead_screw(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.0), 200.0, both=True), rx=90)
