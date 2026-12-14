import math

import sand3d as s3d


def base_link_alone():
    b0 = base_link_body()
    return s3d.assembly("base_link_alone", b0)


def base_link_body():
    return s3d.group(
        "base_link_body",
        s3d.transform(base_link("base_link"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def base_link(
    name,
    length=60.88,
    thickness=8.74,
    height=20,
    bore_d=6.13,
    pitch=15,
    web_t=2.46,
    shoulder_x=20.67,
):
    eye_x = -length / 2 + thickness / 2
    pin_x = length / 2 - bore_d / 2
    web = s3d.at(
        s3d.extrude(name, s3d.rect(shoulder_x - eye_x, web_t), height, both=True),
        x=(shoulder_x + eye_x) / 2,
    )
    web = fork_end(web, eye_x, thickness, bore_d, height, pitch)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(pin_x - shoulder_x, web_t), 2 * (height - pitch), both=True),
        x=(pin_x + shoulder_x) / 2,
    )
    pin = s3d.at(s3d.extrude("pin", s3d.circle(bore_d), height, both=True), x=pin_x)
    return s3d.join(web, tongue, pin)


def fork_end(part, x, diameter, bore, height, pitch):
    ear = s3d.at(
        s3d.extrude("ear", s3d.circle(diameter), height - pitch, both=True), x=x, z=-pitch / 2
    )
    upper = s3d.transform(s3d.copy(ear), mirror="z")
    part = s3d.join(part, ear, upper)
    part = s3d.hole(part, bore, on=s3d.Frame((x, 0, height / 2)))
    relief = s3d.at(s3d.extrude("relief", s3d.circle(diameter), 2 * pitch - height, both=True), x=x)
    return s3d.cut(part, relief)
