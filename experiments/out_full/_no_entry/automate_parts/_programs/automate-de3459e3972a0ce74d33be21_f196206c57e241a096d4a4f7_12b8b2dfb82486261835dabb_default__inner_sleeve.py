import math

import sand3d as s3d


def inner_sleeve_alone():
    b0 = inner_sleeve_body()
    return s3d.assembly("inner_sleeve_alone", b0)


def inner_sleeve_body():
    return s3d.group(
        "inner_sleeve_body",
        s3d.transform(inner_sleeve("inner_sleeve"), x=0, y=0, z=1.45, rx=0, ry=0, rz=0),
    )


def inner_sleeve(
    name,
    outer_d=20.5,
    height=2.9,
    bore_d=10.5,
    shoulder_d=19.15,
    inner_shaft_d=11.85,
    shoulder_h=2.41,
):
    bottom = -height / 2
    top = height / 2
    roof = bottom + shoulder_h
    profile = s3d.poly(
        [
            (bore_d / 2, bottom),
            (inner_shaft_d / 2, bottom),
            (inner_shaft_d / 2, roof),
            (shoulder_d / 2, roof),
            (shoulder_d / 2, bottom),
            (outer_d / 2, bottom),
            (outer_d / 2, top),
            (bore_d / 2, top),
        ]
    )
    return s3d.revolve(name, profile)
