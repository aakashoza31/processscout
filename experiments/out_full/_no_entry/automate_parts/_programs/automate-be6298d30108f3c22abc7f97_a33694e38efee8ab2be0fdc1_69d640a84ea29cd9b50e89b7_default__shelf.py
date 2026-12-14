import math

import sand3d as s3d


def shelf_alone():
    b0 = shelf_body()
    return s3d.assembly("shelf_alone", b0)


def shelf_body():
    return s3d.group(
        "shelf_body",
        s3d.transform(shelf("shelf"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def shelf(name, w=680, d=580, t=25):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    notch_w = w / 17
    notch_d = d / 14.5
    tool = s3d.extrude("corner notch", s3d.rect(notch_w, notch_d), t, both=True)
    corners = s3d.grid(2, 2, w - notch_w, d - notch_d)
    s3d.cut(plate, s3d.at(tool, on=corners))
    return plate
