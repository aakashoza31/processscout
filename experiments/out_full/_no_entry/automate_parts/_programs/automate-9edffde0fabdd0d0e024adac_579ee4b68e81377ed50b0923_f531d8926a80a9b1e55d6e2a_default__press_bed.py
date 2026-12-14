import math

import sand3d as s3d


def press_bed_alone():
    b0 = press_bed_body()
    return s3d.assembly("press_bed_alone", b0)


def press_bed_body():
    return s3d.group(
        "press_bed_body",
        s3d.transform(press_bed("press_bed"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def press_bed(name, w=146.05, t=19.05, h=76.2, bore_d=25.4, opening=25.4):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), t, both=True), x=-36.51, rx=90)
    square = s3d.at(
        s3d.extrude("square_opening", s3d.rect(opening, opening), t, both=True), x=35.56, rx=90
    )
    return s3d.cut(plate, bore, square)
