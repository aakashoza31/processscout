import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=1.4, rx=0, ry=0, rz=0),
    )


def guide_rail(
    name,
    w=71.16,
    d=32.51,
    t=2.8,
    corner=3,
    recess_w=48,
    recess_edge=-0.25,
    floor_z=-1,
    groove_y=7.69,
    groove_w=2,
    groove_depth=1,
    notch_d=12.29,
    notch_inset=0.95,
    notch_y=3.43,
    hole_d=2,
):
    plate = s3d.extrude(name, s3d.rect(w, d, r=corner), t, both=True)
    plate = mounting_holes(plate, w, d, corner, hole_d)
    plate = side_notch(plate, notch_d, -w / 2 + notch_inset, notch_y, t)
    recess_depth = t / 2 - floor_z
    recess_length = d / 2 + recess_edge
    plate = floor_recess(
        plate, recess_w, recess_length, (recess_edge - d / 2) / 2, t / 2, recess_depth
    )
    plate = guide_groove(plate, w, groove_w, groove_y, t / 2, groove_depth)
    return plate


def mounting_holes(plate, w, d, corner, diameter):
    return s3d.hole(plate, diameter, on=s3d.grid(2, 2, w - 2 * corner, d - 2 * corner))


def side_notch(plate, diameter, x, y, t):
    return s3d.hole(plate, diameter, on=s3d.Frame((x, y, t / 2)))


def floor_recess(plate, width, length, y, z, depth):
    return s3d.pocket(plate, s3d.rect(width, length), depth=depth, on=s3d.Frame((0, y, z)))


def guide_groove(plate, length, width, y, z, depth):
    return s3d.pocket(plate, s3d.rect(length, width), depth=depth, on=s3d.Frame((0, y, z)))
