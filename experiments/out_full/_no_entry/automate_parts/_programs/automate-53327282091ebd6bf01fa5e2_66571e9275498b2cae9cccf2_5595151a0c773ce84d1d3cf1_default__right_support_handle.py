import math

import sand3d as s3d


def right_support_handle_alone():
    b0 = right_support_handle_body()
    return s3d.assembly("right_support_handle_alone", b0)


def right_support_handle_body():
    return s3d.group(
        "right_support_handle_body",
        s3d.transform(
            right_support_handle("right_support_handle"), x=0, y=0, z=543.48, rx=0, ry=0, rz=0
        ),
    )


def right_support_handle(
    name,
    width=235.17,
    depth=439.82,
    height=1086.96,
    diameter=25,
    bore=22,
    bend_radius=100,
    foot=100,
    grip=107.5,
):
    x = -89.84
    y = (depth - diameter) / 2
    top = 518.48
    bottom = -height / 2
    path = [(x, -y, bottom), (x, -y, bottom + foot), (x, y, top), (x + bend_radius + grip, y, top)]
    return bent_tube(name, path, diameter, bore, bend_radius)


def bent_tube(name, path, diameter, bore, radius):
    outer = s3d.wire(name, path, diameter, fillet=radius)
    inner = s3d.wire("inside", path, bore, fillet=radius)
    return s3d.cut(outer, inner)
