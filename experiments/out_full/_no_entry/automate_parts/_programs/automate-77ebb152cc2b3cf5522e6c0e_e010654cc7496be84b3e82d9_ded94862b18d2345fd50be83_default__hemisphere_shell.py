import math

import sand3d as s3d


def hemisphere_shell_alone():
    b0 = hemisphere_shell_body()
    return s3d.assembly("hemisphere_shell_alone", b0)


def hemisphere_shell_body():
    return s3d.group(
        "hemisphere_shell_body",
        s3d.transform(hemisphere_shell("hemisphere_shell"), x=0, y=0, z=4.97, rx=0, ry=0, rz=0),
    )


def hemisphere_shell(name, outer_d=10, inner_d=9.4, length=5):
    outer = s3d.at(s3d.sphere("outer", outer_d), x=length / 2, z=-outer_d / 2)
    inner = s3d.at(s3d.sphere("inner", inner_d), x=length / 2, z=-inner_d / 2)
    shell = s3d.cut(outer, inner)
    half = s3d.at(s3d.box("half", length, outer_d * 2, outer_d * 2), x=0, z=-outer_d / 2)
    return s3d.intersect(shell, half)
