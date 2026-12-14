import math

import sand3d as s3d


def rounded_flap_alone():
    b0 = rounded_flap_body()
    return s3d.assembly("rounded_flap_alone", b0)


def rounded_flap_body():
    return s3d.group(
        "rounded_flap_body",
        s3d.transform(rounded_flap("rounded_flap"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def rounded_flap(name, w=1185, d=355, t=15):
    r = 100
    lower_h = d - r
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, lower_h), t, both=True), y=-r / 2)
    upper = s3d.at(
        s3d.extrude(name + "_upper", s3d.rect(w - 2 * r, r), t, both=True), y=d / 2 - r / 2
    )
    s3d.join(plate, upper)
    end = s3d.at(s3d.cylinder(name + "_end", 2 * r, t), y=d / 2 - r, z=-t / 2)
    other = s3d.transform(s3d.copy(end), mirror="x")
    s3d.join(plate, end, other)
    slot_w = 190
    slot_d = 12
    slots = s3d.at(
        s3d.extrude(name + "_slot", s3d.rect(slot_w, slot_d), t + 2, both=True),
        on=s3d.grid(2, 1, 800).move(y=d / 2 - 20),
    )
    s3d.cut(plate, slots)
    return plate
