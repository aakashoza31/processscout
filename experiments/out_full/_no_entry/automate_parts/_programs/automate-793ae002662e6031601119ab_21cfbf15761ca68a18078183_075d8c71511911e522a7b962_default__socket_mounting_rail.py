import math

import sand3d as s3d


def socket_mounting_rail_alone():
    b0 = socket_mounting_rail_body()
    return s3d.assembly("socket_mounting_rail_alone", b0)


def socket_mounting_rail_body():
    return s3d.group(
        "socket_mounting_rail_body",
        s3d.transform(
            socket_mounting_rail("socket_mounting_rail"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def socket_mounting_rail(
    name,
    length=106.4,
    width=38.13,
    height=12.7,
    wall=2,
    corner_d=15.82,
    corner_pitch=14.38,
    socket_pitch=76.2,
    front_corner_y=-11.16,
    spine_start=9.13,
    groove_d=22.23,
    groove_y=28.18,
    slot_length=10.16,
    slot_y=12.94,
):
    spine_depth = width / 2 - spine_start
    rail = s3d.at(
        s3d.extrude(name, s3d.rect(length, spine_depth), height, both=True),
        y=spine_start + spine_depth / 2,
    )
    rail = longitudinal_groove(rail, length, groove_d, groove_y)
    rim = socket_rim("socket_rim", corner_pitch + corner_d, wall, corner_d / 2, height)
    left = s3d.at(rim, x=-socket_pitch / 2, y=front_corner_y + corner_pitch / 2)
    right = s3d.transform(s3d.copy(left), mirror="x")
    rail = s3d.join(rail, left, right)
    rail = mounting_slots(rail, slot_length, wall, socket_pitch / 2, slot_y, height)
    return rail


def socket_rim(name, size, wall, radius, height):
    outer = s3d.extrude(name, s3d.rect(size, size, r=radius), height, both=True)
    return s3d.pocket(
        outer,
        s3d.rect(size - 2 * wall, size - 2 * wall, r=radius - wall),
        depth=height,
        on=outer.face("top"),
    )


def longitudinal_groove(rail, length, diameter, y):
    return s3d.hole(rail, diameter, on=s3d.Frame(origin=(-length / 2, y, 0), normal=(-1, 0, 0)))


def mounting_slots(rail, length, width, pitch, y, height):
    frames = s3d.grid(3, 1, pitch, on=s3d.Frame(origin=(0, y, height / 2)))
    return s3d.pocket(rail, s3d.rect(length, width), depth=height, on=frames)
