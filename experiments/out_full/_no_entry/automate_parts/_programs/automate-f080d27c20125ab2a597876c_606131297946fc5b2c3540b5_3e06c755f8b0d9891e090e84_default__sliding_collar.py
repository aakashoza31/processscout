import math

import sand3d as s3d


def sliding_collar_alone():
    b0 = sliding_collar_body()
    return s3d.assembly("sliding_collar_alone", b0)


def sliding_collar_body():
    return s3d.group(
        "sliding_collar_body",
        s3d.transform(sliding_collar("sliding_collar"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def sliding_collar(
    name,
    length=25,
    outer_d=11.8,
    collar_d=12.7,
    inner_left=10.24,
    inner_right=10.43,
    inner_center=5.68,
):
    body = s3d.at(s3d.cylinder(name, outer_d, length), ry=90, x=-length / 2)
    ring = s3d.at(s3d.cylinder("collar", collar_d, 1), ry=90, x=-0.5)
    s3d.join(body, ring)
    left_bore = s3d.at(s3d.cylinder("left_bore", inner_left, 12), ry=90, x=-12.5)
    right_bore = s3d.at(s3d.cylinder("right_bore", inner_right, 12), ry=90, x=0.5)
    center_bore = s3d.at(s3d.cylinder("center_bore", inner_center, 1), ry=90, x=-0.5)
    s3d.cut(body, left_bore, right_bore, center_bore)
    return body
