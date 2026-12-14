import math

import sand3d as s3d


def support_plate_alone():
    b0 = support_plate_body()
    return s3d.assembly("support_plate_alone", b0)


def support_plate_body():
    return s3d.group(
        "support_plate_body",
        s3d.transform(support_plate("support_plate"), x=0, y=0, z=175, rx=0, ry=0, rz=0),
    )


def support_plate(name, width=100, thickness=8, height=350, hole_d=20, cap_d=100):
    radius = cap_d / 2
    straight = height - radius
    plate = s3d.extrude(name, s3d.rect(width, straight), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    plate = s3d.at(plate, z=-radius / 2)
    crown = s3d.extrude("crown", s3d.circle(cap_d), thickness, both=True)
    crown = s3d.at(crown, rx=90)
    crown = s3d.at(crown, z=height / 2 - radius)
    s3d.join(plate, crown)
    s3d.hole(plate, hole_d, on=plate.face("+Y").move(y=height / 2 - radius))
    return plate
