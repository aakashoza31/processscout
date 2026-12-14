import math

import sand3d as s3d


def handle_grip_alone():
    b0 = handle_grip_body()
    return s3d.assembly("handle_grip_alone", b0)


def handle_grip_body():
    return s3d.group(
        "handle_grip_body",
        s3d.transform(handle_grip("handle_grip"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def handle_grip(name, w=46.65, length=143.56, t=12, hole_d=11, boss_d=30):
    end_y = length / 2 - boss_d / 2
    join_y = 47.3
    join_x = math.sqrt((boss_d / 2) ** 2 - (join_y - end_y) ** 2)
    theta = math.degrees(math.atan2(join_y - end_y, join_x))
    half = s3d.poly(
        [
            (0, -length / 2),
            (w / 2, -length / 2),
            (w / 2, -63.78),
            s3d.spline(
                [
                    (w / 2, -63.78),
                    (16, -52),
                    (11.48, -33.22),
                    (14.5, -10),
                    (15.12, 6.96),
                    (14, 30),
                    (join_x, join_y),
                ]
            ),
            s3d.arc(center=(0, end_y), r=boss_d / 2, start=theta, end=90),
        ]
    )
    body = s3d.extrude(name, half, t, both=True)
    s3d.join(body, s3d.transform(s3d.copy(body), mirror="x"))
    body = grip_windows(body, t)
    s3d.hole(body, hole_d, on=(0, end_y - 0.06))
    s3d.hole(body, 4, on=s3d.grid(2, 1, boss_d).move(y=-length / 2 + 4, z=t / 2), depth=t / 2 + 1)
    tool = s3d.at(s3d.box("heel_relief", w + 2, 8, t / 2), y=-length / 2 + 4, z=-t / 2)
    return s3d.cut(body, tool)


def grip_windows(body, t):
    upper = s3d.poly(
        [
            (-4.61, 5.98),
            (4.61, 5.98),
            s3d.arc(center=(4.61, 10.48), r=4.5, start=-90, end=4),
            s3d.spline([(9.1, 10.8), (8.8, 24), (6.86, 38.8)]),
            s3d.arc(center=(0, 38.05), r=6.905, start=6.24, end=173.76),
            s3d.spline([(-6.86, 38.8), (-8.8, 24), (-9.1, 10.8)]),
            s3d.arc(center=(-4.61, 10.48), r=4.5, start=176, end=270),
        ]
    )
    lower = s3d.poly(
        [
            (-4, -4.52),
            (4, -4.52),
            s3d.arc(center=(4, -9.02), r=4.5, start=90, end=-5),
            s3d.spline([(8.48, -9.41), (7.8, -18), (6.5, -26.2)]),
            s3d.arc(center=(0, -25.67), r=6.525, start=-4.66, end=-175.34),
            s3d.spline([(-6.5, -26.2), (-7.8, -18), (-8.48, -9.41)]),
            s3d.arc(center=(-4, -9.02), r=4.5, start=185, end=90),
        ]
    )
    s3d.pocket(body, upper)
    s3d.pocket(body, lower)
    return body
