import math

import sand3d as s3d


def left_inner_spacer_alone():
    b0 = left_inner_spacer_body()
    return s3d.assembly("left_inner_spacer_alone", b0)


def left_inner_spacer_body():
    return s3d.group(
        "left_inner_spacer_body",
        s3d.transform(left_inner_spacer("left_inner_spacer"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def left_inner_spacer(name, w=101.6, d=203.2, t=12.7, opening_length=44.45, wall_angle=22.5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    return sloped_opening(plate, w - 2 * t, opening_length, t, -d / 2 + 2.5 * t, wall_angle)


def sloped_opening(plate, width, length, thickness, top_start, angle):
    shift = thickness / math.tan(math.radians(angle))
    section = s3d.poly(
        [
            (top_start, thickness / 2),
            (top_start + length, thickness / 2),
            (top_start + length + shift, -thickness / 2),
            (top_start + shift, -thickness / 2),
        ]
    )
    tool = s3d.extrude("sloping opening", section, width, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    return s3d.cut(plate, tool)
