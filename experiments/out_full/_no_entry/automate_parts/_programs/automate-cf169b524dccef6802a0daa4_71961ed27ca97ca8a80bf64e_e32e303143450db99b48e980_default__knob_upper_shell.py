import math

import sand3d as s3d


def knob_upper_shell_alone():
    b0 = knob_upper_shell_body()
    return s3d.assembly("knob_upper_shell_alone", b0)


def knob_upper_shell_body():
    return s3d.group(
        "knob_upper_shell_body",
        s3d.transform(knob_upper_shell("knob_upper_shell"), x=0, y=0, z=16.25, rx=0, ry=0, rz=0),
    )


def knob_upper_shell(name, diameter=65):
    center_z = -diameter / 4
    ball = s3d.at(s3d.sphere(name, diameter), z=center_z - diameter / 2)
    lower = s3d.extrude("lower_tool", s3d.rect(2 * diameter, 2 * diameter), diameter, both=True)
    lower = s3d.at(lower, z=center_z - diameter / 2)
    return s3d.cut(ball, lower)
