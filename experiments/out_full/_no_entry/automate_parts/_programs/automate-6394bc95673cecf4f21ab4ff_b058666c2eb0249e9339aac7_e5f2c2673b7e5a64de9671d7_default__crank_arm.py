import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=11.56, rx=0, ry=0, rz=0),
    )


def crank_arm(
    name,
    length=100,
    width=25,
    height=23.12,
    bar_h=15,
    end_length=20,
    end_width=20,
    bore_d=10,
    boss_d=15,
    boss_length=21,
    edge_r=2,
):
    top = height / 2
    bottom = top - bar_h
    arm = s3d.at(
        s3d.extrude(name, s3d.rect(length - end_length, width), bar_h, both=True),
        x=-end_length / 2,
        z=top - bar_h / 2,
    )
    end = s3d.at(
        s3d.extrude("end", s3d.rect(end_length, end_width), bar_h, both=True),
        x=(length - end_length) / 2,
        z=top - bar_h / 2,
    )
    arm = s3d.join(arm, end)
    s3d.fillet(arm, edge_r)
    boss = pivot_boss(boss_d, boss_length, bottom, edge_r)
    arm = s3d.join(arm, boss)
    pivot_holes(arm, bore_d, bottom, length, top, bar_h)
    return arm


def pivot_boss(d, length, z, radius):
    boss = s3d.at(s3d.extrude("pivot", s3d.circle(d), length, both=True), rx=90, z=z)
    return s3d.fillet(boss, radius)


def pivot_holes(arm, diameter, bottom, length, top, bar_h):
    s3d.hole(arm, diameter, on=s3d.Frame((0, 0, bottom), normal=(0, 1, 0)))
    s3d.hole(arm, diameter, on=s3d.Frame((42.09, 0, top - bar_h / 2), normal=(0, 1, 0)))
    s3d.hole(arm, diameter, on=s3d.Frame((-41.13, 0, 0)))
