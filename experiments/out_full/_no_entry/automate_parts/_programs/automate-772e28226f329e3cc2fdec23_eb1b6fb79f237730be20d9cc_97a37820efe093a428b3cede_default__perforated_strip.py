import math

import sand3d as s3d


def perforated_strip_alone():
    b0 = perforated_strip_body()
    return s3d.assembly("perforated_strip_alone", b0)


def perforated_strip_body():
    return s3d.group(
        "perforated_strip_body",
        s3d.transform(perforated_strip("perforated_strip"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def perforated_strip(name, length=340, width=24.5, thickness=2, hole_d=5.08, pitch=16):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(21, 1, pitch, 0))
    return plate
