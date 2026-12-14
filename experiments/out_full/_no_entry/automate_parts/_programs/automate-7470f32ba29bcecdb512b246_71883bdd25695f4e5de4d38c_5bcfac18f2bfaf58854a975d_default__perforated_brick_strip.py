import math

import sand3d as s3d


def perforated_brick_strip_alone():
    b0 = perforated_brick_strip_body()
    return s3d.assembly("perforated_brick_strip_alone", b0)


def perforated_brick_strip_body():
    return s3d.group(
        "perforated_brick_strip_body",
        s3d.transform(
            perforated_brick_strip("perforated_brick_strip"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0
        ),
    )


def perforated_brick_strip(
    name,
    length=117,
    width=15.6,
    thickness=5,
    pitch=7.8,
    stud_d=4.8,
    stud_h=1.8,
    wall=1.4,
    bore_d=5,
    tube_d=6,
):
    base_h = thickness - stud_h
    body = s3d.at(s3d.extrude(name, s3d.rect(length, width), base_h), z=-thickness / 2)
    body = underside_pocket(body, length, width, wall, stud_h, thickness)
    stud_frames = s3d.grid(15, 2, pitch, pitch)
    studs = s3d.at(s3d.cylinder("stud", stud_d, stud_h), on=stud_frames, z=thickness / 2 - stud_h)
    body = s3d.join(body, studs)
    body = stud_recesses(body, stud_frames, stud_d - 2, thickness, stud_h, wall)
    tube_frames = s3d.grid(14, 1, pitch)
    tubes = s3d.at(s3d.cylinder("tube", tube_d, stud_h), on=tube_frames, z=-thickness / 2)
    body = s3d.join(body, tubes)
    body = s3d.hole(body, bore_d, on=tube_frames)
    return body


def underside_pocket(body, length, width, wall, depth, thickness):
    frame = s3d.Frame((0, 0, -thickness / 2), normal=(0, 0, -1))
    return s3d.pocket(body, s3d.rect(length - 2 * wall, width - 2 * wall), depth=depth, on=frame)


def stud_recesses(body, frames, diameter, thickness, stud_h, wall):
    recess_frames = s3d.grid(
        15,
        2,
        (117 / 15),
        (117 / 15),
        on=s3d.Frame((0, 0, -thickness / 2 + stud_h), normal=(0, 0, -1)),
    )
    return s3d.hole(body, diameter, depth=stud_h / 2, on=recess_frames)
