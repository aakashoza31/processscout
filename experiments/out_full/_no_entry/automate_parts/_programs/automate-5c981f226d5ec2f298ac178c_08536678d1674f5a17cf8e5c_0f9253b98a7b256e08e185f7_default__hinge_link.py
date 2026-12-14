import math

import sand3d as s3d


def hinge_link_alone():
    b0 = hinge_link_body()
    return s3d.assembly("hinge_link_alone", b0)


def hinge_link_body():
    return s3d.group(
        "hinge_link_body",
        s3d.transform(hinge_link("hinge_link"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def hinge_link(name, w=22, length=47, t=2, bore_d=8, pitch=25):
    plate = s3d.at(s3d.extrude(name, s3d.slot(length, w), t), rz=90, z=-1)
    s3d.hole(plate, bore_d, on=s3d.grid(1, 2, 0, pitch))
    return plate
