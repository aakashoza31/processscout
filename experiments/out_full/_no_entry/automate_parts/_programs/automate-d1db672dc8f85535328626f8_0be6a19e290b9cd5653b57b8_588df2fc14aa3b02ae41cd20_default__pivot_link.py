import math

import sand3d as s3d


def pivot_link_alone():
    b0 = pivot_link_body()
    return s3d.assembly("pivot_link_alone", b0)


def pivot_link_body():
    return s3d.group(
        "pivot_link_body",
        s3d.transform(pivot_link("pivot_link"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def pivot_link(name, length=45.72, width=10.16, height=25.4):
    right_r = width / 2
    left_r = right_r / 2
    right_x = length / 2 - right_r
    left_x = -length / 2 + left_r
    left_y = -right_r / 2
    outline = s3d.poly(
        [
            (left_x, left_y + left_r),
            (right_x, right_r),
            (right_x, -right_r),
            (left_x, left_y - left_r),
        ]
    )
    body = s3d.extrude(name, outline, height, both=True)
    left_cap = s3d.at(
        s3d.extrude("left_cap", s3d.circle(left_r * 2), height, both=True), x=left_x, y=left_y
    )
    right_cap = s3d.at(
        s3d.extrude("right_cap", s3d.circle(right_r * 2), height, both=True), x=right_x
    )
    s3d.join(body, left_cap, right_cap)
    s3d.hole(body, width / 4, on=(right_x, 0))
    return body
