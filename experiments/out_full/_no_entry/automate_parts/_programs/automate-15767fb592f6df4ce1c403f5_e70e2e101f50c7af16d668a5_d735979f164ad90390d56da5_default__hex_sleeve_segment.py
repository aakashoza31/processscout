import math

import sand3d as s3d


def hex_sleeve_segment_alone():
    b0 = hex_sleeve_segment_body()
    return s3d.assembly("hex_sleeve_segment_alone", b0)


def hex_sleeve_segment_body():
    return s3d.group(
        "hex_sleeve_segment_body",
        s3d.transform(hex_sleeve_segment("hex_sleeve_segment"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def hex_sleeve_segment(name, width=110.85, depth=128, height=30):
    outer_radius = depth / 2
    inner_radius = outer_radius * 0.70
    outer = s3d.at(s3d.extrude(name, s3d.polygon(6, 2 * outer_radius), height, both=True), rz=90)
    opening = s3d.at(
        s3d.extrude("opening", s3d.polygon(6, 2 * inner_radius), height + 2, both=True), rz=90
    )
    return s3d.cut(outer, opening)
