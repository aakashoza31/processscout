import math

import sand3d as s3d


def stepped_belt_pulley_alone():
    b0 = stepped_belt_pulley_body()
    return s3d.assembly("stepped_belt_pulley_alone", b0)


def stepped_belt_pulley_body():
    return s3d.group(
        "stepped_belt_pulley_body",
        s3d.transform(stepped_belt_pulley("stepped_belt_pulley"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def stepped_belt_pulley(name, flange_d=18, bore_d=5, hub_d=12.4, lower_h=5, hub_h=7):
    lower = s3d.at(s3d.extrude(name + "_lower", s3d.circle(flange_d), lower_h, both=True), z=-4.5)
    upper = s3d.at(s3d.extrude(name + "_upper", s3d.circle(flange_d), 2, both=True), z=6)
    hub = s3d.at(s3d.extrude(name + "_hub", s3d.circle(hub_d), hub_h, both=True), z=1.5)
    pulley = s3d.join(lower, upper, hub)
    s3d.hole(pulley, bore_d)
    return pulley
