import math

import sand3d as s3d


def frame_rail_alone():
    b0 = frame_rail_body()
    return s3d.assembly("frame_rail_alone", b0)


def frame_rail_body():
    return s3d.group(
        "frame_rail_body",
        s3d.transform(frame_rail("frame_rail"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def frame_rail(name, length=1524, width=76.2, thickness=6.35):
    half = width / 2
    inner = half - thickness
    profile = s3d.poly(
        [
            (-half, -half),
            (half, -half),
            (half, -inner),
            (-inner, -inner),
            (-inner, half),
            (-half, half),
        ],
        fillet=1,
    )
    rail = s3d.extrude(name, profile, length, both=True)
    return s3d.at(rail, rx=90)
