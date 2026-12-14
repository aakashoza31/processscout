import math

import sand3d as s3d


def guide_rail_alone():
    b0 = guide_rail_body()
    return s3d.assembly("guide_rail_alone", b0)


def guide_rail_body():
    return s3d.group(
        "guide_rail_body",
        s3d.transform(guide_rail("guide_rail"), x=0, y=0, z=13.1, rx=0, ry=0, rz=0),
    )


def guide_rail(name, width=34, length=800, height=26.2):
    base_t = 4.5
    seat_w = 15
    seat_h = 5.3
    shaft_d = 12
    shaft_z = 7.1
    base = s3d.extrude(name + "_base", s3d.rect(width, base_t), length, both=True)
    base = s3d.at(base, z=-height / 2 + base_t / 2, rx=90)
    seat = s3d.extrude(name + "_seat", s3d.rect(seat_w, seat_h), length, both=True)
    seat = s3d.at(seat, z=-height / 2 + base_t + seat_h / 2, rx=90)
    web_profile = s3d.poly(
        [
            (-seat_w / 2, -height / 2 + base_t + seat_h),
            (seat_w / 2, -height / 2 + base_t + seat_h),
            (shaft_d / 4, shaft_z - shaft_d / 4),
            (-shaft_d / 4, shaft_z - shaft_d / 4),
        ]
    )
    web = s3d.extrude(name + "_web", web_profile, length, both=True)
    web = s3d.at(web, rx=90)
    shaft = s3d.cylinder(name + "_shaft", shaft_d, length)
    shaft = s3d.at(shaft, z=shaft_z, rx=90, y=length / 2)
    return s3d.join(base, seat, web, shaft)
