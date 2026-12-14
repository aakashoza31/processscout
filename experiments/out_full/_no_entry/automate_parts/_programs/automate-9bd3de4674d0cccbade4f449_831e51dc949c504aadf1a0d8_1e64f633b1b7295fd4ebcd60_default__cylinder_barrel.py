import math

import sand3d as s3d


def cylinder_barrel_alone():
    b0 = cylinder_barrel_body()
    return s3d.assembly("cylinder_barrel_alone", b0)


def cylinder_barrel_body():
    return s3d.group(
        "cylinder_barrel_body",
        s3d.transform(cylinder_barrel("cylinder_barrel"), x=0, y=0, z=237.29, rx=0, ry=0, rz=0),
    )


def cylinder_barrel(
    name, height=381, lower_outer=457, upper_outer=324, lower_inner=437.96, upper_inner=304.96
):
    profile = [
        (lower_outer / 2, 0),
        (lower_outer / 2, 9.52),
        (upper_outer / 2, height),
        (upper_inner / 2, height),
        (lower_inner / 2, 9.52),
        (lower_inner / 2, 0),
    ]
    barrel = s3d.revolve(name, profile)
    return s3d.transform(barrel, z=-237.29)
