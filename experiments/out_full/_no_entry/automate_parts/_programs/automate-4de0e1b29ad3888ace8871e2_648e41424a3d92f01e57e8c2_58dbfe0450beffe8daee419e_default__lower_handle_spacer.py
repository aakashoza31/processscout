import math

import sand3d as s3d


def lower_handle_spacer_alone():
    b0 = lower_handle_spacer_body()
    return s3d.assembly("lower_handle_spacer_alone", b0)


def lower_handle_spacer_body():
    return s3d.group(
        "lower_handle_spacer_body",
        s3d.transform(
            lower_handle_spacer("lower_handle_spacer"), x=0, y=0, z=4.31, rx=0, ry=0, rz=0
        ),
    )


def lower_handle_spacer(
    name, length=20, width=21.6, height=8.62, end_inset=0.85, top_drop=3.7, left_depth=5.29
):
    profile = s3d.poly(
        [
            (-height / 2, -width / 2),
            (-height / 2 + top_drop, width / 2),
            (height / 2, width / 2 - end_inset),
            (-height / 2 + left_depth, -width / 2 + end_inset),
        ]
    )
    spacer = s3d.extrude(name, profile, length, both=True)
    return s3d.at(spacer, ry=90)
