import math

import sand3d as s3d


def support_post_alone():
    b0 = support_post_body()
    return s3d.assembly("support_post_alone", b0)


def support_post_body():
    return s3d.group(
        "support_post_body",
        s3d.transform(support_post("support_post"), x=0, y=0, z=1219.2, rx=0, ry=0, rz=0),
    )


def support_post(name, w=105.06, d=50.8, h=2438.4):
    post = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    return post
