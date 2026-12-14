import sand3d as s3d
import math


def ball_joint():
    anchor_pin = anchor_pin_body()
    ball_carrier = carrier(anchor_pin, "ball_carrier", x=-6.05, y=-11.02, z=22.06, rx=90)
    inner_pin = sliding_spinning_pin(ball_carrier, "inner_pin", x=12, z=1.72, rx=180)
    return s3d.assembly("ball_joint", anchor_pin, ball_carrier, inner_pin)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    ball_carrier = s3d.at(ball_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", ball_carrier, frame, kind="prismatic", range=(-3, 3))
    s3d.joint(f"{name}_spin", ball_carrier, frame, kind="continuous")
    return ball_carrier


def sliding_spinning_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    inner_pin = s3d.at(inner_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", inner_pin, frame, kind="prismatic", range=(-3.9, 6.1))
    s3d.joint(f"{name}_spin", inner_pin, frame, kind="continuous")
    return inner_pin


def anchor_pin_body():
    pin_1 = pin("pin_1")
    pin_1 = s3d.transform(pin_1, x=-6.05, y=-1.02, z=22.06, rx=0, ry=0, rz=0)
    return s3d.group("anchor_pin", pin_1)


def ball_carrier_body(name):
    ball_carrier_piece = ball(f"{name}_piece")
    ball_carrier_piece = s3d.transform(ball_carrier_piece, x=6, y=-7.02, z=-10.97, rx=-90, ry=0, rz=0)
    return s3d.group(name, ball_carrier_piece)


def inner_pin_body(name):
    inner_pin_piece = pin(f"{name}_piece")
    inner_pin_piece = s3d.transform(inner_pin_piece, x=0, y=0, z=11.59, rx=90, ry=0, rz=0)
    return s3d.group(name, inner_pin_piece)


def pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.0), 20.0, both=True), rx=90)


def ball(name, d=30, bore_d=2, bore_length=25.07, offset_x=6, offset_z=7.02):
    ob = s3d.at(s3d.sphere(name, d), z=-d / 2)
    drill_bores(ob, bore_d, bore_length, offset_x, offset_z)
    return ob


def drill_bores(ob, d, length, x, z):
    tool = s3d.at(s3d.extrude("bore", s3d.circle(d), length, both=True), rx=90)
    s3d.cut(ob, s3d.at(s3d.copy(tool), x=x, z=z), s3d.at(s3d.copy(tool), x=-x, z=z))
