import math

import sand3d as s3d


def end_link_alone():
    b0 = end_link_body()
    return s3d.assembly("end_link_alone", b0)


def end_link_body():
    return s3d.group(
        "end_link_body",
        s3d.transform(end_link("end_link"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def end_link(
    name,
    length=60.88,
    width=8.74,
    height=20,
    bore_d=6.13,
    web_thick=2.46,
    pitch=15,
    shoulder_x=20.67,
):
    eye_x = -length / 2 + width / 2
    pin_x = length / 2 - bore_d / 2
    leaf = height - pitch
    gap = height - 2 * leaf
    web = s3d.at(
        s3d.extrude(name, s3d.rect(shoulder_x - eye_x, web_thick), height, both=True),
        x=(shoulder_x + eye_x) / 2,
    )
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(pin_x - shoulder_x, web_thick), gap, both=True),
        x=(pin_x + shoulder_x) / 2,
    )
    pin = s3d.at(s3d.extrude("pin", s3d.circle(bore_d), height, both=True), x=pin_x)
    part = s3d.join(web, tongue, pin)
    part = eye_leaves(part, eye_x, width, bore_d, height, leaf, pitch)
    return part


def eye_leaves(part, x, diameter, bore, height, leaf, pitch):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((x, 0, 0), normal=(1, 0, 0), up=(0, 1, 0)))
    # The leaves are at the ends of the height, about the same vertical axis.
    lower = s3d.at(s3d.extrude("eye", s3d.circle(diameter), leaf, both=True), x=x, z=-pitch / 2)
    upper = s3d.transform(s3d.copy(lower), mirror="z")
    part = s3d.join(part, lower, upper)
    part = s3d.hole(part, bore, on=s3d.Frame((x, 0, height / 2)), depth=height)
    part = s3d.hole(
        part, diameter, on=s3d.Frame((x, 0, (height - 2 * leaf) / 2)), depth=height - 2 * leaf
    )
    return part
