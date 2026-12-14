import math

import sand3d as s3d


def peg_link_alone():
    b0 = peg_link_body()
    return s3d.assembly("peg_link_alone", b0)


def peg_link_body():
    return s3d.group(
        "peg_link_body",
        s3d.transform(peg_link("peg_link"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def peg_link(name, w=12.7, length=152.4, h=25.4):
    t = h / 4
    pin_d = w / 2
    pin_h = h * 3 / 4
    pitch = length - 12.7
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, length), t, both=True), z=-h / 2 + t / 2)
    pins = s3d.at(
        s3d.cylinder(name + "_pins", pin_d, pin_h), on=s3d.grid(1, 2, 0, pitch), z=-h / 2 + t
    )
    s3d.join(plate, pins)
    return plate
