import math

import sand3d as s3d


def thrust_cup_alone():
    b0 = thrust_cup_body()
    return s3d.assembly("thrust_cup_alone", b0)


def thrust_cup_body():
    return s3d.group(
        "thrust_cup_body",
        s3d.transform(thrust_cup("thrust_cup"), x=0, y=0, z=0.75, rx=0, ry=0, rz=0),
    )


def thrust_cup(name, d=10.5, h=1.5, bore=9.5):
    cup = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(cup, bore, depth=h - 0.5, on=(0, 0))
    return cup
