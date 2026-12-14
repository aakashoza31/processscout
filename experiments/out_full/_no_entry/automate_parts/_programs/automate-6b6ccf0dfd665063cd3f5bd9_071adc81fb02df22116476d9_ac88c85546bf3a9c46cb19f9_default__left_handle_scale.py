import math

import sand3d as s3d


def left_handle_scale_alone():
    b0 = left_handle_scale_body()
    return s3d.assembly("left_handle_scale_alone", b0)


def left_handle_scale_body():
    return s3d.group(
        "left_handle_scale_body",
        s3d.transform(left_handle_scale("left_handle_scale"), x=0, y=0, z=23.98, rx=0, ry=0, rz=0),
    )


def left_handle_scale(
    name, length=147.91, thickness=4.34, height=47.95, eye_d=25.4, eye_outer=34.34, pin_d=6.35
):
    eye_x = 55.37
    eye_z = -5.39
    # Surveyed stations along the spine and finger relief in the X/Z view.
    spine = [
        (-70.44, -4),
        (-68, 8),
        (-61, 20),
        (-56, height / 2),
        (-32, 23),
        (-2, 19),
        (28, 14),
        (eye_x, eye_z + eye_outer / 2),
    ]
    relief = [
        (eye_x - eye_outer / 2, eye_z),
        (31, -9),
        (15, -8),
        (-8, -10),
        (-28, -11),
        (-42, -7),
        (-52, -1.3),
        (-60.33, -1.215),
        (-67, -4),
        (-69, -9),
        (-70.44, -4),
    ]
    outline = s3d.poly(
        [
            spine[0],
            s3d.spline(spine),
            s3d.arc(center=(eye_x, eye_z), r=eye_outer / 2, start=90, end=-180),
            s3d.spline(relief),
        ]
    )
    part = s3d.extrude(name, outline, thickness - 0.53, both=True)
    part = eye_bores(part, eye_x, eye_z, eye_d, pin_d)
    return s3d.at(part, rx=90)


def eye_bores(part, eye_x, eye_z, eye_d, pin_d):
    s3d.hole(part, eye_d, on=(eye_x, eye_z))
    s3d.hole(part, pin_d, on=(-55.88, 7.04))
    return part
