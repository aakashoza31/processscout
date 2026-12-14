import math

import sand3d as s3d


def clamp_arm_alone():
    b0 = clamp_arm_body()
    return s3d.assembly("clamp_arm_alone", b0)


def clamp_arm_body():
    return s3d.group(
        "clamp_arm_body",
        s3d.transform(clamp_arm("clamp_arm"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def clamp_arm(name, length=62.5, width=15, height=25):
    radius = height / 2
    end_x = length / 2 - radius
    shank = s3d.at(
        s3d.extrude(name + "_shank", s3d.rect(length - radius, height), width, both=True),
        x=-radius / 2,
        rx=90,
    )
    end = s3d.at(s3d.extrude(name + "_end", s3d.circle(height), width, both=True), x=end_x, rx=90)
    arm = s3d.join(shank, end)
    bore = s3d.at(s3d.extrude(name + "_bore", s3d.circle(10), 8, both=True), x=-6.25, y=-3.5, rx=90)
    s3d.cut(arm, bore)
    return arm
