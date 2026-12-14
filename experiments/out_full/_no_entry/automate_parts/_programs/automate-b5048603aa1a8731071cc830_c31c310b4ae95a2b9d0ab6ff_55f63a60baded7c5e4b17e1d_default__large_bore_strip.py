import math

import sand3d as s3d


def large_bore_strip_alone():
    b0 = large_bore_strip_body()
    return s3d.assembly("large_bore_strip_alone", b0)


def large_bore_strip_body():
    return s3d.group(
        "large_bore_strip_body",
        s3d.transform(large_bore_strip("large_bore_strip"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def large_bore_strip(name, length=1046.1, depth=330.2, thickness=12.7, bore_d=177.8):
    half = length / 2
    half_depth = depth / 2
    notch_half = 76.2
    shoulder = half - 90
    notch_top = 88.9
    profile = s3d.poly(
        [
            (-half, half_depth),
            (half, half_depth),
            (shoulder, -half_depth),
            (notch_half, -half_depth),
            (notch_half, notch_top),
            (-notch_half, notch_top),
            (-notch_half, -half_depth),
            (-shoulder, -half_depth),
        ]
    )
    plate = s3d.extrude(name, profile, thickness, both=True)
    s3d.hole(plate, bore_d, on=[(-387.35, 38.1), (-184.15, 38.1), (184.15, 38.1), (387.35, 38.1)])
    return plate
