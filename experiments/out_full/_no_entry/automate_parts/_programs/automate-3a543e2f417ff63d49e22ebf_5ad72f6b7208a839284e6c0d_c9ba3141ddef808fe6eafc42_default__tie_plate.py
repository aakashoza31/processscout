import math

import sand3d as s3d


def tie_plate_alone():
    b0 = tie_plate_body()
    return s3d.assembly("tie_plate_alone", b0)


def tie_plate_body():
    return s3d.group(
        "tie_plate_body",
        s3d.transform(tie_plate("tie_plate"), x=0, y=0, z=12.17, rx=0, ry=0, rz=0),
    )


def tie_plate(name, w=82.8, t=4.25, h=24.34):
    y_top = 1.54
    z_low = -h / 2
    z_high = h / 2
    y_low = y_top - t
    profile = s3d.poly([(-z_low, y_low), (-z_low, y_top), (-z_high, y_top), (-z_low, y_low)])
    plate = s3d.at(s3d.extrude(name, profile, w, both=True), ry=90)
    bore = s3d.cylinder("bore", 6.76, 2.39)
    left_tool = s3d.at(s3d.copy(bore), x=-31.12, y=0.95, z=1.83, rx=10)
    right_tool = s3d.at(s3d.copy(bore), x=31.12, y=0.95, z=1.83, rx=10)
    s3d.cut(plate, left_tool, right_tool)
    return plate
