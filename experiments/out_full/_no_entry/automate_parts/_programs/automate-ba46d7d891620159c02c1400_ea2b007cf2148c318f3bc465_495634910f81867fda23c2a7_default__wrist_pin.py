import math

import sand3d as s3d


def wrist_pin_alone():
    b0 = wrist_pin_body()
    return s3d.assembly("wrist_pin_alone", b0)


def wrist_pin_body():
    return s3d.group(
        "wrist_pin_body",
        s3d.transform(wrist_pin("wrist_pin"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def wrist_pin(name, length=80, diameter=25, tip_diameter=21):
    half_length = length / 2
    chamfer_length = (diameter - tip_diameter) / 2
    profile = [
        (0, -half_length),
        (tip_diameter / 2, -half_length),
        (diameter / 2, -half_length + chamfer_length),
        (diameter / 2, half_length - chamfer_length),
        (tip_diameter / 2, half_length),
        (0, half_length),
    ]
    return s3d.at(s3d.revolve(name, profile), ry=90)
