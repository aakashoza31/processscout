import math

import sand3d as s3d


def rpi0w_alone():
    b0 = rpi0w_body()
    return s3d.assembly("rpi0w_alone", b0)


def rpi0w_body():
    return s3d.group(
        "rpi0w_body",
        s3d.transform(rpi0w("rpi0w"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def rpi0w(name, w=30, length=65, thickness=5, hole_d=2.5):
    plate = s3d.extrude(name, s3d.rect(w, length, r=3), thickness, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, w - 7, length - 7))
    return plate
