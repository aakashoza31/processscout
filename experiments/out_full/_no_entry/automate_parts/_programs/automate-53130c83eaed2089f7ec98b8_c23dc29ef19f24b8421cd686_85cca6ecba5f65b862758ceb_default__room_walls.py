import math

import sand3d as s3d


def room_walls_alone():
    b0 = room_walls_body()
    return s3d.assembly("room_walls_alone", b0)


def room_walls_body():
    return s3d.group(
        "room_walls_body",
        s3d.transform(room_walls("room_walls"), x=0, y=0, z=1150, rx=0, ry=0, rz=0),
    )


def room_walls(
    name, w=1700, d=3400, h=2300, wall=150, nib=75, door_w=750, door_h=1950, partition_w=500
):
    room = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    inside = s3d.extrude("inside", s3d.rect(w - 2 * wall, d - 2 * wall), h, both=True)
    room = s3d.cut(room, inside)
    left = partition("left_nib", nib, 2 * wall, h, -w / 2 + wall + nib / 2, 0)
    right = partition(
        "right_nib", partition_w + nib, 2 * wall, h, w / 2 - wall - (partition_w + nib) / 2, 0
    )
    back = partition(
        "back_partition",
        partition_w,
        d / 2 - 2 * wall,
        h,
        w / 2 - wall - partition_w / 2,
        (d / 2) / 2,
    )
    room = s3d.join(room, left, right, back)
    doorway = s3d.Frame(
        (w / 2, -wall * 2 - door_w / 2, -h / 2 + door_h / 2), normal=(1, 0, 0), up=(0, 0, 1)
    )
    room = s3d.pocket(room, s3d.rect(door_w, door_h), depth=wall, on=doorway)
    return room


def partition(name, width, depth, height, x, y):
    return s3d.at(s3d.extrude(name, s3d.rect(width, depth), height, both=True), x=x, y=y)
