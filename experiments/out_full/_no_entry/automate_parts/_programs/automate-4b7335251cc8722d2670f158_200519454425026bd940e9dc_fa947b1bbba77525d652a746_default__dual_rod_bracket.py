import math

import sand3d as s3d


def dual_rod_bracket_alone():
    b0 = dual_rod_bracket_body()
    return s3d.assembly("dual_rod_bracket_alone", b0)


def dual_rod_bracket_body():
    return s3d.group(
        "dual_rod_bracket_body",
        s3d.transform(dual_rod_bracket("dual_rod_bracket"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def dual_rod_bracket(name, width=14.5, length=50, height=50):
    plate_depth = length / 5
    plate_width = width - height * 0.09
    plate_x = width * 0.1552
    rod_diameter = height * 0.18
    upper_z = height * 0.3904
    lower_z = -height * 0.3702
    plate = s3d.extrude(name, s3d.rect(plate_width, plate_depth), height, both=True)
    plate = s3d.at(plate, x=plate_x)
    upper = rod(name + "_upper_rod", rod_diameter, length, -width * 0.19, upper_z)
    lower = rod(name + "_lower_rod", rod_diameter, length, -width * 0.19, lower_z)
    return s3d.join(plate, upper, lower)


def rod(name, diameter, length, x, z):
    shaft = s3d.at(s3d.cylinder(name, diameter, length), rx=90, y=length / 2)
    return s3d.at(shaft, x=x, z=z)
