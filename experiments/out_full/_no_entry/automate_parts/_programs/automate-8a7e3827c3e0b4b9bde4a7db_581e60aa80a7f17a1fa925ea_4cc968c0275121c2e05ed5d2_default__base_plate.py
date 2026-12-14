import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def base_plate(name, width=146.05, thickness=19.05, height=76.2):
    bore_d = 25.4
    opening = 25.4
    bore_x = 32.45
    bore_z = 1.99
    opening_x = (-52.78 - 27.38) / 2
    opening_z = (-10.6 + 14.8) / 2
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((bore_x, 0, bore_z), normal=(0, 1, 0)))
    square_tool = s3d.extrude("opening_tool", s3d.rect(opening, opening), thickness, both=True)
    square_tool = s3d.at(square_tool, x=opening_x, y=0, z=opening_z, rx=90)
    s3d.cut(plate, square_tool)
    return plate
