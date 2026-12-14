import math

import sand3d as s3d


def wheel_alone():
    b0 = wheel_body()
    return s3d.assembly("wheel_alone", b0)


def wheel_body():
    return s3d.group(
        "wheel_body",
        s3d.transform(wheel("wheel"), x=0, y=0, z=7.58, rx=0, ry=0, rz=0),
    )


def wheel(name, width=7.5, diameter=14, bore_d=2.05):
    radius = diameter / 2
    bore_r = bore_d / 2
    profile = s3d.poly(
        [
            (bore_r, -width / 2),
            (bore_r, width / 2 - 1),
            (bore_r + 1, width / 2),
            (radius - 1, width / 2),
            (radius, width / 2 - 1),
            (radius, -width / 2),
        ]
    )
    body = s3d.revolve(name, profile)
    return s3d.at(body, ry=90)
