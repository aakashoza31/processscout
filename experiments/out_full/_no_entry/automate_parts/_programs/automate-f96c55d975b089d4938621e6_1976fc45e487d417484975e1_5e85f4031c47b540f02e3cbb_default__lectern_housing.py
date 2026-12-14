import math

import sand3d as s3d


def lectern_housing_alone():
    b0 = lectern_housing_body()
    return s3d.assembly("lectern_housing_alone", b0)


def lectern_housing_body():
    return s3d.group(
        "lectern_housing_body",
        s3d.transform(lectern_housing("lectern_housing"), x=0, y=0, z=426.66, rx=0, ry=0, rz=0),
    )


def lectern_housing(
    name,
    width=1041.4,
    depth=533.39,
    height=853.32,
    thickness=12.5,
    rail_depth=63.5,
    slope_start=106.68,
    front_height=444.5,
):
    t = thickness
    low = -height / 2
    high = height / 2
    back = -depth / 2
    front = depth / 2
    shoulder = back + rail_depth
    top_front = low + front_height
    side_profile = s3d.poly(
        [
            (-low, back),
            (-low, front),
            (-top_front, front),
            (-(high - slope_start), shoulder),
            (-high, shoulder),
            (-high, back),
        ]
    )
    side = s3d.at(s3d.extrude(name, side_profile, t, both=True), ry=90, x=(width - t) / 2)
    twin = s3d.transform(s3d.copy(side), mirror="x")
    bottom = s3d.at(s3d.extrude("bottom", s3d.rect(width, depth), t), z=low)
    wall = s3d.at(
        s3d.extrude("front wall", s3d.rect(width, t), front_height), y=front - t / 2, z=low
    )
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(width, rail_depth), t), y=back + rail_depth / 2, z=high - t
    )
    return s3d.join(side, twin, bottom, wall, rail)
