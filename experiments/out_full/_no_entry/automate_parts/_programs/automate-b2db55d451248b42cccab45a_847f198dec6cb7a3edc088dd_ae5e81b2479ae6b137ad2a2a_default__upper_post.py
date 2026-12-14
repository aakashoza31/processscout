import math

import sand3d as s3d


def upper_post_alone():
    b0 = upper_post_body()
    return s3d.assembly("upper_post_alone", b0)


def upper_post_body():
    return s3d.group(
        "upper_post_body",
        s3d.transform(upper_post("upper_post"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def upper_post(name, width=10, depth=30, height=100, bore_d=5):
    post = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    s3d.hole(post, bore_d, on=(0, 0, -height / 2), depth=10)
    point = s3d.at(
        s3d.cone("drill_point", bore_d, bore_d / 2, d2=0), z=-height / 2 + 10 + bore_d / 2
    )
    s3d.cut(post, point)
    return post
