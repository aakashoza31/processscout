import math

import sand3d as s3d


def rear_link_alone():
    b0 = rear_link_body()
    return s3d.assembly("rear_link_alone", b0)


def rear_link_body():
    return s3d.group(
        "rear_link_body",
        s3d.transform(rear_link("rear_link"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def rear_link(name, w=60.88, d=8.74, h=20, bore_d=6.13, pitch=15, web_t=2.46, shoulder_x=20.67):
    eye_x = -w / 2 + d / 2
    pin_x = w / 2 - bore_d / 2
    ear_t = h - pitch
    gap = h - 2 * ear_t
    web = s3d.at(
        s3d.extrude(name, s3d.rect(shoulder_x - eye_x, web_t), h, both=True),
        x=(shoulder_x + eye_x) / 2,
    )
    web = clevis_relief(web, eye_x, d, gap)
    ear = s3d.at(s3d.cylinder("eye", d, ear_t), x=eye_x, z=-h / 2)
    upper = s3d.transform(s3d.copy(ear), mirror="z")
    neck = s3d.at(
        s3d.extrude("neck", s3d.rect(pin_x - shoulder_x, web_t), gap, both=True),
        x=(pin_x + shoulder_x) / 2,
    )
    pin = s3d.at(s3d.extrude("pin", s3d.circle(bore_d), h, both=True), x=pin_x)
    web = s3d.join(web, ear, upper, neck, pin)
    return eye_bore(web, eye_x, bore_d)


def clevis_relief(ob, x, diameter, gap):
    return s3d.hole(ob, diameter, depth=gap, on=s3d.Frame((x, 0, gap / 2)))


def eye_bore(ob, x, diameter):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, 0)))
