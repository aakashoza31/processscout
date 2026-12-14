import math

import sand3d as s3d


def right_steering_arm_alone():
    b0 = right_steering_arm_body()
    return s3d.assembly("right_steering_arm_alone", b0)


def right_steering_arm_body():
    return s3d.group(
        "right_steering_arm_body",
        s3d.transform(right_steering_arm("right_steering_arm"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0),
    )


def right_steering_arm(
    name,
    w=52,
    d=70,
    h=65,
    t=10,
    shaft_d=10,
    root_x=-15,
    root_y=-25,
    tip_x=-21,
    tip_y=25,
    plate_z=7.5,
    pin_d=5,
    bore_d=3,
    pin_root_d=7,
):
    left = -w / 2
    hub_x = left + t
    neck = left + 1
    pin_x = w / 2 - (pin_d + 1)
    upper_angle = math.degrees(math.acos((root_x - hub_x) / t))
    blend_y = tip_y - t + math.sqrt(t * t - (neck - hub_x) ** 2)
    inset = t / 4
    outline = s3d.poly(
        [
            (pin_x, -d / 2),
            (pin_x, root_y + t),
            (-inset, root_y + t),
            (root_x, -inset),
            (root_x, tip_y + math.sqrt(t * t - (root_x - hub_x) ** 2)),
            s3d.arc(center=(hub_x, tip_y), r=t, start=upper_angle, end=180),
            (left, blend_y),
            s3d.arc(
                center=(hub_x, blend_y),
                r=t,
                start=180,
                end=180 + math.degrees(math.acos((hub_x - neck) / t)),
            ),
            (neck, root_y),
            s3d.arc(center=(root_x, root_y), r=t, start=180, end=270),
        ]
    )
    arm = s3d.at(s3d.extrude(name, outline, t), z=plate_z - t / 2)
    arm = s3d.shell(arm, t / 100, open="bottom")
    main = s3d.at(
        s3d.cylinder("main_shaft", shaft_d, h - t * 1.5), x=root_x, y=root_y, z=-h / 2 + t * 1.5
    )
    end = s3d.at(
        s3d.cylinder("end_shaft", shaft_d, h / 2 + plate_z - t / 2), x=tip_x, y=tip_y, z=-h / 2
    )
    arm = s3d.join(arm, main, end)
    return add_pin(arm, pin_x, root_y, plate_z, pin_d, pin_root_d, bore_d, w / 2 - pin_x)


def add_pin(arm, x, y, z, d, root_d, bore, length):
    bevel = (root_d - d) / 2
    pin = s3d.at(s3d.cylinder("pin", d, length), x=x, y=y, z=z, ry=90)
    collar = s3d.at(s3d.cone("pin_bevel", root_d, bevel, d2=d), x=x, y=y, z=z, ry=90)
    arm = s3d.join(arm, pin, collar)
    s3d.hole(arm, bore, on=s3d.Frame((x + length, y, z), (1, 0, 0)), depth=length)
    return arm
