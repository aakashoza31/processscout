import math

import sand3d as s3d


def guide_plate_alone():
    b0 = guide_plate_body()
    return s3d.assembly("guide_plate_alone", b0)


def guide_plate_body():
    return s3d.group(
        "guide_plate_body",
        s3d.transform(guide_plate("guide_plate"), x=0, y=0, z=62.86, rx=0, ry=0, rz=0),
    )


def guide_plate(name, half_side=44.45, thickness=3.175, bore_d=9.53, pitch_radius=38.1):
    side = half_side * 2
    plate = s3d.extrude(name, s3d.rect(side, side), thickness, both=True)
    s3d.hole(plate, bore_d, on=s3d.ring(4, pitch_radius, on=plate.face("+Z")))
    plate = s3d.transform(plate, rz=45)
    return s3d.transform(plate, ry=90)
