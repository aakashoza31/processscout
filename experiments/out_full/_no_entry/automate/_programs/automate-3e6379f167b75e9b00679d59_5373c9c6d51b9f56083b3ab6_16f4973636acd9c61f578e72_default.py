import sand3d as s3d
import math


def guide_rod_support_assembly():
    near_rod_support = near_rod_support_body()
    guide_rod_carrier = guide_rod(near_rod_support, "guide_rod_carrier", x=-329.99, y=11.52, z=40.49, ry=90)
    far_rod_support = rod_support(guide_rod_carrier, "far_rod_support", z=660, rx=180, rz=90)
    return s3d.assembly("guide_rod_support_assembly", near_rod_support, guide_rod_carrier, far_rod_support)


def guide_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    guide_rod_carrier = s3d.at(guide_rod_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", guide_rod_carrier, frame, kind="continuous")
    return guide_rod_carrier


def rod_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    far_rod_support = s3d.at(far_rod_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", far_rod_support, frame, kind="continuous")
    return far_rod_support


def near_rod_support_body():
    guide_rod_end_block_1 = s3d.transform(
        guide_rod_end_block("guide_rod_end_block_1"), x=-329.99, y=0.02, z=25.24, rx=180, ry=0, rz=180
    )
    return s3d.group("near_rod_support", guide_rod_end_block_1)


def guide_rod_carrier_body(name):
    piece = s3d.transform(guide_rod_shaft(f"{name}_piece"), x=0, y=0, z=330, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def far_rod_support_body(name):
    piece = s3d.transform(guide_rod_end_block(f"{name}_piece"), x=-11.5, y=-15.25, z=0, rx=0, ry=90, rz=-90)
    return s3d.group(name, piece)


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
    post = s3d.at(s3d.extrude("post", s3d.rect(post_w, post_l, r=radius), h - radius), x=px, y=py, z=-h / 2 + radius)
    collar = root_blend(post_w, post_l, radius, top)
    s3d.at(collar, x=px, y=py)
    limit = s3d.extrude("limit", s3d.rect(w, length), h, both=True)
    s3d.intersect(collar, limit)
    s3d.join(base, post, collar)
    relief = s3d.at(s3d.box("relief", relief_w, length + 2 * radius, base_h - radius), x=relief_w / 2, z=-h / 2)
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


def guide_rod_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 660.0, both=True), rx=90)
