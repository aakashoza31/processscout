import math

import sand3d as s3d


def hotend_mount_bracket_alone():
    b0 = hotend_mount_bracket_body()
    return s3d.assembly("hotend_mount_bracket_alone", b0)


def hotend_mount_bracket_body():
    return s3d.group(
        "hotend_mount_bracket_body",
        s3d.transform(
            hotend_mount_bracket("hotend_mount_bracket"), x=0, y=0, z=18, rx=0, ry=0, rz=0
        ),
    )


def hotend_mount_bracket(
    name,
    w=45,
    d=45,
    h=36,
    base_t=6,
    wall_w=38,
    wall_t=12,
    wall_y=-1.75,
    brace_w=19.5,
    hole_d=4,
    saddle_d=12,
    nut_d=8.5,
):
    floor = -h / 2 + base_t
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=3), base_t), z=-h / 2)
    wall = s3d.at(
        s3d.extrude("upright", s3d.rect(wall_w, wall_t, r=2), h - base_t), y=wall_y, z=floor
    )
    base = s3d.join(base, wall)
    base = add_brace(base, brace_w, wall_y - wall_t / 2, -d / 2 + 3.5, floor, 2)
    base = add_brace(base, brace_w, wall_y + wall_t / 2, d / 2 - 3.5, floor, 2)
    base = saddle(base, saddle_d, wall_y, wall_t, h / 2)
    frames = s3d.ring(4, 16.26, start=45).move(z=floor)
    base = s3d.hole(base, hole_d, on=frames, depth=base_t)
    base = s3d.pocket(base, s3d.polygon(6, nut_d), on=frames, depth=base_t / 2)
    base = s3d.hole(base, 4.25, on=s3d.grid(2, 1, 27, on=s3d.Frame((0, wall_y, h / 2))), depth=17)
    base = nut_slots(base, 27, 7.5, 4, wall_y, wall_t, 11)
    base = s3d.hole(
        base,
        2.7,
        on=s3d.Frame((-w / 2, -14.15, -h / 2 + base_t / 2), normal=(-1, 0, 0)),
        depth=base_t,
    )
    return base


def add_brace(ob, width, root, tip, bottom, top):
    profile = s3d.poly([(root, bottom), (tip, bottom), (tip, bottom + 5), (root, top)])
    solid = s3d.at(s3d.extrude("brace", profile, width, both=True), rx=90, rz=90)
    plan = s3d.poly([(-width / 2, root), (width / 2, root), (width / 4, tip), (-width / 4, tip)])
    limit = s3d.at(s3d.extrude("brace_plan", plan, top - bottom), z=bottom)
    return s3d.join(ob, s3d.intersect(solid, limit))


def saddle(ob, diameter, y, thickness, z):
    ob = s3d.hole(
        ob, diameter + 4, on=s3d.Frame((0, y + thickness / 2, z), normal=(0, 1, 0)), depth=thickness
    )
    lip = s3d.at(
        s3d.extrude("saddle_lip", s3d.rect(diameter + 8, thickness / 3), diameter / 2),
        y=y,
        z=z - diameter / 2,
    )
    ob = s3d.join(ob, lip)
    return s3d.hole(
        ob, diameter, on=s3d.Frame((0, y + thickness / 6, z), normal=(0, 1, 0)), depth=thickness / 3
    )


def nut_slots(ob, pitch, width, height, y, thickness, z):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, y + thickness / 2, z), normal=(0, 1, 0)))
    return s3d.pocket(ob, s3d.rect(width, height), on=frames, depth=thickness)
