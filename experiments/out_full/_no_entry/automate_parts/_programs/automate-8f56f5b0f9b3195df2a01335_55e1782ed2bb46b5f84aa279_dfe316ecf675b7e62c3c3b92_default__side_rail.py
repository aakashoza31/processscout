import math

import sand3d as s3d


def side_rail_alone():
    b0 = side_rail_body()
    return s3d.assembly("side_rail_alone", b0)


def side_rail_body():
    return s3d.group(
        "side_rail_body",
        s3d.transform(side_rail("side_rail"), x=0, y=0, z=9, rx=0, ry=0, rz=0),
    )


def side_rail(
    name,
    w=30.26,
    length=80,
    h=18,
    end_r=5,
    web=12,
    bore_d=15.29,
    bore_length=34,
    ridge_w=4,
    ridge_x=11.67,
    ridge_h=13.5,
    pitch=20,
):
    right = w / 2
    left = -right
    outline = s3d.poly(
        [
            (3.13, -length / 2),
            (right - end_r, -length / 2),
            s3d.arc(center=(right - end_r, -length / 2 + end_r), r=end_r, start=270, end=360),
            (right, length / 2 - end_r),
            s3d.arc(center=(right - end_r, length / 2 - end_r), r=end_r, start=0, end=90),
            (0.37, length / 2),
            (left + 3, 9),
            (left, 9),
            (left, 9 - bore_length),
            (left + 3, 9 - bore_length),
        ]
    )
    rail = s3d.extrude(name, outline, web, both=True)
    rail = edge_bore(rail, bore_d, bore_length, left - 4.74, 9)
    ridge = s3d.at(
        s3d.extrude("ridge", s3d.rect(ridge_w, length - 2 * end_r), ridge_h, both=True), x=ridge_x
    )
    rail = s3d.join(rail, ridge)
    tooth = rack_tooth(ridge_w, (h - ridge_h) / 2)
    teeth = s3d.at(tooth, on=s3d.grid(1, 4, 0, pitch).move(x=ridge_x, z=ridge_h / 2))
    rail = s3d.join(rail, teeth)
    return s3d.join(rail, s3d.transform(s3d.copy(rail), mirror="z"))


def edge_bore(ob, d, length, x, y):
    return s3d.hole(ob, d, on=s3d.Frame((x, y, 0), normal=(0, 1, 0)), depth=length)


def rack_tooth(width, rise):
    profile = s3d.poly(
        [
            (-width, 0),
            s3d.spline(
                [(-width, 0), (-width / 2 - rise / 2, rise / 2), (-width / 2, rise)],
                tangents=((1, 0), (1, 0)),
            ),
            (width / 2, rise),
            s3d.spline(
                [(width / 2, rise), (width / 2 + rise / 2, rise / 2), (width, 0)],
                tangents=((1, 0), (1, 0)),
            ),
        ]
    )
    ob = s3d.extrude("tooth", profile, width, both=True)
    return s3d.at(ob, rx=90, rz=90)
