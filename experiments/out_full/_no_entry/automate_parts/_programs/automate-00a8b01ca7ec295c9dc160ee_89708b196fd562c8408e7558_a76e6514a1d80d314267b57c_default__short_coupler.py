import math

import sand3d as s3d


def short_coupler_alone():
    b0 = short_coupler_body()
    return s3d.assembly("short_coupler_alone", b0)


def short_coupler_body():
    return s3d.group(
        "short_coupler_body",
        s3d.transform(short_coupler("short_coupler"), x=0, y=0, z=1.27, rx=0, ry=0, rz=0),
    )


def short_coupler(
    name, length=88.9, width=19.05, thickness=2.54, hole_d=6.35, hole_x=38.1, hole_y=3.17
):
    half_l = length / 2
    half_w = width / 2
    clip_x = half_l - width * 0.68
    clip_y = half_w * 0.50
    plate = s3d.extrude(
        name,
        s3d.poly(
            [
                (-half_l, half_w),
                (-half_l, -clip_y),
                (-clip_x, -half_w),
                (half_l, -half_w),
                (half_l, half_w),
            ]
        ),
        thickness,
        both=True,
    )
    s3d.hole(plate, hole_d, on=[(-hole_x, hole_y), (hole_x, hole_y)])
    return plate
