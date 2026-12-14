import math

import sand3d as s3d


def two_by_two_brick_alone():
    b0 = two_by_two_brick_body()
    return s3d.assembly("two_by_two_brick_alone", b0)


def two_by_two_brick_body():
    return s3d.group(
        "two_by_two_brick_body",
        s3d.transform(two_by_two_brick("two_by_two_brick"), x=0, y=0, z=5.7, rx=0, ry=0, rz=0),
    )


def two_by_two_brick(
    name,
    w=15.6,
    d=15.6,
    h=11.4,
    stud_d=4.8,
    stud_h=1.8,
    wall=1.4,
    tube_d=6,
    bore_d=5,
    pitch_r=5.52,
    recess_d=2.8,
    recess_depth=0.9,
):
    body_h = h - stud_h
    cavity_h = body_h - wall
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), body_h, both=True), z=-stud_h / 2)
    base = s3d.shell(base, wall, open="bottom")
    tube = s3d.at(s3d.tube("center_tube", tube_d, bore_d, cavity_h), z=-h / 2)
    studs = s3d.at(
        s3d.cylinder("stud", stud_d, stud_h), on=s3d.ring(4, pitch_r, start=45), z=h / 2 - stud_h
    )
    base = s3d.join(base, tube, studs)
    return underside_recesses(base, pitch_r, -h / 2 + cavity_h, recess_d, recess_depth)


def underside_recesses(ob, radius, roof_z, diameter, depth):
    underside = s3d.Frame(origin=(0, 0, roof_z), normal=(0, 0, -1))
    return s3d.hole(ob, diameter, depth=depth, on=s3d.ring(4, radius, start=45, on=underside))
