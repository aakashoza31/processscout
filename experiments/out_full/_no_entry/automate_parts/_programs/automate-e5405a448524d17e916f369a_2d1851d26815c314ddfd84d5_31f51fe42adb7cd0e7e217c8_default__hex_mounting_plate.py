import math

import sand3d as s3d


def hex_mounting_plate_alone():
    b0 = hex_mounting_plate_body()
    return s3d.assembly("hex_mounting_plate_alone", b0)


def hex_mounting_plate_body():
    return s3d.group(
        "hex_mounting_plate_body",
        s3d.transform(hex_mounting_plate("hex_mounting_plate"), x=0, y=0, z=1.45, rx=0, ry=0, rz=0),
    )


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
