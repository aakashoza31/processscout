import math

import sand3d as s3d


def roller_alone():
    b0 = roller_body()
    return s3d.assembly("roller_alone", b0)


def roller_body():
    return s3d.group(
        "roller_body",
        s3d.transform(roller("roller"), x=0, y=0, z=15.24, rx=0, ry=0, rz=0),
    )


def roller(
    name,
    width=60.77,
    length=115.6,
    diameter=30.48,
    barrel_length=101.6,
    bore_d=25.4,
    bore_depth=99.06,
    tab_depth=16.54,
    tab_thickness=7.16,
):
    axis_x = -width / 2 + diameter / 2
    barrel_y = (barrel_length - length) / 2
    body = s3d.extrude(name, s3d.circle(diameter), barrel_length, both=True)
    body = s3d.at(body, rx=90, x=axis_x, y=barrel_y)
    bore_roller(body, bore_d, bore_depth, axis_x, -length / 2)
    tab_width = width - diameter / 2
    tab = s3d.at(
        s3d.box("tab", tab_width, tab_depth, tab_thickness),
        x=axis_x + tab_width / 2,
        y=(length - tab_depth) / 2,
        z=-tab_thickness,
    )
    return s3d.join(body, tab)


def bore_roller(body, diameter, depth, x, y):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((x, y, 0), normal=(0, -1, 0)))
