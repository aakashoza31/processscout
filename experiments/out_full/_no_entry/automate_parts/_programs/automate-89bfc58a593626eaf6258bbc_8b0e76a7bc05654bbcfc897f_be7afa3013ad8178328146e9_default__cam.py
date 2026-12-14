import math

import sand3d as s3d


def cam_alone():
    b0 = cam_body()
    return s3d.assembly("cam_alone", b0)


def cam_body():
    return s3d.group(
        "cam_body",
        s3d.transform(cam("cam"), x=0, y=0, z=8.82, rx=0, ry=0, rz=0),
    )


def cam(
    name,
    w=35.91,
    t=6.6,
    h=17.64,
    diameter=10.16,
    upper_right=6.18,
    upper_left=-5.14,
    lower_right=5.77,
    lower_left=-5.74,
):
    r = diameter / 2
    cz = h / 2 - r
    left = (-w / 2, cz - w / 2 - upper_left + r * math.sqrt(2))
    right = (w / 2, -cz + w / 2 - lower_right - r * math.sqrt(2))
    top_angle = tangent_angle(right, (upper_right, cz), r, 1)
    bottom_angle = tangent_angle(left, (lower_left, -cz), r, 1)
    outline = s3d.poly(
        [
            right,
            s3d.arc(center=(upper_right, cz), r=r, start=top_angle, end=90),
            (upper_left, h / 2),
            s3d.arc(center=(upper_left, cz), r=r, start=90, end=135),
            left,
            s3d.arc(center=(lower_left, -cz), r=r, start=bottom_angle, end=270),
            (lower_right, -h / 2),
            s3d.arc(center=(lower_right, -cz), r=r, start=270, end=315),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, t, both=True), rx=90)


def tangent_angle(point, center, radius, side):
    dx = point[0] - center[0]
    dy = point[1] - center[1]
    return math.degrees(math.atan2(dy, dx) + side * math.acos(radius / math.hypot(dx, dy)))
