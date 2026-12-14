import math

import sand3d as s3d


def fixed_jaw_alone():
    b0 = fixed_jaw_body()
    return s3d.assembly("fixed_jaw_alone", b0)


def fixed_jaw_body():
    return s3d.group(
        "fixed_jaw_body",
        s3d.transform(fixed_jaw("fixed_jaw"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def fixed_jaw(
    name,
    length=75,
    width=12,
    height=12,
    ramp_length=30,
    tip_height=2.5,
    through_d=6,
    small_d=3,
    bottom_d=5,
    small_depth=5,
    bottom_depth=4,
    bore_x=-0.5,
    bore_y=0.09,
    small_x=-8.5,
    bottom_x=-29.5,
):
    profile = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, -height / 2 + tip_height),
            (length / 2 - ramp_length, height / 2),
            (-length / 2, height / 2),
        ]
    )
    jaw = s3d.at(s3d.extrude(name, profile, width, both=True), rx=90)
    jaw = jaw_bores(
        jaw,
        height,
        through_d,
        small_d,
        bottom_d,
        small_depth,
        bottom_depth,
        bore_x,
        bore_y,
        small_x,
        bottom_x,
    )
    return jaw


def jaw_bores(
    jaw,
    height,
    through_d,
    small_d,
    bottom_d,
    small_depth,
    bottom_depth,
    bore_x,
    bore_y,
    small_x,
    bottom_x,
):
    s3d.hole(jaw, through_d, on=s3d.Frame((bore_x, bore_y, height / 2)), depth=height)
    s3d.hole(jaw, small_d, on=s3d.Frame((small_x, 0, height / 2)), depth=small_depth)
    s3d.hole(
        jaw,
        bottom_d,
        on=s3d.Frame((bottom_x, 0, -height / 2), normal=(0, 0, -1)),
        depth=bottom_depth,
    )
    return jaw
