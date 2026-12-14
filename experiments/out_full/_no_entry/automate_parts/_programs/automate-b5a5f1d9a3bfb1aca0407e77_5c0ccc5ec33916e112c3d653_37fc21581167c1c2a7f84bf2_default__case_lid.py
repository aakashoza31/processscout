import math

import sand3d as s3d


def case_lid_alone():
    b0 = case_lid_body()
    return s3d.assembly("case_lid_alone", b0)


def case_lid_body():
    return s3d.group(
        "case_lid_body",
        s3d.transform(case_lid("case_lid"), x=0, y=0, z=11.73, rx=0, ry=0, rz=0),
    )


def case_lid(
    name,
    w=58.04,
    d=44.23,
    h=23.46,
    t=2,
    top=11.41,
    corner=3.635,
    hinge_d=7.75,
    bore=3.88,
    span=32.6,
    latch_span=28,
    hinge_pitch=40.3,
    relief=8.15,
):
    front = -15.35
    back = 9.15
    axis_y = 18.22
    axis_z = 2.11
    bottom = top - h + 4.86
    # Measured YZ wall section: crown, two stepped lips, and sprung front latch.
    wall_section = s3d.poly(
        [
            (front, top),
            (back, top),
            s3d.arc(center=(back, top - corner), r=corner, start=90, end=0),
            (back + corner, 3.81),
            (11.85, 3.81),
            (11.85, 1.31),
            (10.35, 1.31),
            (10.35, 3.81),
            (10.35, 8.61),
            (back, top - t),
            (front, top - t),
            (-16.55, 8.61),
            (-16.55, 3.81),
            (-18.05, 3.81),
            (-18.05, 1.29),
            (-20.1, 1.29),
            (-19.42, bottom),
            (-20.42, bottom),
            (-22.0, 2.11),
            (-21.1, 6.0),
            (front - corner, top - corner),
            s3d.arc(center=(front, top - corner), r=corner, start=180, end=90),
        ]
    )
    lid = s3d.at(s3d.extrude(name, wall_section, w, both=True), rx=90, rz=90)
    lid = trim_latch(lid, w, latch_span, front, bottom)
    lid = add_ends(lid, w, t, front, back, top, bottom, corner)
    hinge = s3d.at(
        s3d.extrude("hinge", s3d.circle(hinge_d), span, both=True), ry=90, y=axis_y, z=axis_z
    )
    rib_profile = s3d.poly(
        [
            (11.85, 1.31),
            (axis_y, 1.31),
            (axis_y, axis_z + hinge_d / 2),
            (back + corner, 6.9),
            (11.85, 6.9),
        ]
    )
    rib = s3d.at(
        s3d.extrude("hinge_web", rib_profile, hinge_pitch + hinge_d, both=True), rx=90, rz=90
    )
    s3d.hole(
        rib, relief, on=s3d.Frame((span / 2, axis_y, axis_z), normal=(-1, 0, 0)), depth=hinge_d
    )
    s3d.hole(
        rib, relief, on=s3d.Frame((-span / 2, axis_y, axis_z), normal=(1, 0, 0)), depth=hinge_d
    )
    lid = s3d.join(lid, rib, hinge)
    return s3d.hole(
        lid, bore, on=s3d.Frame((span / 2, axis_y, axis_z), normal=(1, 0, 0)), depth=span
    )


def trim_latch(lid, w, span, front, bottom):
    tool = s3d.at(
        s3d.extrude("latch_clearance", s3d.rect((w - span) / 2, 10), 1.29 - bottom),
        x=(w + span) / 4,
        y=front - 5,
        z=bottom,
    )
    image = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(lid, tool, image)


def add_ends(lid, w, t, front, back, top, bottom, r):
    p = s3d.rect(back - front + 2 * r, top - bottom, r=r)
    cap = s3d.at(
        s3d.extrude("end", p, t, both=True),
        rx=90,
        rz=90,
        x=(w - t) / 2,
        y=(front + back) / 2,
        z=(top + bottom) / 2,
    )
    # Forked end leaves a central cable opening beneath the crown.
    fork_profile = s3d.poly(
        [
            (front - r, top - r),
            (front, top),
            (back, top),
            (back + r, top - r),
            (back + r, 1.31),
            (back + r - 1, bottom + 3),
            (2.5, 1.31),
            (2.5, 8),
            (-8.7, 8),
            (-8.7, 1.31),
            (front - r + 1, bottom + 3),
            (front - r, 1.31),
        ]
    )
    fork = s3d.at(s3d.extrude("fork", fork_profile, t, both=True), rx=90, rz=90, x=-(w - t) / 2)
    return s3d.join(lid, cap, fork)
