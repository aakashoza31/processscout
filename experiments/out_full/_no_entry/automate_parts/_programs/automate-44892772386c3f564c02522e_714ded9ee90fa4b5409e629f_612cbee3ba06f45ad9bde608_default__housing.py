import math

import sand3d as s3d


def housing_alone():
    b0 = housing_body()
    return s3d.assembly("housing_alone", b0)


def housing_body():
    return s3d.group(
        "housing_body",
        s3d.transform(housing("housing"), x=0, y=0, z=533.4, rx=0, ry=0, rz=0),
    )


def housing(
    name, w=431.8, d=228.6, h=1066.8, bore_d=28.57, draft_offset=76.2, bore_y=12.7, recess_pitch=254
):
    outline = s3d.poly(
        [(-d / 2, -h / 2), (d / 2, -h / 2), (d / 2, h / 2), (-d / 2 + draft_offset, h / 2)]
    )
    body = s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)
    drill_cross_bore(body, bore_d, bore_y, h / 2 - draft_offset, w)
    bottom_recesses(body, draft_offset, recess_pitch, d, h)
    return body


def drill_cross_bore(body, diameter, y, z, length):
    return s3d.hole(body, diameter, on=s3d.Frame((-length / 2, y, z), normal=(-1, 0, 0)))


def bottom_recesses(body, diameter, pitch, depth, height):
    tool = s3d.at(s3d.sphere("spherical recess", diameter), z=-diameter / 2)
    tools = s3d.at(tool, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, -depth / 2, -height / 2))))
    return s3d.cut(body, tools)
