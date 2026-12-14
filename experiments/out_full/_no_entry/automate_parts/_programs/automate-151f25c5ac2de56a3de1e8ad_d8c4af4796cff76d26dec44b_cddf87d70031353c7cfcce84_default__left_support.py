import math

import sand3d as s3d


def left_support_alone():
    b0 = left_support_body()
    return s3d.assembly("left_support_alone", b0)


def left_support_body():
    return s3d.group(
        "left_support_body",
        s3d.transform(left_support("left_support"), x=0, y=0, z=16.19, rx=0, ry=0, rz=0),
    )


def left_support(
    name, w=60, d=30, h=30, t=3, upright=15, rail=15, corner=5, edge=3, bore=6.5, toe=2
):
    x0 = -w / 2 - 0.4555
    y0 = -d / 2 - 0.6169
    z0 = -h / 2 - 0.88
    plan = s3d.poly(
        [(x0, y0), (x0 + w, y0), (x0 + w, y0 + rail), (x0 + upright, y0 + d), (x0, y0 + d)]
    )
    foot = s3d.at(s3d.extrude(name, plan, t), z=z0)
    s3d.fillet(foot, toe, edges="top")
    rail_profile = s3d.poly(
        [
            (y0, z0),
            (y0 + rail + toe, z0),
            (y0 + rail + toe, z0 + t),
            s3d.arc(center=(y0 + rail + toe, z0 + t + toe), r=toe, start=270, end=180),
            (y0 + rail, z0 + rail - corner),
            s3d.arc(center=(y0 + rail - corner, z0 + rail - corner), r=corner, start=0, end=90),
            (y0 + corner, z0 + rail),
            s3d.arc(center=(y0 + corner, z0 + rail - corner), r=corner, start=90, end=180),
        ]
    )
    beam = s3d.extrude(
        "rail", rail_profile, w, on=s3d.Frame((x0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
    wall_profile = s3d.poly(
        [
            (y0, z0 - corner),
            (y0 + d, z0 - corner),
            (y0 + d, z0 + h - corner),
            (y0 + d - corner, z0 + h),
            (y0 + rail - corner, z0 + h),
            (y0, z0 + rail - corner),
        ],
        fillet=corner,
    )
    wall = s3d.extrude(
        "upright", wall_profile, upright, on=s3d.Frame((x0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
    s3d.fillet(wall, edge, edges="top bottom")
    wall = s3d.split(wall, s3d.Frame((0, 0, z0)), keep="above")
    s3d.fillet(beam, edge, edges="top bottom")
    s3d.join(foot, beam, wall)
    support_bores(foot, x0, y0, z0, w, h, upright, rail, bore)
    return foot


def support_bores(ob, x0, y0, z0, w, h, upright, rail, d):
    s3d.hole(
        ob, d, on=s3d.Frame((x0 + w, y0 + rail / 2, z0 + rail / 2), normal=(1, 0, 0)), depth=w / 2
    )
    s3d.hole(
        ob,
        d,
        on=s3d.Frame((x0 + upright / 2, y0 + rail, z0 + h), normal=(0, 0, 1)),
        depth=h - rail / 2,
    )
