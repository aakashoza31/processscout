import sand3d as s3d
import math


def sliding_rail_fixture():
    fixed_base = fixed_base_body()
    sliding_carriage = carriage(fixed_base, "sliding_carriage", y=2, z=6.3, ry=-90, rz=-90)
    return s3d.assembly("sliding_rail_fixture", fixed_base, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    sliding_carriage = s3d.at(sliding_carriage_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(-8, 4))
    s3d.joint(f"{name}_spin", sliding_carriage, s3d.local(parent, x, y, z, 180, 0, 90), kind="continuous")
    return sliding_carriage


def fixed_base_body():
    leg_1 = s3d.transform(block("leg_1_piece", 0.3, 0.8, 3), x=1.65, y=-4, z=1.5, rx=0, ry=0, rz=0)
    slot_plate = s3d.transform(block("slot_plate_piece", 1.5, 6, 0.2), x=0, y=0, z=6.4, rx=0, ry=0, rz=0)
    slotted_cover_piece = s3d.transform(slotted_cover("slotted_cover_piece"), x=0, y=0, z=5.62, rx=0, ry=0, rz=0)
    leg_2 = s3d.transform(block("leg_2_piece", 0.3, 0.8, 3), x=1.65, y=-2, z=1.5, rx=0, ry=0, rz=0)
    leg_3 = s3d.transform(block("leg_3_piece", 0.3, 0.8, 3), x=-1.65, y=-2, z=1.5, rx=0, ry=0, rz=0)
    base_rail_piece = s3d.transform(base_rail("base_rail_piece"), x=0, y=0, z=4.25, rx=0, ry=0, rz=0)
    leg_4 = s3d.transform(block("leg_4_piece", 0.3, 0.8, 3), x=1.65, y=2, z=1.5, rx=0, ry=0, rz=0)
    leg_5 = s3d.transform(block("leg_5_piece", 0.3, 0.8, 3), x=1.65, y=4, z=1.5, rx=0, ry=0, rz=0)
    leg_6 = s3d.transform(block("leg_6_piece", 0.3, 0.8, 3), x=-1.65, y=-4, z=1.5, rx=0, ry=0, rz=0)
    leg_7 = s3d.transform(block("leg_7_piece", 0.3, 0.8, 3), x=-1.65, y=4, z=1.5, rx=0, ry=0, rz=0)
    leg_8 = s3d.transform(block("leg_8_piece", 0.3, 0.8, 3), x=-1.65, y=2, z=1.5, rx=0, ry=0, rz=0)
    return s3d.group(
        "fixed_base",
        leg_1,
        slot_plate,
        slotted_cover_piece,
        leg_2,
        leg_3,
        base_rail_piece,
        leg_4,
        leg_5,
        leg_6,
        leg_7,
        leg_8,
    )


def sliding_carriage_body(name):
    piece = s3d.transform(actuator_block(f"{name}_piece"), x=0, y=0, z=-1, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def actuator_block(name):
    return block(name, 1.5, 1.5, 2)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def slotted_cover(name, width=3.6, length=13.4, height=1.75, sheet=0.2, slot_width=1.5, slot_length=6.0):
    top_z = height / 2 - sheet / 2
    top = s3d.at(s3d.extrude("top", s3d.rect(width, length - sheet), sheet, both=True), z=top_z)
    opening = s3d.at(s3d.extrude("slot", s3d.rect(slot_width, slot_length), sheet + 1, both=True), z=top_z)
    s3d.cut(top, opening)
    drop = height - sheet
    flange = s3d.extrude("return", s3d.rect(width, sheet), drop)
    low_z = -height / 2
    left = s3d.at(s3d.copy(flange), y=-length / 2 + sheet / 2, z=low_z)
    right = s3d.at(flange, y=length / 2 - sheet / 2, z=low_z)
    return s3d.join(top, left, right)


def base_rail(name, w=3.6, length=13, h=3.3, shaft_d=0.8, shaft_l=0.68, shaft_pitch=10):
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    body = s3d.at(body, z=shaft_l / 2)
    shafts = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), on=s3d.grid(1, 2, 0, shaft_pitch), z=-h / 2 - shaft_l / 2)
    s3d.join(body, shafts)
    return body
