import math

import sand3d as s3d


def outer_tube_alone():
    b0 = outer_tube_body()
    return s3d.assembly("outer_tube_alone", b0)


def outer_tube_body():
    return s3d.group(
        "outer_tube_body",
        s3d.transform(outer_tube("outer_tube"), x=0, y=0, z=23.82, rx=0, ry=0, rz=0),
    )


def outer_tube(name, length=254, diameter=47.62, bore_d=44.45, port_d=19.05, boss_d=25.4):
    tube = s3d.extrude(
        name, s3d.circle(diameter), length, both=True, on=s3d.Frame(normal=(1, 0, 0))
    )
    s3d.hole(tube, bore_d, on=s3d.Frame(normal=(1, 0, 0)))
    boss = s3d.extrude("port_boss", s3d.circle(boss_d), 4.76, both=True)
    boss = s3d.at(boss, x=76.2, z=-19.84)
    s3d.join(tube, boss)
    s3d.hole(tube, port_d, depth=6.35, on=s3d.Frame((76.2, 0, -23.81), normal=(0, 0, 1)))
    return tube
