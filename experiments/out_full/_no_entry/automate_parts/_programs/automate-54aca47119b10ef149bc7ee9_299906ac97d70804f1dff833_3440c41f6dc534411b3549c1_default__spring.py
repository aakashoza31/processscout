import math

import sand3d as s3d


def spring_alone():
    b0 = spring_body()
    return s3d.assembly("spring_alone", b0)


def spring_body():
    return s3d.group(
        "spring_body",
        s3d.transform(spring("spring"), x=0, y=0, z=9.09, rx=0, ry=0, rz=0),
    )


def spring(name, diameter=11, height=18.18, wire_d=1, turns=4):
    path_height = height - wire_d
    coil = s3d.wire(name, s3d.helix(diameter - wire_d, path_height / turns, path_height), wire_d)
    return s3d.transform(coil, z=-path_height / 2)
