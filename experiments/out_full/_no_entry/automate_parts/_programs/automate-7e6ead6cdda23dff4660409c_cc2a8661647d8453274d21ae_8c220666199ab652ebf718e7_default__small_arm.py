import math

import sand3d as s3d


def small_arm_alone():
    b0 = small_arm_body()
    return s3d.assembly("small_arm_alone", b0)


def small_arm_body():
    return s3d.group(
        "small_arm_body",
        s3d.transform(small_arm("small_arm"), x=0, y=0, z=49.18, rx=0, ry=0, rz=0),
    )


def small_arm(
    name,
    width=142.19,
    thickness=5,
    height=98.36,
    end_d=25,
    head_d=50,
    relief_d=30,
    bore_d=10,
    left_z=7.14,
    low_x=2.27,
    head_z=24.18,
    relief_x=-8.07,
    relief_z=4.65,
):
    left = (-width / 2 + end_d / 2, left_z)
    low = (low_x, -height / 2 + end_d / 2)
    head = (width / 2 - head_d / 2, head_z)
    relief = (relief_x, relief_z)
    r = end_d / 2
    R = head_d / 2
    q = relief_d / 2
    lower_angle = math.degrees(math.atan2(low[1] - left[1], low[0] - left[0])) - 90
    head_angle = tangent_angle(low, head, r - R, -1)
    upper_angle = tangent_angle(relief, head, -q - R, 1)
    left_angle = tangent_angle(left, relief, r + q, 1)
    outline = s3d.poly(
        [
            circle_point(left, r, lower_angle),
            circle_point(low, r, lower_angle),
            s3d.arc(center=low, r=r, start=lower_angle, end=head_angle),
            circle_point(head, R, head_angle),
            s3d.arc(center=head, r=R, start=head_angle, end=upper_angle),
            circle_point(relief, q, upper_angle + 180),
            s3d.arc(center=relief, r=q, start=upper_angle + 180, end=left_angle + 180),
            circle_point(left, r, left_angle),
            s3d.arc(center=left, r=r, start=left_angle, end=lower_angle + 360),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    drill_bore(plate, bore_d, left)
    drill_bore(plate, bore_d, low)
    drill_bore(plate, bore_d, head)
    return plate


def tangent_angle(a, b, radial_difference, side):
    dx, dz = b[0] - a[0], b[1] - a[1]
    return math.degrees(
        math.atan2(dz, dx) + side * math.acos(radial_difference / math.hypot(dx, dz))
    )


def circle_point(center, radius, angle):
    return (
        center[0] + radius * math.cos(math.radians(angle)),
        center[1] + radius * math.sin(math.radians(angle)),
    )


def drill_bore(plate, diameter, center):
    return s3d.hole(plate, diameter, on=s3d.Frame((center[0], 0, center[1]), normal=(0, 1, 0)))
