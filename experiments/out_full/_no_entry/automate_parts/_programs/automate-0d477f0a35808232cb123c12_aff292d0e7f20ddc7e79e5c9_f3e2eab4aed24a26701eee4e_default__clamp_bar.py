import math

import sand3d as s3d


def clamp_bar_alone():
    b0 = clamp_bar_body()
    return s3d.assembly("clamp_bar_alone", b0)


def clamp_bar_body():
    return s3d.group(
        "clamp_bar_body",
        s3d.transform(clamp_bar("clamp_bar"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def clamp_bar(
    name,
    length=38.1,
    width=12.7,
    height=12.7,
    end_chamfer=2.54,
    nose_chamfer=5.08,
    relief=1.59,
    bore_d=6.76,
    counterbore_d=11.11,
):
    x = length / 2
    y = width / 2
    z = height / 2
    outline = s3d.poly(
        [
            (-x, -y + end_chamfer),
            (-x + end_chamfer, -y),
            (x - nose_chamfer, -y),
            (x, -y + nose_chamfer),
            (x, y - nose_chamfer),
            (x - nose_chamfer, y),
            (-x + end_chamfer, y),
            (-x, y - end_chamfer),
        ]
    )
    bar = s3d.extrude(name, outline, height, both=True)
    bar = end_bevel(bar, length, width, height, nose_chamfer)
    bar = underside_relief(bar, length, width, height, relief)
    s3d.hole(bar, bore_d, on=(-width / 2, 0), cbore=(counterbore_d, height / 2))
    return bar


def end_bevel(bar, length, width, height, bevel):
    x = -length / 2
    z = height / 2
    profile = s3d.poly([(x, z - bevel), (x + bevel, z), (x, z)])
    tool = s3d.extrude("end_bevel", profile, width, both=True)
    tool = s3d.at(tool, rx=90)
    return s3d.cut(bar, tool)


def underside_relief(bar, length, width, height, depth):
    span = length / 2 + width / 2
    tool = s3d.box("underside_relief", span, width, depth)
    tool = s3d.at(tool, x=(width - length) / 4, z=-height / 2)
    return s3d.cut(bar, tool)
