import math

import sand3d as s3d


def upper_bearing_block_alone():
    b0 = upper_bearing_block_body()
    return s3d.assembly("upper_bearing_block_alone", b0)


def upper_bearing_block_body():
    return s3d.group(
        "upper_bearing_block_body",
        s3d.transform(
            upper_bearing_block("upper_bearing_block"), x=0, y=0, z=7.39, rx=0, ry=0, rz=0
        ),
    )


def upper_bearing_block(name, w=20, length=30, h=14.78):
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    large = s3d.at(
        s3d.extrude("large_bore", s3d.circle(10.2), 27.5, both=True), y=-1.25, z=7.61, rx=90
    )
    small = s3d.at(s3d.extrude("small_bore", s3d.circle(8.2), 2, both=True), y=14, z=7.61, rx=90)
    bevel = s3d.at(s3d.cone("lead_in", 9.2, 0.5, d2=8.2), y=12.75, z=7.61, rx=90)
    s3d.cut(body, large, small, bevel)
    return body
