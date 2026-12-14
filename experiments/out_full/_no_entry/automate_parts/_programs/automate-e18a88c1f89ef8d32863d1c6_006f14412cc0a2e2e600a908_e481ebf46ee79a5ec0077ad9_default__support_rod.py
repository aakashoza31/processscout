import math

import sand3d as s3d


def support_rod_alone():
    b0 = support_rod_body()
    return s3d.assembly("support_rod_alone", b0)


def support_rod_body():
    return s3d.group(
        "support_rod_body",
        s3d.transform(support_rod("support_rod"), x=0, y=0, z=460.56, rx=0, ry=0, rz=0),
    )


def support_rod(name, span=3667.9, thick=12.7, height=921.13):
    bend_radius = 304.8 / 2
    leg = 749.3
    top_z = 441.14
    leg_x = 1814.52
    top_x = leg_x - bend_radius
    leg_bottom = -height / 2
    leg_top = leg_bottom + leg
    path = [
        (-leg_x, 0, leg_bottom),
        (-leg_x, 0, leg_top),
        (-top_x, 0, top_z),
        (top_x, 0, top_z),
        (leg_x, 0, leg_top),
        (leg_x, 0, leg_bottom),
    ]
    return s3d.wire(name, path, thick, fillet=bend_radius)
