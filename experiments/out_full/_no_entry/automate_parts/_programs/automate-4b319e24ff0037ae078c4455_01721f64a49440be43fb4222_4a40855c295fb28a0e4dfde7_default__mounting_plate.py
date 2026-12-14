import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=250, d=250, t=20, boss_d=100, boss_h=25, hole_d=10):
    cx = -1.17
    plate = s3d.extrude(name, s3d.rect(w, d, r=10), t, both=True)
    plate = s3d.at(plate, x=cx, y=cx, z=-12.5)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), x=cx, y=cx, z=-2.5)
    s3d.join(plate, boss)
    corners = s3d.grid(2, 2, w - 25, d - 25).move(x=cx, y=cx)
    s3d.hole(plate, hole_d, on=corners, cbore=(21, 3))
    return plate
