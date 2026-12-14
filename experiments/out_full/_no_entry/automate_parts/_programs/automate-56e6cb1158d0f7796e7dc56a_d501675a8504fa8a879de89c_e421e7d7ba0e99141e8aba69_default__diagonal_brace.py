import math

import sand3d as s3d


def diagonal_brace_alone():
    b0 = diagonal_brace_body()
    return s3d.assembly("diagonal_brace_alone", b0)


def diagonal_brace_body():
    return s3d.group(
        "diagonal_brace_body",
        s3d.transform(diagonal_brace("diagonal_brace"), x=0, y=0, z=6.49, rx=0, ry=0, rz=0),
    )


def diagonal_brace(name, x=12.7, y=83.26, z=12.98):
    end_run = z
    profile = s3d.poly(
        [(z / 2, -y / 2), (-z / 2, -y / 2 + end_run), (-z / 2, y / 2 - end_run), (z / 2, y / 2)]
    )
    brace = s3d.at(s3d.extrude(name, profile, x, both=True), ry=90)
    return brace
