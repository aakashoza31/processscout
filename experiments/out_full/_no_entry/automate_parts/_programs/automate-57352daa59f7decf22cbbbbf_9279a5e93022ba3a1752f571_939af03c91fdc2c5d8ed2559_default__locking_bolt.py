import math

import sand3d as s3d


def locking_bolt_alone():
    b0 = locking_bolt_body()
    return s3d.assembly("locking_bolt_alone", b0)


def locking_bolt_body():
    return s3d.group(
        "locking_bolt_body",
        s3d.transform(locking_bolt("locking_bolt"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def locking_bolt(
    name,
    length=39.96,
    depth=8.59,
    height=12,
    small_d=2.72,
    large_d=20.4,
    neck_x=-3.53,
    neck_y=-0.94,
    arc_x=-9.67,
    arc_y=12.18,
    shoulder_x=0.83,
    wall=2,
    ledge_y=1.98,
    window_y=-0.02,
):
    radius = large_d / 2
    left_wall = neck_x - small_d / 2
    arc_end = 270 + math.degrees(math.asin((left_wall - arc_x) / radius))
    curve_y = arc_y - math.sqrt(radius * radius - (left_wall - arc_x) ** 2)
    outline = s3d.poly(
        [
            (-length / 2, -depth / 2),
            (length / 2, -depth / 2),
            (length / 2, ledge_y),
            (shoulder_x, ledge_y),
            (shoulder_x, depth / 2),
            (neck_x + small_d / 2, depth / 2),
            (neck_x + small_d / 2, neck_y),
            s3d.arc(center=(neck_x, neck_y), r=small_d / 2, start=0, end=-180),
            (left_wall, curve_y),
            s3d.arc(center=(arc_x, arc_y), r=radius, start=arc_end, end=270),
            (-length / 2, ledge_y),
        ]
    )
    part = s3d.extrude(name, outline, height, both=True)
    side_window(part, shoulder_x, length / 2 - wall, -depth / 2, window_y, height - 2 * wall)
    return part


def side_window(part, x_start, x_end, y_start, y_end, height):
    tool = s3d.extrude("side_window", s3d.rect(x_end - x_start, y_end - y_start), height, both=True)
    tool = s3d.at(tool, x=(x_start + x_end) / 2, y=(y_start + y_end) / 2)
    return s3d.cut(part, tool)
