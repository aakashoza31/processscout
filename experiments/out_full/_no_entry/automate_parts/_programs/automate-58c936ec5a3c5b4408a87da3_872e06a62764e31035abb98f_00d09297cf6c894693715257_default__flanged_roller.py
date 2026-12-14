import math

import sand3d as s3d


def flanged_roller_alone():
    b0 = flanged_roller_body()
    return s3d.assembly("flanged_roller_alone", b0)


def flanged_roller_body():
    return s3d.group(
        "flanged_roller_body",
        s3d.transform(flanged_roller("flanged_roller"), x=0, y=0, z=10.5, rx=0, ry=0, rz=0),
    )


def flanged_roller(
    name, length=11.2, flange_d=21, bore_d=14, body_bore_d=15.95, shaft_d=17.5, pitch=9.9
):
    half = length / 2
    outer = flange_d / 2
    body = shaft_d / 2
    inner = body_bore_d / 2
    shoulder = pitch / 2
    profile = [
        (bore_d / 2, -half),
        (10.2, -half),
        (outer, -5.3),
        (outer, -4.3),
        (10.2, -4),
        (body, -4),
        (body, 4),
        (outer, 4.3),
        (outer, 5.3),
        (10.2, half),
        (inner, half),
        (inner, 4.55),
        (8.475, half),
        (inner, 4.55),
        (inner, -4),
        (bore_d / 2, -4),
    ]
    roller = s3d.at(s3d.revolve(name, profile), ry=90)
    return roller
