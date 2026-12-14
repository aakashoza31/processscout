import math

import sand3d as s3d


def motor_bracket_alone():
    b0 = motor_bracket_body()
    return s3d.assembly("motor_bracket_alone", b0)


def motor_bracket_body():
    return s3d.group(
        "motor_bracket_body",
        s3d.transform(motor_bracket("motor_bracket"), x=0, y=0, z=15.94, rx=0, ry=0, rz=0),
    )


def motor_bracket(
    name, w=32, d=24, h=31.88, t=3, hole_d=4, hole_pitch_x=13.5, hole_pitch_y=17, hole_center_x=1.25
):
    bottom = -h / 2
    crown = h / 2 - d / 2
    base = bracket_foot(name, w, d, t, bottom)
    profile = s3d.poly(
        [
            (-d / 2, bottom),
            (d / 2, bottom),
            (d / 2, crown),
            s3d.arc(center=(0, crown), r=d / 2, start=0, end=180),
        ]
    )
    web = s3d.extrude(
        name + "_upright", profile, t, on=s3d.Frame((-w / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
    s3d.join(base, web)
    mounting_holes(base, hole_d, hole_pitch_x, hole_pitch_y, hole_center_x)
    s3d.hole(base, t, on=s3d.Frame((-w / 2, 0, crown), normal=(-1, 0, 0)))
    return base


def bracket_foot(name, w, d, t, bottom):
    r = t
    outline = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2 - r, -d / 2),
            s3d.arc(center=(w / 2 - r, -d / 2 + r), r=r, start=270, end=360),
            (w / 2, d / 2 - r),
            s3d.arc(center=(w / 2 - r, d / 2 - r), r=r, start=0, end=90),
            (-w / 2, d / 2),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, t), z=bottom)


def mounting_holes(ob, diameter, pitch_x, pitch_y, center_x):
    frames = s3d.grid(2, 2, pitch_x, pitch_y, on=s3d.Frame((center_x, 0, 0)))
    return s3d.hole(ob, diameter, on=frames)
