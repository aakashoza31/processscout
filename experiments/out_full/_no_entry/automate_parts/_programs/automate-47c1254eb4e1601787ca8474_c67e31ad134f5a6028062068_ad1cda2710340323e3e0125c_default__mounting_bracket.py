import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=45,
    d=69,
    h=15,
    wall=3,
    radius=5,
    bore=5,
    neck_width=15,
    neck_length=10,
    latch_width=23,
    tip_width=33,
    tip_length=7,
    cross_start=0.5,
):
    cross_end = cross_start + wall
    neck_end = cross_end + neck_length
    ridge_end = neck_end + radius
    window_end = d / 2 - wall
    bottom = -h / 2
    part = make_fork(name, w, -d / 2, cross_end, h, wall, radius, bore, neck_length)
    add_block(part, "cross", w, wall, h, 0, cross_start + wall / 2, 0)
    add_block(
        part,
        "neck",
        neck_width,
        neck_length,
        h - radius,
        0,
        (cross_end + neck_end) / 2,
        bottom + (h - radius) / 2,
    )
    cut_window(part, neck_length, neck_length - wall, (cross_end + neck_end) / 2, h)
    add_block(
        part,
        "ridge",
        latch_width,
        radius,
        h - wall,
        0,
        (neck_end + ridge_end) / 2,
        bottom + (h - wall) / 2,
    )
    add_block(
        part,
        "rear",
        latch_width,
        window_end - ridge_end,
        radius,
        0,
        (ridge_end + window_end) / 2,
        bottom + radius / 2,
    )
    add_block(
        part, "tip", tip_width, tip_length, radius, 0, (d - tip_length) / 2, bottom + radius / 2
    )
    cut_window(part, neck_width, neck_length, window_end - neck_length / 2, h)
    ear_width = (tip_width - latch_width) / 2
    ear = s3d.at(
        s3d.box("ear", ear_width, tip_length, tip_length),
        x=(tip_width - ear_width) / 2,
        y=(d - tip_length) / 2,
        z=bottom + radius,
    )
    s3d.join(part, ear, s3d.transform(s3d.copy(ear), mirror="x"))
    return part


def add_block(ob, name, w, d, h, x, y, z):
    block = s3d.at(s3d.extrude(name, s3d.rect(w, d), h, both=True), x=x, y=y, z=z)
    return s3d.join(ob, block)


def cut_window(ob, w, d, y, h):
    return s3d.pocket(ob, s3d.rect(w, d), on=s3d.Frame((0, y, h / 2)), depth=h * 2)


def make_fork(name, w, y0, y1, h, t, r, bore, neck_length):
    outline = s3d.poly(
        [
            (y0, -h / 2 + r),
            s3d.arc(center=(y0 + r, -h / 2 + r), r=r, start=180, end=270),
            (y1, -h / 2),
            (y1, h / 2),
            (y0 + r, h / 2),
            s3d.arc(center=(y0 + r, h / 2 - r), r=r, start=90, end=180),
        ]
    )
    side = s3d.extrude(
        name, outline, t, on=s3d.Frame((w / 2 - t, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
    s3d.hole(side, bore, on=s3d.Frame((w / 2, -2 * neck_length, 0), normal=(1, 0, 0)), depth=t)
    return s3d.join(side, s3d.transform(s3d.copy(side), mirror="x"))
