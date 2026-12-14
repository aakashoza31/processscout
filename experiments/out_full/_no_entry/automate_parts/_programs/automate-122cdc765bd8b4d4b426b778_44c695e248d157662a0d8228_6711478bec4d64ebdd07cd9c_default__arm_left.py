import math

import sand3d as s3d


def arm_left_alone():
    b0 = arm_left_body()
    return s3d.assembly("arm_left_alone", b0)


def arm_left_body():
    return s3d.group(
        "arm_left_body",
        s3d.transform(arm_left("arm_left"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def arm_left(name, length=359.85, width=36, thickness=12):
    strip_width = width - 8
    end_length = (length - 335.85) / 2
    strip = s3d.extrude(name, s3d.rect(length, strip_width), thickness, both=True)
    strip = s3d.at(strip, y=-4)
    pad = s3d.extrude("end_pad", s3d.rect(end_length, width), thickness, both=True)
    pads = s3d.at(pad, x=length / 2 - end_length / 2)
    other = s3d.transform(s3d.copy(pads), mirror="x")
    s3d.join(strip, pads, other)
    s3d.hole(strip, 4, on=[(-169.93, -10), (-169.93, 10), (169.92, -10), (169.92, 10)])
    s3d.hole(strip, 4, on=(-169.93, 10))
    return strip
