import math

import sand3d as s3d


def nema17_stepper_alone():
    b0 = nema17_stepper_body()
    return s3d.assembly("nema17_stepper_alone", b0)


def nema17_stepper_body():
    return s3d.group(
        "nema17_stepper_body",
        s3d.transform(nema17_stepper("nema17_stepper"), x=0, y=0, z=29, rx=0, ry=0, rz=0),
    )


def nema17_stepper(
    name,
    width=42,
    depth=44,
    height=58,
    cap_h=10,
    rear_h=12,
    corner_d=6.35,
    rear_corner_d=10.16,
    boss_d=22,
    boss_h=2,
    shaft_d=5,
    shaft_h=22,
    hole_d=3,
    hole_pitch=31,
    hole_depth=4,
    lip_h=3.12,
):
    shift = (depth - width) / 2
    bottom = -height / 2
    top = height / 2 - shaft_h - boss_h
    middle_h = top - bottom - cap_h - rear_h
    rear = s3d.at(
        s3d.extrude(name, s3d.rect(width, width, r=rear_corner_d / 2), rear_h), y=shift, z=bottom
    )
    middle = s3d.at(
        s3d.extrude("core", s3d.rect(width, width, chamfer=rear_corner_d / 2), middle_h),
        y=shift,
        z=bottom + rear_h,
    )
    cap = s3d.at(
        s3d.extrude("front", s3d.rect(width, width, r=corner_d / 2), cap_h), y=shift, z=top - cap_h
    )
    body = s3d.join(rear, middle, cap)
    body = mounting_holes(body, hole_d, hole_pitch, hole_depth, shift, top)
    boss = s3d.at(s3d.cylinder("register", boss_d, boss_h), y=shift, z=top)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_h), y=shift, z=top + boss_h)
    lip = s3d.at(
        s3d.box("connector", boss_d / 2, depth - width, lip_h),
        y=-depth / 2 + (depth - width) / 2,
        z=bottom,
    )
    return s3d.join(body, boss, shaft, lip)


def mounting_holes(body, diameter, pitch, depth, shift, top):
    return s3d.hole(
        body, diameter, depth=depth, on=s3d.grid(2, 2, pitch, pitch).move(y=shift, z=top)
    )
