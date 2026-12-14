import math

import sand3d as s3d


def drive_shaft_alone():
    b0 = drive_shaft_body()
    return s3d.assembly("drive_shaft_alone", b0)


def drive_shaft_body():
    return s3d.group(
        "drive_shaft_body",
        s3d.transform(drive_shaft("drive_shaft"), x=0, y=0, z=5.51, rx=0, ry=0, rz=0),
    )


def drive_shaft(name, length=50.8, diameter=7.94, shaft_length=44.45, shaft_x=-3.18):
    shaft = s3d.extrude(name, s3d.circle(diameter), shaft_length, both=True)
    shaft = s3d.at(shaft, ry=90, x=shaft_x)
    end_length = length - shaft_length
    end = s3d.cone("end", diameter, end_length, d2=diameter / 2)
    end = s3d.at(end, ry=90, x=shaft_x + shaft_length / 2)
    s3d.join(shaft, end)
    return shaft
