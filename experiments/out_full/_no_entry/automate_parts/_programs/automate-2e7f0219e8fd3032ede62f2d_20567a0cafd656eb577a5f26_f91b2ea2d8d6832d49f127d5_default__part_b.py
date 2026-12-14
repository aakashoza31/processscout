import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=9.63, rx=0, ry=0, rz=0),
    )


def part_b(name, w=63.5, d=63.5, t=19.05, step=12.7, bore_d=3.17, sphere_d=22.86, bevel=2.54):
    outline = s3d.poly(
        [
            (-w / 2 + bevel, -d / 2),
            (w / 2 - bevel, -d / 2),
            (w / 2, -d / 2 + bevel),
            (w / 2, d / 2 - step),
            (w / 2 - step, d / 2),
            (-w / 2 + step, d / 2),
            (-w / 2, d / 2 - step),
            (-w / 2, -d / 2 + bevel),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    envelope = s3d.copy(plate)
    s3d.chamfer(plate, bevel, edges="bottom")
    rear = s3d.at(
        s3d.box("rear relief", w + step, step * 1.5, step), y=-d / 2 + step * 0.75, z=-t / 2 + t / 3
    )
    plate = s3d.cut(plate, rear)
    ear = rear_ear(step, step * 0.75, bevel)
    ear = s3d.at(ear, x=w / 2 - step / 2, y=-d / 2 + step * 0.75, z=-t / 2 + t / 3)
    pad = s3d.at(
        s3d.box("raised ledge", step, step * 0.75, t / 6),
        x=w / 2 - step / 2,
        y=-d / 2 + step * 1.125,
        z=-t / 6,
    )
    ear = s3d.join(ear, pad)
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    ears = s3d.join(ear, twin)
    ears = s3d.intersect(ears, envelope)
    plate = s3d.join(plate, ears)
    plate = ball_pocket(plate, sphere_d, t / 2, d / 2 - step, sphere_d / 6)
    return cross_bores(plate, bore_d, w - step, -d / 2 + step * 0.375, t / 4, step)


def rear_ear(width, depth, bevel):
    profile = s3d.poly(
        [
            (-width / 2, 0),
            (width / 2, 0),
            (width / 2, width - bevel),
            (width / 2 - bevel, width),
            (-width / 2, width),
        ]
    )
    ear = s3d.at(s3d.extrude("ear", profile, depth), rx=90)
    cutter = s3d.extrude(
        "rear bevel",
        s3d.poly([(-depth, width - bevel), (-depth, width), (-depth + bevel, width)]),
        width * 2,
        both=True,
    )
    cutter = s3d.at(cutter, rx=90, rz=90)
    return s3d.cut(ear, cutter)


def ball_pocket(ob, diameter, height, y, flat):
    tool = s3d.at(s3d.sphere("ball pocket", diameter), y=y, z=height - diameter / 2)
    limit = s3d.at(
        s3d.box("flat limit", diameter * 2, diameter * 2, diameter * 2),
        x=flat - diameter,
        y=y,
        z=height - diameter,
    )
    tool = s3d.intersect(tool, limit)
    return s3d.cut(ob, tool)


def cross_bores(ob, diameter, pitch, y, z, length):
    return s3d.hole(
        ob, diameter, on=s3d.grid(2, 1, pitch).move(y=y, z=z).turn(ry=90), depth=length * 2
    )
