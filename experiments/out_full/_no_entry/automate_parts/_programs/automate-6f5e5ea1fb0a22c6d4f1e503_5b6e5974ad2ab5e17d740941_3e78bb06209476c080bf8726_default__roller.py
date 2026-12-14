import math

import sand3d as s3d


def roller_alone():
    b0 = roller_body()
    return s3d.assembly("roller_alone", b0)


def roller_body():
    return s3d.group(
        "roller_body",
        s3d.transform(roller("roller"), x=0, y=0, z=15.24, rx=0, ry=0, rz=0),
    )


def roller(name, width=60.77, length=115.6, diameter=30.48):
    center_x = -15.15
    bore_diameter = 25.4
    shaft_length = 101.6
    shaft_y = -7
    bore_length = 99.06
    bore_y = -8.27
    pad_depth = length - shaft_length
    tube = s3d.extrude("roller_shell", s3d.circle(diameter), shaft_length, both=True)
    tube = s3d.at(tube, x=center_x, y=shaft_y, rx=90)
    bore = s3d.extrude("bore_tool", s3d.circle(bore_diameter), bore_length, both=True)
    bore = s3d.at(bore, x=center_x, y=bore_y, rx=90)
    tube = s3d.cut(tube, bore)
    pad = s3d.extrude("pad", s3d.rect(width - 15.15, pad_depth), 7.16, both=True)
    pad = s3d.at(pad, x=7.62, y=length / 2 - pad_depth / 2, z=-3.58)
    s3d.join(tube, pad)
    return tube
