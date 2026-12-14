import math

import sand3d as s3d


def rotor_housing_alone():
    b0 = rotor_housing_body()
    return s3d.assembly("rotor_housing_alone", b0)


def rotor_housing_body():
    return s3d.group(
        "rotor_housing_body",
        s3d.transform(rotor_housing("rotor_housing"), x=0, y=0, z=8.5, rx=0, ry=0, rz=0),
    )


def rotor_housing(
    name,
    diameter=35,
    height=17,
    flange_t=3,
    wall=2,
    outer_width=24.1,
    depth=13,
    notch_d=9,
    slot_d=4,
    slot_pitch=6,
    slot_x=8.05,
    lip=1.5,
):
    base_z = -height / 2 + flange_t
    top_z = height / 2
    ob = s3d.at(s3d.extrude(name, s3d.circle(diameter), flange_t), z=-height / 2)
    side = s3d.at(
        s3d.extrude("side", s3d.rect(wall, depth), height - flange_t),
        x=(outer_width - wall) / 2,
        z=base_z,
    )
    other = s3d.transform(s3d.copy(side), mirror="x")
    front = s3d.at(
        s3d.extrude("front", s3d.rect(outer_width, wall), height - flange_t),
        y=-(depth - wall) / 2,
        z=base_z,
    )
    front = open_bearing(front, notch_d, flange_t / 2, depth, top_z)
    rear = s3d.at(
        s3d.extrude(
            "rear_ledge", s3d.rect(outer_width / 2 + slot_pitch, wall), flange_t + wall / 4
        ),
        x=-outer_width / 4 + slot_pitch / 2,
        y=(depth - wall) / 2,
        z=base_z,
    )
    lip_ob = s3d.at(
        s3d.extrude("lip", s3d.rect(lip, wall), height - flange_t),
        x=-outer_width / 2 + wall + lip / 2,
        y=(depth - wall) / 2,
        z=base_z,
    )
    ob = s3d.join(ob, side, other, front, rear, lip_ob)
    ob = edge_slots(ob, diameter, flange_t, slot_d, slot_pitch, slot_x, -height / 2)
    return ob


def open_bearing(ob, diameter, center_z, depth, top_z):
    frame = s3d.Frame((0, -depth / 2, center_z), (0, -1, 0))
    ob = s3d.hole(ob, diameter, on=frame)
    tool = s3d.at(s3d.extrude("opening", s3d.rect(diameter, depth), top_z - center_z), z=center_z)
    return s3d.cut(ob, tool)


def edge_slots(ob, diameter, thickness, slot_d, pitch, x, bottom):
    tool = s3d.at(
        s3d.extrude("radial_slot", s3d.rect(slot_d, slot_d), thickness),
        on=s3d.ring(4, diameter / 2 - slot_d / 4, start=45),
        z=bottom,
    )
    ob = s3d.cut(ob, tool)
    frame = s3d.Frame((x, pitch + pitch / 4, bottom + thickness)).turn(rz=90)
    return s3d.pocket(ob, s3d.slot(pitch + slot_d, slot_d), depth=thickness, on=frame)
