import math
import sand3d as s3d


def folding_support():
    fixed_support = fixed_support_body()
    pivot_bracket = pivot_mount(
        fixed_support, "pivot_bracket", x=27.25, y=-27.18, z=142.53, rx=-154.79, ry=-24.93, rz=85.55
    )
    swinging_support = support(
        pivot_bracket, "swinging_support", x=29.76, y=0.56, z=5.29, rx=-23.32, ry=-19.42, rz=4.05
    )
    return s3d.assembly("folding_support", fixed_support, pivot_bracket, swinging_support)


def pivot_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_bracket = s3d.at(pivot_bracket_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", pivot_bracket, frame, kind="prismatic", range=(0, 132.2))
    s3d.joint(f"{name}_spin", pivot_bracket, frame, kind="continuous")
    return pivot_bracket


def support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_support = s3d.at(swinging_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", swinging_support, frame, kind="prismatic", range=(-16.4, 0))
    s3d.joint(f"{name}_spin", swinging_support, frame, kind="continuous")
    return swinging_support


def fixed_support_body():
    support_tube_1 = support_tube("support_tube_1")
    support_tube_1 = s3d.transform(support_tube_1, x=-2.43, y=3.87, z=80.89, rx=24.41, ry=25.71, rz=0)
    return s3d.group("fixed_support", support_tube_1)


def pivot_bracket_body(name):
    pivot_bracket_piece = twin_boss_bracket(f"{name}_piece")
    pivot_bracket_piece = s3d.transform(pivot_bracket_piece, x=14.95, y=-0.1, z=0.74, rx=-11.14, ry=-10.1, rz=0)
    return s3d.group(name, pivot_bracket_piece)


def swinging_support_body(name):
    swinging_support_piece = support_tube(f"{name}_piece")
    swinging_support_piece = s3d.transform(swinging_support_piece, x=0, y=0, z=74.98, rx=0, ry=0, rz=0)
    return s3d.group(name, swinging_support_piece)


def support_tube(name):
    ob = s3d.extrude(name, s3d.circle(22.0), 150.0, both=True)
    s3d.hole(ob, 20.0)
    return s3d.at(ob)


def twin_boss_bracket(
    name,
    w=60,
    d=30,
    h=18.71,
    boss_d=23,
    bore_d=16.7,
    plate_t=4,
    corner_r=10,
    collar_d=19.7,
    collar_h=5,
    lean=10,
):
    bottom = -7.38
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner_r), plate_t), z=bottom)
    s3d.chamfer(plate, 2, angle=40, edges="top")
    a = math.radians(lean)
    boss = boss_feature(name + "_boss", boss_d, collar_d, bore_d, collar_h, 6.5 + plate_t)
    boss = s3d.at(
        boss,
        x=-15.95 - plate_t * math.sin(a) * math.cos(a),
        y=0.89 + plate_t * math.sin(a),
        z=-4.24 - plate_t * math.cos(a) ** 2,
        rx=lean,
        ry=lean,
    )
    twin = s3d.transform(s3d.copy(boss), mirror="x")
    twin = s3d.transform(twin, mirror="y")
    plate = s3d.join(plate, boss, twin)
    return s3d.split(plate, s3d.Frame((0, 0, bottom)), keep="above")


def boss_feature(name, diameter, collar_d, bore_d, collar_h, seat):
    shoulder = s3d.cylinder(name, diameter, seat)
    collar = s3d.at(s3d.cylinder(name + "_collar", collar_d, collar_h), z=seat)
    s3d.hole(collar, bore_d, depth=collar_h)
    return s3d.join(shoulder, collar)
