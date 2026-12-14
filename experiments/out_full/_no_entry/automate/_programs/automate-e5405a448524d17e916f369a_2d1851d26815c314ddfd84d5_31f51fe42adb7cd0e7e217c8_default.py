import math

import sand3d as s3d


def rotary_potentiometer():
    stator = stator_body()
    rotating_member = member(stator, "rotating_member", y=0.5, z=2.9, rx=180, rz=180)
    return s3d.assembly("rotary_potentiometer", stator, rotating_member)


def member(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_member = s3d.at(rotating_member_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_member, frame, kind="continuous")
    return rotating_member


def stator_body():
    hex_mounting_plate_piece = hex_mounting_plate("hex_mounting_plate")
    hex_mounting_plate_piece = s3d.transform(hex_mounting_plate_piece, x=-0.01, y=0.02, z=1.45, rz=-0.71)
    return s3d.group("stator", hex_mounting_plate_piece)


def rotating_member_body(name):
    piece = rotor(f"{name}_piece")
    piece = s3d.transform(piece, z=1.45)
    return s3d.group(name, piece)


def hex_mounting_plate(
    name,
    w=11,
    d=12.04,
    t=2.9,
    plate_t=1.93,
    bore_d=5,
    bore_y=0.48,
    flat_w=5,
    corner_rise=3.57,
    pin_d=1.4,
    pin_l=0.79,
    tip_d=1.04,
    pin_pitch_x=5,
    pin_pitch_y=7.5,
    pin_y=-0.27,
):
    z_top = t / 2
    outline = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2 - corner_rise),
            (flat_w / 2, d / 2),
            (-flat_w / 2, d / 2),
            (-w / 2, d / 2 - corner_rise),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, plate_t), z=z_top - plate_t)
    mounting_bore(plate, bore_d, bore_y)
    pins = locating_pins(pin_d, pin_l, tip_d, t, pin_pitch_x, pin_pitch_y, pin_y)
    return s3d.join(plate, pins)


def mounting_bore(plate, diameter, y):
    return s3d.hole(plate, diameter, on=s3d.Frame((0, y, 0)))


def locating_pins(diameter, length, tip_diameter, height, pitch_x, pitch_y, y):
    bevel = (diameter - tip_diameter) / 2
    pin = s3d.revolve(
        "locating_pin",
        s3d.poly(
            [
                (0, 0),
                (tip_diameter / 2, 0),
                (diameter / 2, bevel),
                (diameter / 2, bevel + length),
                (0, bevel + length),
            ]
        ),
    )
    return s3d.at(pin, on=s3d.grid(2, 2, pitch_x, pitch_y).move(y=y, z=-height / 2))


def rotor(name, d=5, h=2.9, bore_d=4):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore_d)
    cap_cylinder = s3d.extrude("cap", s3d.circle(bore_d), h, both=True)
    cap_clip = s3d.extrude("cap_clip", s3d.rect(d, d), h, both=True)
    cap_clip = s3d.at(cap_clip, y=1 + d / 2)
    cap = s3d.intersect(cap_cylinder, cap_clip)
    s3d.join(body, cap)
    return body
