import math

import sand3d as s3d


def board_alone():
    b0 = board_body()
    return s3d.assembly("board_alone", b0)


def board_body():
    return s3d.group(
        "board_body",
        s3d.transform(board("board"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def board(name, w=1651, d=1701.8, t=25.4):
    pts = [
        (-0.39 * w, d / 2),
        (0.05 * w, d / 2),
        (w / 2, 0.23 * d),
        (w / 2, -0.43 * d),
        (0.46 * w, -0.43 * d),
        (0.46 * w, -d / 2),
        (0.12 * w, -d / 2),
        (-w / 2, 0.12 * d),
        (-w / 2, 0.40 * d),
    ]
    return s3d.extrude(name, s3d.poly(pts), t, both=True)
