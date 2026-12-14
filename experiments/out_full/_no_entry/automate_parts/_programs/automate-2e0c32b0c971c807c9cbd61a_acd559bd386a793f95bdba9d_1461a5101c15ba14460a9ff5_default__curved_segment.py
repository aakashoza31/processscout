import math

import sand3d as s3d


def curved_segment_alone():
    b0 = curved_segment_body()
    return s3d.assembly("curved_segment_alone", b0)


def curved_segment_body():
    return s3d.group(
        "curved_segment_body",
        s3d.transform(curved_segment("curved_segment"), x=0, y=0, z=8.03, rx=0, ry=0, rz=0),
    )


def curved_segment(
    name,
    bore_d=108.04,
    shaft_d=118.42,
    length=12,
    width=65.76,
    height=16.06,
    axis_x=-7.67,
    axis_z=-51.18,
    end_angle=40,
):
    ri, ro = bore_d / 2, shaft_d / 2
    left_x = -width / 2 - axis_x
    left_z = math.sqrt(ro * ro - left_x * left_x)
    slope = -math.tan(math.radians(end_angle))
    intercept = left_z - slope * left_x
    a = 1 + slope * slope
    b = 2 * slope * intercept
    c = intercept * intercept - ri * ri
    inner_x = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
    inner_z = slope * inner_x + intercept
    bottom = -height / 2 - axis_z
    outer_start = math.degrees(math.asin(bottom / ro))
    outer_end = math.degrees(math.atan2(left_z, left_x))
    inner_start = math.degrees(math.atan2(inner_z, inner_x))
    inner_end = math.degrees(math.asin(bottom / ri))
    outline = s3d.poly(
        [
            s3d.arc((0, 0), ro, start=outer_start, end=outer_end),
            (inner_x, inner_z),
            s3d.arc((0, 0), ri, start=inner_start, end=inner_end),
        ]
    )
    part = s3d.extrude(name, outline, length, both=True)
    return s3d.transform(part, rx=90, x=axis_x, z=axis_z)
