import math

import sand3d as s3d


def support_post_alone():
    b0 = support_post_body()
    return s3d.assembly("support_post_alone", b0)


def support_post_body():
    return s3d.group(
        "support_post_body",
        s3d.transform(support_post("support_post"), x=0, y=0, z=4000, rx=0, ry=0, rz=0),
    )


def support_post(name, w=530, d=530, h=8000):
    post_w = 305
    wall = 10
    plate_t = 50
    post_h = h - plate_t
    post = s3d.extrude("post", s3d.rect(post_w, post_w), post_h, both=True)
    core = s3d.at(
        s3d.extrude("core", s3d.rect(post_w - 2 * wall, post_w - 2 * wall), post_h + 2), z=0
    )
    s3d.cut(post, core)
    s3d.at(post, z=plate_t / 2)
    plate = s3d.at(s3d.extrude("plate", s3d.rect(w, d), plate_t, both=True), z=-h / 2 + plate_t / 2)
    s3d.join(post, plate)
    return post
