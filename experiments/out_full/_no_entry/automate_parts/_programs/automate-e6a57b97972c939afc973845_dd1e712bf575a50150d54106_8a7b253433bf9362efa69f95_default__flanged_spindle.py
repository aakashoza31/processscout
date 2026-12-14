import math

import sand3d as s3d


def flanged_spindle_alone():
    b0 = flanged_spindle_body()
    return s3d.assembly("flanged_spindle_alone", b0)


def flanged_spindle_body():
    return s3d.group(
        "flanged_spindle_body",
        s3d.transform(flanged_spindle("flanged_spindle"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def flanged_spindle(name, shaft_d=24, small_d=6, flange_d=24, shaft_len=8, small_len=20):
    # axial outline in (radius, axial coordinate), revolved about Z then turned to X
    r = flange_d / 2
    profile = [
        (0, -16),
        (r - 1, -16),
        (r, -15),
        (r, -7),
        (r - 1, -6),
        (small_d / 2 + 1, -6),
        (small_d / 2, -5),
        (small_d / 2, 15),
        (small_d / 2 - 1, 16),
        (0, 16),
    ]
    ob = s3d.revolve(name, profile)
    return s3d.at(ob, ry=90)
