import math

import sand3d as s3d


def propeller_blade_alone():
    b0 = propeller_blade_body()
    return s3d.assembly("propeller_blade_alone", b0)


def propeller_blade_body():
    return s3d.group(
        "propeller_blade_body",
        s3d.transform(propeller_blade("propeller_blade"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def propeller_blade(name, w=44.11, length=90.73, thickness=25.4, root_width=28.9, tip_drop=3.8):
    left = -w / 2
    bottom = -length / 2
    root = left + root_width
    tip_y = length / 2 - tip_drop
    edge = s3d.spline(
        [(root, bottom), (root + 3.8, 0), (w / 2, tip_y)], tangents=((0, 1), (0.34, 1))
    )
    end = s3d.spline(
        [(w / 2, tip_y), (0, length / 2 - tip_drop / 4), (left, length / 2)],
        tangents=((-1, 0.17), (-1, 0)),
    )
    plan = s3d.poly([(left, bottom), (root, bottom), edge, end, (left, bottom)])
    return s3d.extrude(name, plan, thickness, both=True)
