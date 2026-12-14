import math

import sand3d as s3d


def hinge_leaf_a_alone():
    b0 = hinge_leaf_a_body()
    return s3d.assembly("hinge_leaf_a_alone", b0)


def hinge_leaf_a_body():
    return s3d.group(
        "hinge_leaf_a_body",
        s3d.transform(hinge_leaf_a("hinge_leaf_a"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def hinge_leaf_a(name, width=13.5, thick=3.06, length=50, hole_d=2, pin_d=3, leaf_t=1.56):
    axis_x = -width / 2 + pin_d / 2
    axis_y = -thick / 2 + leaf_t
    leaf_left = axis_x + hole_d
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width / 2 - leaf_left, leaf_t), length, both=True),
        x=(width / 2 + leaf_left) / 2,
        y=axis_y - leaf_t / 2,
    )
    plate = add_knuckles(plate, axis_x, axis_y, pin_d, hole_d, leaf_t, length)
    plate = mounting_pair(
        plate, hole_d, pin_d, width / 2 - pin_d * 2, axis_y, length / 10, length * 0.6
    )
    plate = mounting_pair(
        plate, hole_d, pin_d, width / 2 - pin_d, axis_y, -length / 10, length * 0.6
    )
    return plate


def add_knuckles(plate, x, y, outer, bore, wall, length):
    pitch = length / 2
    span = length / 4
    knuckle = s3d.extrude("knuckle", s3d.circle(outer), span, both=True)
    bridge = s3d.at(
        s3d.extrude("web", s3d.rect(bore, wall), span, both=True), x=bore / 2, y=-wall / 2
    )
    knuckle = s3d.join(knuckle, bridge)
    knuckle = s3d.hole(knuckle, bore)
    knuckle = s3d.at(knuckle, rx=-90)
    copies = s3d.at(
        knuckle,
        on=s3d.grid(
            1, 2, 0, pitch, on=s3d.Frame((x, y, -length / 8), normal=(0, -1, 0), up=(0, 0, 1))
        ),
    )
    return s3d.join(plate, copies)


def mounting_pair(plate, bore, sink, x, y, z, pitch):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, z), normal=(0, 1, 0), up=(0, 0, 1)))
    return s3d.hole(plate, bore, on=frames, csk=(sink, 90))
