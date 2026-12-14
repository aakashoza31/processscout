import math

import sand3d as s3d


def round_bore_wheel_alone():
    b0 = round_bore_wheel_body()
    return s3d.assembly("round_bore_wheel_alone", b0)


def round_bore_wheel_body():
    return s3d.group(
        "round_bore_wheel_body",
        s3d.transform(round_bore_wheel("round_bore_wheel"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def round_bore_wheel(name, diameter=29.8, depth=26.77, thickness=6.35, bore_d=9.25):
    offset_y = -1.51
    chord_y = -13.39
    wheel = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    wheel = s3d.at(wheel, y=offset_y)
    trim = s3d.extrude("trim", s3d.rect(diameter * 2, diameter), thickness + 2, both=True)
    trim = s3d.at(trim, y=chord_y - diameter / 2)
    wheel = s3d.cut(wheel, trim)
    s3d.hole(wheel, bore_d, on=(0, offset_y))
    return wheel
