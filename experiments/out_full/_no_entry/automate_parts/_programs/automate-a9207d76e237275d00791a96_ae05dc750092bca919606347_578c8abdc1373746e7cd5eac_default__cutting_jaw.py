import math

import sand3d as s3d


def cutting_jaw_alone():
    b0 = cutting_jaw_body()
    return s3d.assembly("cutting_jaw_alone", b0)


def cutting_jaw_body():
    return s3d.group(
        "cutting_jaw_body",
        s3d.transform(cutting_jaw("cutting_jaw"), x=0, y=0, z=20.48, rx=0, ry=0, rz=0),
    )


def cutting_jaw(
    name,
    w=56.9,
    t=7.5,
    h=40.95,
    outer_r=25,
    heel_r=10,
    tip_r=5,
    throat_d=31.9,
    pin_d=7,
    vertical_d=6.45,
    ledge_h=20,
):
    low = -h / 2
    high = h / 2
    right = w / 2
    left = -right
    outer_x = right - outer_r
    axis_z = low + outer_r
    heel_x = left + heel_r
    heel_z = low + heel_r
    tip_z = high - tip_r
    inner_x = right - 3 * tip_r
    throat_x = inner_x - throat_d / 2
    ledge_z = low + ledge_h
    entry_angle = 180 + math.degrees(math.asin((axis_z - ledge_z) / (throat_d / 2)))
    entry_x = throat_x - math.sqrt((throat_d / 2) ** 2 - (axis_z - ledge_z) ** 2)
    profile = s3d.poly(
        [
            (left, ledge_z),
            (left, heel_z),
            s3d.arc(center=(heel_x, heel_z), r=heel_r, start=180, end=270),
            (outer_x, low),
            s3d.arc(center=(outer_x, axis_z), r=outer_r, start=270, end=360),
            (right, tip_z),
            s3d.arc(center=(right - tip_r, tip_z), r=tip_r, start=0, end=90),
            (inner_x + tip_r, high),
            s3d.arc(center=(inner_x + tip_r, tip_z), r=tip_r, start=90, end=180),
            (inner_x, axis_z),
            s3d.arc(center=(throat_x, axis_z), r=throat_d / 2, start=360, end=entry_angle),
            (left, ledge_z),
        ]
    )
    jaw = s3d.at(s3d.extrude(name, profile, t, both=True), rx=90)
    jaw = pin_bore(jaw, pin_d, right - tip_r - pin_d / 2 + 0.5, axis_z + pin_d)
    jaw = vertical_bore(jaw, vertical_d, left + tip_r, ledge_z)
    return jaw


def pin_bore(jaw, d, x, z):
    return s3d.hole(jaw, d, on=s3d.Frame((x, 0, z), normal=(0, 1, 0)))


def vertical_bore(jaw, d, x, z):
    return s3d.hole(jaw, d, on=s3d.Frame((x, 0, z)))
