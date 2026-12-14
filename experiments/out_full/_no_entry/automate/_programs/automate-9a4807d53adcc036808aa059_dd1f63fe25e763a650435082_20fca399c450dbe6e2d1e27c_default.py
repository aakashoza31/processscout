import sand3d as s3d
import math


def support_pole():
    pole_structure = pole_structure_body()
    sliding_rod_carriage = adjustment_rod(pole_structure, "sliding_rod_carriage", x=25.03, y=-45.21, z=417.55, ry=-90)
    return s3d.assembly("support_pole", pole_structure, sliding_rod_carriage)


def adjustment_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod_carriage = s3d.at(sliding_rod_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod_carriage, frame, kind="prismatic", range=(-3721, 3771))
    return sliding_rod_carriage


def pole_structure_body():
    steel_rod_2 = s3d.transform(steel_rod("pole_structure_steel_rod_2"), x=25.03, y=-45.21, z=417.55)
    steel_rod_3 = s3d.transform(steel_rod("pole_structure_steel_rod_3"), x=25.03, y=208.75, z=265.05, rz=90)
    support_post_piece = s3d.transform(support_post("pole_structure_support_post"), x=0.03, y=-197.71, z=265.05, ry=90)
    return s3d.group("pole_structure", steel_rod_2, steel_rod_3, support_post_piece)


def sliding_rod_carriage_body(name):
    piece = s3d.transform(steel_rod(f"{name}_piece"), ry=90)
    return s3d.group(name, piece)


def steel_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(15.74), 507.93, both=True), ry=90)


def support_post(name, w=530, d=530, h=8000):
    post_w = 305
    wall = 10
    plate_t = 50
    post_h = h - plate_t
    post = s3d.extrude("post", s3d.rect(post_w, post_w), post_h, both=True)
    core = s3d.at(s3d.extrude("core", s3d.rect(post_w - 2 * wall, post_w - 2 * wall), post_h + 2), z=0)
    s3d.cut(post, core)
    s3d.at(post, z=plate_t / 2)
    plate = s3d.at(s3d.extrude("plate", s3d.rect(w, d), plate_t, both=True), z=-h / 2 + plate_t / 2)
    s3d.join(post, plate)
    return post
