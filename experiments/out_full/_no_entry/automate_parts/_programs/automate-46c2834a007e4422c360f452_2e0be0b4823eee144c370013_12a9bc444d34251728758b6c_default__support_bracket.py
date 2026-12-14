import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=15.01, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    w=35.01,
    d=19.71,
    h=30.01,
    boss_r=7,
    bore_d=8.4,
    slot_w=3,
    corner_r=2,
    bolt_d=4.2,
    small_d=3.2,
    pitch=15.68,
    step=2.5,
    lip_width=5.25,
):
    bx = -w / 2 + boss_r
    by = -d / 2 + boss_r
    lip = w / 2 - lip_width
    upper = by + boss_r + 0.4
    outline = s3d.poly(
        [
            (bx, -d / 2),
            (step, -d / 2),
            (step, -d / 2 + 0.7),
            (lip, -d / 2 + 0.7),
            (lip, 6.35),
            (w / 2, 4.15),
            (w / 2, d / 2),
            (step + corner_r, d / 2),
            s3d.arc(center=(step + corner_r, d / 2 - corner_r), r=corner_r, start=90, end=180),
            (step, upper),
            (bx, upper),
            s3d.arc(center=(bx, by + 0.4), r=boss_r, start=90, end=180),
            (bx - boss_r, by),
            s3d.arc(center=(bx, by), r=boss_r, start=180, end=270),
        ]
    )
    ob = s3d.extrude(name, outline, h, both=True)
    ob = clamp_slot(ob, bx + 0.2, by + 0.2, bore_d, slot_w, 1.25, h)
    ob = cross_bores(ob, bolt_d, small_d, pitch, -2.35, 7.5, d)
    nut_traps(ob, -2.35, -d / 2, pitch, 7.2, 3.5, -1)
    nut_traps(ob, 7.5, d / 2, pitch, 5.7, 4, 1)
    return ob


def clamp_slot(ob, x, y, bore_d, width, end, height):
    s3d.hole(ob, bore_d, on=(x, y))
    tool = s3d.extrude("split", s3d.rect(end - x, width), height * 2, both=True)
    return s3d.cut(ob, s3d.at(tool, x=(x + end) / 2, y=y))


def cross_bores(ob, large, small, pitch, xlarge, xsmall, depth):
    plane = s3d.Frame((xlarge, -depth / 2, 0), normal=(0, -1, 0))
    s3d.hole(ob, large, on=s3d.grid(1, 2, 0, pitch, on=plane))
    plane = s3d.Frame((xsmall, -depth / 2, 0), normal=(0, -1, 0))
    s3d.hole(ob, small, on=s3d.grid(1, 2, 0, pitch, on=plane))
    return ob


def nut_traps(ob, x, y, pitch, flats, depth, side):
    frame = s3d.Frame((x, y, 0), normal=(0, side, 0))
    frames = s3d.grid(1, 2, 0, pitch, on=frame).turn(rz=90)
    return s3d.pocket(ob, s3d.polygon(6, flats * 2 / math.sqrt(3)), depth=depth, on=frames)
