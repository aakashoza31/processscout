import math

import sand3d as s3d


def box_shell_alone():
    b0 = box_shell_body()
    return s3d.assembly("box_shell_alone", b0)


def box_shell_body():
    return s3d.group(
        "box_shell_body",
        s3d.transform(box_shell("box_shell"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def box_shell(name, w=250, d=150, h=100, t=2.5):
    outer = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w - 2 * t, d - 2 * t), h), z=-h / 2 + t)
    s3d.cut(outer, cavity)
    return outer
