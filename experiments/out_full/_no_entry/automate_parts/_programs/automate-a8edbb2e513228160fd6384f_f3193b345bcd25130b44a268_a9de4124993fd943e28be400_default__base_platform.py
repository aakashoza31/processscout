import math

import sand3d as s3d


def base_platform_alone():
    b0 = base_platform_body()
    return s3d.assembly("base_platform_alone", b0)


def base_platform_body():
    return s3d.group(
        "base_platform_body",
        s3d.transform(base_platform("base_platform"), x=0, y=0, z=2425.7, rx=0, ry=0, rz=0),
    )


def base_platform(name, width=9779, depth=4826, height=4851.4):
    t = 25.4
    wall_t = 38.1
    wall_w = 1900
    base = s3d.extrude(name, s3d.rect(width, depth), t, both=True)
    base = s3d.at(base, z=-height / 2 + t / 2)
    wall_h = height - t
    wall = s3d.extrude("upright", s3d.rect(wall_w, wall_t), wall_h, both=True)
    wall = s3d.at(wall, x=width / 2 - wall_w / 2, y=-489, z=-height / 2 + t + wall_h / 2)
    return s3d.join(base, wall)
