import math

import sand3d as s3d


def sliding_link_alone():
    b0 = sliding_link_body()
    return s3d.assembly("sliding_link_alone", b0)


def sliding_link_body():
    return s3d.group(
        "sliding_link_body",
        s3d.transform(sliding_link("sliding_link"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def sliding_link(
    name, length=60, width=30, thickness=15, bore_d=24, bore_y=-7, end_land=20, groove_h=5
):
    body = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    groove = s3d.extrude(
        "end_groove", s3d.rect(length / 2 - end_land, width + 2), groove_h, both=True
    )
    left_groove = s3d.at(s3d.copy(groove), x=-(length / 2 + end_land) / 2)
    right_groove = s3d.at(s3d.copy(groove), x=(length / 2 + end_land) / 2)
    s3d.cut(body, left_groove, right_groove)
    s3d.hole(body, bore_d, on=(0, bore_y))
    return body
