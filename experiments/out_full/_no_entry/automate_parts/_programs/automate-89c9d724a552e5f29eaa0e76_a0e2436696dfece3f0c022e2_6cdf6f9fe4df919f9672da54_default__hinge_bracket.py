import math

import sand3d as s3d


def hinge_bracket_alone():
    b0 = hinge_bracket_body()
    return s3d.assembly("hinge_bracket_alone", b0)


def hinge_bracket_body():
    return s3d.group(
        "hinge_bracket_body",
        s3d.transform(hinge_bracket("hinge_bracket"), x=0, y=0, z=15.01, rx=0, ry=0, rz=0),
    )


def hinge_bracket(
    name,
    width=24,
    length=60,
    height=30,
    thickness=1.5,
    bend_radius=1,
    peak_radius=8.25,
    peak_y=12,
    bore_d=5,
    fixing_d=4,
    sink_d=7,
    pitch=15,
):
    bottom = -height / 2
    bend_x = width / 2 - thickness - bend_radius
    bend_z = bottom + thickness + bend_radius
    base = s3d.at(
        s3d.extrude(name, s3d.rect(bend_x + width / 2, length), thickness, both=True),
        x=(bend_x - width / 2) / 2,
        z=bottom + thickness / 2,
    )
    fixing_holes(base, fixing_d, sink_d, pitch, bottom + thickness, thickness)
    corner_profile = s3d.poly(
        [
            (bend_x, bottom),
            s3d.arc(center=(bend_x, bend_z), r=bend_radius + thickness, start=-90, end=0),
            (width / 2, bend_z),
            (width / 2 - thickness, bend_z),
            s3d.arc(center=(bend_x, bend_z), r=bend_radius, start=0, end=-90),
        ]
    )
    corner = s3d.at(s3d.extrude("bend", corner_profile, length, both=True), rx=90)
    peak_z = height / 2 - peak_radius
    left_angle = tangent_angle(-length / 2, bottom + thickness, peak_y, peak_z, peak_radius, -1)
    right_angle = tangent_angle(length / 2, bottom + thickness, peak_y, peak_z, peak_radius, 1)
    web_profile = s3d.poly(
        [
            (-length / 2, bottom + thickness),
            s3d.arc(center=(peak_y, peak_z), r=peak_radius, start=left_angle, end=right_angle),
            (length / 2, bottom + thickness),
        ]
    )
    web = s3d.extrude("web", web_profile, thickness, both=True)
    web = s3d.transform(web, rx=90, rz=90, x=width / 2 - thickness / 2)
    s3d.hole(web, bore_d, depth=thickness, on=s3d.Frame((width / 2, peak_y, peak_z), (1, 0, 0)))
    return s3d.join(base, corner, web)


def tangent_angle(y, z, cy, cz, radius, side):
    dy, dz = y - cy, z - cz
    return math.degrees(math.atan2(dz, dy) + side * math.acos(radius / math.hypot(dy, dz))) % 360


def fixing_holes(ob, diameter, sink, pitch, top, thickness):
    s3d.hole(
        ob,
        diameter,
        depth=thickness,
        csk=(sink, 90),
        on=s3d.grid(1, 4, 0, pitch, on=s3d.Frame((0, 0, top))),
    )
