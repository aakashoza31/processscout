import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=10.51, rx=0, ry=0, rz=0),
    )


def base_plate(name, d=115.53, t=4, boss_d=20, boss_h=16.98):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    plate = s3d.at(plate, z=-8.51)
    plate = s3d.chamfer(plate, 1.8, edges="top bottom")
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=-6.51)
    s3d.join(plate, boss)
    slot = s3d.at(s3d.box("slot", boss_d, 10, boss_h / 2), z=10.47 - boss_h / 4)
    s3d.cut(plate, slot)
    return plate
