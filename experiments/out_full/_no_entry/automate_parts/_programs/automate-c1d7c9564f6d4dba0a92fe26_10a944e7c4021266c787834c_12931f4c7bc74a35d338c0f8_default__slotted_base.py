import math

import sand3d as s3d


def slotted_base_alone():
    b0 = slotted_base_body()
    return s3d.assembly("slotted_base_alone", b0)


def slotted_base_body():
    return s3d.group(
        "slotted_base_body",
        s3d.transform(slotted_base("slotted_base"), x=0, y=0, z=28, rx=0, ry=0, rz=0),
    )


def slotted_base(
    name,
    length=200,
    width=60,
    height=56,
    floor_t=10,
    rail_w=10,
    rail_start=-40,
    slot_start=-20,
    slot_end=80,
    slot_d=10,
    recess_d=42,
    recess_depth=4,
    pin_d=4,
    pin_length=50,
):
    bottom = -height / 2
    floor_top = bottom + floor_t
    base = s3d.at(s3d.box(name, length, width, floor_t), z=bottom)
    base = add_rails(base, length, width, floor_top, floor_t, rail_w, rail_start)
    base = cut_slot(base, slot_start, slot_end, slot_d, floor_top, floor_t)
    pin_x = -length / 2 + width / 2
    base = recess_bore(base, pin_x, floor_top, recess_d, recess_depth)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_length), x=pin_x, z=floor_top - recess_depth)
    return s3d.join(base, pin)


def add_rails(base, length, width, z, h, w, start):
    rail_length = length / 2 - start
    rail = s3d.at(
        s3d.box("rail", rail_length, w, h), x=(start + length / 2) / 2, y=-(width - w) / 2, z=z
    )
    twin = s3d.transform(s3d.copy(rail), mirror="y")
    return s3d.join(base, rail, twin)


def cut_slot(base, start, end, d, top, depth):
    return s3d.pocket(
        base, s3d.slot(end - start + d, d), depth=depth, on=s3d.Frame(((start + end) / 2, 0, top))
    )


def recess_bore(base, x, top, d, depth):
    return s3d.hole(base, d, depth=depth, on=s3d.Frame((x, 0, top)))
