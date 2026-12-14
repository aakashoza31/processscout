import math

import sand3d as s3d


def hinge_bracket_alone():
    b0 = hinge_bracket_body()
    return s3d.assembly("hinge_bracket_alone", b0)


def hinge_bracket_body():
    return s3d.group(
        "hinge_bracket_body",
        s3d.transform(hinge_bracket("hinge_bracket"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def hinge_bracket(name, width=38.1, length=254, wall=2.286, radius=3.175, end_angle=30):
    axis = s3d.Frame().turn(rx=90)
    outer = s3d.extrude(name, s3d.rect(width, width, r=radius), length, both=True, on=axis)
    bore = s3d.extrude(
        "core",
        s3d.rect(width - 2 * wall, width - 2 * wall, r=radius),
        length + 2 * wall,
        both=True,
        on=axis,
    )
    s3d.cut(outer, bore)
    return mitred_ends(outer, width, length, end_angle)


def mitred_ends(ob, width, length, angle):
    slope = math.tan(math.radians(angle))
    end = length / 2 - width / 2 * slope
    s3d.split(ob, s3d.Frame((0, -end, 0), normal=(0, 1, slope)), keep="above")
    s3d.split(ob, s3d.Frame((0, end, 0), normal=(0, -1, slope)), keep="above")
    return ob
