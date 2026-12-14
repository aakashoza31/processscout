import math

import sand3d as s3d


def rear_shell_alone():
    b0 = rear_shell_body()
    return s3d.assembly("rear_shell_alone", b0)


def rear_shell_body():
    return s3d.group(
        "rear_shell_body",
        s3d.transform(rear_shell("rear_shell"), x=0, y=0, z=13.02, rx=0, ry=0, rz=0),
    )


def rear_shell(
    name,
    length=15.88,
    diameter=26.04,
    entry_d=21,
    entry_depth=3.8,
    socket_depth=5,
    socket_flat=14.72,
    bore_d=4,
):
    radius = diameter / 2
    dome_length = length + bore_d / 20
    outer = s3d.at(s3d.sphere(name, diameter), z=-radius)
    outer = s3d.scale(outer, (dome_length / radius, 1, 1))
    outer = s3d.transform(outer, x=-length / 2)
    clip = s3d.extrude("trim", s3d.rect(length, diameter), diameter, both=True)
    part = s3d.intersect(outer, clip)
    part = rear_socket(
        part,
        length=length,
        entry_d=entry_d,
        entry_depth=entry_depth,
        socket_depth=socket_depth,
        socket_flat=socket_flat,
    )
    part = s3d.hole(part, bore_d, on=s3d.Frame(origin=(length / 2, 0, 0), normal=(1, 0, 0)))
    return part


def rear_socket(part, *, length, entry_d, entry_depth, socket_depth, socket_flat):
    rear = s3d.Frame(origin=(-length / 2, 0, 0), normal=(-1, 0, 0))
    s3d.hole(part, entry_d, depth=entry_depth, on=rear)
    hexagon = s3d.polygon(6, socket_flat * 2 / (3**0.5))
    s3d.pocket(part, hexagon, depth=entry_depth + socket_depth, on=rear.turn(rz=90))
    return part
