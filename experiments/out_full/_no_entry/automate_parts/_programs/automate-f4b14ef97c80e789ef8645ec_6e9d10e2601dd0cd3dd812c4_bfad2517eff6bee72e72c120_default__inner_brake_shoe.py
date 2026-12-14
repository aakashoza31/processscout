import math

import sand3d as s3d


def inner_brake_shoe_alone():
    b0 = inner_brake_shoe_body()
    return s3d.assembly("inner_brake_shoe_alone", b0)


def inner_brake_shoe_body():
    return s3d.group(
        "inner_brake_shoe_body",
        s3d.transform(inner_brake_shoe("inner_brake_shoe"), x=0, y=0, z=56.81, rx=0, ry=0, rz=0),
    )


def inner_brake_shoe(
    name,
    width=45.52,
    depth=32,
    height=113.62,
    outer_d=196,
    inner_d=183,
    lower_d=20,
    upper_d=16,
    center_x=-75.24,
    center_z=18.14,
):
    outline = shoe_outline(
        height, outer_d / 2, inner_d / 2, lower_d / 2, upper_d / 2, center_x, center_z
    )
    shoe = s3d.extrude(name, outline, depth, both=True)
    return s3d.at(shoe, rx=90)


def shoe_outline(height, outer_r, inner_r, lower_r, upper_r, cx, cz):
    low_z = -height / 2 + lower_r
    high_z = height / 2 - upper_r
    low_x = cx + math.sqrt((outer_r - lower_r) ** 2 - (low_z - cz) ** 2)
    high_x = cx + math.sqrt((outer_r - upper_r) ** 2 - (high_z - cz) ** 2)
    low_angle = math.degrees(math.atan2(low_z - cz, low_x - cx))
    high_angle = math.degrees(math.atan2(high_z - cz, high_x - cx))
    inner_low = math.degrees(math.asin((-height / 2 - cz) / inner_r))
    inner_high = math.degrees(math.asin((height / 2 - cz) / inner_r))
    return s3d.poly(
        [
            s3d.arc(center=(low_x, low_z), r=lower_r, start=-90, end=low_angle),
            s3d.arc(center=(cx, cz), r=outer_r, start=low_angle, end=high_angle),
            s3d.arc(center=(high_x, high_z), r=upper_r, start=high_angle, end=90),
            s3d.arc(center=(cx, cz), r=inner_r, start=inner_high, end=inner_low),
        ]
    )
