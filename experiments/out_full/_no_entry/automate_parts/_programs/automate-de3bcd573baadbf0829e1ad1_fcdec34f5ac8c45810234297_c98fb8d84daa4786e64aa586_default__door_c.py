import math

import sand3d as s3d


def door_c_alone():
    b0 = door_c_body()
    return s3d.assembly("door_c_alone", b0)


def door_c_body():
    return s3d.group(
        "door_c_body",
        s3d.transform(door_c("door_c"), x=0, y=0, z=415.93, rx=0, ry=0, rz=0),
    )


def door_c(name, w=482.6, d=50.8, h=831.85):
    frame = s3d.extrude(name, s3d.rect(w, h), d, both=True)
    frame = s3d.at(frame, rx=90)
    opening = s3d.extrude("opening", s3d.rect(w - d, h - d), d + 2, both=True)
    opening = s3d.at(opening, rx=90)
    return s3d.cut(frame, opening)
