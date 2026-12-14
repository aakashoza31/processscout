import math

import sand3d as s3d


def three_hole_plate_alone():
    b0 = three_hole_plate_body()
    return s3d.assembly("three_hole_plate_alone", b0)


def three_hole_plate_body():
    return s3d.group(
        "three_hole_plate_body",
        s3d.transform(three_hole_plate("three_hole_plate"), x=0, y=0, z=14, rx=0, ry=0, rz=0),
    )


def three_hole_plate(name, length=280, width=90, thickness=28, bore=42, pitch=100):
    plate = s3d.extrude(name, s3d.rect(length, width, chamfer=16), thickness, both=True)
    s3d.hole(plate, bore, on=s3d.grid(3, 1, pitch))
    end_top = s3d.at(
        s3d.box("end_top_cut", length / 2 - 65, width, 3), x=-length / 4 - 32.5, z=12.5
    )
    s3d.cut(plate, end_top)
    return plate
