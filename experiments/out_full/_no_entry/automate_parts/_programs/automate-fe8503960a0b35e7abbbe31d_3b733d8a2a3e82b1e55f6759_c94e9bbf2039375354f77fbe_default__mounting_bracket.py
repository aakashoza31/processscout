import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=50.99, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    w=70,
    d=60,
    h=100,
    t=12,
    ear_d=32,
    ear_bore=16,
    tip_d=24,
    tip_bore=12.5,
    tip_pitch=76,
    blend=3,
):
    back_y = d / 2 + 0.66
    ear_y = back_y - d + ear_d / 2
    shoulder = ear_d / 2
    profile = s3d.poly(
        [
            (-w / 2, -shoulder),
            s3d.arc(center=(0, -tip_pitch / 2), r=tip_d / 2, start=220, end=320),
            (w / 2, -shoulder),
            (w / 2, shoulder),
            s3d.arc(center=(0, tip_pitch / 2), r=tip_d / 2, start=40, end=140),
            (-w / 2, shoulder),
        ]
    )
    plate = s3d.extrude(name, profile, t)
    plate = s3d.at(plate, rx=90, y=back_y)
    plate = mounting_holes(plate, tip_bore, tip_pitch, back_y)
    ear = fork_ear("ear", t, ear_d, ear_bore, ear_y, back_y - t, w / 2 - t)
    return s3d.join(plate, ear, s3d.transform(s3d.copy(ear), mirror="x"))


def mounting_holes(ob, diameter, pitch, y):
    return s3d.hole(
        ob, diameter, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, y, 0), (0, 1, 0), (0, 0, 1)))
    )


def fork_ear(name, t, diameter, bore, y, end_y, x):
    r = diameter / 2
    outline = s3d.poly(
        [(end_y, -r), (y, -r), s3d.arc(center=(y, 0), r=r, start=270, end=90), (end_y, r)]
    )
    ob = s3d.extrude(name, outline, t, on=s3d.Frame((x, 0, 0), (1, 0, 0), (0, 0, 1)))
    return s3d.hole(ob, bore, on=s3d.Frame((x + t, y, 0), (1, 0, 0)))
