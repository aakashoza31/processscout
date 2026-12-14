import math

import sand3d as s3d


def lego_brick_assembly():
    fixed_bricks = fixed_bricks_body()
    turning_brick = brick(fixed_bricks, "turning_brick", x=-0.23, y=-29.98, z=30.39, ry=-5)
    return s3d.assembly("lego_brick_assembly", fixed_bricks, turning_brick)


def brick(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turning_brick = s3d.at(turning_brick_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", turning_brick, frame, kind="continuous")
    return turning_brick


def fixed_bricks_body():
    lego_brick_1 = s3d.transform(lego_brick("lego_brick_1"), x=28.8, y=0.02, z=42.72, ry=-5)
    lego_brick_2 = s3d.transform(lego_brick("lego_brick_2"), x=30.98, y=0.02, z=17.82, ry=-5)
    return s3d.group("fixed_bricks", lego_brick_1, lego_brick_2)


def turning_brick_body(name):
    lego_brick_piece = s3d.transform(lego_brick(f"{name}_piece"), x=-30, y=30, z=9.75)
    return s3d.group(name, lego_brick_piece)


def lego_brick(name, w=60, d=60, h=30.5, wall=1, stud_d=13, stud_h=5, mark_h=0.5):
    pitch = w / 3
    bottom = -h / 2
    body_h = h - stud_h - mark_h
    roof = bottom + body_h
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d), body_h), z=bottom)
    body = s3d.shell(body, wall, open="bottom")
    body = add_studs(body, stud_d, stud_h, pitch, roof, wall)
    return body


def add_studs(body, diameter, height, pitch, roof, wall):
    frames = s3d.grid(3, 3, pitch, pitch)
    studs = s3d.at(s3d.cylinder("stud", diameter, height), on=frames, z=roof)
    body = s3d.join(body, studs)
    bore_frames = s3d.grid(3, 3, pitch, pitch, on=s3d.Frame((0, 0, roof - wall), (0, 0, -1)))
    return s3d.hole(body, diameter - 2 * wall, depth=height, on=bore_frames)
