import math

import sand3d as s3d


def rotating_foot_platform_alone():
    b0 = rotating_foot_platform_body()
    return s3d.assembly("rotating_foot_platform_alone", b0)


def rotating_foot_platform_body():
    return s3d.group(
        "rotating_foot_platform_body",
        s3d.transform(
            rotating_foot_platform("rotating_foot_platform"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0
        ),
    )


def rotating_foot_platform(name, w=362.44, d=381.85, t=25):
    outline = s3d.poly(
        [
            (0, -d / 2),
            (w * 0.31, -d * 0.42),
            (w / 2, d * 0.20),
            (w * 0.43, d * 0.37),
            (0, d / 2),
            (-w * 0.43, d * 0.37),
            (-w / 2, d * 0.20),
            (-w * 0.31, -d * 0.42),
        ],
        fillet=28,
    )
    platform = s3d.extrude(name, outline, t, both=True)
    return platform
