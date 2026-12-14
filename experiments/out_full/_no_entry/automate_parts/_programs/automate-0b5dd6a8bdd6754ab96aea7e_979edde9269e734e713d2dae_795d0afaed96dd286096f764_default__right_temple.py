import math

import sand3d as s3d


def right_temple_alone():
    b0 = right_temple_body()
    return s3d.assembly("right_temple_alone", b0)


def right_temple_body():
    return s3d.group(
        "right_temple_body",
        s3d.transform(right_temple("right_temple"), x=0, y=0, z=2.96, rx=0, ry=0, rz=0),
    )


def right_temple(
    name,
    length=130.16,
    width=29.51,
    thick=5.92,
    outer_r=30,
    inner_r=20,
    bend_x=-27.08,
    outer_y=-19.36,
    inner_y=-14.85,
    arm_t=2.6,
    hinge_d=4.4,
    hinge_pitch=6.8,
    bore_d=1,
    bend_angle=140,
    tip_length=9,
    edge_r=1,
):
    tangent = (
        bend_x + inner_r * math.cos(math.radians(bend_angle)),
        inner_y + inner_r * math.sin(math.radians(bend_angle)),
    )
    outline = s3d.poly(
        [
            (-length / 2, -width / 2 + edge_r),
            (-length / 2 + edge_r, -width / 2),
            (-length / 2 + tip_length, -width / 2),
            tangent,
            s3d.arc(center=(bend_x, inner_y), r=inner_r, start=bend_angle, end=90),
            (length / 2, inner_y + inner_r),
            (length / 2, width / 2),
            (bend_x, outer_y + outer_r),
            s3d.arc(center=(bend_x, outer_y), r=outer_r, start=90, end=bend_angle),
        ]
    )
    arm = s3d.extrude(name, outline, arm_t, both=True)
    arm = s3d.fillet(arm, edge_r, edges="top bottom")
    arm = s3d.at(arm, z=-thick / 2 + arm_t / 2)
    return add_hinge(
        arm, length / 2 - hinge_d / 2, width / 2, thick, hinge_d, hinge_pitch, bore_d, edge_r
    )


def add_hinge(arm, x, y, thick, d, pitch, bore, t):
    ear = s3d.extrude(
        "ear",
        s3d.poly(
            [
                (-d * 2, -thick / 2),
                (d / 2, -thick / 2),
                (d / 2, 0),
                s3d.arc(center=(0, 0), r=d / 2, start=0, end=130),
            ]
        ),
        t,
    )
    ear = s3d.hole(ear, bore, on=ear.face("top"))
    ear = s3d.at(ear, rx=90)
    ears = s3d.at(ear, on=s3d.grid(1, 2, 0, pitch), x=x, y=y - pitch / 2, z=thick / 2 - d / 2)
    return s3d.join(arm, ears)
