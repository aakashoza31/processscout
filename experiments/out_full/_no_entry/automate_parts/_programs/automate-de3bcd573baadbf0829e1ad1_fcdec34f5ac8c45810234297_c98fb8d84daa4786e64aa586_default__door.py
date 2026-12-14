import math

import sand3d as s3d


def door_alone():
    b0 = door_body()
    return s3d.assembly("door_alone", b0)


def door_body():
    return s3d.group(
        "door_body",
        s3d.transform(door("door"), x=0, y=0, z=415.93, rx=0, ry=0, rz=0),
    )


def door(name, width=482.6, depth=50.8, height=831.85):
    rail = (height - 50.8) / 2
    stile = (width - 50.8) / 2
    frame = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    opening = s3d.extrude("opening", s3d.rect(width - 50.8, depth + 2), height - 50.8, both=True)
    opening = s3d.at(opening, z=0)
    return s3d.cut(frame, opening)
