import math

import sand3d as s3d


def return_spring_alone():
    b0 = return_spring_body()
    return s3d.assembly("return_spring_alone", b0)


def return_spring_body():
    return s3d.group(
        "return_spring_body",
        s3d.transform(return_spring("return_spring"), x=0, y=0, z=6.92, rx=0, ry=0, rz=0),
    )


def return_spring(
    name,
    length=91.96,
    width=48.71,
    height=13.83,
    wire_d=0.5,
    coil_d=6.5,
    turns=20.25,
    hook_length=7,
):
    radius = coil_d / 2
    cx = -length / 2 + radius + wire_d / 2
    cz = height / 2 - radius - wire_d / 2 - wire_d
    span = width - 2 * wire_d
    coil = s3d.wire(name, s3d.helix(coil_d, span / turns, span), wire_d)
    coil = s3d.at(coil, rz=180)
    coil = s3d.transform(coil, rx=-90, x=cx, y=-span / 2, z=cz)
    start = (cx, span / 2, cz + radius)
    end = (length / 2 - hook_length, width / 11, -height / 8)
    tail = s3d.wire("arm", [start, end], wire_d)
    hook = end_loop(end, length / 2 - wire_d / 2, height, wire_d)
    return s3d.join(coil, tail, hook)


def end_loop(end, tip, height, d):
    x, y, z = end
    path = [
        (x, y, z),
        (tip, y - height / 9, z + height / 3),
        (tip, y - height / 9, z - height / 3 - height / 12),
        (x, y, z),
    ]
    return s3d.wire("loop", path, d, fillet=height / 12)
