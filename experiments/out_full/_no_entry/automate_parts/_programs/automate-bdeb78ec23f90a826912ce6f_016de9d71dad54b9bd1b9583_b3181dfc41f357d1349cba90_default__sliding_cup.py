import math

import sand3d as s3d


def sliding_cup_alone():
    b0 = sliding_cup_body()
    return s3d.assembly("sliding_cup_alone", b0)


def sliding_cup_body():
    return s3d.group(
        "sliding_cup_body",
        s3d.transform(sliding_cup("sliding_cup"), x=0, y=0, z=24.13, rx=0, ry=0, rz=0),
    )


def sliding_cup(name, d=88.9, h=48.26, pocket_d=77.27, bore_d=9.53):
    cup = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(cup, pocket_d, depth=18.34, on=s3d.local(cup, z=h / 2))
    s3d.hole(cup, pocket_d, depth=18.34, on=s3d.local(cup, z=-h / 2).turn(rx=180))
    s3d.hole(cup, bore_d, depth=h, on=s3d.local(cup, z=h / 2))
    return cup
