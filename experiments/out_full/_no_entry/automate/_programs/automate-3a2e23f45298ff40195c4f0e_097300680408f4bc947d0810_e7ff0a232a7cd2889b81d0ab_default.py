import sand3d as s3d
import math


def piano_hinge():
    fixed_leaf = fixed_leaf_body()
    pin_carrier = carrier(fixed_leaf, "pin_carrier", x=221.06, y=-0.1, z=3.5, rx=-90, ry=6.89, rz=-90)
    moving_leaf = leaf(pin_carrier, "moving_leaf", rz=173.11)
    return s3d.assembly("piano_hinge", fixed_leaf, pin_carrier, moving_leaf)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin_carrier = s3d.at(pin_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pin_carrier, frame, kind="continuous")
    return pin_carrier


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_leaf = s3d.at(moving_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", moving_leaf, frame, kind="continuous")
    return moving_leaf


def fixed_leaf_body():
    hinge_leaf_1 = s3d.transform(hinge_leaf("hinge_leaf_1"), x=-0.02, y=7.81, z=4.46, rx=-6.89, ry=0, rz=180)
    return s3d.group("fixed_leaf", hinge_leaf_1)


def pin_carrier_body(name):
    pin_carrier_piece = s3d.transform(hinge_pin(f"{name}_piece"), x=0, y=0, z=-221.08, rx=0, ry=90, rz=-6.89)
    return s3d.group(name, pin_carrier_piece)


def moving_leaf_body(name):
    moving_leaf_piece = s3d.transform(hinge_leaf(f"{name}_piece"), x=-7.97, y=0, z=-221.08, rx=0, ry=-90, rz=-90)
    return s3d.group(name, moving_leaf_piece)


def hinge_leaf(name, length=442.16, width=22.16, thickness=6.22, pitch=25.33):
    plate_width = width - thickness
    plate = s3d.extrude(name, s3d.rect(length, plate_width), 1.52, both=True)
    plate = s3d.at(plate, y=-11.08 + plate_width / 2, z=-2.35)
    s3d.hole(plate, 3.17, on=s3d.grid(9, 1, 2 * pitch).move(y=-1.58, z=-2.35))
    tube = s3d.extrude(name + "_knuckle", s3d.circle(thickness), pitch * 310 / 360, both=True)
    s3d.hole(tube, 3.17)
    tube = s3d.at(tube, rx=90, y=7.97)
    barrels = s3d.at(tube, on=s3d.grid(18, 1, pitch))
    s3d.join(plate, barrels)
    return plate


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.18), 442.16, both=True), ry=90)
