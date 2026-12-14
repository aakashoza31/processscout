import math

import sand3d as s3d


def guide_plate_alone():
    b0 = guide_plate_body()
    return s3d.assembly("guide_plate_alone", b0)


def guide_plate_body():
    return s3d.group(
        "guide_plate_body",
        s3d.transform(guide_plate("guide_plate"), x=0, y=0, z=11.43, rx=0, ry=0, rz=0),
    )


def guide_plate(name, sx=6.35, sy=40.64, sz=22.86):
    plate = s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
    bore_frame = s3d.Frame((sx / 2, 0, 0), normal=(-1, 0, 0))
    plate = s3d.hole(plate, 1.27, on=bore_frame, depth=5.08)
    return plate
