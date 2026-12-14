import math

import sand3d as s3d


def outer_shell_alone():
    b0 = outer_shell_body()
    return s3d.assembly("outer_shell_alone", b0)


def outer_shell_body():
    return s3d.group(
        "outer_shell_body",
        s3d.transform(outer_shell("outer_shell"), x=0, y=0, z=13.2, rx=0, ry=0, rz=0),
    )


def outer_shell(name, length=560.78, width=205.18, height=26.39):
    thickness = 1
    wall_h = height - thickness
    bottom = s3d.at(
        s3d.extrude(name, s3d.rect(length, width), thickness, both=True), z=thickness / 2
    )
    long_wall = s3d.at(
        s3d.extrude("long_wall", s3d.rect(length, thickness), wall_h, both=True),
        y=width / 2 - thickness / 2,
        z=thickness + wall_h / 2,
    )
    long_pair = s3d.transform(s3d.copy(long_wall), mirror="y")
    end_wall = s3d.at(
        s3d.extrude("end_wall", s3d.rect(thickness, width - 2 * thickness), wall_h, both=True),
        x=length / 2 - thickness / 2,
        z=thickness + wall_h / 2,
    )
    end_pair = s3d.transform(s3d.copy(end_wall), mirror="x")
    s3d.join(bottom, long_wall, long_pair, end_wall, end_pair)
    return s3d.transform(bottom, z=-height / 2)
