import math

import sand3d as s3d


def earcup_housing_alone():
    b0 = earcup_housing_body()
    return s3d.assembly("earcup_housing_alone", b0)


def earcup_housing_body():
    return s3d.group(
        "earcup_housing_body",
        s3d.transform(earcup_housing("earcup_housing"), x=0, y=0, z=16.24, rx=0, ry=0, rz=0),
    )


def earcup_housing(
    name,
    d=81.39,
    h=32.48,
    neck_d=55.19,
    lip_d=57.73,
    bore_d=6.35,
    deck_z=-3.92,
    shoulder_d=80.14,
    crown_d=53.16,
    bore_z=7.64,
):
    cushion = make_cushion(d, h, deck_z)
    r = lip_d / 2
    inner = neck_d / 2
    pitch = 1.91
    groove = 0.64
    first = 5.42
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, deck_z),
                (shoulder_d / 2, deck_z),
                (shoulder_d / 2, -3.07),
                s3d.spline([(shoulder_d / 2, -3.07), (shoulder_d / 2, -1.5), (37.75, -0.55)]),
                (crown_d / 2, 0.44),
                (crown_d / 2, 2.02),
                (r, 2.02),
                (r, first),
                (inner, first),
                (inner, first + groove),
                (r, first + groove),
                (r, first + pitch),
                (inner, first + pitch),
                (inner, first + pitch + groove),
                (r, first + pitch + groove),
                (r, first + 2 * pitch),
                (inner, first + 2 * pitch),
                (inner, first + 2 * pitch + groove),
                (r, first + 2 * pitch + groove),
                (r, 13.18),
                (crown_d / 2, 13.18),
                (crown_d / 2, 14.05),
                s3d.spline([(crown_d / 2, 14.05), (crown_d / 4, 15.58), (0, h / 2)]),
                (0, deck_z),
            ]
        ),
    )
    body = drill_bosses(body, neck_d, bore_d, bore_z)
    body = crown_recesses(body, h)
    return s3d.join(body, cushion)


def make_cushion(d, h, deck_z):
    r = d / 2
    top = deck_z + 0.01
    profile = s3d.poly(
        [
            (20, top),
            (r - 2.54, top),
            s3d.spline(
                [
                    (r - 2.54, top),
                    (r - 0.3, -6.5),
                    (r - 0.3, -10),
                    (r - 2.54, -13.5),
                    (29, -h / 2 + 0.2),
                    (24, -h / 2 + 0.2),
                    (18, -14.5),
                    (15, -10),
                    (16, -6.5),
                    (20, top),
                ]
            ),
        ]
    )
    return s3d.revolve("cushion", profile)


def crown_recesses(body, h, radius=9.3, depth=3.2):
    triangle = s3d.poly([(-radius, 0), (radius / 2, radius * 0.866), (radius / 2, -radius * 0.866)])
    return s3d.pocket(
        body, triangle, depth=depth, on=s3d.ring(3, radius, start=90, on=s3d.Frame((0, 0, h / 2)))
    )


def drill_bosses(body, neck_d, bore_d, bore_z, span=60.96, fillet_r=1.27):
    boss = s3d.cylinder("boss", bore_d + 2 * fillet_r, (span - neck_d) / 2 + fillet_r)
    s3d.fillet(boss, fillet_r, edges="top")
    boss = s3d.at(boss, ry=90, x=neck_d / 2 - fillet_r, z=bore_z)
    image = s3d.transform(s3d.copy(boss), mirror="x")
    s3d.join(body, boss, image)
    s3d.hole(body, bore_d, on=s3d.Frame((span / 2, 0, bore_z), normal=(1, 0, 0)), depth=span)
    return body
