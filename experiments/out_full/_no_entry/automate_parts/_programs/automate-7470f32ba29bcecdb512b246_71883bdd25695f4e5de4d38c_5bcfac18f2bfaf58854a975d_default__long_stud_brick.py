import math

import sand3d as s3d


def long_stud_brick_alone():
    b0 = long_stud_brick_body()
    return s3d.assembly("long_stud_brick_alone", b0)


def long_stud_brick_body():
    return s3d.group(
        "long_stud_brick_body",
        s3d.transform(long_stud_brick("long_stud_brick"), x=0, y=0, z=5.7, rx=0, ry=0, rz=0),
    )


def long_stud_brick(
    name,
    length=78,
    width=15.6,
    height=11.4,
    pitch=7.8,
    wall=1.4,
    stud_d=4.8,
    stud_h=1.8,
    tube_d=6,
    bore_d=5,
):
    skirt_h = height - stud_h
    roof_z = height / 2 - stud_h
    cavity_h = skirt_h - wall
    body = s3d.at(s3d.extrude(name, s3d.rect(length, width), skirt_h), z=-height / 2)
    body = underside(body, length, width, wall, cavity_h, -height / 2)
    studs = s3d.at(
        s3d.cylinder("stud", stud_d, stud_h),
        on=s3d.grid(round(length / pitch), 2, pitch, pitch),
        z=roof_z,
    )
    body = s3d.join(body, studs)
    body = support_tubes(
        body, round(length / pitch) - 1, pitch, tube_d, bore_d, cavity_h, -height / 2
    )
    return body


def underside(body, length, width, wall, depth, bottom):
    return s3d.pocket(
        body,
        s3d.rect(length - 2 * wall, width - 2 * wall),
        depth=depth,
        on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1)),
    )


def support_tubes(body, count, pitch, diameter, bore, depth, bottom):
    tube = s3d.cylinder("clutch_tube", diameter, depth)
    tube = s3d.hole(tube, bore)
    tubes = s3d.at(tube, on=s3d.grid(count, 1, pitch), z=bottom)
    return s3d.join(body, tubes)
