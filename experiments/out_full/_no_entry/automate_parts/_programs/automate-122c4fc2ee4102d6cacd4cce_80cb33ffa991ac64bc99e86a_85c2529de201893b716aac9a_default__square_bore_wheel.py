import math

import sand3d as s3d


def square_bore_wheel_alone():
    b0 = square_bore_wheel_body()
    return s3d.assembly("square_bore_wheel_alone", b0)


def square_bore_wheel_body():
    return s3d.group(
        "square_bore_wheel_body",
        s3d.transform(square_bore_wheel("square_bore_wheel"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def square_bore_wheel(name, diameter=29.8, thickness=6.35, bore=9.3, center_y=-1.51):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), y=center_y)
    clip = s3d.at(
        s3d.extrude("clip", s3d.rect(diameter * 2, diameter), thickness * 2, both=True),
        y=-13.39 - diameter / 2,
    )
    s3d.cut(wheel, clip)
    opening = s3d.at(
        s3d.extrude("square_bore", s3d.rect(bore, bore), thickness * 2, both=True), y=center_y
    )
    s3d.cut(wheel, opening)
    return wheel
