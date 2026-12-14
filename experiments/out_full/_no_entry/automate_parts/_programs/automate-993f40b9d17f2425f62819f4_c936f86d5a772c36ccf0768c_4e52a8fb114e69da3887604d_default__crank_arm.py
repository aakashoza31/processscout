import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=70, rx=0, ry=0, rz=0),
    )


def crank_arm(
    name,
    width=70.73,
    depth=39.8,
    length=140.01,
    offset=34.64,
    waist=60,
    bore=20,
    counterbore=25,
    throat=10,
    pilot=6,
    pilot_pitch=100,
    front_depth=10,
    land=4.9,
):
    radius = width / 2
    outline = s3d.poly(
        [
            (radius, offset),
            s3d.arc(center=(0, offset), r=radius, start=0, end=180),
            s3d.spline(
                [
                    (-radius, offset),
                    (-(radius + waist / 2) / 2, offset / 2),
                    (-waist / 2, 0),
                    (-(radius + waist / 2) / 2, -offset / 2),
                    (-radius, -offset),
                ],
                tangents=((0, -1), (0, -1)),
            ),
            s3d.arc(center=(0, -offset), r=radius, start=180, end=360),
            s3d.spline(
                [
                    (radius, -offset),
                    ((radius + waist / 2) / 2, -offset / 2),
                    (waist / 2, 0),
                    ((radius + waist / 2) / 2, offset / 2),
                    (radius, offset),
                ],
                tangents=((0, 1), (0, 1)),
            ),
        ]
    )
    part = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    stepped_bore(part, depth, bore, counterbore, throat, front_depth, land)
    pilot_holes(part, depth, pilot, pilot_pitch, front_depth)
    return part


def stepped_bore(part, depth, bore, counterbore, throat, front_depth, land):
    s3d.hole(part, throat, on=s3d.Frame((0, -depth / 2, 0), (0, -1, 0)))
    s3d.hole(part, bore, on=s3d.Frame((0, -depth / 2, 0), (0, -1, 0)), depth=front_depth)
    s3d.hole(
        part,
        counterbore,
        on=s3d.Frame((0, depth / 2, 0), (0, 1, 0)),
        depth=depth - front_depth - land,
    )


def pilot_holes(part, depth, diameter, pitch, reach):
    front = s3d.Frame((0, -depth / 2, 0), (0, -1, 0))
    s3d.hole(part, diameter, on=s3d.grid(1, 2, py=pitch, on=front), depth=reach)
