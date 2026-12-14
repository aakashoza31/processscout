import math

import sand3d as s3d


def crank_mount_alone():
    b0 = crank_mount_body()
    return s3d.assembly("crank_mount_alone", b0)


def crank_mount_body():
    return s3d.group(
        "crank_mount_body",
        s3d.transform(crank_mount("crank_mount"), x=0, y=0, z=67.53, rx=0, ry=0, rz=0),
    )


def crank_mount(
    name,
    width=50,
    depth=29,
    height=135.06,
    plate_t=15,
    rim=2.5,
    shaft_d=18,
    shaft_l=100,
    top_width=30,
    shoulder=4.53,
    axle_z=-40.47,
    rounding=5,
    bore_d=8,
    tip_d=15,
    tip_l=4,
):
    r = width / 2
    back = -depth / 2
    front = back + plate_t
    outline = s3d.poly(
        [
            (-top_width / 2, shoulder),
            (top_width / 2, shoulder),
            (r, axle_z),
            s3d.arc(center=(0, axle_z), r=r, start=0, end=-180),
            (-top_width / 2, shoulder),
        ],
        fillet=rounding,
    )
    body = s3d.at(s3d.extrude(name, outline, plate_t), rx=90, y=front)
    body = round_plate(body, rounding)
    body = s3d.hole(
        body, width - 2 * rim, on=s3d.Frame((0, back, axle_z), (0, -1, 0)), depth=plate_t - rounding
    )
    shaft = s3d.at(
        s3d.extrude("upright", s3d.circle(shaft_d), shaft_l, both=True),
        y=front - 1,
        z=height / 2 - shaft_l / 2,
    )
    boss = front_boss("boss", front, depth / 2 - tip_l, axle_z, rounding)
    tip = s3d.at(
        s3d.extrude("tip", s3d.circle(tip_d), tip_l), rx=-90, y=depth / 2 - tip_l, z=axle_z
    )
    body = s3d.join(body, shaft, boss, tip)
    return s3d.hole(body, bore_d, on=s3d.Frame((0, depth / 2, axle_z), (0, 1, 0)))


def round_plate(ob, r):
    return s3d.fillet(ob, r, edges="bottom")


def front_boss(name, front, end, z, r):
    p = s3d.poly(
        [
            (0, front),
            (3 * r, front),
            s3d.arc(center=(3 * r, front + r), r=r, start=270, end=180),
            (2 * r, end),
            (0, end),
        ]
    )
    return s3d.at(s3d.revolve(name, p), rx=-90, z=z)
