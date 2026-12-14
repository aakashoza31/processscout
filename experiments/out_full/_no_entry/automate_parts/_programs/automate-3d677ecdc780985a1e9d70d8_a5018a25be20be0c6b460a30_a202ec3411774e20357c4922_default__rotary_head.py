import math

import sand3d as s3d


def rotary_head_alone():
    b0 = rotary_head_body()
    return s3d.assembly("rotary_head_alone", b0)


def rotary_head_body():
    return s3d.group(
        "rotary_head_body",
        s3d.transform(rotary_head("rotary_head"), x=0, y=0, z=23.75, rx=0, ry=0, rz=0),
    )


def rotary_head(
    name,
    width=31,
    height=47.5,
    body_width=25,
    flange_t=5,
    shaft_d=10,
    shaft_length=12.5,
    port=10,
    pilot=4,
    top_bore=8,
):
    top = height / 2
    body_bottom = -flange_t / 4
    flange_bottom = body_bottom - flange_t
    head = s3d.at(s3d.extrude(name, s3d.rect(body_width, body_width), body_width), z=body_bottom)
    flange = s3d.at(s3d.extrude("flange", s3d.rect(width, width, r=1), flange_t), z=flange_bottom)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_length), z=flange_bottom - shaft_length)
    s3d.chamfer(shaft, 0.5, edges="bottom")
    tang = s3d.at(s3d.box("drive", pilot / 2, pilot / 2, flange_t), z=-top)
    s3d.join(head, flange, shaft, tang)
    radial_ports(head, body_width, port, pilot, top - body_width / 2 - flange_t / 2)
    top_ports(head, top, top_bore, pilot)
    return head


def radial_ports(ob, width, diameter, pilot, z):
    for frame in s3d.ring(4, width / 2, on=s3d.Frame((0, 0, z))):
        face = frame.turn(ry=90)
        s3d.hole(ob, diameter, depth=5, on=face)
        s3d.hole(ob, pilot, depth=width / 2, on=face)


def top_ports(ob, top, diameter, pilot):
    frame = s3d.Frame((0, 0, top)).turn(rz=36.87)
    s3d.hole(ob, diameter, depth=pilot, on=s3d.grid(2, 1, 10, on=frame))
    s3d.hole(ob, pilot, depth=pilot * 2, on=s3d.grid(2, 1, 10, on=frame))
