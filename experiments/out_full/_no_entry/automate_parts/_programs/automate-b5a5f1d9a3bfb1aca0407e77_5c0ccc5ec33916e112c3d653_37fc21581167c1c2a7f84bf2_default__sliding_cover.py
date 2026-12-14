import math

import sand3d as s3d


def sliding_cover_alone():
    b0 = sliding_cover_body()
    return s3d.assembly("sliding_cover_alone", b0)


def sliding_cover_body():
    return s3d.group(
        "sliding_cover_body",
        s3d.transform(sliding_cover("sliding_cover"), x=0, y=0, z=6.8, rx=0, ry=0, rz=0),
    )


def sliding_cover(name, length=49.8, width=25.7, height=13.6):
    top = height / 2
    bottom = -height / 2
    roof_bottom = 1.8
    roof = s3d.at(
        s3d.extrude(name, s3d.rect(length, width), top - roof_bottom, both=True),
        z=(top + roof_bottom) / 2,
    )
    rail_depth = roof_bottom - bottom
    rail_width = 2.6
    rail_length = 35.9
    rail = s3d.at(
        s3d.extrude(name + "_rail", s3d.rect(rail_length, rail_width), rail_depth, both=True),
        x=0.6,
        y=width / 2 - rail_width / 2,
        z=(roof_bottom + bottom) / 2,
    )
    twin = s3d.transform(s3d.copy(rail), mirror="y")
    s3d.join(roof, rail, twin)
    return roof
