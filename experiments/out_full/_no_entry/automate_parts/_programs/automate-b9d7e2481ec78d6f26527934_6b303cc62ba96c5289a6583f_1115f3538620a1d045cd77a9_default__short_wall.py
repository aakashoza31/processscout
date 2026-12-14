import math

import sand3d as s3d


def short_wall_alone():
    b0 = short_wall_body()
    return s3d.assembly("short_wall_alone", b0)


def short_wall_body():
    return s3d.group(
        "short_wall_body",
        s3d.transform(short_wall("short_wall"), x=0, y=0, z=36.5, rx=0, ry=0, rz=0),
    )


def short_wall(name, width=12, depth=50, height=73, step=3):
    cutback = width
    plan = s3d.poly(
        [
            (-width / 2, -depth / 2 + cutback),
            (-width / 2, depth / 2 - cutback),
            (width / 2, depth / 2),
            (width / 2, -depth / 2),
        ]
    )
    wall = s3d.extrude(name, plan, height)
    notch = s3d.extrude("lower_notch", s3d.rect(width / 2, depth - 2 * cutback), step)
    notch = s3d.at(notch, x=-width / 4)
    s3d.cut(wall, notch)
    wall = s3d.at(wall, z=-height / 2)
    return wall
