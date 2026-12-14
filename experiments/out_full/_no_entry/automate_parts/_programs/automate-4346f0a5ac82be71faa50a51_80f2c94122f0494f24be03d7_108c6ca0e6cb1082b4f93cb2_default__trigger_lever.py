import math

import sand3d as s3d


def trigger_lever_alone():
    b0 = trigger_lever_body()
    return s3d.assembly("trigger_lever_alone", b0)


def trigger_lever_body():
    return s3d.group(
        "trigger_lever_body",
        s3d.transform(trigger_lever("trigger_lever"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def trigger_lever(
    name,
    width=9.8,
    length=25,
    height=20,
    foot_width=5.8,
    thickness=6,
    fork_wall=1.8,
    fork_bottom=-0.1,
    slot_floor=2.9,
    bore=3,
    pin_height=7.5,
    hole_pitch=5,
    end_margin=4,
):
    low = -height / 2
    rear = -(length - thickness) / 2
    foot_top = low + thickness
    foot = s3d.at(s3d.extrude(name, s3d.rect(foot_width, length), thickness), z=low)
    stem = s3d.at(
        s3d.extrude("stem", s3d.rect(foot_width, thickness), fork_bottom - foot_top),
        y=rear,
        z=foot_top,
    )
    head = s3d.at(
        s3d.extrude("fork", s3d.rect(width, thickness), height / 2 - fork_bottom),
        y=rear,
        z=fork_bottom,
    )
    part = s3d.join(foot, stem, head)
    part = fork_opening(part, width - 2 * fork_wall, thickness, rear, slot_floor, height / 2)
    part = drill_pins(part, bore, width, rear, low + thickness / 2, pin_height)
    frames = s3d.grid(
        2,
        1,
        hole_pitch,
        on=s3d.Frame((0, length / 2 - end_margin - hole_pitch / 2, foot_top)).turn(rz=90),
    )
    s3d.hole(part, bore, on=frames, depth=thickness)
    return part


def fork_opening(part, gap, depth, y, floor, top):
    tool = s3d.at(s3d.extrude("fork opening", s3d.rect(gap, depth), top - floor), y=y, z=floor)
    return s3d.cut(part, tool)


def drill_pins(part, diameter, width, y, lower, upper):
    s3d.hole(part, diameter, on=s3d.Frame((width / 2, y, lower), normal=(1, 0, 0)))
    s3d.hole(part, diameter, on=s3d.Frame((width / 2, y, upper), normal=(1, 0, 0)))
    return part
