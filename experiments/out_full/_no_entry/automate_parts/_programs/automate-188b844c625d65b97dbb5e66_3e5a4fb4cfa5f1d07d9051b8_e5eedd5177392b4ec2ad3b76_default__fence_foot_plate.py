import math

import sand3d as s3d


def fence_foot_plate_alone():
    b0 = fence_foot_plate_body()
    return s3d.assembly("fence_foot_plate_alone", b0)


def fence_foot_plate_body():
    return s3d.group(
        "fence_foot_plate_body",
        s3d.transform(fence_foot_plate("fence_foot_plate"), x=0, y=0, z=4.76, rx=0, ry=0, rz=0),
    )


def fence_foot_plate(name, length=304.8, width=130.18, thickness=9.53):
    step = 9.53
    profile = s3d.poly(
        [
            (-length / 2, -width / 2),
            (length / 2 - step, -width / 2),
            (length / 2 - step, -width / 2 + step),
            (length / 2, -width / 2 + step),
            (length / 2, width / 2),
            (-length / 2, width / 2),
        ]
    )
    return s3d.extrude(name, profile, thickness, both=True)
