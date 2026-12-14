import math

import sand3d as s3d


def two_by_two_plate_alone():
    b0 = two_by_two_plate_body()
    return s3d.assembly("two_by_two_plate_alone", b0)


def two_by_two_plate_body():
    return s3d.group(
        "two_by_two_plate_body",
        s3d.transform(two_by_two_plate("two_by_two_plate"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def two_by_two_plate(
    name,
    width=15.6,
    height=5,
    thickness=3.2,
    stud_d=4.8,
    stud_h=1.8,
    wall=1.4,
    bore_d=5,
    tube_d=6,
    recess_d=2.8,
    recess_depth=0.9,
):
    bottom = -height / 2
    top = bottom + thickness
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, width), thickness), z=bottom)
    studs = s3d.at(
        s3d.cylinder("stud", stud_d, stud_h), on=s3d.grid(2, 2, width / 2, width / 2), z=top
    )
    plate = s3d.join(plate, studs)
    plate = underside_pocket(plate, width - 2 * wall, stud_h, bottom)
    tube = s3d.at(s3d.cylinder("central_tube", tube_d, stud_h), z=bottom)
    plate = s3d.join(plate, tube)
    plate = s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, top)))
    plate = stud_recesses(plate, recess_d, recess_depth, width / 2, bottom + stud_h)
    return plate


def underside_pocket(plate, width, depth, bottom):
    return s3d.pocket(
        plate, s3d.rect(width, width), depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1))
    )


def stud_recesses(plate, diameter, depth, pitch, ceiling):
    frames = s3d.grid(2, 2, pitch, pitch, on=s3d.Frame((0, 0, ceiling), normal=(0, 0, -1)))
    return s3d.hole(plate, diameter, depth=depth, on=frames)
