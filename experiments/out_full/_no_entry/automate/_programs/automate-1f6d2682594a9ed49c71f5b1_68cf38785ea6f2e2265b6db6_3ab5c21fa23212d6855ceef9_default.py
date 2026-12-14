import math
import sand3d as s3d


def interlocking_brick_assembly():
    brick_base = brick_base_body()
    sliding_brick = brick(brick_base, "sliding_brick", x=10.05, y=10, z=20.03, ry=90)
    return s3d.assembly("interlocking_brick_assembly", brick_base, sliding_brick)


def brick(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    sliding_brick = s3d.at(sliding_brick_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", sliding_brick, frame, kind="prismatic", range=(-80, 0))
    s3d.joint(f"{name}_spin", sliding_brick, frame_2, kind="continuous")
    return sliding_brick


def brick_base_body():
    building_brick_1 = s3d.transform(building_brick("building_brick_1"), x=-39.95, z=11.53)
    building_brick_3 = s3d.transform(building_brick("building_brick_3"), x=20.05, z=31.53)
    return s3d.group("brick_base", building_brick_1, building_brick_3)


def sliding_brick_body(name):
    piece = s3d.transform(building_brick(f"{name}_piece"), x=30, y=-10, z=-8.5)
    return s3d.group(name, piece)


def building_brick(name, w=80, d=40, h=23, stud_d=15, stud_h=3, corner_r=2, recess_depth=3.5, rim_r=1):
    pitch = d / 2
    body_h = h - stud_h
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner_r), body_h, both=True), z=-stud_h / 2)
    add_studs(body, stud_d, stud_h, h / 2 - stud_h, pitch, rim_r)
    recesses(body, stud_d, recess_depth, h, pitch)
    return body


def add_studs(body, diameter, height, base_z, pitch, radius):
    stud = s3d.cylinder("stud", diameter, height)
    s3d.fillet(stud, radius, edges="top")
    studs = s3d.at(stud, on=s3d.grid(4, 2, pitch, pitch), z=base_z)
    s3d.join(body, studs)


def recesses(body, diameter, depth, height, pitch):
    underside = s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1))
    s3d.hole(body, diameter, depth=depth, on=s3d.grid(4, 2, pitch, pitch, on=underside))
