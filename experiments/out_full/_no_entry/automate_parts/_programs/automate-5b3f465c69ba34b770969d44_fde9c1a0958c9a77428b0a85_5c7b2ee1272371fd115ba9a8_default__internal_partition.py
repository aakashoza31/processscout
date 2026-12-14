import math

import sand3d as s3d


def internal_partition_alone():
    b0 = internal_partition_body()
    return s3d.assembly("internal_partition_alone", b0)


def internal_partition_body():
    return s3d.group(
        "internal_partition_body",
        s3d.transform(
            internal_partition("internal_partition"), x=0, y=0, z=171.45, rx=0, ry=0, rz=0
        ),
    )


def internal_partition(name, width=317.5, depth=93.84, height=342.9, thickness=12.7, wing_angle=40):
    half = width / 2
    low = -depth / 2
    slope = math.tan(math.radians(wing_angle))
    end_drop = thickness / math.cos(math.radians(wing_angle))
    shoulder = half - (depth - end_drop) / slope
    inner_shoulder = shoulder + (thickness - end_drop) / slope
    profile = s3d.poly(
        [
            (-half, depth / 2 - end_drop),
            (-shoulder, low),
            (shoulder, low),
            (half, depth / 2 - end_drop),
            (half, depth / 2),
            (inner_shoulder, low + thickness),
            (-inner_shoulder, low + thickness),
            (-half, depth / 2),
        ]
    )
    return s3d.extrude(name, profile, height, both=True)
