import math

import sand3d as s3d


def left_mounting_panel_alone():
    b0 = left_mounting_panel_body()
    return s3d.assembly("left_mounting_panel_alone", b0)


def left_mounting_panel_body():
    return s3d.group(
        "left_mounting_panel_body",
        s3d.transform(
            left_mounting_panel("left_mounting_panel"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0
        ),
    )


def left_mounting_panel(name, width=119.05, height=193, thickness=5):
    half_w = width / 2
    half_h = height / 2
    step = 8
    inset_x = half_w - 24
    outline = s3d.poly(
        [
            (-half_w, -half_h),
            (inset_x, -half_h),
            (inset_x, -half_h + step),
            (half_w, -half_h + step),
            (half_w, half_h - step),
            (inset_x, half_h - step),
            (inset_x, half_h),
            (-half_w, half_h),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(
        plate,
        3.5,
        on=[
            (-48, -70),
            (-48, -25),
            (-32, -34),
            (44, -34),
            (-48, 20),
            (-48, 26),
            (-32, 31),
            (44, 31),
        ],
    )
    return plate
