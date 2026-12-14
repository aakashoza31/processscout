import math

import sand3d as s3d


def pulley_alone():
    b0 = pulley_body()
    return s3d.assembly("pulley_alone", b0)


def pulley_body():
    return s3d.group(
        "pulley_body",
        s3d.transform(pulley("pulley"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def pulley(name, d=30, width=3.7, bore_d=16, counter_d=19.5, hub_d=23.5):
    r = d / 2
    b = bore_d / 2
    c = counter_d / 2
    h = hub_d / 2
    hub_start = 0.66 - 2.39 / 2
    profile = [
        (b, -width / 2),
        (b, -0.85),
        (c, -0.85),
        (c, width / 2),
        (h, width / 2),
        (h, hub_start),
        (r, -width / 2 + 0.5),
        (r, -width / 2),
    ]
    wheel = s3d.revolve(name, profile)
    return s3d.at(wheel, rx=-90)
