import math

import sand3d as s3d


def rack_arm_alone():
    b0 = rack_arm_body()
    return s3d.assembly("rack_arm_alone", b0)


def rack_arm_body():
    return s3d.group(
        "rack_arm_body",
        s3d.transform(rack_arm("rack_arm"), x=0, y=0, z=47.62, rx=0, ry=0, rz=0),
    )


def rack_arm(name, width=28.58, length=814.39, height=95.25):
    bar_d = 25.4
    arm_len = 788.47
    end_len = 95.25
    end_y = 392.91
    arm_y = -7.88
    arm = s3d.at(s3d.extrude(name, s3d.circle(bar_d), arm_len, both=True), rx=90, y=arm_y)
    sleeve_outer = s3d.at(
        s3d.extrude("sleeve", s3d.circle(28.57), end_len, both=True), z=0, y=end_y
    )
    sleeve_bore = s3d.at(s3d.extrude("bore", s3d.circle(bar_d), end_len, both=True), z=0, y=end_y)
    sleeve = s3d.cut(sleeve_outer, sleeve_bore)
    s3d.join(arm, sleeve)
    return arm
