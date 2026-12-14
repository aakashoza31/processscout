import math
import sand3d as s3d


def mechanical_pencil():
    pencil_housing = pencil_housing_body()
    lead_carriage = lead_mechanism(pencil_housing, "lead_carriage", x=3.13, y=0.04, z=32.27)
    return s3d.assembly("mechanical_pencil", pencil_housing, lead_carriage, lead_carriage=lead_carriage)


def lead_mechanism(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lead_carriage = s3d.at(lead_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", lead_carriage, frame, kind="prismatic", range=(-14.3, 14.3))
    return lead_carriage


def pencil_housing_body():
    pocket_clip_piece = s3d.transform(pocket_clip("pencil_housing_pocket_clip"), x=-4.67, y=-0.09, z=27.46)
    pencil_barrel_piece = s3d.transform(pencil_barrel("pencil_housing_pencil_barrel"), x=3.13, y=0.04, z=44.54)
    nose_sleeve_piece = s3d.transform(
        nose_sleeve("pencil_housing_nose_sleeve"), x=3.13, y=0.04, z=95.97, rx=180, rz=180
    )
    rear_grip_piece = s3d.transform(rear_grip("pencil_housing_rear_grip"), x=3.13, y=0.04, z=102.97)
    return s3d.group("pencil_housing", pocket_clip_piece, pencil_barrel_piece, nose_sleeve_piece, rear_grip_piece)


def lead_carriage_body(name):
    lead_carriage_lead_clutch = s3d.transform(lead_clutch(f"{name}_lead_clutch"), z=-11.4)
    lead_carriage_lead_chuck = s3d.transform(lead_chuck(f"{name}_lead_chuck"), z=-20.59)
    lead_carriage_pencil_lead = s3d.transform(pencil_lead(f"{name}_pencil_lead"), z=55.23)
    return s3d.group(name, lead_carriage_lead_clutch, lead_carriage_lead_chuck, lead_carriage_pencil_lead)


def pocket_clip(name, length=42.92, width=4.112, gauge=1.6, bend=7.017):
    h = length / 2
    return s3d.loft(
        name,
        clip_section(-h, gauge * 0.1, width * 0.85, bend * 0.48),
        clip_section(-h * 0.91, gauge, width * 0.95, bend * 0.36),
        clip_section(-h * 0.85, gauge, width, bend * 0.05),
        clip_section(-h * 0.65, gauge, width, -bend * 0.31),
        clip_section(-h * 0.45, gauge, width, -bend * 0.39),
        clip_section(-h * 0.20, gauge, width, -bend * 0.33),
        clip_section(0, gauge, width, -bend * 0.21),
        clip_section(h * 0.40, gauge, width, bend * 0.06),
        clip_section(h * 0.70, gauge, width, bend * 0.22),
        clip_section(h * 0.90, gauge, width, bend * 0.20),
        clip_section(h * 0.96, gauge * 0.60, width * 0.85, bend * 0.17),
        clip_section(h, gauge * 0.1, width * 0.1, bend * 0.16),
    )


def clip_section(z, gauge, width, x):
    return s3d.station(z, gauge, width, x=x, n=1.5)


def pencil_barrel(name, diameter=10.2, length=79.26, bore=8.5):
    barrel = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(barrel, bore)
    return barrel


def lead_clutch(name, body_d=7, shoulder_d=7.96, lower_h=14.8, upper_h=8):
    lower = s3d.at(s3d.extrude("lower", s3d.circle(body_d), lower_h, both=True), z=-4)
    upper = s3d.at(s3d.extrude("upper", s3d.circle(shoulder_d), upper_h, both=True), z=7.4)
    return s3d.join(lower, upper)


def lead_chuck(name, d=7.96, h=23.4):
    t = (d - 7.1) / 2
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, 7.1, depth=h - 9.5, on=s3d.local(body, z=4.74))
    s3d.fillet(body, 2, edges="bottom")
    return body


def pencil_lead(
    name,
    shaft_d=5,
    shaft_l=90.5,
    shoulder_d=4,
    shoulder_l=4,
    neck_d=3.5,
    neck_l=6.25,
    tip_d=2.86,
    tip_l=5.5,
    point_h=3.46,
):
    body = s3d.at(s3d.cylinder("main_shaft", shaft_d, shaft_l), z=-9.48 - shaft_l / 2)
    shoulder = s3d.at(s3d.cylinder("shoulder", shoulder_d, shoulder_l), z=37.77 - shoulder_l / 2)
    neck = s3d.at(s3d.cylinder("neck", neck_d, neck_l), z=43.15 - neck_l / 2)
    tipbase = s3d.at(s3d.cylinder("tipbase", tip_d, tip_l), z=49.02 - tip_l / 2)
    tip = s3d.at(s3d.cone("tip", tip_d, point_h, d2=0.06), z=51.77)
    s3d.join(body, shoulder, neck, tipbase, tip)
    return body


def nose_sleeve(name, length=86, outer_d=9.5, upper_d=8.5):
    middle_len = 39.8
    upper_len = 30.2
    tip_len = length - middle_len - upper_len
    lower = s3d.at(s3d.cone("lower", outer_d, tip_len, d2=2.2), z=0)
    body = s3d.at(s3d.cylinder("body", outer_d, middle_len), z=tip_len)
    top = s3d.at(s3d.cylinder("top", upper_d, upper_len), z=tip_len + middle_len)
    part = s3d.join(lower, body, top)
    lower_bore = s3d.at(s3d.cylinder("lower_bore", 8.5, middle_len), z=tip_len)
    upper_bore = s3d.at(s3d.cylinder("upper_bore", 8, upper_len), z=tip_len + middle_len)
    s3d.cut(part, lower_bore, upper_bore)
    return s3d.at(part, z=-43)


def rear_grip(name, outer_d=11, bore_d=9, length=38):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(body, bore_d)
    return body
