import math

import sand3d as s3d


def sliding_bolt_alone():
    b0 = sliding_bolt_body()
    return s3d.assembly("sliding_bolt_alone", b0)


def sliding_bolt_body():
    return s3d.group(
        "sliding_bolt_body",
        s3d.transform(sliding_bolt("sliding_bolt"), x=0, y=0, z=23.01, rx=0, ry=0, rz=0),
    )


def sliding_bolt(
    name,
    width=25,
    length=138.3,
    height=46.02,
    relief_start=4.63,
    pin_d=5,
    pin_pitch=15.26,
    pin_y=26.69,
    pin_z=-15.94,
):
    body = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    body = end_relief(body, width, length, height, relief_start)
    pins = s3d.extrude("pins", s3d.circle(pin_d), width / 2)
    pins = s3d.at(pins, on=s3d.grid(1, 2, 0, pin_pitch), ry=90, x=-width / 2, y=pin_y, z=pin_z)
    return s3d.join(body, pins)


def end_relief(body, width, length, height, start):
    tool = s3d.extrude("end_relief", s3d.rect(width / 2, length / 2 - start), height / 2)
    tool = s3d.at(tool, x=-width / 4, y=(length / 2 + start) / 2, z=-height / 2)
    return s3d.cut(body, tool)
