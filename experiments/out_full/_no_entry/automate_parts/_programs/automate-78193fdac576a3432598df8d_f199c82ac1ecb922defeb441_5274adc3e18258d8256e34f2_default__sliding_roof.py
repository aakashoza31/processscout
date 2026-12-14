import math

import sand3d as s3d


def sliding_roof_alone():
    b0 = sliding_roof_body()
    return s3d.assembly("sliding_roof_alone", b0)


def sliding_roof_body():
    return s3d.group(
        "sliding_roof_body",
        s3d.transform(sliding_roof("sliding_roof"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def sliding_roof(name, w=320, d=350, h=30, gap=10, rib_w=15):
    board_w = (w - 2 * gap) / 3
    thickness = h / 2
    boards = s3d.at(s3d.box(name, board_w, d, thickness), on=s3d.grid(3, 1, board_w + gap))
    base = s3d.join(*boards)
    add_ribs(base, w, rib_w, thickness, 3, d / 4)
    add_ribs(base, w, rib_w, thickness, 2, d - rib_w)
    return base


def add_ribs(base, width, rib_width, thickness, count, pitch):
    ribs = s3d.at(
        s3d.box("rib", width, rib_width, thickness), on=s3d.grid(1, count, 0, pitch), z=-thickness
    )
    return s3d.join(base, ribs)
