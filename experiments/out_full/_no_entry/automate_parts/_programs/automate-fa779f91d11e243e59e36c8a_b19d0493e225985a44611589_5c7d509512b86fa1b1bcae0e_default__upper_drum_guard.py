import math

import sand3d as s3d


def upper_drum_guard_alone():
    b0 = upper_drum_guard_body()
    return s3d.assembly("upper_drum_guard_alone", b0)


def upper_drum_guard_body():
    return s3d.group(
        "upper_drum_guard_body",
        s3d.transform(upper_drum_guard("upper_drum_guard"), x=0, y=0, z=6.04, rx=0, ry=0, rz=0),
    )


def upper_drum_guard(
    name, w=21.85, length=30, h=12.09, outer_d=80, bore_d=60, axis_x=0.07, axis_z=-33.96
):
    blank = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    crown = s3d.at(
        s3d.extrude("outer_curve", s3d.circle(outer_d), length, both=True),
        rx=90,
        x=axis_x,
        z=axis_z,
    )
    blank = s3d.intersect(blank, crown)
    return drum_bore(blank, bore_d, length, axis_x, axis_z)


def drum_bore(ob, diameter, length, x, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, -length / 2, z), normal=(0, -1, 0)))
