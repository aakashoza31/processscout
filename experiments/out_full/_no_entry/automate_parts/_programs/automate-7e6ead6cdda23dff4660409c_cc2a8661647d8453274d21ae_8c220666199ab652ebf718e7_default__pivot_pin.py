import math

import sand3d as s3d


def pivot_pin_alone():
    b0 = pivot_pin_body()
    return s3d.assembly("pivot_pin_alone", b0)


def pivot_pin_body():
    return s3d.group(
        "pivot_pin_body",
        s3d.transform(pivot_pin("pivot_pin"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def pivot_pin(name, body_d=15, body_l=30, shaft_d=10, shaft_l=10, pitch=40):
    body = s3d.at(s3d.extrude("body", s3d.circle(body_d), body_l, both=True), rx=90)
    shafts = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True),
        rx=90,
        on=s3d.grid(1, 2, 0, pitch),
    )
    s3d.join(body, shafts)
    return body
