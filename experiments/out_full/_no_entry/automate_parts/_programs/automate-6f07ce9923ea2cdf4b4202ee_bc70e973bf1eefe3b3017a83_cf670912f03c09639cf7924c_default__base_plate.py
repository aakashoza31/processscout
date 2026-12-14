import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=3.15, rx=0, ry=0, rz=0),
    )


def base_plate(name, w=125, d=125, t=6.3):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d), t), z=-t / 2)
    recess = s3d.at(s3d.extrude("recess", s3d.rect(w - 25, d - 25, r=8), t / 2), z=t / 2 - 3)
    s3d.cut(plate, recess)
    boss = s3d.at(s3d.cylinder("boss", 30, t / 2), z=t / 2 - 3)
    s3d.join(plate, boss)
    s3d.hole(plate, 4.5, csk=(9.5, 90))
    return plate
