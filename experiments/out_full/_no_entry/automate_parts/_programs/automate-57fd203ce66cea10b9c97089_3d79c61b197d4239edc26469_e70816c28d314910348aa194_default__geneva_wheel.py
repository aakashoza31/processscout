import math

import sand3d as s3d


def geneva_wheel_alone():
    b0 = geneva_wheel_body()
    return s3d.assembly("geneva_wheel_alone", b0)


def geneva_wheel_body():
    return s3d.group(
        "geneva_wheel_body",
        s3d.transform(geneva_wheel("geneva_wheel"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def geneva_wheel(
    name,
    outer_d=177.8,
    thickness=3.175,
    slot_d=20.32,
    center_d=19.81,
    scallop_d=71.12,
    scallop_radius=101.6,
    root_radius=29.85,
):
    wheel = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    scallops(wheel, scallop_d, scallop_radius)
    radial_slots(wheel, slot_d, root_radius, outer_d)
    s3d.hole(wheel, center_d)
    return wheel


def scallops(wheel, diameter, radius):
    s3d.hole(wheel, diameter, on=s3d.ring(6, radius))


def radial_slots(wheel, diameter, root, reach):
    length = reach
    profile = s3d.slot(length, diameter)
    cutter = s3d.extrude("slot", profile, diameter, both=True)
    cutter = s3d.at(cutter, on=s3d.ring(6, root + (length - diameter) / 2, start=30))
    s3d.cut(wheel, cutter)
