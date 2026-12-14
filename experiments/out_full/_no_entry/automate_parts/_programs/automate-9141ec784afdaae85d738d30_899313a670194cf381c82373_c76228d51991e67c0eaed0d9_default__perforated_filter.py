import math

import sand3d as s3d


def perforated_filter_alone():
    b0 = perforated_filter_body()
    return s3d.assembly("perforated_filter_alone", b0)


def perforated_filter_body():
    return s3d.group(
        "perforated_filter_body",
        s3d.transform(perforated_filter("perforated_filter"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def perforated_filter(
    name,
    diameter=50,
    thickness=5,
    outer_hole_d=6.5,
    middle_hole_d=6,
    inner_hole_d=5,
    center_hole_d=4,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, outer_hole_d, on=s3d.ring(16, 19.75))
    s3d.hole(plate, middle_hole_d, on=s3d.ring(8, 12.5))
    s3d.hole(plate, inner_hole_d, on=s3d.ring(4, 6))
    s3d.hole(plate, center_hole_d)
    return plate
