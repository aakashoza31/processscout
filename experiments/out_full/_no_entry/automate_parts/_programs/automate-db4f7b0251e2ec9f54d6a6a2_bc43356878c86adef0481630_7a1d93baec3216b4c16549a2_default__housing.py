import math

import sand3d as s3d


def housing_alone():
    b0 = housing_body()
    return s3d.assembly("housing_alone", b0)


def housing_body():
    return s3d.group(
        "housing_body",
        s3d.transform(housing("housing"), x=0, y=0, z=23.36, rx=0, ry=0, rz=0),
    )


def housing(
    name,
    w=49,
    d=35,
    h=46.71,
    corner=5,
    side_wall=3,
    skin=2,
    web=5.02,
    floor=4.23,
    notch=8.04,
    notch_h=25,
):
    case = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    case = channels(
        case, w - 2 * side_wall, (d - 2 * skin - web) / 2, (d - 2 * skin + web) / 2, h - floor
    )
    case = reliefs(case, 40.99, 41.06, -42.57, 43.41, 10.19, d)
    case = wall_notch(case, notch, skin, notch_h, d, h)
    return case


def channels(ob, length, width, pitch, depth):
    return s3d.pocket(
        ob, s3d.rect(length, width), depth=depth, on=s3d.grid(1, 2, 0, pitch, on=ob.face("top"))
    )


def reliefs(ob, left_d, right_d, left_x, right_x, height, depth):
    s3d.hole(ob, left_d, on=s3d.Frame((left_x, depth / 2, height), (0, 1, 0)))
    s3d.hole(ob, right_d, on=s3d.Frame((right_x, depth / 2, height), (0, 1, 0)))
    return ob


def wall_notch(ob, width, thickness, height, depth, total_h):
    tool = s3d.extrude("wall opening", s3d.rect(width, thickness * 2), height)
    tool = s3d.at(tool, y=-depth / 2, z=-total_h / 2)
    return s3d.cut(ob, tool)
