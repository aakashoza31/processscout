import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=145.62, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name, outer_d=292.1, thickness=25.4, bore_d=177.8, small_d=38.1, lower_d=31.75
):
    plate = s3d.at(s3d.extrude(name, s3d.circle(outer_d), thickness, both=True), rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((0, 0, -29.18), normal=(0, 1, 0)))
    s3d.hole(
        plate,
        small_d,
        on=[
            s3d.Frame((36.29, 0, 114.63), normal=(0, 1, 0)),
            s3d.Frame((-36.29, 0, 114.63), normal=(0, 1, 0)),
            s3d.Frame((-95.74, 0, 72.99), normal=(0, 1, 0)),
            s3d.Frame((95.74, 0, 72.99), normal=(0, 1, 0)),
        ],
    )
    s3d.hole(plate, lower_d, on=s3d.Frame((0, 0, -146.48), normal=(0, 1, 0)))
    return plate
