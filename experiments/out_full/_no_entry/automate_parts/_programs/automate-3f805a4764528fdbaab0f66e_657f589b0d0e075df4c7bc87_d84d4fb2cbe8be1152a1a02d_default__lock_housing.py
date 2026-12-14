import math

import sand3d as s3d


def lock_housing_alone():
    b0 = lock_housing_body()
    return s3d.assembly("lock_housing_alone", b0)


def lock_housing_body():
    return s3d.group(
        "lock_housing_body",
        s3d.transform(lock_housing("lock_housing"), x=0, y=0, z=21.9, rx=0, ry=0, rz=0),
    )


def lock_housing(
    name,
    w=40.05,
    d=33,
    h=43.8,
    ear_d=9,
    ear_x=-15.53,
    bottom_land=8.8,
    top_land=5,
    upper_bore=26.5,
    lower_bore=29,
    step=1.9,
    relief_low=17.6,
    relief_high=14,
    relief_length=15,
    pin_d=3,
    pin_x=-16.5,
):
    cx = w / 2 - d / 2
    lower = ring_land(name, cx, d, lower_bore, bottom_land, -h / 2)
    lower_ear = s3d.at(s3d.cylinder("lower ear", ear_d, bottom_land), x=ear_x, z=-h / 2)
    lower = s3d.join(lower, lower_ear)
    lower = s3d.hole(lower, pin_d, on=s3d.Frame((pin_x, 0, -h / 2 + bottom_land)))
    bottom_slot = ring_land("lower slot", cx, d, lower_bore, relief_length, -h / 2 + bottom_land)
    bottom_slot = s3d.hole(bottom_slot, relief_low, on=s3d.Frame((pin_x, 0, step)))
    top_slot = ring_land("upper slot", cx, d, upper_bore, relief_length, step)
    top_slot = s3d.hole(top_slot, relief_high, on=s3d.Frame((pin_x, 0, h / 2 - top_land)))
    upper = ring_land("top land", cx, d, upper_bore, top_land, h / 2 - top_land)
    upper_ear = s3d.at(s3d.cylinder("upper ear", ear_d, top_land), x=ear_x, z=h / 2 - top_land)
    upper = s3d.join(upper, upper_ear)
    upper = s3d.hole(upper, pin_d, on=s3d.Frame((pin_x, 0, h / 2)))
    return s3d.join(lower, bottom_slot, top_slot, upper)


def ring_land(name, x, outer_d, bore_d, length, z):
    ob = s3d.at(s3d.cylinder(name, outer_d, length), x=x, z=z)
    return s3d.hole(ob, bore_d, on=s3d.Frame((x, 0, z + length)))
