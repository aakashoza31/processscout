import math

import sand3d as s3d


def handwheel_disc_alone():
    b0 = handwheel_disc_body()
    return s3d.assembly("handwheel_disc_alone", b0)


def handwheel_disc_body():
    return s3d.group(
        "handwheel_disc_body",
        s3d.transform(handwheel_disc("handwheel_disc"), x=0, y=0, z=154.47, rx=0, ry=0, rz=0),
    )


def handwheel_disc(name, thickness=7.55, diameter=308.93, bore_d=50):
    r = diameter / 2
    half = thickness / 2
    inner = bore_d / 2
    profile = [
        (inner, -half),
        (r, -half),
        (r, half),
        (120, half),
        (30, 1.66),
        (25, -2.5),
        (inner, -half),
    ]
    disc = s3d.revolve(name, profile)
    disc = s3d.at(disc, ry=90)
    return disc
