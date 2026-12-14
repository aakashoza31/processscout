import math

import sand3d as s3d


def switch_housing_alone():
    b0 = switch_housing_body()
    return s3d.assembly("switch_housing_alone", b0)


def switch_housing_body():
    return s3d.group(
        "switch_housing_body",
        s3d.transform(switch_housing("switch_housing"), x=0, y=0, z=10.25, rx=0, ry=0, rz=0),
    )


def switch_housing(
    name,
    width=42,
    depth=31,
    height=20.5,
    body_d=28,
    rear_width=15,
    base_t=1.5,
    ear_d=7,
    ear_t=0.8,
    screw_d=4.2,
    boss_d=9,
    boss_bore=5,
    boss_y=9.5,
):
    axis_y = depth / 2 - body_d / 2
    bottom = -height / 2 + base_t
    body_h = height - base_t
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h), y=axis_y, z=bottom)
    rear_depth = depth / 2 + axis_y
    rear = s3d.at(
        s3d.extrude("rear", s3d.rect(rear_width, rear_depth), body_h),
        y=axis_y - rear_depth / 2,
        z=bottom,
    )
    flange = s3d.at(
        s3d.extrude("mounting_flange", s3d.slot(width, ear_d), ear_t), y=axis_y, z=bottom
    )
    boss = s3d.at(s3d.cylinder("bottom_boss", boss_d, base_t), y=boss_y, z=-height / 2)
    body = s3d.join(body, rear, flange, boss)
    mounting_bores(body, screw_d, width - ear_d, axis_y, bottom + ear_t, ear_t)
    underside_bore(body, boss_bore, boss_y, -height / 2, base_t)
    return body


def mounting_bores(ob, diameter, pitch, y, z, depth):
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch).move(y=y, z=z), depth=depth)


def underside_bore(ob, diameter, y, z, depth):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, y, z), normal=(0, 0, -1)), depth=depth)
