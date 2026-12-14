import math

import sand3d as s3d


def detent_wheel_alone():
    b0 = detent_wheel_body()
    return s3d.assembly("detent_wheel_alone", b0)


def detent_wheel_body():
    return s3d.group(
        "detent_wheel_body",
        s3d.transform(detent_wheel("detent_wheel"), x=0, y=0, z=0.5, rx=0, ry=0, rz=0),
    )


def detent_wheel(
    name,
    diameter=20,
    thickness=1,
    bore_d=5.4,
    slot_count=12,
    slot_length=3,
    slot_width=1,
    pitch_radius=7.52,
    center_y=0.1,
    notch_d=4,
    notch_y=6.8,
    key_width=0.5,
    key_end=-4.6,
):
    plate = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), y=center_y)
    s3d.hole(plate, bore_d, on=(0, center_y))
    radial_slots(plate, slot_count, pitch_radius, slot_length, slot_width, thickness, center_y)
    open_notch(plate, notch_d, notch_y, diameter, thickness)
    keyway(plate, key_width, key_end, center_y, thickness)
    return plate


def radial_slots(plate, count, radius, length, width, thickness, center_y):
    frames = s3d.ring(count, radius, on=s3d.Frame((0, center_y, thickness)))
    s3d.pocket(plate, s3d.rect(length, width), depth=thickness * 2, on=frames)


def open_notch(plate, diameter, y, outer_d, thickness):
    s3d.hole(plate, diameter, on=(0, y))
    tool = s3d.extrude("notch_opening", s3d.rect(diameter, outer_d - y), thickness * 2, both=True)
    tool = s3d.at(tool, y=(y + outer_d) / 2)
    s3d.cut(plate, tool)


def keyway(plate, width, end, center_y, thickness):
    tool = s3d.extrude("keyway", s3d.rect(width, center_y - end), thickness * 2, both=True)
    s3d.cut(plate, s3d.at(tool, y=(center_y + end) / 2))
