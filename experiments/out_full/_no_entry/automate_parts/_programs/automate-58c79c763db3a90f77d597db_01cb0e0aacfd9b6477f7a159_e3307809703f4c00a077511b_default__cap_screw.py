import math

import sand3d as s3d


def cap_screw_alone():
    b0 = cap_screw_body()
    return s3d.assembly("cap_screw_alone", b0)


def cap_screw_body():
    return s3d.group(
        "cap_screw_body",
        s3d.transform(cap_screw("cap_screw"), x=0, y=0, z=2.87, rx=0, ry=0, rz=0),
    )


def cap_screw(name, shaft_d=3.51, shaft_l=43.72, head_d=5.74, head_l=3.15):
    radius = shaft_d / 2
    head_radius = head_d / 2
    left = -23.98
    shoulder = left + head_l
    shaft_end = 23.5
    profile = [
        (0, left),
        (2.515, left),
        (head_radius, -23.445),
        (head_radius, shoulder),
        (radius, shoulder),
        (radius, shaft_end),
        (1.28, 23.975),
        (0, 23.975),
    ]
    body = s3d.revolve(name, profile)
    body = s3d.at(body, ry=90)
    socket = s3d.at(s3d.cone("socket", 2.77, 1.85, d2=0), ry=90, x=-22.0)
    s3d.cut(body, socket)
    return body
