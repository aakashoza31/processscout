import math

import sand3d as s3d


def m3_button_head_screw_alone():
    b0 = m3_button_head_screw_body()
    return s3d.assembly("m3_button_head_screw_alone", b0)


def m3_button_head_screw_body():
    return s3d.group(
        "m3_button_head_screw_body",
        s3d.transform(
            m3_button_head_screw("m3_button_head_screw"), x=0, y=0, z=2.85, rx=0, ry=0, rz=0
        ),
    )


def m3_button_head_screw(
    name,
    shaft_d=3,
    shaft_l=7.7,
    head_d=5.7,
    sphere_d=6.35,
    collar_t=0.25,
    head_front=-4.64,
    shoulder=-2.99,
    sphere_center=-1.84,
    socket_flat=2,
    socket_depth=1.2,
    tip_bevel=0.3,
    socket_mouth=2.41,
):
    shaft = s3d.at(s3d.cylinder(name, shaft_d, shaft_l + tip_bevel), z=shoulder)
    s3d.chamfer(shaft, tip_bevel, edges="top", angle=45)
    head = button_cap(head_d, sphere_d, sphere_center, head_front, shoulder - collar_t)
    collar = s3d.at(s3d.cylinder("collar", head_d, collar_t), z=shoulder - collar_t)
    part = s3d.join(shaft, head, collar)
    hex_socket(part, socket_flat, socket_depth, head_front, socket_mouth)
    return s3d.transform(part, ry=90)


def button_cap(diameter, sphere_diameter, center, front, rear):
    cap = s3d.at(s3d.sphere("button", sphere_diameter), z=center - sphere_diameter / 2)
    limit = s3d.at(s3d.box("cap limits", diameter, diameter, rear - front), z=front)
    return s3d.intersect(cap, limit)


def hex_socket(part, flats, depth, front, mouth):
    face = s3d.Frame((0, 0, front), normal=(0, 0, -1))
    s3d.hole(part, flats, depth=depth, csk=(mouth, 90), on=face)
    s3d.pocket(part, s3d.polygon(6, flats / (3**0.5 / 2)), depth=depth, on=face)
