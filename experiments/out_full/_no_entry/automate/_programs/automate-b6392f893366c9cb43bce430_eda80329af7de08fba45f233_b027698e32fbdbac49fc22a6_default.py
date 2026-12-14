import math
import sand3d as s3d


def door_hinge():
    fixed_leaf = fixed_leaf_body()
    swinging_leaf = hinge_leaf(fixed_leaf, "swinging_leaf", x=-0.53, y=3.12, z=15.05)
    pin_carrier = carrier(swinging_leaf, "pin_carrier", z=13.98)
    return s3d.assembly("door_hinge", fixed_leaf, swinging_leaf, pin_carrier)


def hinge_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    leaf = s3d.at(swinging_leaf_body(name), on=frame)
    s3d.joint(f"{name}_spin", leaf, frame, kind="continuous")
    return leaf


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin = s3d.at(pin_carrier_body(name), on=frame)
    s3d.joint(f"{name}_slide", pin, frame, kind="prismatic", range=(-4, 0))
    return pin


def fixed_leaf_body():
    piece = right_hinge_leaf("fixed_leaf_piece")
    piece = s3d.transform(piece, x=-6.79, y=-0.02, z=10.05, rz=26.58)
    return s3d.group("fixed_leaf", piece)


def swinging_leaf_body(name):
    piece = left_hinge_leaf(f"{name}_piece")
    piece = s3d.transform(piece, x=7.01, z=-5, rz=180)
    return s3d.group(name, piece)


def pin_carrier_body(name):
    piece = hinge_pin(f"{name}_piece")
    piece = s3d.transform(piece, y=0, z=-12.5, rx=90)
    return s3d.group(name, piece)


def left_hinge_leaf(name, w=16.01, t=2, h=20, pin_d=2, bore_d=1.5, knuckle_l=5, pitch=10):
    neck_w = w - 3 * pin_d - 0.01
    neck_x = -(w - neck_w) / 2
    leaf = s3d.at(s3d.extrude(name, s3d.rect(neck_w, t), h, both=True), x=neck_x)
    outer_x = w / 2 - pin_d / 2
    inner_x = pin_d / 2
    barrel = s3d.cylinder("barrel", pin_d, knuckle_l)
    s3d.hole(barrel, bore_d, on=(0, 0))
    for_x = w / 2 - pin_d
    tab = s3d.at(s3d.extrude("web", s3d.rect(for_x, t), knuckle_l, both=True), x=(inner_x + outer_x) / 2)
    upper = s3d.at(s3d.copy(tab), z=pitch * 0.75)
    lower = s3d.at(s3d.copy(tab), z=-pitch * 0.25)
    low_inner = s3d.at(s3d.copy(tab), x=inner_x / 2, z=-pitch * 0.75)
    high_inner = s3d.at(s3d.copy(tab), x=inner_x / 2, z=pitch * 0.25)
    outer = s3d.at(s3d.copy(barrel), x=outer_x, z=pitch * 0.75 - knuckle_l / 2)
    outer2 = s3d.at(s3d.copy(barrel), x=outer_x, z=-pitch * 0.25 - knuckle_l / 2)
    inner = s3d.at(s3d.copy(barrel), x=inner_x, z=-pitch * 0.75 - knuckle_l / 2)
    inner2 = s3d.at(s3d.copy(barrel), x=inner_x, z=pitch * 0.25 - knuckle_l / 2)
    s3d.join(leaf, upper, lower, low_inner, high_inner, outer, outer2, inner, inner2)
    return leaf


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(1.5), 25.0, both=True), rx=90)


def right_hinge_leaf(name, width=16.01, depth=2, height=20, bore=1.5, pitch=10):
    left = -width / 2
    tip = width / 2 - depth / 2
    root = tip - pitch / 2
    plate = round_leaf(name, left, root, depth, height)
    plate = s3d.at(plate, z=-height / 2)
    knuckle = round_leaf("knuckle", root - depth / 2, tip, depth, pitch / 2)
    s3d.hole(knuckle, bore, on=(tip, 0))
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, 0, -height / 2 + pitch / 2), normal=(0, -1, 0), up=(0, 0, 1)))
    knuckles = s3d.at(knuckle, on=frames, rx=-90)
    return s3d.join(plate, knuckles)


def round_leaf(name, left, end, thickness, length):
    radius = thickness / 2
    outline = s3d.poly(
        [(left, -radius), (end, -radius), s3d.arc(center=(end, 0), r=radius, start=270, end=450), (left, radius)]
    )
    return s3d.extrude(name, outline, length)
