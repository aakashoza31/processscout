import math

import sand3d as s3d


def left_support_handle_alone():
    b0 = left_support_handle_body()
    return s3d.assembly("left_support_handle_alone", b0)


def left_support_handle_body():
    return s3d.group(
        "left_support_handle_body",
        s3d.transform(
            left_support_handle("left_support_handle"), x=0, y=0, z=543.48, rx=0, ry=0, rz=0
        ),
    )


def left_support_handle(
    name,
    width=235.17,
    depth=439.82,
    height=1086.96,
    rod_d=25,
    bore_d=22,
    bend_r=100,
    foot_length=100,
    grip_length=107.5,
):
    x = width / 2 - rod_d - 2.745
    y = (depth - rod_d) / 2
    z = height / 2 - rod_d
    bottom = -height / 2
    path = [
        (x, -y, bottom),
        (x, -y, bottom + foot_length),
        (x, y, z),
        (x - bend_r - grip_length, y, z),
    ]
    return bent_tube(name, path, rod_d, bore_d, bend_r)


def bent_tube(name, path, diameter, bore, radius):
    tube = s3d.wire(name, path, diameter, fillet=radius)
    return s3d.shell(tube, (diameter - bore) / 2, open="start end")
