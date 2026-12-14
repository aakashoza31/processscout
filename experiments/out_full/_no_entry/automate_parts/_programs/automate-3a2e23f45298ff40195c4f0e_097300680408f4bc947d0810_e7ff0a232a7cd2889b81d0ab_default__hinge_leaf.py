import math

import sand3d as s3d


def hinge_leaf_alone():
    b0 = hinge_leaf_body()
    return s3d.assembly("hinge_leaf_alone", b0)


def hinge_leaf_body():
    return s3d.group(
        "hinge_leaf_body",
        s3d.transform(hinge_leaf("hinge_leaf"), x=0, y=0, z=3.11, rx=0, ry=0, rz=0),
    )


def hinge_leaf(name, length=442.16, width=22.16, thickness=6.22, pitch=25.33):
    plate_width = width - thickness
    plate = s3d.extrude(name, s3d.rect(length, plate_width), 1.52, both=True)
    plate = s3d.at(plate, y=-11.08 + plate_width / 2, z=-2.35)
    s3d.hole(plate, 3.17, on=s3d.grid(9, 1, 2 * pitch).move(y=-1.58, z=-2.35))
    tube = s3d.extrude(name + "_knuckle", s3d.circle(thickness), pitch * 310 / 360, both=True)
    s3d.hole(tube, 3.17)
    tube = s3d.at(tube, rx=90, y=7.97)
    barrels = s3d.at(tube, on=s3d.grid(18, 1, pitch))
    s3d.join(plate, barrels)
    return plate
