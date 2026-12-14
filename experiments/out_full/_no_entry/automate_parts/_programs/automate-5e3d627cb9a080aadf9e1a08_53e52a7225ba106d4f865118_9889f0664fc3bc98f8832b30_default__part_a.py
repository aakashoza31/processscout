import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=165.1, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=63.5,
    d=82.55,
    h=330.2,
    slot_w=25.4,
    groove_w=31.75,
    channel_floor=-76.2,
    cap=12.7,
    pin_d=19.05,
):
    depth = d - pin_d
    center_y = pin_d / 2
    body = s3d.at(s3d.extrude(name, s3d.rect(w, depth), h, both=True), y=center_y)
    body = channel(body, slot_w, depth, h / 2 - cap - channel_floor, center_y, channel_floor)
    body = channel(body, groove_w, groove_w, h / 2 - channel_floor, center_y, channel_floor)
    pin = s3d.at(
        s3d.extrude("pin", s3d.circle(pin_d), pin_d),
        rx=90,
        y=-depth / 2 + center_y,
        z=channel_floor - slot_w,
    )
    return s3d.join(body, pin)


def channel(body, width, depth, height, y, floor):
    tool = s3d.at(s3d.extrude("channel", s3d.rect(width, depth), height), y=y, z=floor)
    return s3d.cut(body, tool)
