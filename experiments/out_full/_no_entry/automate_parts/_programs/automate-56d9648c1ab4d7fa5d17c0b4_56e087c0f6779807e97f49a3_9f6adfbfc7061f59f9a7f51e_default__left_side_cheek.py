import math

import sand3d as s3d


def left_side_cheek_alone():
    b0 = left_side_cheek_body()
    return s3d.assembly("left_side_cheek_alone", b0)


def left_side_cheek_body():
    return s3d.group(
        "left_side_cheek_body",
        s3d.transform(left_side_cheek("left_side_cheek"), x=0, y=0, z=54.98, rx=0, ry=0, rz=0),
    )


def left_side_cheek(name, length=139.7, depth=85.725, thickness=63.5, tilt=21.3):
    outline = s3d.poly(
        [(-length / 2, -depth / 2), (-length / 2, depth / 2), (length / 2, depth / 2)]
    )
    part = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(part, ry=tilt)
