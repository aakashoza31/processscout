import math

import sand3d as s3d


def bearing_housing_alone():
    b0 = bearing_housing_body()
    return s3d.assembly("bearing_housing_alone", b0)


def bearing_housing_body():
    return s3d.group(
        "bearing_housing_body",
        s3d.transform(bearing_housing("bearing_housing"), x=0, y=0, z=13.41, rx=0, ry=0, rz=0),
    )


def bearing_housing(
    name,
    width=35.67,
    depth=28.43,
    height=26.82,
    bore_d=20.22,
    bore_x=-0.08,
    bore_z=-0.22,
    recess_x=-9.19,
    recess_y0=-4.74,
    recess_y1=8.5,
    recess_floor=-6.86,
):
    body = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    body = bearing_bore(body, bore_d, depth, bore_x, bore_z)
    body = open_recess(body, width, height, recess_x, recess_y0, recess_y1, recess_floor)
    return body


def bearing_bore(body, diameter, depth, x, z):
    return s3d.hole(body, diameter, on=s3d.Frame((x, depth / 2, z), normal=(0, 1, 0)))


def open_recess(body, width, height, x_start, y_start, y_end, floor):
    recess_width = width / 2 - x_start
    frame = s3d.Frame(((width / 2 + x_start) / 2, (y_start + y_end) / 2, height / 2))
    return s3d.pocket(
        body, s3d.rect(recess_width, y_end - y_start), depth=height / 2 - floor, on=frame
    )
