import math

import sand3d as s3d


def base_alone():
    b0 = base_body()
    return s3d.assembly("base_alone", b0)


def base_body():
    return s3d.group(
        "base_body",
        s3d.transform(base("base"), x=0, y=0, z=95, rx=0, ry=0, rz=0),
    )


def base(name, w=35, d=30, h=190):
    post_w = 10
    post = s3d.at(s3d.extrude("post", s3d.rect(post_w, d), h, both=True), x=12.5)
    ledge_t = 5
    ledge_w = w - post_w
    lower = s3d.at(
        s3d.extrude("lower ledge", s3d.rect(ledge_w, d), ledge_t, both=True), x=-5, z=-87.5
    )
    upper = s3d.at(
        s3d.extrude("upper ledge", s3d.rect(ledge_w, d), ledge_t, both=True), x=-5, z=-70.5
    )
    s3d.join(post, lower, upper)
    s3d.hole(post, 5, depth=10, on=s3d.local(post, 0, 0, 90))
    return post
