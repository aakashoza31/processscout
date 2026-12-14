import math

import sand3d as s3d


def holder_alone():
    b0 = holder_body()
    return s3d.assembly("holder_alone", b0)


def holder_body():
    return s3d.group(
        "holder_body",
        s3d.transform(holder("holder"), x=0, y=0, z=14, rx=0, ry=0, rz=0),
    )


def holder(
    name,
    w=50.5,
    d=53,
    h=27.9,
    bore=43,
    recess=45.5,
    roof=2.5,
    mid_h=8.3,
    window_h=15,
    window_d=35,
    axis_y=1.25,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    saddle(body, bore, h - 2 * roof, axis_y, d)
    saddle(body, recess, mid_h, axis_y, d)
    window = s3d.at(
        s3d.extrude("side opening", s3d.rect(w / 2, window_d), window_h, both=True),
        x=-w / 4,
        y=axis_y - (bore / 2 - window_d / 2),
    )
    return s3d.cut(body, window)


def saddle(body, diameter, height, axis_y, depth):
    radius = diameter / 2
    profile = s3d.poly(
        [
            (radius, -depth / 2),
            (radius, axis_y),
            s3d.arc(center=(0, axis_y), r=radius, start=0, end=180),
            (-radius, -depth / 2),
        ]
    )
    tool = s3d.extrude("saddle", profile, height, both=True)
    return s3d.cut(body, tool)
