import math

import sand3d as s3d


def pivot_bushing_alone():
    b0 = pivot_bushing_body()
    return s3d.assembly("pivot_bushing_alone", b0)


def pivot_bushing_body():
    return s3d.group(
        "pivot_bushing_body",
        s3d.transform(pivot_bushing("pivot_bushing"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def pivot_bushing(name, outer_d=24, inner_d=18, length=15, bore_d=5):
    body = s3d.revolve(
        name,
        [
            (inner_d / 2, -length / 2),
            (outer_d / 2, -length / 2),
            (outer_d / 2, length / 2),
            (inner_d / 2, length / 2),
        ],
    )
    transverse = s3d.Frame((-11, 1.26, 0), normal=(1, 0, 0))
    s3d.hole(body, bore_d, on=transverse, depth=2)
    return body
