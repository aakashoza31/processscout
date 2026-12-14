import sand3d as s3d
import math


def electrical_connector():
    housing = housing_body()
    switch_carrier = carrier(housing, "switch_carrier", x=3.91, y=-3.93, z=5.13, rx=-90, rz=-90)
    return s3d.assembly("electrical_connector", housing, switch_carrier)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    switch_carrier = s3d.at(switch_carrier_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", switch_carrier, frame, kind="prismatic", range=(-16.3, 8.4))
    s3d.joint(f"{name}_spin", switch_carrier, frame_2, kind="continuous")
    return switch_carrier


def housing_body():
    connector_housing_piece = connector_housing("housing_piece")
    connector_housing_piece = s3d.transform(connector_housing_piece, x=-0.03, y=2.99, z=5.13)
    return s3d.group("housing", connector_housing_piece)


def switch_carrier_body(name):
    switch_carrier_piece = switch_insert(f"{name}_piece")
    switch_carrier_piece = s3d.transform(switch_carrier_piece, z=-3.04, rx=90)
    return s3d.group(name, switch_carrier_piece)


def connector_housing(
    name,
    w=30.23,
    d=13.84,
    h=10.16,
    body_w=20.32,
    shoulder_y=0.57,
    ear_t=0.41,
    pin_w=1.98,
    pin_t=0.5,
    pin_pitch=4.52,
    pin_z=3.71,
    hole_d=2.54,
):
    back = -d / 2
    body = s3d.at(
        s3d.extrude(name, s3d.rect(body_w, shoulder_y - back), h, both=True),
        y=(shoulder_y + back) / 2,
    )
    rear_relief(body, 13.42, 3.18, 1, back)
    mounting_flange(body, w, body_w, h, ear_t, back, hole_d)
    contacts(body, pin_w, pin_t, pin_pitch, pin_z, shoulder_y, d / 2)
    return body


def rear_relief(ob, width, height, depth, back):
    tool = s3d.at(
        s3d.extrude("rear recess", s3d.rect(width, depth), height, both=True),
        y=back + depth / 2,
    )
    s3d.cut(ob, tool)


def mounting_flange(ob, width, body_width, height, thickness, back, bore):
    profile = s3d.poly(
        [
            (-body_width / 2, -height / 2 + thickness),
            (body_width / 2, -height / 2 + thickness),
            (width / 2, -height / 2 + 1.8),
            (width / 2, height / 2 - 1.8),
            (body_width / 2, height / 2 - thickness),
            (-body_width / 2, height / 2 - thickness),
            (-width / 2, height / 2 - 1.8),
            (-width / 2, -height / 2 + 1.8),
        ],
        fillet=1.6,
    )
    flange = s3d.at(s3d.extrude("flange", profile, thickness), rx=90, y=back + thickness)
    frames = s3d.grid(2, 1, 25.4, on=s3d.Frame((0, back, 0), normal=(0, -1, 0)))
    s3d.hole(flange, bore, on=frames)
    s3d.join(ob, flange)


def contacts(ob, width, thickness, pitch, z_pitch, root, tip):
    pin = s3d.extrude("contact", s3d.rect(width, tip - root), thickness, both=True)
    frames = s3d.grid(4, 2, pitch, 2 * z_pitch, on=s3d.Frame((0, (root + tip) / 2, 0), normal=(0, -1, 0)))
    pin = s3d.at(pin, on=frames, rx=90)
    s3d.join(ob, pin)


def switch_insert(name):
    return s3d.extrude(name, s3d.rect(5.54, 6.08), 3.18, both=True)
