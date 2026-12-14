import math

import sand3d as s3d


def hinge_leaf_alone():
    b0 = hinge_leaf_body()
    return s3d.assembly("hinge_leaf_alone", b0)


def hinge_leaf_body():
    return s3d.group(
        "hinge_leaf_body",
        s3d.transform(hinge_leaf("hinge_leaf"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def hinge_leaf(name, width=111.13, depth=63.5, thickness=6.35, shaft_d=19.05):
    radius = shaft_d / 2
    barrel_x = -width / 2 + radius
    overlap = radius / 3
    plate_w = width - 2 * radius + overlap
    plate_x = radius - overlap / 2
    plate = s3d.extrude(name, s3d.rect(plate_w, depth), thickness, both=True)
    plate = s3d.at(plate, x=plate_x, z=-thickness)
    barrel = s3d.extrude("barrel", s3d.circle(shaft_d), depth, both=True)
    barrel = s3d.at(barrel, x=barrel_x, rx=90)
    s3d.join(plate, barrel)
    return plate
