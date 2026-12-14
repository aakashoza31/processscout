import math

import sand3d as s3d


def limit_switch_alone():
    b0 = limit_switch_body()
    return s3d.assembly("limit_switch_alone", b0)


def limit_switch_body():
    return s3d.group(
        "limit_switch_body",
        s3d.transform(limit_switch("limit_switch"), x=0, y=0, z=9.29, rx=0, ry=0, rz=0),
    )


def limit_switch(
    name,
    w=21.59,
    d=6.35,
    h=18.57,
    case_right=9.015,
    bottom=-6.08,
    top=4.53,
    step=0.71,
    corner=0.76,
    tab_pitch=7.49,
    tab_t=0.51,
    tab_d=3.81,
    bore=2.41,
    strip=0.305,
):
    left = -w / 2
    shoulder = -1.905
    outline = s3d.poly(
        [
            (left, bottom),
            (case_right, bottom),
            (case_right, top - step - corner),
            s3d.arc(center=(case_right - corner, top - step - corner), r=corner, start=0, end=90),
            (shoulder + step, top - step),
            (shoulder, top),
            (left + corner, top),
            s3d.arc(center=(left + corner, top - corner), r=corner, start=90, end=180),
        ]
    )
    ob = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    ob = mounting_bores(ob, d, bore)
    terminal = s3d.extrude("terminal", s3d.rect(tab_t, tab_d), h / 2 + bottom)
    s3d.hole(
        terminal, 1.52, on=s3d.Frame((-tab_t / 2, 0, h / 2 - 7.76), normal=(-1, 0, 0)), depth=tab_t
    )
    tabs = s3d.at(terminal, on=s3d.grid(3, 1, tab_pitch).move(x=-0.875, z=-h / 2))
    s3d.join(ob, tabs)
    plunger = s3d.at(s3d.extrude("plunger", s3d.rect(1.27, tab_d), 1.02), x=-4.064, z=top)
    s3d.join(ob, plunger)
    return s3d.join(ob, lever_strip(tab_d, strip, top))


def mounting_bores(ob, depth, diameter):
    s3d.hole(ob, diameter, on=s3d.Frame((3.84, -depth / 2, -3.23), normal=(0, -1, 0)), depth=depth)
    s3d.pocket(
        ob,
        s3d.slot(diameter + 0.25, diameter),
        on=s3d.Frame((-5.665, -depth / 2, -3.23), normal=(0, -1, 0)),
        depth=depth,
    )
    return ob


def lever_strip(width, t, base):
    x = -7.49
    z = 5.04
    r = 0.51
    cx = 7.78
    cz = 7.76
    outer = 0.813
    tipx = 9.54
    tipz = 8.01
    tipr = 1.27
    profile = s3d.poly(
        [
            (x - r, base),
            (x - r, z),
            s3d.arc(center=(x, z), r=r, start=180, end=96),
            (cx, cz - outer),
            s3d.arc(center=(cx, cz), r=outer, start=270, end=360),
            (cx + outer, tipz),
            s3d.arc(center=(tipx, tipz), r=tipr - t, start=180, end=10),
            (tipx + tipr, tipz),
            s3d.arc(center=(tipx, tipz), r=tipr, start=0, end=180),
            (cx + outer - t, cz),
            s3d.arc(center=(cx, cz), r=outer - t, start=0, end=-90),
            (x, z + r - t),
            s3d.arc(center=(x, z), r=r - t, start=90, end=180),
            (x - r + t, base),
        ]
    )
    return s3d.at(s3d.extrude("lever", profile, width, both=True), rx=90)
