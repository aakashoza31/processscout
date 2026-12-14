import math

import sand3d as s3d


def flanged_post_alone():
    b0 = flanged_post_body()
    return s3d.assembly("flanged_post_alone", b0)


def flanged_post_body():
    return s3d.group(
        "flanged_post_body",
        s3d.transform(flanged_post("flanged_post"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def flanged_post(name, shaft_d=4, height=20, flange_d=7.6, flange_h=0.5, tip_d=3, socket_depth=1.5):
    bottom = -height / 2
    shoulder = bottom + flange_h
    taper_h = (flange_d - shaft_d) / 2
    tip_h = (shaft_d - tip_d) / 2
    post = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (flange_d / 2, bottom),
                (flange_d / 2, shoulder),
                (shaft_d / 2, shoulder + taper_h),
                (shaft_d / 2, height / 2 - tip_h),
                (tip_d / 2, height / 2),
                (0, height / 2),
            ]
        ),
    )
    return hex_socket(post, shaft_d, socket_depth)


def hex_socket(post, across_flats, depth):
    profile = s3d.polygon(6, across_flats / math.cos(math.radians(30)))
    return s3d.pocket(post, profile, depth=depth, on=s3d.bbox(post, "-Z").turn(rz=90))
