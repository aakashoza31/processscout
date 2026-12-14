import math

import sand3d as s3d


def control_rod_alone():
    b0 = control_rod_body()
    return s3d.assembly("control_rod_alone", b0)


def control_rod_body():
    return s3d.group(
        "control_rod_body",
        s3d.transform(control_rod("control_rod"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def control_rod(name, length=125.41, diameter=3.17):
    shaft = s3d.extrude("shaft", s3d.circle(diameter), length, both=True)
    shaft = s3d.at(shaft, rx=90, y=-0.795)
    end = s3d.at(s3d.sphere("end", diameter), y=61.91)
    return s3d.join(shaft, end)
