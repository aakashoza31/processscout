import math
import sand3d as s3d


def piano_hinge():
    left_leaf_support = left_leaf_support_body()
    hinge_pin_shaft = shaft(left_leaf_support, "hinge_pin_shaft", x=-10, y=-1219.2, z=20.7, rx=-90, ry=1.44)
    right_leaf_panel = hinge_leaf(left_leaf_support, "right_leaf_panel", x=-10, y=1193.8, z=20.7, rx=90, ry=45.04)
    return s3d.assembly("piano_hinge", left_leaf_support, hinge_pin_shaft, right_leaf_panel)


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinge_pin_shaft = s3d.at(hinge_pin_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinge_pin_shaft, frame, kind="continuous")
    return hinge_pin_shaft


def hinge_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_hinge_leaf = s3d.at(right_leaf_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", right_hinge_leaf, frame, kind="continuous")
    return right_hinge_leaf


def left_leaf_support_body():
    left_hinge_leaf_piece = left_hinge_leaf("left_leaf_support_piece")
    left_hinge_leaf_piece = s3d.transform(left_hinge_leaf_piece, x=0.74, y=0, z=20.43, rx=0, ry=1.44, rz=0)
    return s3d.group("left_leaf_support", left_hinge_leaf_piece)


def hinge_pin_shaft_body(name):
    hinge_pin_shaft_piece = hinge_pin(f"{name}_piece")
    hinge_pin_shaft_piece = s3d.transform(hinge_pin_shaft_piece, x=0, y=0, z=1219.2, rx=90, ry=0, rz=0)
    return s3d.group(name, hinge_pin_shaft_piece)


def right_leaf_panel_body(name):
    right_leaf_panel_piece = right_hinge_leaf(f"{name}_piece")
    right_leaf_panel_piece = s3d.transform(right_leaf_panel_piece, x=10.75, y=0, z=1193.8, rx=-90, ry=0, rz=180)
    return s3d.group(name, right_leaf_panel_piece)


def hinge_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4.76), 2438.4, both=True), rx=90)


def left_hinge_leaf(name, w=29.31, length=2438.4, h=7.81):
    t = h / 5.125
    knuckle_d = h
    pitch = length / 48
    sheet_w = w - knuckle_d
    sheet = s3d.at(
        s3d.extrude("leaf sheet", s3d.rect(sheet_w, length), t, both=True),
        x=knuckle_d / 2,
        z=-h / 2 + t / 2,
    )
    rings = s3d.at(s3d.tube("knuckle", knuckle_d, knuckle_d - 2 * t, 25.4), rx=90, x=-10.75, z=0)
    rings = s3d.at(rings, on=s3d.grid(1, 48, 0, pitch))
    s3d.join(sheet, rings)
    return sheet


def right_hinge_leaf(name, w=29.31, length=2438.4, thick=1.524, barrel_d=7.81, pitch=50.8, barrel_len=25.4):
    leaf = s3d.extrude(name, s3d.rect(w, length), thick, both=True)
    leaf = s3d.at(leaf, z=-3.145)
    barrel = s3d.at(s3d.cylinder("barrel", barrel_d, barrel_len), x=10.75, rx=90)
    frames = s3d.grid(1, 48, 0, pitch)
    barrels = s3d.at(barrel, on=frames)
    s3d.join(leaf, barrels)
    return leaf
