import math

import sand3d as s3d


def outer_sleeve_alone():
    b0 = outer_sleeve_body()
    return s3d.assembly("outer_sleeve_alone", b0)


def outer_sleeve_body():
    return s3d.group(
        "outer_sleeve_body",
        s3d.transform(outer_sleeve("outer_sleeve"), x=0, y=0, z=1016, rx=0, ry=0, rz=0),
    )


def outer_sleeve(name, outer_d=82.55, inner_d=76.2, length=2032):
    tube = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(tube, inner_d, depth=length)
    return tube
