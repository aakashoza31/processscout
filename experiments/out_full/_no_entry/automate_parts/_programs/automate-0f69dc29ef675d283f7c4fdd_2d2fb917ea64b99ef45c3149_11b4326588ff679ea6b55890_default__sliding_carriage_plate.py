import math

import sand3d as s3d


def sliding_carriage_plate_alone():
    b0 = sliding_carriage_plate_body()
    return s3d.assembly("sliding_carriage_plate_alone", b0)


def sliding_carriage_plate_body():
    return s3d.group(
        "sliding_carriage_plate_body",
        s3d.transform(
            sliding_carriage_plate("sliding_carriage_plate"), x=0, y=0, z=50.59, rx=0, ry=0, rz=0
        ),
    )


def sliding_carriage_plate(name, width=134.13, thickness=5, height=101.18):
    half_w = width / 2
    half_h = height / 2
    outline = s3d.poly(
        [
            (-half_w, -half_h),
            (half_w, -half_h),
            (width * 0.43, height * 0.20),
            (0, half_h),
            (-width * 0.43, height * 0.20),
        ],
        fillet=7,
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(plate, rx=90)
