import math

import sand3d as s3d


def plier_arm_alone():
    b0 = plier_arm_body()
    return s3d.assembly("plier_arm_alone", b0)


def plier_arm_body():
    return s3d.group(
        "plier_arm_body",
        s3d.transform(plier_arm("plier_arm"), x=0, y=0, z=8.06, rx=0, ry=0, rz=0),
    )


def plier_arm(name, length=143.51, width=33.4, thickness=8, pivot_d=22.89, bore_d=9):
    cx, cy = -15.15, -8.79
    # Measured straight jaw outline, ending at the pivot's circular shoulder.
    outline = [(-71.6, -8.79), (-26.6, -8.79), (-26.6, -16.54), (-39.6, -16.54), (-71.6, -11.04)]
    jaw = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    pivot = s3d.at(
        s3d.extrude("pivot", s3d.circle(pivot_d), thickness / 2), x=cx, y=cy, z=-thickness / 2
    )
    # Clip the round pivot at the two parallel sides of the head.
    clip = s3d.at(
        s3d.extrude("clip", s3d.rect(pivot_d, width / 2 - 1.2), thickness, both=True), x=cx, y=cy
    )
    pivot = s3d.intersect(pivot, clip)
    s3d.hole(pivot, bore_d, on=(cx, cy))
    neck = s3d.at(s3d.extrude("neck", s3d.rect(7, 8), thickness, both=True), x=-1.5, y=-4.8)
    grip = make_grip(thickness)
    jaw = s3d.join(jaw, pivot, neck, grip)
    return jaw


def make_grip(thickness):
    grip = s3d.loft(
        "grip",
        s3d.station(-2, thickness, 7, y=-5),
        s3d.station(12, thickness, 7, y=1.3),
        s3d.station(30, thickness, 7, y=9),
        s3d.station(48, thickness, 7, y=13.8),
        s3d.station(62, thickness, 7, y=14.7),
        s3d.station(68.6, thickness - 2, 5, y=13.8),
    )
    return s3d.at(grip, ry=90)
