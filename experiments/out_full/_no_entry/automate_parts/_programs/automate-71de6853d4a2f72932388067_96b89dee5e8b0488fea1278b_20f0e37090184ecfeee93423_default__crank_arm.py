import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def crank_arm(name, length=200, width=32, thickness=6):
    plate_width = width - 12
    plate_y = width / 2 - plate_width / 2
    arm = s3d.at(s3d.extrude(name, s3d.rect(length, plate_width, r=5), thickness), y=plate_y, z=-3)
    s3d.hole(arm, 5, on=[(-90.27, 6)])
    pin = s3d.extrude("pin", s3d.circle(10), thickness, both=True)
    pin_a = s3d.at(s3d.copy(pin), x=-95, y=1)
    pin_b = s3d.at(pin, x=-95, y=11)
    cross_pin = s3d.at(s3d.extrude("cross_pin", s3d.circle(6), 12, both=True), x=-35, y=-10, rx=90)
    s3d.join(arm, pin_a, pin_b, cross_pin)
    return arm
