import math

import sand3d as s3d


def cross_handle_alone():
    b0 = cross_handle_body()
    return s3d.assembly("cross_handle_alone", b0)


def cross_handle_body():
    return s3d.group(
        "cross_handle_body",
        s3d.transform(cross_handle("cross_handle"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def cross_handle(name, width=81.4, span=116.37, outer_d=10, bore_d=8):
    branch = s3d.at(s3d.tube("branch", outer_d, bore_d, width), x=-width / 2, ry=90)
    crossbar = s3d.at(
        s3d.tube("crossbar", outer_d, bore_d, span), x=-(width / 2 - outer_d / 2), y=span / 2, rx=90
    )
    return s3d.join(branch, crossbar)
