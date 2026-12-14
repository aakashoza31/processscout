import math

import sand3d as s3d


def shaft_alone():
    b0 = shaft_body()
    return s3d.assembly("shaft_alone", b0)


def shaft_body():
    return s3d.group(
        "shaft_body",
        s3d.transform(shaft("shaft"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def shaft(name, length=261.5, shaft_d=40, collar_d=50, collar_l=5.5):
    shoulder_l = collar_d - shaft_d
    main_l = length - collar_l - shoulder_l
    main = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), main_l, both=True), y=5.75, rx=90)
    collar_y = -length / 2 + collar_l / 2
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), y=collar_y, rx=90
    )
    shoulder_y = -length / 2 + collar_l
    shoulder = s3d.at(s3d.cone("shoulder", shaft_d, shoulder_l, d2=collar_d), y=shoulder_y, rx=-90)
    return s3d.join(main, collar, shoulder)
