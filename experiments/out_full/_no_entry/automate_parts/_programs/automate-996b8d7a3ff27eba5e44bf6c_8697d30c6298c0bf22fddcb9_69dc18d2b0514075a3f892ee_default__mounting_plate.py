import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=63.83, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, x=30, y=184.04, z=127.66, t=2.5):
    outer = s3d.at(s3d.box(name, x, y, z), z=-z / 2)
    cavity = s3d.at(s3d.box("cavity", x - t, y - 2 * t, z - 2 * t), x=t / 2, z=t - z / 2)
    s3d.cut(outer, cavity)
    return outer
