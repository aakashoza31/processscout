import math

import sand3d as s3d


def crossbar_alone():
    b0 = crossbar_body()
    return s3d.assembly("crossbar_alone", b0)


def crossbar_body():
    return s3d.group(
        "crossbar_body",
        s3d.transform(crossbar("crossbar"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def crossbar(name, width=40.64, length=564.47, height=50.8):
    shaft_d = 38.1
    bore_d = 35.56
    shaft_len = 508
    end_y = length / 2 - width / 2
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_len, both=True)
    shaft = s3d.hole(shaft, bore_d, depth=shaft_len)
    shaft = s3d.at(shaft, rx=90)
    collar = s3d.extrude("collar", s3d.circle(width), height, both=True)
    collar = s3d.hole(collar, shaft_d, depth=height)
    collars = s3d.at(collar, on=s3d.ring(2, end_y, start=90, angle=180))
    s3d.join(shaft, collars)
    return shaft
