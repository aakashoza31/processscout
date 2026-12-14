import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=14.65, rx=0, ry=0, rz=0),
    )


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
