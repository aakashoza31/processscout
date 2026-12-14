import math

import sand3d as s3d


def output_housing_alone():
    b0 = output_housing_body()
    return s3d.assembly("output_housing_alone", b0)


def output_housing_body():
    return s3d.group(
        "output_housing_body",
        s3d.transform(output_housing("output_housing"), x=0, y=0, z=33.05, rx=0, ry=0, rz=0),
    )


def output_housing(
    name,
    width=75,
    depth=20,
    height=66.1,
    disk_d=56,
    plate_t=5.3,
    center_x=-9.5,
    cheek_d=30,
    cheek_x=7.74,
    cheek_z=5.19,
    shaft_d=15,
    shaft_l=14.86,
    lug_w=18,
    lug_h=10,
    lug_r=3,
    lower_d=8.4,
    lower_z=-28.85,
    hole_d=3.9,
    slot_pitch=10.1,
    slot_z=28.35,
):
    face_y = (depth - plate_t) / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.circle(disk_d), plate_t, both=True), x=center_x, y=face_y, rx=90
    )
    cheek = s3d.at(
        s3d.extrude("cheek", s3d.circle(cheek_d), depth, both=True), x=cheek_x, z=cheek_z, rx=90
    )
    other = s3d.transform(s3d.copy(cheek), mirror="z")
    s3d.join(cheek, other)
    s3d.hole(cheek, disk_d, on=s3d.Frame((center_x, depth / 2, 0), (0, 1, 0)))
    s3d.join(plate, cheek)
    top = s3d.at(
        s3d.extrude("upper_lug", s3d.rect(lug_w, lug_h, r=lug_r), plate_t, both=True),
        x=center_x,
        y=face_y,
        z=height / 2 - lug_h / 2,
        rx=90,
    )
    lower = s3d.at(
        s3d.extrude("lower_lug", s3d.circle(lower_d), plate_t, both=True),
        x=center_x,
        y=face_y,
        z=lower_z,
        rx=90,
    )
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True),
        x=width / 2 - shaft_l / 2,
        y=-plate_t / 2,
        ry=90,
    )
    s3d.join(plate, top, lower, shaft)
    mounting_holes(plate, center_x, depth / 2, hole_d, slot_pitch, slot_z, lower_z)
    return plate


def mounting_holes(ob, cx, y, d, pitch, z, lower_z):
    frame = s3d.Frame((cx, y, z), (0, 1, 0))
    s3d.pocket(ob, s3d.slot(pitch + d, d), on=frame)
    s3d.hole(ob, d, on=s3d.Frame((cx, y, lower_z), (0, 1, 0)))
    return ob
