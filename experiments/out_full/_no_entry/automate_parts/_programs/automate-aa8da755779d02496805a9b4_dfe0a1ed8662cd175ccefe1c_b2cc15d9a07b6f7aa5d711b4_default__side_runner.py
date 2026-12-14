import math

import sand3d as s3d


def side_runner_alone():
    b0 = side_runner_body()
    return s3d.assembly("side_runner_alone", b0)


def side_runner_body():
    return s3d.group(
        "side_runner_body",
        s3d.transform(side_runner("side_runner"), x=0, y=0, z=128.31, rx=0, ry=0, rz=0),
    )


def side_runner(
    name,
    length=2336.8,
    thickness=19.05,
    height=256.63,
    level=20.36,
    end_depth=44.45,
    lower_start=152.4,
    lower_end=914.4,
    upper_start=508.0,
):
    half = length / 2
    low = -height / 2
    end_low = level - end_depth
    profile = s3d.poly(
        [
            (-half, level),
            (upper_start, level),
            (half, height / 2),
            (half, end_low),
            (lower_end, low),
            (lower_start, low),
            (-half, end_low),
        ]
    )
    runner = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(runner, rx=90)
