import math

import sand3d as s3d


def nema_17_alone():
    b0 = nema_17_body()
    return s3d.assembly("nema_17_alone", b0)


def nema_17_body():
    return s3d.group(
        "nema_17_body",
        s3d.transform(nema_17("nema_17"), x=0, y=0, z=36, rx=0, ry=0, rz=0),
    )


def nema_17(
    name,
    w=42.42,
    body_h=48,
    cap_h=8.75,
    cap_d=53,
    core_d=50,
    inset=0.1,
    boss_d=22,
    boss_h=2,
    shaft_d=5,
    shaft_len=22,
    flat_y=2,
    flat_len=15,
    hole_d=3,
    hole_pitch=31,
    hole_depth=6,
):
    top = (body_h - shaft_len - boss_h) / 2
    bottom = top - body_h
    housing = clipped_case(name, w, cap_d, cap_h, bottom)
    core = clipped_case("laminations", w - 2 * inset, core_d, body_h - 2 * cap_h, bottom + cap_h)
    front = clipped_case("front", w, cap_d, cap_h, top - cap_h)
    housing = s3d.join(housing, core, front)
    mounting_holes(housing, hole_d, hole_pitch, hole_depth, top)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=top)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_len), z=top + boss_h)
    flat_tool = s3d.at(
        s3d.box("flat", shaft_d, shaft_d, flat_len),
        y=flat_y + shaft_d / 2,
        z=top + boss_h + shaft_len - flat_len,
    )
    shaft = s3d.cut(shaft, flat_tool)
    return s3d.join(housing, boss, shaft)


def clipped_case(name, width, diameter, height, base):
    block = s3d.extrude(name, s3d.rect(width, width), height)
    limit = s3d.cylinder("corner_radius", diameter, height)
    return s3d.at(s3d.intersect(block, limit), z=base)


def mounting_holes(ob, diameter, pitch, depth, top):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(2, 2, pitch, pitch).move(z=top))
