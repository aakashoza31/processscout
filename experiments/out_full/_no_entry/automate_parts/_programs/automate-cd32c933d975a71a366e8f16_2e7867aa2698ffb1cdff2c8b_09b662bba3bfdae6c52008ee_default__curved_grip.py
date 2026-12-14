import math

import sand3d as s3d


def curved_grip_alone():
    b0 = curved_grip_body()
    return s3d.assembly("curved_grip_alone", b0)


def curved_grip_body():
    return s3d.group(
        "curved_grip_body",
        s3d.transform(curved_grip("curved_grip"), x=0, y=0, z=61.86, rx=0, ry=0, rz=0),
    )


def curved_grip(name, major_d=76.2, wire_d=38.1, end_angle=63.65):
    radius = major_d / 2
    outer_radius = radius + wire_d / 2
    grip = s3d.wire(name, s3d.arc(r=radius, start=end_angle, end=360 - end_angle), wire_d)
    centre_shift = outer_radius * (1 - math.cos(math.radians(end_angle))) / 2
    return s3d.at(grip, rx=90, x=centre_shift)
