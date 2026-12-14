import sand3d as s3d
import math


def hinged_case():
    part_a = part_a_body()
    part_b_body = case_base(part_a, "part_b_body", x=19.12, y=-19.11, z=14.43, rx=90, ry=-45, rz=90)
    return s3d.assembly("hinged_case", part_a, part_b_body)


def case_base(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_builder(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", part_b_body, frame, kind="prismatic", range=(-6.4, 6.4))
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def part_a_body():
    part_a_piece = s3d.transform(part_a("part_a"), x=0.07, y=-6.98, z=40.47, rx=45, ry=0, rz=0)
    return s3d.group("part_a_body", part_a_piece)


def part_b_body_builder(name):
    part_b_piece = s3d.transform(part_b("part_b"), x=15.72, y=-22.45, z=-19.07, rx=0, ry=-90, rz=-135)
    return s3d.group(name, part_b_piece)


def part_a(
    name,
    w=63.5,
    d=63.5,
    h=29.21,
    slab=19.05,
    corner=12.7,
    bevel=2.54,
    lug_w=38.1,
    lug_d=9.525,
    ball_d=22.86,
    bore_d=3.17,
    relief=3.81,
):
    bottom = h / 2 - slab
    outline = s3d.poly(
        [
            (-w / 2 + bevel, -d / 2),
            (w / 2 - bevel, -d / 2),
            (w / 2, -d / 2 + bevel),
            (w / 2, d / 2 - corner),
            (w / 2 - corner, d / 2),
            (-w / 2 + corner, d / 2),
            (-w / 2, d / 2 - corner),
            (-w / 2, -d / 2 + bevel),
        ]
    )
    ob = s3d.at(s3d.extrude(name, outline, slab), z=bottom)
    s3d.chamfer(ob, bevel, edges="top")
    lug = s3d.at(s3d.box("lug", lug_w, lug_d, h - slab), y=-d / 2 + lug_d / 2, z=-h / 2)
    ob = s3d.join(ob, lug)
    ob = side_reliefs(ob, w, d, lug_w, corner, bottom, relief)
    ob = ball_recess(ob, ball_d, slab, bottom, relief, w, d, h)
    ob = lug_bevel(ob, lug_w, d, h, bevel)
    return cross_bore(ob, bore_d, lug_w, -d / 2 + lug_d / 2, -h / 2 + lug_d / 2)


def side_reliefs(ob, w, d, lug_w, length, z, depth):
    tool = s3d.at(
        s3d.box("side relief", (w - lug_w) / 2, length, depth),
        x=(w + lug_w) / 4,
        y=-d / 2 + length / 2,
        z=z,
    )
    other = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(ob, tool, other)


def lug_bevel(ob, width, d, h, size):
    profile = s3d.poly([(-d / 2, -h / 2), (-d / 2 + size, -h / 2), (-d / 2, -h / 2 + size)])
    tool = s3d.extrude("lug bevel", profile, width, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    return s3d.cut(ob, tool)


def ball_recess(ob, diameter, y, bottom, limit, w, d, h):
    tool = s3d.at(s3d.sphere("ball recess", diameter), y=y, z=bottom - diameter / 2)
    mask = s3d.at(s3d.box("limit", w, d, h * 2), x=limit - w / 2, z=-h)
    tool = s3d.intersect(tool, mask)
    return s3d.cut(ob, tool)


def cross_bore(ob, diameter, length, y, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((-length / 2, y, z), normal=(1, 0, 0)), depth=length)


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
    rear = s3d.at(s3d.box("rear relief", w + step, step * 1.5, step), y=-d / 2 + step * 0.75, z=-t / 2 + t / 3)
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
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch).move(y=y, z=z).turn(ry=90), depth=length * 2)
