import math

import sand3d as s3d


def lower_drum_guard_alone():
    b0 = lower_drum_guard_body()
    return s3d.assembly("lower_drum_guard_alone", b0)


def lower_drum_guard_body():
    return s3d.group(
        "lower_drum_guard_body",
        s3d.transform(lower_drum_guard("lower_drum_guard"), x=0, y=0, z=7.83, rx=0, ry=0, rz=0),
    )


def lower_drum_guard(name, outer_d=60, inner_d=50, length=40, sweep=110):
    profile = [
        (inner_d / 2, -length / 2),
        (outer_d / 2, -length / 2),
        (outer_d / 2, length / 2),
        (inner_d / 2, length / 2),
    ]
    sector = s3d.revolve(name, profile, angle=sweep)
    sector = s3d.transform(sector, rz=35)
    return s3d.transform(sector, rx=90, z=-22.203)
