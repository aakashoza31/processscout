import math

import sand3d as s3d


def hinge_socket_leaf_alone():
    b0 = hinge_socket_leaf_body()
    return s3d.assembly("hinge_socket_leaf_alone", b0)


def hinge_socket_leaf_body():
    return s3d.group(
        "hinge_socket_leaf_body",
        s3d.transform(hinge_socket_leaf("hinge_socket_leaf"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def hinge_socket_leaf(
    name,
    width=36,
    length=50,
    height=12,
    thickness=2,
    bore_d=8,
    hole_d=7,
    knuckle_length=10,
    knuckle_pitch=20,
    spine_x=-5.98,
):
    axis_x = -width / 2 + height / 2
    right_x = width / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(right_x - spine_x, length), thickness),
        x=(right_x + spine_x) / 2,
        z=-height / 2,
    )
    plate = socket_tabs(
        plate, axis_x, spine_x, height, thickness, knuckle_length, knuckle_pitch, bore_d
    )
    mounting_holes(plate, hole_d, height, length)
    return plate


def socket_tabs(plate, axis_x, spine_x, diameter, thickness, length, pitch, bore):
    frames = s3d.grid(1, 2, 0, pitch)
    tab = s3d.extrude("tab", s3d.rect(spine_x - axis_x, length), thickness)
    tabs = s3d.at(tab, on=frames, x=(axis_x + spine_x) / 2, z=-diameter / 2)
    barrel = s3d.extrude("socket", s3d.circle(diameter), length, both=True)
    s3d.hole(barrel, bore)
    barrels = s3d.at(barrel, on=frames, x=axis_x, rx=90)
    return s3d.join(plate, tabs, barrels)


def mounting_holes(plate, diameter, height, length):
    first = s3d.Frame((height - 1, height / 2 - 1, 0))
    second = s3d.Frame((1, -height / 2 - 1, 0))
    s3d.hole(plate, diameter, on=s3d.grid(1, 2, 0, length - 2 * height - 2, on=first))
    s3d.hole(plate, diameter, on=s3d.grid(1, 2, 0, length - 2 * height - 2, on=second))
