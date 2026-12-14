import math

import sand3d as s3d


def sliding_carriage_alone():
    b0 = sliding_carriage_body()
    return s3d.assembly("sliding_carriage_alone", b0)


def sliding_carriage_body():
    return s3d.group(
        "sliding_carriage_body",
        s3d.transform(sliding_carriage("sliding_carriage"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def sliding_carriage(
    name,
    length=21.95,
    width=9.57,
    height=6.35,
    channel=5.4,
    shelf_bottom=-1.03,
    shelf_top=-0.18,
    bridge_start=4.23,
    bridge_end=5.88,
    key_start=-6.93,
    key_end=-4.27,
    key_width=2.15,
    arch_d=2.24,
    arch_z=1.66,
    trough_d=6,
    trough_z=2.63,
):
    wall = (width - channel) / 2
    rail_h = height / 2 - shelf_bottom
    rail = s3d.at(
        s3d.extrude(name, s3d.rect(length, wall), rail_h), y=-(width - wall) / 2, z=shelf_bottom
    )
    other = s3d.transform(s3d.copy(rail), mirror="y")
    shelf = s3d.at(
        s3d.extrude(
            "shelf", s3d.rect(bridge_start + length / 2, channel), shelf_top - shelf_bottom
        ),
        x=(bridge_start - length / 2) / 2,
        z=shelf_bottom,
    )
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(bridge_end - bridge_start, channel), rail_h),
        x=(bridge_start + bridge_end) / 2,
        z=shelf_bottom,
    )
    bridge = arch_opening(bridge, arch_d, arch_z, key_width, shelf_bottom, bridge_end)
    key = s3d.at(
        s3d.extrude("key", s3d.rect(key_end - key_start, key_width), shelf_bottom + height / 2),
        x=(key_start + key_end) / 2,
        z=-height / 2,
    )
    result = s3d.join(rail, other, shelf, bridge, key)
    return trough(result, trough_d, trough_z, bridge_start + length / 2, -length / 2)


def arch_opening(ob, diameter, center_z, opening_width, bottom, end):
    face = s3d.Frame((end, 0, center_z), normal=(1, 0, 0))
    ob = s3d.hole(ob, diameter, on=face)
    opening_frame = s3d.Frame((end, 0, (center_z + bottom) / 2), normal=(1, 0, 0))
    return s3d.pocket(ob, s3d.rect(opening_width, center_z - bottom), on=opening_frame)


def trough(ob, diameter, center_z, length, start):
    frame = s3d.Frame((start, 0, center_z), normal=(-1, 0, 0))
    return s3d.hole(ob, diameter, depth=length, on=frame)
