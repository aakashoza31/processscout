import math

import sand3d as s3d


def twin_boss_bracket_alone():
    b0 = twin_boss_bracket_body()
    return s3d.assembly("twin_boss_bracket_alone", b0)


def twin_boss_bracket_body():
    return s3d.group(
        "twin_boss_bracket_body",
        s3d.transform(twin_boss_bracket("twin_boss_bracket"), x=0, y=0, z=9.36, rx=0, ry=0, rz=0),
    )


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
