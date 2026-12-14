import math

import sand3d as s3d


def lead_screw_alone():
    b0 = lead_screw_body()
    return s3d.assembly("lead_screw_alone", b0)


def lead_screw_body():
    return s3d.group(
        "lead_screw_body",
        s3d.transform(lead_screw("lead_screw"), x=0, y=0, z=14.34, rx=0, ry=0, rz=0),
    )


def lead_screw(
    name, length=84.5, base_d=14, flange_d=17.8, shaft_d=11, nose_d=7.45, tip_d=5.85, pitch=12.38
):
    bottom = -44.75
    shoulder = bottom + base_d
    flange_end = shoulder + 2
    cone_start = -27.45
    cone_end = -16.35
    # Radius/axial stations of the turned blank, from the foot to the nose.
    profile = [
        (0, bottom),
        (base_d / 2, bottom),
        (base_d / 2, shoulder),
        (flange_d / 2, shoulder),
        (flange_d / 2, flange_end),
        (7.3, flange_end),
        (7.3, cone_start),
        (shaft_d / 2, cone_end),
        (shaft_d / 2, 3.88),
        (4.925, 3.88),
        (4.455, 6.68),
        (4.5, 6.7),
        (4.5, 14.7),
        (4.4, 15.2),
        (nose_d / 2, 21.77),
        (nose_d / 2, 30.45),
        (3, 30.45),
        (3, 34.25),
        (tip_d / 2, 34.25),
        (tip_d / 2, bottom + length),
        (0, bottom + length),
    ]
    return s3d.at(s3d.revolve(name, profile), rx=-90)
