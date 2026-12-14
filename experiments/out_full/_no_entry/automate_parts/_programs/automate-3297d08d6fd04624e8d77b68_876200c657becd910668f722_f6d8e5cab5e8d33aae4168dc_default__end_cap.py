import math

import sand3d as s3d


def end_cap_alone():
    b0 = end_cap_body()
    return s3d.assembly("end_cap_alone", b0)


def end_cap_body():
    return s3d.group(
        "end_cap_body",
        s3d.transform(end_cap("end_cap"), x=0, y=0, z=15.39, rx=0, ry=0, rz=0),
    )


def end_cap(
    name, d=81.55, h=30.78, bore_d=25.4, bore_depth=6.24, rim_r=3.86, base_d=71.1, dish_z=5.38
):
    r = d / 2
    bottom = -h / 2
    rim_z = h / 2 - rim_r
    ring_r = r - rim_r
    profile = s3d.poly(
        [
            (0, bottom),
            (base_d / 2, bottom),
            s3d.spline(
                [
                    (base_d / 2, bottom),
                    (base_d / 2 + 0.5, -h / 4),
                    (r - rim_r / 2, h / 4),
                    (r, rim_z),
                ],
                tangents=((0, 1), (0, 1)),
            ),
            s3d.arc(center=(ring_r, rim_z), r=rim_r, start=0, end=120),
            s3d.spline(
                [
                    (ring_r - rim_r / 2, rim_z + rim_r * 0.866),
                    (r / 2, dish_z + rim_r / 2),
                    (0, dish_z),
                ],
                tangents=((-1, -0.5), (-1, 0)),
            ),
            (0, bottom),
        ]
    )
    cap = s3d.revolve(name, profile)
    return bore(cap, bore_d, bore_depth)


def bore(ob, d, depth):
    return s3d.hole(ob, d, depth=depth, on=s3d.bbox(ob, "-Z"))
