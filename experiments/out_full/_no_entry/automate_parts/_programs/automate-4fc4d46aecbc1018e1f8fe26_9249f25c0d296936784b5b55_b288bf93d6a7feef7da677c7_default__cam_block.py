import math

import sand3d as s3d


def cam_block_alone():
    b0 = cam_block_body()
    return s3d.assembly("cam_block_alone", b0)


def cam_block_body():
    return s3d.group(
        "cam_block_body",
        s3d.transform(cam_block("cam_block"), x=0, y=0, z=23.23, rx=0, ry=0, rz=0),
    )


def cam_block(name, w=70, d=50, h=45.36, end_r=5, left_z=1.21, right_z=-17.14):
    top = right_z - end_r + h
    outline = cam_outline(w, top, end_r, left_z, right_z)
    part = s3d.extrude(name, outline, d, both=True)
    return s3d.at(part, rx=90, z=-(top + right_z - end_r) / 2)


def cam_outline(w, top, r, left_z, right_z):
    left = -w / 2 + r
    right = w / 2 - r
    return s3d.poly(
        [
            (-w / 2, top),
            (-w / 2, left_z),
            s3d.arc(center=(left, left_z), r=r, start=180, end=260),
            s3d.spline(
                [
                    (left - r * 0.174, left_z - r * 0.985),
                    (-20, -9.5),
                    (0, -17.7),
                    (20, -21.9),
                    (right, right_z - r),
                ],
                tangents=((1, -0.5), (1, 0)),
            ),
            s3d.arc(center=(right, right_z), r=r, start=270, end=360),
            (w / 2, top),
        ]
    )
