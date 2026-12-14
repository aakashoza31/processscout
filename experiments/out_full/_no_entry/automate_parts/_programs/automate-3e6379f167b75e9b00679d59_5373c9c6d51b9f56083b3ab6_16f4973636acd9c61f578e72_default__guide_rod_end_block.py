import math

import sand3d as s3d


def guide_rod_end_block_alone():
    b0 = guide_rod_end_block_body()
    return s3d.assembly("guide_rod_end_block_alone", b0)


def guide_rod_end_block_body():
    return s3d.group(
        "guide_rod_end_block_body",
        s3d.transform(
            guide_rod_end_block("guide_rod_end_block"), x=0, y=0, z=25.25, rx=0, ry=0, rz=0
        ),
    )


def guide_rod_end_block(
    name,
    w=40,
    length=73,
    h=50.5,
    radius=5,
    base_h=25,
    post_w=23,
    post_l=24,
    relief_w=15,
    slot_d=8.2,
    hole_d=3.4,
    screw_d=2.5,
):
    top = -h / 2 + base_h
    px = (post_w - w) / 2
    py = -(length - post_l) / 2
    base = s3d.at(s3d.extrude(name, s3d.rect(w, length), base_h, both=True), z=-h / 2 + base_h / 2)
    s3d.fillet(base, radius)
    post = s3d.at(
        s3d.extrude("post", s3d.rect(post_w, post_l, r=radius), h - radius),
        x=px,
        y=py,
        z=-h / 2 + radius,
    )
    collar = root_blend(post_w, post_l, radius, top)
    s3d.at(collar, x=px, y=py)
    limit = s3d.extrude("limit", s3d.rect(w, length), h, both=True)
    s3d.intersect(collar, limit)
    s3d.join(base, post, collar)
    relief = s3d.at(
        s3d.box("relief", relief_w, length + 2 * radius, base_h - radius), x=relief_w / 2, z=-h / 2
    )
    end_relief = s3d.at(
        s3d.box("edge_relief", w / 2 - relief_w, length + 2 * radius, base_h - 2 * radius),
        x=(w / 2 + relief_w) / 2,
        z=-h / 2,
    )
    s3d.cut(base, relief, end_relief)
    fork = s3d.at(s3d.box("fork", w, slot_d, radius + 0.5), x=px, y=py + 1, z=h / 2 - radius - 0.5)
    s3d.cut(base, fork)
    top_holes(base, hole_d, radius, relief_w / 2, top)
    post_holes(base, screw_d, h / 2, px, py)
    cross_hole(base, slot_d, -w / 2, 11.5, -h / 2 + 2 * radius, w / 2)
    cross_hole(base, slot_d, -w / 2, -23.5, h / 2 - radius - 0.5, w / 2)
    return base


def root_blend(w, l, r, z):
    collar = s3d.at(s3d.extrude("root", s3d.rect(w + 2 * r, l + 2 * r, r=2 * r), r), z=z)
    rounding = s3d.wire("rounding", collar.edge("top"), 2 * r)
    return s3d.cut(collar, rounding)


def top_holes(ob, d, depth, x, z):
    return s3d.hole(ob, d, depth=depth, on=s3d.grid(1, 2, 0, 25).move(x=x, y=-1, z=z))


def post_holes(ob, d, z, x, y):
    return s3d.hole(ob, d, depth=13.5, on=s3d.grid(1, 2, 0, 18).move(x=x, y=y, z=z))


def cross_hole(ob, d, x, y, z, depth):
    return s3d.hole(ob, d, depth=depth, on=s3d.Frame((x, y, z), normal=(-1, 0, 0)))
