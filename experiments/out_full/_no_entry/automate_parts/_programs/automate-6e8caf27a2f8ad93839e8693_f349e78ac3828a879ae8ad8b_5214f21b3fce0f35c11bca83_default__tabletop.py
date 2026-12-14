import math

import sand3d as s3d


def tabletop_alone():
    b0 = tabletop_body()
    return s3d.assembly("tabletop_alone", b0)


def tabletop_body():
    return s3d.group(
        "tabletop_body",
        s3d.transform(tabletop("tabletop"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def tabletop(name, w=1524, d=1016, t=76.2, hole_d=127):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(
        plate,
        hole_d,
        on=[(-680.37, -424.56), (685.2, -431.73), (-681.83, 433.59), (686.84, 433.04)],
    )
    return plate
