import math

import sand3d as s3d


def support_plate_alone():
    b0 = support_plate_body()
    return s3d.assembly("support_plate_alone", b0)


def support_plate_body():
    return s3d.group(
        "support_plate_body",
        s3d.transform(support_plate("support_plate"), x=0, y=0, z=15.2, rx=0, ry=0, rz=0),
    )


def support_plate(name, w=76.2, length=152.4, height=30.4):
    t = 2
    radius = w / 2
    straight = length - radius
    plate = s3d.extrude("plate", s3d.rect(w, straight), t, both=True)
    plate = s3d.at(plate, y=-radius / 2, z=-14.2)
    nose = s3d.at(s3d.cylinder("rounded_end", w, t), y=straight / 2 - radius / 2, z=-14.2)
    s3d.join(plate, nose)
    lug = s3d.extrude("lug", s3d.rect(9.5, 10), 19.05, both=True)
    lug = s3d.at(lug, y=-30.7, z=-3.675)
    boss = s3d.at(s3d.cylinder("boss", 14, 3), y=38.1, z=-11.7)
    pin = s3d.at(s3d.cylinder("pin", 9.23, 25.4), y=38.1, z=-10.2)
    s3d.join(plate, lug, boss, pin)
    return plate
