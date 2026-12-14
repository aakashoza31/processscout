import math

import sand3d as s3d


def rocker_arm_alone():
    b0 = rocker_arm_body()
    return s3d.assembly("rocker_arm_alone", b0)


def rocker_arm_body():
    return s3d.group(
        "rocker_arm_body",
        s3d.transform(rocker_arm("rocker_arm"), x=0, y=0, z=31.61, rx=0, ry=0, rz=0),
    )


def rocker_arm(
    name,
    length=114.59,
    thickness=10,
    height=63.23,
    bore_d=3.3,
    web_top=-12.22,
    web_bottom=-29.32,
    bore_x=-47.09,
    bore_z=-18.61,
):
    h = length / 2
    top = height / 2
    outline = arm_outline(h, top, web_top, web_bottom)
    arm = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return drill_pivot(arm, bore_d, bore_x, bore_z, thickness)


def arm_outline(h, top, upper, lower):
    return s3d.poly(
        [
            (-h + 1, -27),
            s3d.spline(
                [
                    (-h + 1, -27),
                    (-h + 10, -top),
                    (-h + 22, lower - 1),
                    (-18, lower),
                    (5, lower),
                    (19, -28),
                    (31, -27.5),
                    (42, -24),
                    (49, -18),
                    (53, -10),
                    (h, 1),
                ]
            ),
            (h, top),
            (h - 4, 17),
            (h - 14, 3),
            (h - 26, -9.5),
            (15, upper),
            (-26, upper),
            (-34, -11.5),
            s3d.spline(
                [(-34, -11.5), (-43, -8.5), (-50, -9), (-54, -12), (-55, -18), (-h + 1, -27)]
            ),
        ]
    )


def drill_pivot(arm, diameter, x, z, thickness):
    return s3d.hole(
        arm, diameter, on=s3d.Frame(origin=(x, -thickness / 2, z), normal=(0, -1, 0), up=(0, 0, 1))
    )
