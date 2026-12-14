import math

import sand3d as s3d


def steering_bracket_alone():
    b0 = steering_bracket_body()
    return s3d.assembly("steering_bracket_alone", b0)


def steering_bracket_body():
    return s3d.group(
        "steering_bracket_body",
        s3d.transform(steering_bracket("steering_bracket"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def steering_bracket(
    name,
    w=92,
    d=56,
    h=60,
    t=8,
    wall_h=36,
    bore=24,
    counter=32,
    counter_depth=10,
    hole_d=6.4,
    bolt_pitch=72,
    row_pitch=30,
    pattern_x=-1,
    pattern_y=-4,
    wall_hole_drop=9,
):
    base = s3d.at(s3d.extrude(name, rounded_top(w, d, t), t), rz=180, z=-h / 2)
    wall = s3d.at(
        s3d.extrude("upright", rounded_top(w, wall_h, t), t), rx=90, y=d / 2, z=-h / 2 + wall_h / 2
    )
    hub = s3d.at(s3d.cylinder("hub", d, h - t), z=-h / 2 + t)
    shoulders = s3d.at(s3d.box("shoulders", d, d / 2, wall_h - t), y=d / 4, z=-h / 2 + t)
    base = s3d.join(base, wall, hub, shoulders)
    base = stepped_bore(base, bore, counter, counter_depth, h)
    base = base_bolts(base, hole_d, bolt_pitch, row_pitch, pattern_x, pattern_y, h, t)
    base = wall_bolts(base, hole_d, w, d, h, wall_h, t, wall_hole_drop)
    return base


def rounded_top(w, h, r):
    return s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - r),
            s3d.arc(center=(w / 2 - r, h / 2 - r), r=r, start=0, end=90),
            (-w / 2 + r, h / 2),
            s3d.arc(center=(-w / 2 + r, h / 2 - r), r=r, start=90, end=180),
        ]
    )


def stepped_bore(ob, bore, counter, depth, h):
    ob = s3d.hole(ob, bore, on=s3d.Frame((0, 0, h / 2)), cbore=(counter, depth))
    return s3d.hole(ob, counter, depth=depth, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)))


def base_bolts(ob, d, px, py, x, y, h, t):
    return s3d.hole(ob, d, on=s3d.grid(2, 2, px, py, on=s3d.Frame((x, y, -h / 2 + t))), depth=t)


def wall_bolts(ob, d, w, depth, h, wall_h, t, drop):
    frame = s3d.Frame((0, depth / 2, -h / 2 + wall_h - drop), normal=(0, 1, 0))
    return s3d.hole(ob, d, on=s3d.grid(2, 1, w - 2 * (t + 1), on=frame), depth=t)
