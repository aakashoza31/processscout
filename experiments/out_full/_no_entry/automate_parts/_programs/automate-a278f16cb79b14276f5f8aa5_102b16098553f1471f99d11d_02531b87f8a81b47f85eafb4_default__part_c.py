import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def part_c(
    name,
    main_d=20,
    main_l=255,
    main_y=22.5,
    mid_d=14,
    mid_l=30,
    mid_y=-120,
    tip_d=10,
    tip_l=15,
    tip_y=-142.5,
):
    main = s3d.at(s3d.extrude(name, s3d.circle(main_d), main_l, both=True), rx=90, y=main_y)
    mid = s3d.at(s3d.extrude("mid", s3d.circle(mid_d), mid_l, both=True), rx=90, y=mid_y)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l, both=True), rx=90, y=tip_y)
    return s3d.join(main, mid, tip)
