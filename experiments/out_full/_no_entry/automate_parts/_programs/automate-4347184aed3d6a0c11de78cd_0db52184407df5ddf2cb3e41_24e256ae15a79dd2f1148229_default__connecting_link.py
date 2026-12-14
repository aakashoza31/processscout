import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=6.5, rx=0, ry=0, rz=0),
    )


def connecting_link(
    name,
    length=134.75,
    width=11.26,
    height=13,
    plate_t=10,
    bore_d=5,
    bore_x=-57.38,
    bore_y=-0.18,
    pin_x=61.03,
):
    pin_length = height - plate_t
    link = s3d.at(s3d.extrude(name, s3d.rect(length, width), plate_t, both=True), z=pin_length / 2)
    drill_link(link, bore_d, bore_x, bore_y)
    pin = s3d.at(s3d.cylinder("locating_pin", bore_d, pin_length), x=pin_x, z=-height / 2)
    return s3d.join(link, pin)


def drill_link(link, diameter, x, y):
    return s3d.hole(link, diameter, on=link.face("top").move(x=x, y=y))
