import math

import sand3d as s3d


def spool_alone():
    b0 = spool_body()
    return s3d.assembly("spool_alone", b0)


def spool_body():
    return s3d.group(
        "spool_body",
        s3d.transform(spool("spool"), x=0, y=0, z=17.62, rx=0, ry=0, rz=0),
    )


def spool(
    name,
    flange_d=25.4,
    length=22.86,
    bore_d=6.35,
    groove_r=8.89,
    groove_d=32.57,
    small_d=2.62,
    hole_x=-8.72,
    hole_z=2.22,
):
    radius = flange_d / 2
    half = length / 2
    major = groove_d / 2
    angle = math.degrees(math.acos((radius - major) / groove_r))
    shoulder = math.sqrt(groove_r**2 - (major - radius) ** 2)
    outline = s3d.poly(
        [
            (0, -half),
            (radius, -half),
            (radius, -shoulder),
            s3d.arc(center=(major, 0), r=groove_r, start=360 - angle, end=angle),
            (radius, half),
            (0, half),
        ]
    )
    body = s3d.revolve(name, outline)
    drill_bores(body, bore_d, small_d, hole_x, hole_z)
    return s3d.at(body, rx=90)


def drill_bores(body, bore_d, small_d, hole_x, hole_z):
    s3d.hole(body, bore_d, on=body.face("top"))
    s3d.hole(body, small_d, on=body.face("top").move(x=hole_x, y=hole_z))
    return body
