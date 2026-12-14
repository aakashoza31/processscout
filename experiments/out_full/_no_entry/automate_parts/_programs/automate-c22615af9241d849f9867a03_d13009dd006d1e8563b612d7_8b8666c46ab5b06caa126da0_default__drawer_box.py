import math

import sand3d as s3d


def drawer_box_alone():
    b0 = drawer_box_body()
    return s3d.assembly("drawer_box_alone", b0)


def drawer_box_body():
    return s3d.group(
        "drawer_box_body",
        s3d.transform(drawer_box("drawer_box"), x=0, y=0, z=120, rx=0, ry=0, rz=0),
    )


def drawer_box(name, w=1220, d=700, h=240):
    wall_x = 5
    wall_y = 10
    floor = 10
    outer = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cavity = s3d.extrude(
        "drawer_cavity", s3d.rect(w - 2 * wall_x, d - 2 * wall_y), h - floor + 1, both=True
    )
    s3d.at(cavity, z=(floor + 1) / 2)
    s3d.cut(outer, cavity)
    return outer
