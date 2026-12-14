import math

import sand3d as s3d


def inclined_work_plate_alone():
    b0 = inclined_work_plate_body()
    return s3d.assembly("inclined_work_plate_alone", b0)


def inclined_work_plate_body():
    return s3d.group(
        "inclined_work_plate_body",
        s3d.transform(
            inclined_work_plate("inclined_work_plate"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0
        ),
    )


def inclined_work_plate(name, width=285.67, depth=279.4, height=101.6):
    half_w = width / 2
    half_h = height / 2
    top_flat = half_w - height * 0.93 / 0.36
    profile = s3d.poly(
        [(-half_w, -half_h), (half_w, -half_h), (top_flat, half_h), (-half_w, half_h)]
    )
    plate = s3d.extrude(name, profile, depth, both=True)
    return s3d.at(plate, rx=90)
