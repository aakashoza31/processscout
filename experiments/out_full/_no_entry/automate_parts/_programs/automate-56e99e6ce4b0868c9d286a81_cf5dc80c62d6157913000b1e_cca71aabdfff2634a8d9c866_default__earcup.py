import math

import sand3d as s3d


def earcup_alone():
    b0 = earcup_body()
    return s3d.assembly("earcup_alone", b0)


def earcup_body():
    return s3d.group(
        "earcup_body",
        s3d.transform(earcup("earcup"), x=0, y=0, z=16.24, rx=0, ry=0, rz=0),
    )


def earcup(
    name,
    width=81.36,
    height=32.48,
    housing_d=57.73,
    neck_d=53.14,
    cushion_inner=40.23,
    seat_z=-3.92,
    shoulder_z=2.02,
    cap_z=13.0,
    bore_d=6.35,
    bore_z=7.64,
    sphere_d=270.77,
):
    r = width / 2
    bottom = -height / 2
    base = s3d.revolve(name, cushion_profile(r, cushion_inner / 2, bottom, seat_z))
    sphere_r = sphere_d / 2
    sphere_center = height / 2 - sphere_r
    crown_start = math.degrees(math.acos(neck_d / sphere_d))
    crown_edge = sphere_center + math.sqrt(sphere_r**2 - (neck_d / 2) ** 2)
    housing = s3d.revolve(
        "housing",
        s3d.poly(
            [
                (0, seat_z),
                (r - 0.63, seat_z),
                (r - 0.63, seat_z + 0.85),
                (neck_d / 2, 0.44),
                (neck_d / 2, shoulder_z),
                (housing_d / 2, shoulder_z),
                (housing_d / 2, cap_z),
                (neck_d / 2, cap_z),
                (neck_d / 2, crown_edge),
                s3d.arc(center=(0, sphere_center), r=sphere_r, start=crown_start, end=90),
                (0, seat_z),
            ]
        ),
    )
    base = s3d.join(base, housing)
    cross_bore(base, bore_d, bore_z)
    crown_recesses(base, neck_d, cap_z + 0.55, height)
    return base


def cushion_profile(r, inner, bottom, seat):
    return s3d.poly(
        [
            (0, seat),
            (inner, seat),
            s3d.spline(
                [
                    (inner, seat),
                    (inner - 4.5, seat - 3),
                    (inner - 5.3, bottom + 6),
                    (inner - 3, bottom + 2.5),
                    (inner + 4, bottom),
                ],
                tangents=((-1, -0.5), (1, 0)),
            ),
            (r - 6, bottom),
            s3d.spline(
                [
                    (r - 6, bottom),
                    (r - 1, bottom + 2.5),
                    (r, bottom + 6),
                    (r - 0.6, bottom + 9),
                    (r - 0.4, seat - 1),
                    (r - 2, seat + 3),
                    (r - 6, seat + 3.8),
                ],
                tangents=((1, 0), (-1, 0)),
            ),
            (0, seat + 3.8),
        ]
    )


def cross_bore(ob, diameter, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, z), normal=(1, 0, 0)))


def crown_recesses(ob, diameter, floor, height):
    radius = diameter / 6
    tool = s3d.extrude("triangular recess", s3d.polygon(3, radius * 2), height / 2 - floor + 1)
    tool = s3d.at(tool, on=s3d.ring(3, radius, start=90), z=floor, rz=180)
    return s3d.cut(ob, tool)
