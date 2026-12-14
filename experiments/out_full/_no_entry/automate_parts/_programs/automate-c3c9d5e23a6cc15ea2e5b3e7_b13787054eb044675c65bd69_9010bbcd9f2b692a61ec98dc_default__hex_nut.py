import math

import sand3d as s3d


def hex_nut_alone():
    b0 = hex_nut_body()
    return s3d.assembly("hex_nut_alone", b0)


def hex_nut_body():
    return s3d.group(
        "hex_nut_body",
        s3d.transform(hex_nut("hex_nut"), x=0, y=0, z=50.84, rx=0, ry=0, rz=0),
    )


def hex_nut(
    name,
    across_corners=117.4,
    length=50.8,
    bore_d=50.8,
    counter_d=66.04,
    bevel=5,
    axis_y=0.79,
    pitch=15.875,
    flank=10,
    root_width=5.08,
):
    blank = s3d.extrude(name, s3d.polygon(6, across_corners), length, both=True)
    s3d.chamfer(blank, bevel, edges="top bottom")
    bore(blank, bore_d, counter_d, length, pitch, flank, root_width)
    return s3d.at(blank, rx=90, y=axis_y)


def bore(blank, diameter, counter_d, length, pitch, flank, root_width):
    s3d.hole(blank, diameter)
    depth = (counter_d - diameter) / 2
    inner_r = diameter / 2 - depth / 2
    crest_width = root_width + 3 * depth * math.tan(math.radians(flank))
    outer_angle = 180 * root_width / pitch
    inner_angle = 180 * crest_width / pitch
    profile = s3d.poly(
        [
            s3d.arc(r=counter_d / 2, start=-outer_angle, end=outer_angle),
            (
                inner_r * math.cos(math.radians(inner_angle)),
                inner_r * math.sin(math.radians(inner_angle)),
            ),
            s3d.arc(r=inner_r, start=inner_angle, end=-inner_angle),
        ]
    )
    height = length + 2 * pitch
    tool = s3d.extrude("groove", profile, height, twist=360 * height / pitch)
    s3d.at(tool, z=-height / 2 + length / 8)
    s3d.cut(blank, tool)
