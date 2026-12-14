import math

import sand3d as s3d


def cup_tray_alone():
    b0 = cup_tray_body()
    return s3d.assembly("cup_tray_alone", b0)


def cup_tray_body():
    return s3d.group(
        "cup_tray_body",
        s3d.transform(cup_tray("cup_tray"), x=0, y=0, z=55.83, rx=0, ry=0, rz=0),
    )


def cup_tray(name, w=240, t=15, h=110):
    plate = s3d.extrude(name, s3d.rect(w, h, r=10), t, both=True)
    s3d.pocket(plate, s3d.rect(160, 73), depth=3, on=plate.face("top"))
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, 2, on=s3d.grid(2, 1, 130))
    return plate
