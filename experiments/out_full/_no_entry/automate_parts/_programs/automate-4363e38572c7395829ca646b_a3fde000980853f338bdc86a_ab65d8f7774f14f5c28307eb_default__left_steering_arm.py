import math

import sand3d as s3d


def left_steering_arm_alone():
    b0 = left_steering_arm_body()
    return s3d.assembly("left_steering_arm_alone", b0)


def left_steering_arm_body():
    return s3d.group(
        "left_steering_arm_body",
        s3d.transform(left_steering_arm("left_steering_arm"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0),
    )


def left_steering_arm(
    name,
    w=52,
    d=70,
    h=65,
    thickness=10,
    pin_d=10,
    boss_d=20,
    root_x=15,
    tip_x=21,
    root_y=-25,
    tip_y=25,
    web_x=25,
    inset=20,
    plate_z=7.5,
    bend_y=19.36,
    cross_d=5,
    bore_d=3,
):
    r = boss_d / 2
    cx = tip_x - pin_d / 2
    top_angle = math.degrees(math.acos((root_x - cx) / r))
    low_angle = -math.degrees(math.acos((web_x - cx) / r))
    profile = s3d.poly(
        [
            (-inset, -d / 2),
            (root_x, -d / 2),
            s3d.arc(center=(root_x, root_y), r=r, start=270, end=360),
            (web_x, bend_y + r * math.sin(math.radians(low_angle))),
            s3d.arc(center=(cx, bend_y), r=r, start=low_angle, end=0),
            (cx + r, tip_y),
            s3d.arc(center=(cx, tip_y), r=r, start=0, end=top_angle),
            (root_x, -thickness / 4),
            (thickness / 4, root_y + r),
            (-inset, root_y + r),
        ]
    )
    arm = s3d.at(s3d.extrude(name, profile, thickness, both=True), z=plate_z)
    arm = add_pin(
        arm,
        "root",
        pin_d,
        h / 2 - (plate_z + thickness / 2),
        root_x,
        root_y,
        plate_z + thickness / 2,
    )
    arm = add_pin(arm, "root_lower", pin_d, inset, root_x, root_y, plate_z - thickness / 2 - inset)
    arm = add_pin(arm, "tip", pin_d, h / 2 + plate_z - thickness / 2, tip_x, tip_y, -h / 2)
    return cross_fitting(arm, inset, root_y, plate_z, cross_d, bore_d, w)


def add_pin(arm, name, diameter, length, x, y, z):
    return s3d.join(arm, s3d.at(s3d.cylinder(name, diameter, length), x=x, y=y, z=z))


def cross_fitting(arm, inset, y, z, diameter, bore_d, width):
    length = width / 2 - inset
    boss = s3d.at(s3d.cylinder("cross", diameter, length - 1), x=-width / 2, y=y, z=z, ry=90)
    bevel = s3d.at(
        s3d.cone("cross_bevel", diameter, 1, d2=diameter + 2), x=-inset - 1, y=y, z=z, ry=90
    )
    arm = s3d.join(arm, boss, bevel)
    return s3d.hole(arm, bore_d, on=s3d.Frame((-width / 2, y, z), normal=(-1, 0, 0)), depth=length)
