import math

import sand3d as s3d


def hinge_socket_alone():
    b0 = hinge_socket_body()
    return s3d.assembly("hinge_socket_alone", b0)


def hinge_socket_body():
    return s3d.group(
        "hinge_socket_body",
        s3d.transform(hinge_socket("hinge_socket"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def hinge_socket(name, w=10, d=25, h=35, outer_d=10, bore_d=5, barrel_h=25):
    base_h = h - barrel_h
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), base_h, both=True), z=-barrel_h / 2)
    barrel_y = -d / 2 + outer_d / 2
    barrel = s3d.at(
        s3d.extrude("barrel", s3d.circle(outer_d), barrel_h, both=True), y=barrel_y, z=5
    )
    s3d.join(base, barrel)
    s3d.hole(base, bore_d, depth=barrel_h, on=s3d.bbox(base, "+Z").move(y=barrel_y))
    return base
