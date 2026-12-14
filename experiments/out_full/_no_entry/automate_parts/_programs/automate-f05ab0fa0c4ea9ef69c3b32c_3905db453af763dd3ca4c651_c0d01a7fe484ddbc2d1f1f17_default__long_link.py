import math

import sand3d as s3d


def long_link_alone():
    b0 = long_link_body()
    return s3d.assembly("long_link_alone", b0)


def long_link_body():
    return s3d.group(
        "long_link_body",
        s3d.transform(long_link("long_link"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def long_link(name, length=38, thickness=2, height=10):
    left_x = -14
    right_x = 16
    large_r = height / 2
    small_r = 3
    web_len = right_x - left_x
    web = s3d.extrude(
        "web",
        s3d.poly([(left_x, -large_r), (right_x, -small_r), (right_x, small_r), (left_x, large_r)]),
        thickness,
        both=True,
    )
    ends = s3d.extrude("ends", s3d.circle(large_r * 2), thickness, both=True)
    ends = s3d.at(ends, x=left_x)
    tip = s3d.extrude("tip", s3d.circle(small_r * 2), thickness, both=True)
    tip = s3d.at(tip, x=right_x)
    s3d.join(web, ends, tip)
    s3d.hole(web, 6, on=s3d.Frame((left_x, 0, 0)))
    s3d.hole(web, 3, on=s3d.Frame((right_x, 0, 0)))
    return s3d.at(web, rx=90)
