import math

import sand3d as s3d


def sliding_cover_alone():
    b0 = sliding_cover_body()
    return s3d.assembly("sliding_cover_alone", b0)


def sliding_cover_body():
    return s3d.group(
        "sliding_cover_body",
        s3d.transform(sliding_cover("sliding_cover"), x=0, y=0, z=6.36, rx=0, ry=0, rz=0),
    )


def sliding_cover(
    name,
    outer_d=62.5,
    bore_d=46,
    thickness=12.72,
    rim_z=-2.25,
    ceiling_z=1.75,
    pin_d=5,
    pin_length=5.66,
    full_d=64.52,
    pin_z=-3.25,
):
    r = outer_d / 2
    inner = bore_d / 2
    cap = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, ceiling_z),
                (inner, ceiling_z),
                (inner, rim_z),
                (r, rim_z),
                (r, rim_z + 1.5),
                s3d.spline(
                    [
                        (r, rim_z + 1.5),
                        (r - 1, 1),
                        (inner, 3.5),
                        (inner / 2, 5.7),
                        (0, thickness / 2),
                    ],
                    tangents=((-1, 1), (-1, 0)),
                ),
                (0, ceiling_z),
            ]
        ),
    )
    radial_shafts(cap, pin_d, pin_length, (full_d - pin_length) / 2, pin_z)
    return cap


def radial_shafts(cap, diameter, length, radius, height):
    shaft = s3d.extrude("radial_shaft", s3d.circle(diameter), length, both=True)
    shaft = s3d.transform(shaft, ry=90)
    shafts = s3d.at(shaft, on=s3d.ring(4, radius), z=height)
    return s3d.join(cap, shafts)
