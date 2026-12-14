import math

import sand3d as s3d


def adjustment_wheel_alone():
    b0 = adjustment_wheel_body()
    return s3d.assembly("adjustment_wheel_alone", b0)


def adjustment_wheel_body():
    return s3d.group(
        "adjustment_wheel_body",
        s3d.transform(adjustment_wheel("adjustment_wheel"), x=0, y=0, z=5.38, rx=0, ry=0, rz=0),
    )


def adjustment_wheel(
    name, rim_d=16, bore_d=13.5, rim_h=4, web_w=3.2, web_h=2.57, pin_d=1.75, pin_l=6.35
):
    rim_bottom = 1.37
    rim = s3d.extrude(name, s3d.circle(rim_d), rim_h, both=True)
    s3d.at(rim, z=rim_bottom + rim_h / 2)
    s3d.hole(rim, bore_d, depth=rim_h)
    web = s3d.extrude("web", s3d.rect(rim_d, web_w), web_h, both=True)
    s3d.at(web, z=rim_bottom + web_h / 2)
    cross = s3d.extrude("cross", s3d.rect(web_w, rim_d), web_h, both=True)
    s3d.at(cross, z=rim_bottom + web_h / 2)
    pin = s3d.extrude("pin", s3d.circle(pin_d), pin_l, both=True)
    s3d.at(pin, z=-2.2)
    neck = s3d.extrude("neck", s3d.circle(2.55), 0.8, both=True)
    s3d.at(neck, z=1.37 - 0.4)
    s3d.join(rim, web, cross, pin, neck)
    return rim
