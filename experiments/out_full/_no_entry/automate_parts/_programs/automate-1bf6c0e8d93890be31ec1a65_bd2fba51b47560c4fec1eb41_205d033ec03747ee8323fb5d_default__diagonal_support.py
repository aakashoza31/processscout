import math

import sand3d as s3d


def diagonal_support_alone():
    b0 = diagonal_support_body()
    return s3d.assembly("diagonal_support_alone", b0)


def diagonal_support_body():
    return s3d.group(
        "diagonal_support_body",
        s3d.transform(diagonal_support("diagonal_support"), x=0, y=0, z=127, rx=0, ry=0, rz=0),
    )


def diagonal_support(name, thickness=50.8, span=254):
    half = span / 2
    end = 2 * thickness * math.sqrt(2) - half
    section = s3d.poly([(half, -half), (half, end), (end, half), (-half, half)])
    part = s3d.extrude(name, section, thickness, both=True)
    return s3d.at(part, ry=90)
