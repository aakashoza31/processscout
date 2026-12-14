import math

import sand3d as s3d


def split_cylindrical_collar_alone():
    b0 = split_cylindrical_collar_body()
    return s3d.assembly("split_cylindrical_collar_alone", b0)


def split_cylindrical_collar_body():
    return s3d.group(
        "split_cylindrical_collar_body",
        s3d.transform(
            split_cylindrical_collar("split_cylindrical_collar"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0
        ),
    )


def split_cylindrical_collar(name, outer_d=88.9, inner_d=77.27, length=76.2, opening_width=50.8):
    collar = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(collar, inner_d)
    lower_openings(collar, outer_d, opening_width, length / 2)
    return collar


def lower_openings(collar, span, width, depth):
    return s3d.pocket(collar, s3d.rect(span, width), depth=depth, on=collar.face("bottom"))
