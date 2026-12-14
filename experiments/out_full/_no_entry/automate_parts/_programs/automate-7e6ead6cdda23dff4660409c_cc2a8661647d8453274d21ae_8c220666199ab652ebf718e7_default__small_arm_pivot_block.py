import math

import sand3d as s3d


def small_arm_pivot_block_alone():
    b0 = small_arm_pivot_block_body()
    return s3d.assembly("small_arm_pivot_block_alone", b0)


def small_arm_pivot_block_body():
    return s3d.group(
        "small_arm_pivot_block_body",
        s3d.transform(
            small_arm_pivot_block("small_arm_pivot_block"), x=0, y=0, z=16.04, rx=0, ry=0, rz=0
        ),
    )


def small_arm_pivot_block(
    name, w=32.08, depth=40, h=32.08, boss_d=10, boss_length=5, groove_depth=10, edge_radius=2
):
    core_depth = depth - 2 * boss_length
    body = rear_rounded_block(name, w, core_depth, h, edge_radius)
    body = vee_groove(body, h, core_depth, groove_depth)
    boss = s3d.at(s3d.cylinder("pivot", boss_d, boss_length), rx=90, y=-core_depth / 2)
    other_boss = s3d.transform(s3d.copy(boss), mirror="y")
    return s3d.join(body, boss, other_boss)


def vee_groove(body, h, length, depth):
    profile = s3d.poly([(-depth / 2, h / 2), (depth / 2, h / 2), (0, h / 2 - depth)])
    tool = s3d.at(s3d.extrude("vee", profile, length, both=True), rx=90)
    return s3d.cut(body, tool)


def rear_rounded_block(name, w, depth, h, r):
    x = w / 2
    y = depth / 2
    z = h / 2
    plan = s3d.poly(
        [
            (-x, -y),
            (x, -y),
            (x, y - r),
            s3d.arc(center=(x - r, y - r), r=r, start=0, end=90),
            (-x + r, y),
            s3d.arc(center=(-x + r, y - r), r=r, start=90, end=180),
        ]
    )
    body = s3d.extrude(name, plan, h, both=True)
    side = s3d.poly(
        [
            (-y, -z),
            (y - r, -z),
            s3d.arc(center=(y - r, -z + r), r=r, start=270, end=360),
            (y, z),
            (-y, z),
        ]
    )
    limit = s3d.at(s3d.extrude("bottom_round", side, w, both=True), rx=90, rz=90)
    return s3d.intersect(body, limit)
