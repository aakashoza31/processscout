import math
import sand3d as s3d


def pipe_clamp():
    fixed_base = fixed_base_body()
    sliding_jaw_carriage = jaw(fixed_base, "sliding_jaw_carriage", x=33.07, y=16.98, z=61.48, rx=90)
    adjustable_post = post(sliding_jaw_carriage, "adjustable_post", x=-33.02, y=20.58, z=-6.23, rx=90)
    return s3d.assembly("pipe_clamp", fixed_base, sliding_jaw_carriage, adjustable_post)


def jaw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_jaw_carriage = s3d.at(sliding_jaw_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_jaw_carriage, frame, kind="prismatic", range=(0, 68.6))
    return sliding_jaw_carriage


def post(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_post = s3d.at(adjustable_post_body(name), on=frame)
    s3d.joint(f"{name}_slide", adjustable_post, frame, kind="prismatic", range=(-8.2, 8.2))
    return adjustable_post


def fixed_base_body():
    clamp_base_piece = s3d.transform(clamp_base("fixed_base_piece"), x=0.05, y=-9.45, z=55.13, rx=180, ry=0, rz=0)
    return s3d.group("fixed_base", clamp_base_piece)


def sliding_jaw_carriage_body(name):
    sliding_jaw_carriage_piece = s3d.transform(
        sliding_jaw("sliding_jaw_carriage_piece"), x=-33.02, y=-6.35, z=-17.36, rx=-90, ry=0, rz=0
    )
    return s3d.group(name, sliding_jaw_carriage_piece)


def adjustable_post_body(name):
    adjustable_post_piece = s3d.transform(clamp_post("adjustable_post_piece"), x=0, y=0, z=41.02, rx=0, ry=0, rz=0)
    return s3d.group(name, adjustable_post_piece)


def clamp_base(name, w=77.04, d=65.57, h=26.24):
    body = s3d.extrude(name, s3d.rect(50.8, 38.1, r=8), h, both=True)
    cap = s3d.at(s3d.extrude("cap", s3d.circle(53.34), h, both=True), y=3.92)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(50.8, 16, r=3), h, both=True), y=-20)
    ears = s3d.at(s3d.extrude("ears", s3d.rect(w, 6.35, r=2), h, both=True), y=-29.61)
    s3d.join(body, cap, neck, ears)
    s3d.hole(body, 29.46, on=(0, 3.92))
    s3d.hole(body, 15.24, on=(-14.73, 3.92))
    s3d.hole(body, 22.61, on=(0, -32.79))
    face = s3d.Frame((0, -29.61, 0), normal=(0, 1, 0))
    s3d.hole(body, 5.59, depth=6.35, on=s3d.grid(2, 2, 66.04, 15.24, on=face))
    return body


def sliding_jaw(
    name,
    width=76.2,
    height=25.4,
    thickness=6.35,
    outer_d=35.28,
    inner_d=22.58,
    arc_y=-11.13,
    back_y=-7.96,
    corner=5.08,
    hole_d=5.59,
    hole_x=33.02,
    hole_z=7.62,
):
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width, height, r=corner), thickness, both=True), rx=90, y=back_y + thickness / 2
    )
    bow = s3d.at(s3d.extrude("bow", s3d.circle(outer_d), height, both=True), y=arc_y)
    trim = s3d.at(s3d.extrude("trim", s3d.rect(width, outer_d), height, both=True), y=back_y + outer_d / 2)
    bow = s3d.intersect(bow, trim)
    plate = s3d.join(plate, bow)
    plate = central_opening(plate, inner_d, arc_y)
    plate = mounting_holes(plate, hole_d, hole_x, hole_z)
    return plate


def central_opening(ob, diameter, y):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, y, 0)))


def mounting_holes(ob, diameter, x, z):
    return s3d.hole(ob, diameter, on=s3d.grid(2, 2, 2 * x, 2 * z, on=s3d.bbox(ob, "-Y")))


def clamp_post(name):
    return s3d.at(s3d.extrude(name, s3d.circle(22.58), 82.04, both=True))
