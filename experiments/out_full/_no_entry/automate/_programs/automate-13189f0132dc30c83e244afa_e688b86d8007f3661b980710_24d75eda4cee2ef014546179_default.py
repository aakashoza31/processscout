import sand3d as s3d
import math


def four_post_platform():
    fixed_post = fixed_post_body()
    platform = sliding_platform(fixed_post, "platform", x=648.98, y=357.15, z=57.31)
    left_post = post(platform, "left_post", x=-1295.92, rx=-180)
    rear_post = post(platform, "rear_post", x=-1298.58, y=-697.19, rx=-180)
    right_post = post(platform, "right_post", x=-2.66, y=-697.19, rx=-180)
    return s3d.assembly("four_post_platform", fixed_post, platform, left_post, rear_post, right_post)


def sliding_platform(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    platform = s3d.at(platform_body(name), on=frame)
    s3d.joint(f"{name}_slide", platform, frame, kind="prismatic", range=(0, 616.1))
    return platform


def post(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    post_body_obj = s3d.at(post_body(name), on=frame)
    s3d.joint(f"{name}_slide", post_body_obj, frame, kind="prismatic", range=(0, 57.3))
    return post_body_obj


def fixed_post_body():
    support_rod_1 = support_rod("support_rod_1")
    support_rod_1 = s3d.transform(support_rod_1, x=648.98, y=357.15, z=362.11, rx=0, ry=0, rz=0)
    return s3d.group("fixed_post", support_rod_1)


def platform_body(name):
    platform_piece = mounting_plate(f"{name}_piece")
    platform_piece = s3d.transform(platform_piece, x=-649.02, y=-357.11, z=-31.92, rx=0, ry=0, rz=0)
    return s3d.group(name, platform_piece)


def post_body(name):
    post_piece = support_rod(f"{name}_piece")
    post_piece = s3d.transform(post_piece, x=0, y=0, z=-304.8, rx=0, ry=0, rz=0)
    return s3d.group(name, post_piece)


def support_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(76.2), 609.6, both=True))


def mounting_plate(name, w=1524, d=889, t=50.8, bore_d=76.2):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, depth=t / 2, on=[(-646.9, 357.11), (646.36, -340.07), (-649.56, -340.07), (649.02, 357.11)])
    return plate
