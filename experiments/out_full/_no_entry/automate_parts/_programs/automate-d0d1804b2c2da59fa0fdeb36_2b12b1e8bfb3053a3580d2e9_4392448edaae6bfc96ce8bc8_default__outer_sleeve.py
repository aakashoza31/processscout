import math

import sand3d as s3d


def outer_sleeve_alone():
    b0 = outer_sleeve_body()
    return s3d.assembly("outer_sleeve_alone", b0)


def outer_sleeve_body():
    return s3d.group(
        "outer_sleeve_body",
        s3d.transform(outer_sleeve("outer_sleeve"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def outer_sleeve(name, outer_d=16, inner_d=13.5, height=5, bevel=0.2):
    body = s3d.extrude(name, s3d.circle(outer_d), height, both=True)
    s3d.hole(body, inner_d)
    s3d.chamfer(body, bevel, edges="top bottom")
    return body
