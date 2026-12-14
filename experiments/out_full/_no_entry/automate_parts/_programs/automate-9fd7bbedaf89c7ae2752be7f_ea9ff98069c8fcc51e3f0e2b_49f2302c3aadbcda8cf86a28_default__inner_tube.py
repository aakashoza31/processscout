import math

import sand3d as s3d


def inner_tube_alone():
    b0 = inner_tube_body()
    return s3d.assembly("inner_tube_alone", b0)


def inner_tube_body():
    return s3d.group(
        "inner_tube_body",
        s3d.transform(inner_tube("inner_tube"), x=0, y=0, z=29.39, rx=0, ry=0, rz=0),
    )


def inner_tube(name, length=203.32, diameter=50.92):
    outer = s3d.at(s3d.cylinder(name, diameter, length), ry=90, x=-length / 2)
    bore = s3d.at(s3d.cylinder("main_bore", 47.62, length), ry=90, x=-length / 2)
    s3d.cut(outer, bore)
    step = s3d.at(s3d.cylinder("step_bore", 49.21, 6.35), ry=90, x=-95.255)
    s3d.cut(outer, step)
    radial = s3d.at(s3d.cylinder("radial_bore", 19.05, 6.35), x=-50.8, z=-25.4)
    s3d.cut(outer, radial)
    slot = s3d.at(s3d.box("slot", 170, 3, 24), x=-16, z=-40)
    s3d.cut(outer, slot)
    return outer
