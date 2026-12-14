import math

import sand3d as s3d


def recessed_cup_alone():
    b0 = recessed_cup_body()
    return s3d.assembly("recessed_cup_alone", b0)


def recessed_cup_body():
    return s3d.group(
        "recessed_cup_body",
        s3d.transform(recessed_cup("recessed_cup"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def recessed_cup(name, diameter=40, height=20, bore_d=8, bowl_d=30):
    cup = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    bowl = s3d.at(s3d.sphere("bowl", bowl_d), z=16 - bowl_d / 2)
    s3d.cut(cup, bowl)
    side_bore = s3d.at(s3d.extrude("side_bore", s3d.circle(bore_d), 10, both=True), x=-15, ry=90)
    s3d.cut(cup, side_bore)
    return cup
