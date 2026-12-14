import math

import sand3d as s3d


def support_plate_alone():
    b0 = support_plate_body()
    return s3d.assembly("support_plate_alone", b0)


def support_plate_body():
    return s3d.group(
        "support_plate_body",
        s3d.transform(support_plate("support_plate"), x=0, y=0, z=45.09, rx=0, ry=0, rz=0),
    )


def support_plate(
    name,
    thickness=4,
    width=77.76,
    height=90.18,
    radius=5,
    step_y=-1.12,
    arm_top=10.09,
    arm_bottom=0.09,
    lower_center=-5.23,
    upper_center=-12.29,
):
    top = height / 2
    right = width / 2
    left_center = -right + radius
    low = -top + radius
    high = top - radius
    angle = math.degrees(math.atan2(high - low, upper_center - left_center))
    normal = 90 - angle
    tangent_y = lower_center + radius * math.cos(math.radians(normal))
    tangent_z = low - radius * math.sin(math.radians(normal))
    inner_y = tangent_y + (arm_bottom - tangent_z) * math.tan(math.radians(normal))
    outline = plate_outline(
        top,
        right,
        radius,
        step_y,
        arm_top,
        arm_bottom,
        lower_center,
        upper_center,
        left_center,
        low,
        high,
        normal,
        inner_y,
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(plate, ry=90)


def plate_outline(
    top,
    right,
    radius,
    step_y,
    arm_top,
    arm_bottom,
    lower_center,
    upper_center,
    left_center,
    low,
    high,
    normal,
    inner_y,
):
    return s3d.poly(
        [
            (-top, step_y),
            (-arm_top, step_y),
            (-arm_top, right),
            (-(arm_bottom + radius), right),
            s3d.arc(center=(-(arm_bottom + radius), right - radius), r=radius, start=90, end=0),
            (-arm_bottom, inner_y),
            s3d.arc(center=(-low, lower_center), r=radius, start=90 - normal, end=0),
            (top, left_center),
            s3d.arc(center=(-low, left_center), r=radius, start=0, end=-90 - normal),
            s3d.arc(center=(-high, upper_center), r=radius, start=-90 - normal, end=-180),
            (-top, step_y),
        ]
    )
