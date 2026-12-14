import math

import sand3d as s3d


def cabinet_door_alone():
    b0 = cabinet_door_body()
    return s3d.assembly("cabinet_door_alone", b0)


def cabinet_door_body():
    return s3d.group(
        "cabinet_door_body",
        s3d.transform(cabinet_door("cabinet_door"), x=0, y=0, z=505, rx=0, ry=0, rz=0),
    )


def cabinet_door(name, width=485, thickness=2, height=1010):
    door = s3d.extrude(name, s3d.rect(width, thickness), height, both=True)
    notch_width = width / 8
    notch_height = height / 18
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(notch_width, thickness * 2), notch_height), z=-height / 2
    )
    return s3d.cut(door, notch)
