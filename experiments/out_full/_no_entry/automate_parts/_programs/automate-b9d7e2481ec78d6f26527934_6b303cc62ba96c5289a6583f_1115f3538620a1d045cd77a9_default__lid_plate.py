import math

import sand3d as s3d


def lid_plate_alone():
    b0 = lid_plate_body()
    return s3d.assembly("lid_plate_alone", b0)


def lid_plate_body():
    return s3d.group(
        "lid_plate_body",
        s3d.transform(lid_plate("lid_plate"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def lid_plate(name, w=100, d=50, h=12, inset=6):
    step = inset
    upper = s3d.at(s3d.extrude("upper", s3d.rect(w, d), step), z=h - step)
    lower = s3d.extrude("lower", s3d.rect(w - 2 * step, d - 2 * step), step)
    s3d.join(upper, lower)
    return s3d.transform(upper, z=-step)
