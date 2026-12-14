import math

import sand3d as s3d


def guide_bearing_alone():
    b0 = guide_bearing_body()
    return s3d.assembly("guide_bearing_alone", b0)


def guide_bearing_body():
    return s3d.group(
        "guide_bearing_body",
        s3d.transform(guide_bearing("guide_bearing"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def guide_bearing(name, width=101.6, thickness=19.05, bore_d=50.8):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    s3d.hole(plate, bore_d)
    return plate
