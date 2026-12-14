import math

import sand3d as s3d


def extruder_idler_arm_alone():
    b0 = extruder_idler_arm_body()
    return s3d.assembly("extruder_idler_arm_alone", b0)


def extruder_idler_arm_body():
    return s3d.group(
        "extruder_idler_arm_body",
        s3d.transform(
            extruder_idler_arm("extruder_idler_arm"), x=0, y=0, z=13.53, rx=0, ry=0, rz=0
        ),
    )


def extruder_idler_arm(
    name,
    w=52,
    d=12,
    h=27,
    beam=11,
    cheek=4,
    fork_r=6.5,
    fork_x=-19.5,
    relief_r=9.5,
    pivot_d=2.46,
    axle_d=3.5,
    counter_d=8,
    screw_d=3.24,
    feed_d=4.92,
):
    top = h / 2
    bottom = top - beam
    p = s3d.poly(
        [
            (-w / 2, top - 1),
            s3d.arc(center=(-w / 2 + 1, top - 1), r=1, start=180, end=90),
            (w / 2 - relief_r, top),
            s3d.arc(center=(w / 2, top), r=relief_r, start=180, end=270),
            (w / 2, bottom),
            (fork_x + fork_r + 1, bottom),
            s3d.tangent_arc((fork_x + fork_r, bottom - 1)),
            (fork_x + fork_r, -7),
            s3d.arc(center=(fork_x, -7), r=fork_r, start=0, end=-180),
            (-w / 2, top - 1),
        ]
    )
    arm = s3d.at(s3d.extrude(name, p, d, both=True), rx=90)
    arm = fork_gap(arm, w, d, h, beam, cheek, fork_x, fork_r)
    arm = bores(arm, d, top, bottom, pivot_d, axle_d, counter_d, screw_d, feed_d)
    return arm


def fork_gap(arm, w, d, h, beam, cheek, fork_x, fork_r):
    tool = s3d.at(
        s3d.extrude("fork gap", s3d.rect(fork_r * 2, d - 2 * cheek), h),
        x=fork_x,
        z=h / 2 - beam - h,
    )
    return s3d.cut(arm, tool)


def bores(arm, d, top, bottom, pivot_d, axle_d, counter_d, screw_d, feed_d):
    s3d.hole(arm, pivot_d, on=s3d.Frame((-18, d / 2, -8), normal=(0, 1, 0)))
    s3d.hole(arm, axle_d, on=s3d.Frame((-20.5, d / 2, 8), normal=(0, 1, 0)))
    s3d.hole(arm, counter_d, depth=d / 2 + 0.5, on=s3d.Frame((-20.5, -d / 2, 8), normal=(0, -1, 0)))
    s3d.hole(arm, screw_d, depth=top - bottom, on=s3d.Frame((6, 1, top)))
    s3d.hole(arm, feed_d, depth=top - bottom, on=s3d.Frame((-10.5, 1, top)))
    return arm
