import math

import sand3d as s3d


def bearing_segment_alone():
    b0 = bearing_segment_body()
    return s3d.assembly("bearing_segment_alone", b0)


def bearing_segment_body():
    return s3d.group(
        "bearing_segment_body",
        s3d.transform(bearing_segment("bearing_segment"), x=0, y=0, z=300, rx=0, ry=0, rz=0),
    )


def bearing_segment(
    name, width=1000, depth=400, height=600, bore_d=900, end_d=783.55, end_x=139.05, end_z=152.33
):
    center_z = width / 2 - height / 2
    outer_r = width / 2
    inner_r = bore_d / 2
    end_r = end_d / 2
    outer_a, outer_b = circle_meeting(outer_r, -end_x, -end_z, end_r)
    inner_a, inner_b = circle_meeting(inner_r, -end_x, -end_z, end_r)
    left_outer = outer_b
    left_inner = inner_b
    right_outer = (-left_outer[0], -left_outer[1])
    right_inner = (-left_inner[0], -left_inner[1])
    outline = s3d.poly(
        [
            left_outer,
            circular_run((0, 0), outer_r, left_outer, right_outer, True),
            circular_run((end_x, end_z), end_r, right_outer, right_inner, False),
            circular_run((0, 0), inner_r, right_inner, left_inner, False),
            circular_run((-end_x, -end_z), end_r, left_inner, left_outer, True),
        ]
    )
    part = s3d.extrude(name, outline, depth, both=True)
    return s3d.at(part, rx=90, z=center_z)


def circle_meeting(radius, x, y, end_radius):
    distance = math.hypot(x, y)
    along = (radius**2 - end_radius**2 + distance**2) / (2 * distance)
    across = math.sqrt(radius**2 - along**2)
    return (
        (
            along * x / distance - across * y / distance,
            along * y / distance + across * x / distance,
        ),
        (
            along * x / distance + across * y / distance,
            along * y / distance - across * x / distance,
        ),
    )


def circular_run(center, radius, start, end, forward):
    a = math.degrees(math.atan2(start[1] - center[1], start[0] - center[0]))
    b = math.degrees(math.atan2(end[1] - center[1], end[0] - center[0]))
    if forward:
        while b <= a:
            b += 360
    else:
        while b >= a:
            b -= 360
    return s3d.arc(center=center, r=radius, start=a, end=b)
