import math

import sand3d as s3d


def hollow_support_post_alone():
    b0 = hollow_support_post_body()
    return s3d.assembly("hollow_support_post_alone", b0)


def hollow_support_post_body():
    return s3d.group(
        "hollow_support_post_body",
        s3d.transform(
            hollow_support_post("hollow_support_post"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0
        ),
    )


def hollow_support_post(name, width=26, depth=26, height=35, bore_d=2.5):
    wall = 2
    outer_radius = 5
    inner_radius = outer_radius - wall
    floor = wall
    post = s3d.extrude(name, s3d.rect(width, depth, r=outer_radius), height, both=True)
    s3d.pocket(
        post,
        s3d.rect(width - 2 * wall, depth - 2 * wall, r=inner_radius),
        depth=height - floor,
        on=post.face("top"),
    )
    s3d.hole(post, bore_d, depth=floor, on=post.face("bottom"))
    return post
