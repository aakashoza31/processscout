import math

import sand3d as s3d


def cutting_head_alone():
    b0 = cutting_head_body()
    return s3d.assembly("cutting_head_alone", b0)


def cutting_head_body():
    return s3d.group(
        "cutting_head_body",
        s3d.transform(cutting_head("cutting_head"), x=0, y=0, z=100, rx=0, ry=0, rz=0),
    )


def cutting_head(
    name,
    width=420,
    depth=300,
    height=200,
    extension=70,
    front_top=114,
    recess_back=66.85,
    recess_inner=150,
    recess_outer=306,
    bore_d=20,
    bore_y=118.47,
    bore_z=-88.58,
    shaft_d=50,
    shaft_y=59.6,
    shaft_z=66.25,
    pilot_d=10,
):
    length = width - extension
    center_x = -extension / 2
    outline = s3d.poly(
        [
            (-depth / 2, -height / 2),
            (depth / 2, -height / 2),
            (front_top, height / 2),
            (-depth / 2, height / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, length), rx=90, rz=90, x=-width / 2)
    body = open_recess(
        body, center_x, recess_back, front_top, recess_inner, recess_outer, depth, height
    )
    body = axial_bore(body, bore_d, -width / 2, bore_y, bore_z, length)
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), extension),
        ry=90,
        x=width / 2 - extension,
        y=shaft_y,
        z=shaft_z,
    )
    shaft = axial_bore(shaft, pilot_d, width / 2, shaft_y, shaft_z, extension, reverse=True)
    return s3d.join(body, shaft)


def open_recess(body, center_x, back, front, inner, outer, depth, height):
    slope = (outer - inner) / (2 * (front - back))
    far = depth
    far_half = inner / 2 + slope * (far - back)
    profile = s3d.poly(
        [
            (center_x - inner / 2, back),
            (center_x + inner / 2, back),
            (center_x + far_half, far),
            (center_x - far_half, far),
        ]
    )
    return s3d.cut(body, s3d.extrude("recess", profile, height / 2))


def axial_bore(body, diameter, x, y, z, length, reverse=False):
    direction = 90 if reverse else -90
    return s3d.hole(body, diameter, depth=length, on=s3d.Frame((x, y, z)).turn(ry=direction))
