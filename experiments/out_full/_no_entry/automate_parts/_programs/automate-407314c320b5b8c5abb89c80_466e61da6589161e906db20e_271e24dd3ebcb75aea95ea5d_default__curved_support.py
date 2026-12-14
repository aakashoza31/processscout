import math

import sand3d as s3d


def curved_support_alone():
    b0 = curved_support_body()
    return s3d.assembly("curved_support_alone", b0)


def curved_support_body():
    return s3d.group(
        "curved_support_body",
        s3d.transform(curved_support("curved_support"), x=0, y=0, z=3.63, rx=0, ry=0, rz=0),
    )


def curved_support(
    name,
    width=10,
    length=23,
    height=7.27,
    base_t=3,
    ledge_h=2,
    wall=1,
    recess_w=4,
    recess_l=6,
    saddle_r=20,
):
    bottom = -height / 2
    base = s3d.at(s3d.extrude(name, s3d.rect(width, length, r=wall / 2), base_t), z=bottom)
    ledge = s3d.at(
        s3d.extrude("ledge", s3d.rect(width - 2 * wall, length - 8 * wall, r=wall / 2), ledge_h),
        z=bottom + base_t,
    )
    roof = s3d.at(
        s3d.extrude(
            "roof", s3d.rect(width - 2 * wall, length - 11 * wall), height - base_t - ledge_h
        ),
        y=-base_t / 2,
        z=bottom + base_t + ledge_h,
    )
    base = s3d.join(base, ledge, roof)
    base = saddle(base, saddle_r, -base_t / 2, 22.73)
    return underside(base, recess_w, recess_l, base_t + ledge_h, bottom, -base_t / 2)


def saddle(ob, radius, y, z):
    return s3d.hole(ob, 2 * radius, on=s3d.Frame((0, y, z), normal=(1, 0, 0)))


def underside(ob, width, length, depth, bottom, y):
    return s3d.pocket(
        ob, s3d.rect(width, length), depth=depth, on=s3d.Frame((0, y, bottom), normal=(0, 0, -1))
    )
