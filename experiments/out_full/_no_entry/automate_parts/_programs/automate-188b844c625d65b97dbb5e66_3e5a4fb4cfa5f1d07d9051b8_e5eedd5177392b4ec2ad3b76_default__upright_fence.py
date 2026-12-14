import math

import sand3d as s3d


def upright_fence_alone():
    b0 = upright_fence_body()
    return s3d.assembly("upright_fence_alone", b0)


def upright_fence_body():
    return s3d.group(
        "upright_fence_body",
        s3d.transform(upright_fence("upright_fence"), x=0, y=0, z=63.5, rx=0, ry=0, rz=0),
    )


def upright_fence(name, length=304.8, thickness=19.05, height=127):
    bevel = height / 10
    profile = s3d.poly(
        [
            (-length / 2, -height / 2),
            (length / 2, -height / 2),
            (length / 2, height / 2 - bevel),
            (length / 2 - bevel, height / 2),
            (-length / 2 + bevel, height / 2),
            (-length / 2, height / 2 - bevel),
        ]
    )
    board = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(board, rx=90)
