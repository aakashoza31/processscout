import math

import sand3d as s3d


def handwheel_rim_alone():
    b0 = handwheel_rim_body()
    return s3d.assembly("handwheel_rim_alone", b0)


def handwheel_rim_body():
    return s3d.group(
        "handwheel_rim_body",
        s3d.transform(handwheel_rim("handwheel_rim"), x=0, y=0, z=11.5, rx=0, ry=0, rz=0),
    )


def handwheel_rim(name):
    profile = [(120, -1.5), (141, -11.5), (141, 11.5), (120, 1.5)]
    return s3d.revolve(name, profile)
