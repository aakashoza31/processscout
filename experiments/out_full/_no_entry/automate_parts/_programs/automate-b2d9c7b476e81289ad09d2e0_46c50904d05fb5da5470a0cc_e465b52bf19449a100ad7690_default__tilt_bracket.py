import math

import sand3d as s3d


def tilt_bracket_alone():
    b0 = tilt_bracket_body()
    return s3d.assembly("tilt_bracket_alone", b0)


def tilt_bracket_body():
    return s3d.group(
        "tilt_bracket_body",
        s3d.transform(tilt_bracket("tilt_bracket"), x=0, y=0, z=11.75, rx=0, ry=0, rz=0),
    )


def tilt_bracket(
    name,
    w=25.31,
    d=30,
    h=23.5,
    t=1,
    crown_d=15,
    bore_d=7,
    pivot_z=4.25,
    bend_r=2.5,
    slot_r=12,
    slot_w=2,
    slot_angle=80,
):
    bottom = -h / 2
    bend_z = bottom + bend_r
    bend_y = d / 2 - bend_r
    foot = s3d.extrude(name, s3d.rect(w, 2 * bend_y), t, both=True)
    foot = s3d.at(foot, z=bottom + t / 2)
    corner = bend_corner(w, bend_y, bend_z, bend_r, t)
    s3d.join(foot, corner, s3d.transform(s3d.copy(corner), mirror="y"))
    ear_profile = s3d.poly(
        [
            (-w / 2, bend_z),
            (w / 2, bend_z),
            s3d.arc(center=(0, pivot_z), r=crown_d / 2, start=10, end=170),
            (-w / 2, bend_z),
        ]
    )
    ear = s3d.at(s3d.extrude("ear", ear_profile, t, both=True), rx=90, y=(d - t) / 2)
    ear = s3d.hole(ear, bore_d, on=s3d.Frame((0, d / 2, pivot_z), (0, -1, 0)))
    twin = s3d.transform(s3d.copy(ear), mirror="y")
    ear = adjustment_slot(ear, d / 2, pivot_z, slot_r, slot_w, slot_angle, t)
    return s3d.join(foot, ear, twin)


def bend_corner(w, y, z, r, t):
    outline = s3d.poly(
        [
            (y, z - r),
            s3d.arc(center=(y, z), r=r, start=270, end=360),
            (y + r - t, z),
            s3d.arc(center=(y, z), r=r - t, start=0, end=-90),
        ]
    )
    return s3d.extrude(
        "bend", outline, w, both=True, on=s3d.Frame((0, 0, 0), (1, 0, 0), up=(0, 0, 1))
    )


def adjustment_slot(ob, y, z, r, width, angle, t):
    path = s3d.arc(center=(0, z), r=r, start=270 - angle / 2, end=270 + angle / 2)
    tool = s3d.extrude("adjustment", s3d.stroke(path, width), t * 2, both=True)
    return s3d.cut(ob, s3d.at(tool, rx=90, y=y - t / 2))
