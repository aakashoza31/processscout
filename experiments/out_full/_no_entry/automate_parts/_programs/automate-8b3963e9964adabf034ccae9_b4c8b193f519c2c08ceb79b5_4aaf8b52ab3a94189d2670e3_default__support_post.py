import math

import sand3d as s3d


def support_post_alone():
    b0 = support_post_body()
    return s3d.assembly("support_post_alone", b0)


def support_post_body():
    return s3d.group(
        "support_post_body",
        s3d.transform(support_post("support_post"), x=0, y=0, z=203.2, rx=0, ry=0, rz=0),
    )


def support_post(
    name,
    width=198.12,
    height=406.4,
    foot_h=25.4,
    flat_offset=60.32,
    bore_d=10.72,
    bore_depth=19.05,
    bolt_r=82.55,
):
    bottom = -height / 2
    stock = s3d.at(s3d.cylinder(name, width, height - foot_h), z=bottom + foot_h)
    flats = s3d.at(
        s3d.extrude("flats", s3d.polygon(3, 4 * flat_offset), height - foot_h),
        rz=90,
        z=bottom + foot_h,
    )
    post = s3d.intersect(stock, flats)
    foot = s3d.at(s3d.cylinder("foot", width, foot_h), z=bottom)
    post = s3d.join(post, foot)
    drill_mounts(post, bore_d, bore_depth, bolt_r, bottom)
    return post


def drill_mounts(post, diameter, depth, radius, bottom):
    face = s3d.Frame((0, 0, bottom), normal=(0, 0, -1))
    s3d.hole(post, diameter, depth=depth, on=s3d.ring(8, radius, on=face))
    s3d.hole(post, diameter, depth=depth, on=face)
    return post
