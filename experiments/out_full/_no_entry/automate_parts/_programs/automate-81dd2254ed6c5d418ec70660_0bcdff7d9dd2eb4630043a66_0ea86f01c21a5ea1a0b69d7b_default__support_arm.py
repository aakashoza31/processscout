import math

import sand3d as s3d


def support_arm_alone():
    b0 = support_arm_body()
    return s3d.assembly("support_arm_alone", b0)


def support_arm_body():
    return s3d.group(
        "support_arm_body",
        s3d.transform(support_arm("support_arm"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def support_arm(
    name,
    length=125.33,
    width=26.6,
    thickness=20,
    ear_r=5,
    tip_r=2.5,
    neck=35,
    ear_x=45,
    outer_x=47.02,
    hole_pitch=100,
    hole_d=9,
    hole_y=-2.99,
    cross_d=5,
    cross_pitch=40,
):
    front = width / 2 - 2 * ear_r
    ear_y = width / 2 - ear_r
    tip_y = -width / 2 + tip_r
    tip_x = length / 2 - tip_r
    half = rounded_half(
        name, thickness, width, front, ear_y, tip_y, tip_x, neck, ear_x, outer_x, ear_r, tip_r
    )
    arm = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    s3d.hole(arm, hole_d, on=s3d.grid(2, 1, hole_pitch).move(y=hole_y))
    return cross_bores(arm, cross_d, cross_pitch, front)


def rounded_half(
    name, thickness, width, front, ear_y, tip_y, tip_x, neck, ear_x, outer_x, ear_r, tip_r
):
    flank_angle = 30
    rear_angle = -100
    tip_start = (
        tip_x + tip_r * math.cos(math.radians(flank_angle)),
        tip_y + tip_r * math.sin(math.radians(flank_angle)),
    )
    tip_end = (
        tip_x + tip_r * math.cos(math.radians(rear_angle)),
        tip_y + tip_r * math.sin(math.radians(rear_angle)),
    )
    rear = -width / 4
    outline = s3d.poly(
        [
            (0, front),
            (neck, front),
            s3d.arc(center=(neck, ear_y), r=ear_r, start=270, end=360),
            s3d.arc(center=(ear_x, ear_y), r=ear_r, start=180, end=90),
            (outer_x, width / 2),
            s3d.arc(center=(outer_x, ear_y), r=ear_r, start=90, end=flank_angle),
            tip_start,
            s3d.arc(center=(tip_x, tip_y), r=tip_r, start=flank_angle, end=rear_angle),
            s3d.spline(
                [tip_end, (neck, rear - width / 20), (0, rear)], tangents=((-1, 0), (-1, 0))
            ),
        ]
    )
    return s3d.extrude(name, outline, thickness, both=True)


def cross_bores(arm, diameter, pitch, front):
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((0, front, 0), normal=(0, -1, 0)))
    return s3d.hole(arm, diameter, on=frames)
