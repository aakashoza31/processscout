import math

import sand3d as s3d


def projectile_ball_alone():
    b0 = projectile_ball_body()
    return s3d.assembly("projectile_ball_alone", b0)


def projectile_ball_body():
    return s3d.group(
        "projectile_ball_body",
        s3d.transform(projectile_ball("projectile_ball"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def projectile_ball(name, diameter=30):
    return s3d.at(s3d.sphere(name, diameter), z=-diameter / 2)
