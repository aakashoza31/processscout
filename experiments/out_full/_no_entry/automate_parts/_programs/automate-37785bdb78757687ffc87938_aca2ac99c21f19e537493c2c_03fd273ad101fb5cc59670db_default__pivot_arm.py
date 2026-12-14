import math

import sand3d as s3d


def pivot_arm_alone():
    b0 = pivot_arm_body()
    return s3d.assembly("pivot_arm_alone", b0)


def pivot_arm_body():
    return s3d.group(
        "pivot_arm_body",
        s3d.transform(pivot_arm("pivot_arm"), x=0, y=0, z=83.21, rx=0, ry=0, rz=0),
    )


def pivot_arm(
    name,
    thickness=38.1,
    length=301.72,
    height=166.42,
    bore_d=38.1,
    shaft_d=63.5,
    shoulder_y=103.5,
    knee_y=56.9,
    knee_z=-69.9,
    neck_y=50.5,
    neck_z=-46,
):
    radius = shaft_d / 2
    pivot_y = -length / 2 + radius
    pivot_z = height / 2 - radius
    outline = s3d.poly(
        [
            (pivot_y, height / 2),
            (shoulder_y, height / 2),
            (length / 2, -height / 2),
            (knee_y, knee_z),
            (neck_y, neck_z),
            (
                pivot_y + radius * math.cos(math.radians(260)),
                pivot_z + radius * math.sin(math.radians(260)),
            ),
            s3d.arc(center=(pivot_y, pivot_z), r=radius, start=260, end=90),
        ]
    )
    arm = s3d.extrude(name, outline, thickness, both=True)
    arm = pivot_bore(arm, bore_d, pivot_y, pivot_z)
    return s3d.at(arm, rx=90, rz=90)


def pivot_bore(arm, diameter, y, z):
    return s3d.hole(arm, diameter, on=(y, z))
