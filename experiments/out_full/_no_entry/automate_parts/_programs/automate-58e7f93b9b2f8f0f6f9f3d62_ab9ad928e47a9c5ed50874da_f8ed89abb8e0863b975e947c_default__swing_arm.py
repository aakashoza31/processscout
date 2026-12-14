import math

import sand3d as s3d


def swing_arm_alone():
    b0 = swing_arm_body()
    return s3d.assembly("swing_arm_alone", b0)


def swing_arm_body():
    return s3d.group(
        "swing_arm_body",
        s3d.transform(swing_arm("swing_arm"), x=0, y=0, z=20, rx=0, ry=0, rz=0),
    )


def swing_arm(name, length=100, thickness=10, height=40, bore_d=20):
    radius = height / 2
    end_x = length / 2 - radius
    outline = s3d.poly(
        [
            (-length / 2, -radius),
            (end_x, -radius),
            s3d.arc(center=(end_x, 0), r=radius, start=270, end=450),
            (end_x, radius),
            (-length / 2, radius),
        ]
    )
    arm = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(arm, bore_d, on=(-length * 0.3, 0))
    return s3d.at(arm, rx=90)
