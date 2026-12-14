import math

import sand3d as s3d


def support_post_alone():
    b0 = support_post_body()
    return s3d.assembly("support_post_alone", b0)


def support_post_body():
    return s3d.group(
        "support_post_body",
        s3d.transform(support_post("support_post"), x=0, y=0, z=81.92, rx=0, ry=0, rz=0),
    )


def support_post(name, width=44.87, depth=50, height=163.83, bore_d=13, shaft_d=23):
    post = s3d.extrude(name, s3d.rect(width, depth / 2), height, both=True)
    post = s3d.at(post, y=depth / 4)
    s3d.hole(post, bore_d, depth=depth / 2, on=s3d.local(post, 0, depth / 4, 56.91, 90, 0, 0))
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), depth / 2, both=True)
    shaft = s3d.at(shaft, y=-depth / 4, z=56.91, rx=90)
    s3d.join(post, shaft)
    return post
