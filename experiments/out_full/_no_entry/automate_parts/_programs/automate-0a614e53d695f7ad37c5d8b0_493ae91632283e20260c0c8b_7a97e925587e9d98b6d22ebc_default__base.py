import math

import sand3d as s3d


def base_alone():
    b0 = base_body()
    return s3d.assembly("base_alone", b0)


def base_body():
    return s3d.group(
        "base_body",
        s3d.transform(base("base"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def base(name, w=100, d=50, t=10, shaft_d=10, shaft_l=10):
    plate = s3d.extrude(name, s3d.rect(w, d, r=5), t, both=True)
    return plate
