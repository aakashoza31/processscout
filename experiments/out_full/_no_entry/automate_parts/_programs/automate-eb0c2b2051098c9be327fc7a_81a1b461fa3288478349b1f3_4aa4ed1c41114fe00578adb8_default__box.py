import math

import sand3d as s3d


def box_alone():
    b0 = box_body()
    return s3d.assembly("box_alone", b0)


def box_body():
    return s3d.group(
        "box_body",
        s3d.transform(box("box"), x=0, y=0, z=22.05, rx=0, ry=0, rz=0),
    )


def box(
    name,
    w=40.64,
    d=43.71,
    h=44.09,
    cup_h=35.56,
    wall=5.08,
    floor=4.07,
    corner_r=11.04,
    tab_w=18.54,
    tab_t=2.28,
    eye_d=3.81,
    bore_d=2.3,
):
    cy = (d - w) / 2
    bottom = -h / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, w, r=corner_r), cup_h), y=cy, z=bottom)
    s3d.pocket(
        body,
        s3d.rect(w - 2 * wall, w - 2 * wall),
        cup_h - floor,
        on=s3d.Frame((0, cy, bottom + cup_h)),
    )
    eye_z = h / 2 - eye_d / 2
    eye_y = cy - w / 2 - tab_t / 2
    return add_hinge(body, tab_w, tab_t, eye_d, bore_d, eye_y, eye_z, bottom)


def add_hinge(body, width, thickness, diameter, bore_d, y, z, base):
    tab = s3d.at(s3d.extrude("tab", s3d.rect(width, thickness), z - base), y=y, z=base)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(diameter), width, both=True), ry=90, y=y, z=z)
    s3d.join(body, tab, eye)
    s3d.hole(body, bore_d, on=s3d.Frame((width / 2, y, z), normal=(1, 0, 0)), depth=width)
    return body
