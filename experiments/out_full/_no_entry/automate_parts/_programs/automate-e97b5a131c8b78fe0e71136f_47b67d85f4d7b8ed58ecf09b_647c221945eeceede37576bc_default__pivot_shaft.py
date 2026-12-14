import math

import sand3d as s3d


def pivot_shaft_alone():
    b0 = pivot_shaft_body()
    return s3d.assembly("pivot_shaft_alone", b0)


def pivot_shaft_body():
    return s3d.group(
        "pivot_shaft_body",
        s3d.transform(pivot_shaft("pivot_shaft"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def pivot_shaft(name, body_d=10, body_l=25, shaft_d=3.3, shaft_l=7):
    body = s3d.at(s3d.cylinder(name, body_d, body_l), rx=90, y=body_l / 2)
    near = s3d.at(s3d.cylinder(name, shaft_d, shaft_l), rx=90, y=-body_l / 2)
    far = s3d.at(s3d.cylinder(name, 3.33, shaft_l), rx=90, y=body_l / 2 + shaft_l)
    return s3d.join(body, near, far)
