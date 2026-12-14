import math

import sand3d as s3d


def mounting_flange_alone():
    b0 = mounting_flange_body()
    return s3d.assembly("mounting_flange_alone", b0)


def mounting_flange_body():
    return s3d.group(
        "mounting_flange_body",
        s3d.transform(mounting_flange("mounting_flange"), x=0, y=0, z=40.2, rx=0, ry=0, rz=0),
    )


def mounting_flange(name, w=101.6, d=101.6, h=80.39):
    plate_t = h - 76.2
    boss_d = 59.18
    bore_d = 50.8
    hole_d = 9.53
    overlap = 0.2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d), plate_t, both=True), z=38.1)
    boss = s3d.at(
        s3d.extrude("boss", s3d.circle(boss_d), 76.2 + overlap, both=True), z=-2.1 + overlap / 2
    )
    flange = s3d.join(plate, boss)
    s3d.hole(flange, bore_d, depth=76.2, on=flange.face("bottom"))
    s3d.hole(flange, hole_d, depth=plate_t, on=(-38.1, 38.1))
    return flange
