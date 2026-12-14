import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=54.92,
    d=12.25,
    h=16,
    t=0.5,
    tab_width=7.69,
    end_length=2.5,
    rise=11.92,
    slope_run=24.38,
    hole_a=4.3,
    hole_b=4.1,
    hole_x=-19.56,
    hole_pitch=12.91,
    window_width=3.85,
    window_height=11.3,
):
    low = -h / 2
    high = low + t + rise
    end = w / 2 - end_length
    start = end - slope_run
    outline = s3d.poly(
        [
            (-end, low),
            (start, low),
            (end, high - t),
            (w / 2, high - t),
            (w / 2, high),
            (end, high),
            (start, low + t),
            (-end, low + t),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    plate = mounting_holes(plate, hole_a, hole_b, hole_x, hole_pitch, low + t)
    upright = bent_tab(w, h, t, tab_width, end_length)
    upright = window(upright, window_width, window_height, low + 1.5, t)
    return s3d.join(plate, upright)


def mounting_holes(ob, da, db, x, pitch, z):
    s3d.hole(ob, da, on=s3d.Frame((x, 0, z)))
    return s3d.hole(ob, db, on=s3d.Frame((x + pitch, 0, z)))


def bent_tab(w, h, t, width, end_length):
    x = -w / 2
    z = -h / 2
    profile = s3d.poly(
        [
            (x, z + t),
            (x, h / 2),
            (x + t, h / 2),
            (x + t, z + t),
            (x + end_length, z + t),
            (x + end_length, z),
            (x + t, z),
        ]
    )
    return s3d.at(s3d.extrude("bent_tab", profile, width, both=True), rx=90)


def window(ob, width, height, bottom, t):
    shoulder = height - 1.4
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, bottom + shoulder),
            (width / 2 - t, bottom + shoulder),
            (width / 2 - t, bottom + height),
            (-width / 2 + t, bottom + height),
            (-width / 2 + t, bottom + shoulder),
            (-width / 2, bottom + shoulder),
        ]
    )
    return s3d.pocket(ob, profile, on=s3d.bbox(ob, "-X"), depth=t * 2)
