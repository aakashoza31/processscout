import sand3d as s3d
import math


def garden_shed():
    shed_structure = shed_structure_body()
    door_leaf = leaf(shed_structure, "door_leaf", x=49.34, y=-14.27, z=34.98)
    return s3d.assembly("garden_shed", shed_structure, door_leaf)


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    door_leaf = s3d.at(door_leaf_body(name), on=frame)
    s3d.joint(f"{name}_spin", door_leaf, frame, kind="continuous")
    return door_leaf


def shed_structure_body():
    shed_piece = shed("shed_structure_piece")
    shed_piece = s3d.transform(shed_piece, x=-0.04, y=-0.02, z=54.98, rx=0, ry=0, rz=0)
    return s3d.group("shed_structure", shed_piece)


def door_leaf_body(name):
    door_leaf_piece = door(f"{name}_piece")
    door_leaf_piece = s3d.transform(door_leaf_piece, x=8.83, y=9.19, z=0, rx=0, ry=0, rz=34.85)
    return s3d.group(name, door_leaf_piece)


def shed(
    name,
    width=150,
    depth=150,
    height=110,
    wall=5,
    span=85,
    length=100,
    eave=65,
    window_w=30,
    window_h=20,
    door_w=25,
    door_h=50,
):
    floor = wall * 2
    bottom = -height / 2 + floor
    cx = -0.63
    cy = -1.01
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth), floor), z=-height / 2)
    panel = s3d.at(s3d.extrude("side", s3d.rect(length, wall), eave), x=cx, y=cy - span / 2 + wall / 2, z=bottom)
    panel = windows(
        panel,
        window_w,
        window_h,
        length / 2 - wall / 2,
        s3d.Frame((cx, cy - span / 2, bottom + eave - window_h), normal=(0, -1, 0)),
        wall,
    )
    twin = s3d.transform(s3d.copy(panel), y=2 * cy, mirror="y")
    outline = s3d.poly([(-span / 2, 0), (span / 2, 0), (span / 2, eave), (0, height - floor), (-span / 2, eave)])
    end = s3d.at(s3d.extrude("gable", outline, wall), rx=90, rz=90, x=cx - length / 2, y=cy, z=bottom)
    opposite = s3d.transform(s3d.copy(end), x=2 * cx, mirror="x")
    opposite = s3d.pocket(
        opposite,
        s3d.rect(door_w, door_h),
        depth=wall * 2,
        on=s3d.Frame((cx + length / 2, cy, bottom + door_h / 2), normal=(1, 0, 0)),
    )
    return s3d.join(base, panel, twin, end, opposite)


def windows(ob, w, h, pitch, frame, t):
    return s3d.pocket(ob, s3d.rect(w, h), depth=t * 2, on=s3d.grid(2, 1, pitch, on=frame))


def door(name):
    return s3d.extrude(name, s3d.rect(25.0, 5.0), 50.0, both=True)
