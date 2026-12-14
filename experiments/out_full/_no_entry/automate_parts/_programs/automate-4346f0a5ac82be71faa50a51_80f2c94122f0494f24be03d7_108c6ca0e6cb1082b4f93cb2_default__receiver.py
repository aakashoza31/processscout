import math

import sand3d as s3d


def receiver_alone():
    b0 = receiver_body()
    return s3d.assembly("receiver_alone", b0)


def receiver_body():
    return s3d.group(
        "receiver_body",
        s3d.transform(receiver("receiver"), x=0, y=0, z=36.05, rx=0, ry=0, rz=0),
    )


def receiver(
    name,
    width=22.11,
    length=230.43,
    height=72.09,
    wall=5,
    floor_z=10,
    bottom_z=-4,
    rail_top=26,
    rear_end=-42,
    rail_end=80,
    rear_slot=-75,
    support_y=-67.63,
    guard_end=-20,
    guard_t=4,
    slot_w=6.2,
    window_end=-53,
    window_top=22,
    support_d=12,
):
    rear_y = -length / 2
    front_y = length / 2
    top = height / 2
    low = -height / 2
    part = s3d.at(
        s3d.box(name, width, front_y - rear_end, floor_z - bottom_z),
        y=(front_y + rear_end) / 2,
        z=bottom_z,
    )
    side = s3d.at(
        s3d.box("rail wall", wall, rail_end - rear_end, rail_top - floor_z),
        x=(width - wall) / 2,
        y=(rail_end + rear_end) / 2,
        z=floor_z,
    )
    s3d.join(part, side, s3d.transform(s3d.copy(side), mirror="x"))
    rear = side_prism(
        "rear",
        [
            (rear_y, top),
            (rear_end, top),
            (rear_end, bottom_z),
            (rear_slot, bottom_z),
            (rear_slot - wall * 3, -22),
            (rear_y + wall * 3, -14),
            (rear_y + wall, -14),
            (rear_y + wall, -10),
            (rear_y, -6),
        ],
        width,
    )
    s3d.join(part, rear)
    slot = s3d.at(
        s3d.box("rear slot", slot_w, rear_end - rear_slot, top - bottom_z + wall),
        y=(rear_end + rear_slot) / 2,
        z=bottom_z,
    )
    window = s3d.at(
        s3d.box("window", width / 2, window_end - rear_slot, window_top - bottom_z),
        x=width / 4,
        y=(window_end + rear_slot) / 2,
        z=bottom_z,
    )
    mouth_end = rear_end + slot_w
    mouth = s3d.at(
        s3d.box("lower mouth", (width + slot_w) / 2, mouth_end - rear_slot, floor_z - bottom_z),
        x=(width - slot_w) / 4,
        y=(mouth_end + rear_slot) / 2,
        z=bottom_z,
    )
    s3d.cut(part, slot, window, mouth)
    support = s3d.at(
        s3d.extrude("support", s3d.slot(width, support_d), bottom_z - low), y=support_y, z=low
    )
    s3d.join(part, support)
    end = s3d.at(s3d.box("front lip", width, wall * 2, wall), y=front_y - wall, z=floor_z)
    s3d.join(part, end)
    guard = side_prism(
        "trigger guard",
        [
            (support_y, low),
            (guard_end, low),
            (wall, bottom_z),
            (wall - guard_t, bottom_z),
            (guard_end - guard_t, low + guard_t),
            (support_y, low + guard_t),
        ],
        wall * 2,
    )
    s3d.join(part, guard)
    drill_details(part, 92.67, -79.83, -35.83, rear_y, rear_end, top, wall)
    return part


def side_prism(name, outline, thickness):
    ob = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    return s3d.at(ob, rx=90, rz=90)


def drill_details(ob, front, rear, forward, rear_y, rear_end, top, wall):
    pin = 3.2
    s3d.hole(ob, 6, on=(0, front))
    s3d.hole(ob, pin, on=s3d.Frame((0, rear, 1), normal=(1, 0, 0)))
    s3d.hole(ob, pin, on=s3d.Frame((0, forward, 1), normal=(1, 0, 0)))
    s3d.hole(ob, pin, on=s3d.Frame((0, rear, 14), normal=(1, 0, 0)))
    s3d.hole(ob, pin, on=s3d.Frame((0, rear_end - pin, top - wall), normal=(1, 0, 0)))
    s3d.hole(ob, wall * 2 + 6, on=s3d.Frame((0, rear_y, -4), normal=(1, 0, 0)))
    s3d.hole(ob, 6.8, on=s3d.Frame((0, -81.45, -15.01), normal=(0, -0.52, -0.86)))
    s3d.hole(ob, 4, on=s3d.Frame((0, -40.83, top)), depth=wall * 2)
