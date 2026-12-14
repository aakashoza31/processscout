import math

import sand3d as s3d


def slotted_mounting_plate_alone():
    b0 = slotted_mounting_plate_body()
    return s3d.assembly("slotted_mounting_plate_alone", b0)


def slotted_mounting_plate_body():
    return s3d.group(
        "slotted_mounting_plate_body",
        s3d.transform(
            slotted_mounting_plate("slotted_mounting_plate"), x=0, y=0, z=57.5, rx=0, ry=0, rz=0
        ),
    )


def slotted_mounting_plate(
    name,
    width=249.8,
    thickness=10,
    height=115,
    rib_width=14,
    rib_pitch=90.06,
    rib_center=-11.07,
    rib_top=49.4,
    rib_bottom=-11.3,
    bridge_height=13.9,
    hole_d=8,
    hole_z=-14.6,
):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width, thickness / 2), height, both=True), y=thickness / 4
    )
    plate = mounting_bore(plate, hole_d, rib_center, hole_z)
    bracket = rear_frame(
        rib_width, rib_pitch, rib_center, rib_top, rib_bottom, bridge_height, thickness / 2
    )
    return s3d.join(plate, bracket)


def mounting_bore(plate, diameter, x, z):
    return s3d.hole(plate, diameter, on=s3d.Frame((x, 0, z), normal=(0, -1, 0)))


def rear_frame(w, pitch, center, top, bottom, bridge, depth):
    rib = s3d.extrude("rib", s3d.rect(w, depth), top - bottom, both=True)
    ribs = s3d.at(rib, on=s3d.grid(2, 1, pitch).move(x=center, y=-depth / 2, z=(top + bottom) / 2))
    bar = s3d.at(
        s3d.box("bridge", pitch + w, depth, bridge), x=center, y=-depth / 2, z=top - bridge
    )
    return s3d.join(bar, ribs)
