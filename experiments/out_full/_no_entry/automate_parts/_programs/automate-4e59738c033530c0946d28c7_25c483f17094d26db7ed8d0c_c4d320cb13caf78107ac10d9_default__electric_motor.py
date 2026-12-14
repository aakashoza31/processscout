import math

import sand3d as s3d


def electric_motor_alone():
    b0 = electric_motor_body()
    return s3d.assembly("electric_motor_alone", b0)


def electric_motor_body():
    return s3d.group(
        "electric_motor_body",
        s3d.transform(electric_motor("electric_motor"), x=0, y=0, z=26.93, rx=0, ry=0, rz=0),
    )


def electric_motor(name, w=61.87, d=61.87, h=53.87):
    hub_d = 41.91
    hub_h = 31.57
    hub_z = -11.15
    ear_h = 6.35
    body = s3d.at(s3d.extrude(name, s3d.circle(hub_d), hub_h, both=True), z=hub_z)
    ears = s3d.at(
        s3d.extrude("mounting_ear", s3d.rect(10.44, 14.0), ear_h, both=True),
        on=s3d.ring(4, 25.72).move(z=-23.76),
    )
    s3d.join(body, ears)
    s3d.hole(body, 3.89, depth=ear_h, on=s3d.ring(4, 25.72).move(z=-23.76))
    shaft = s3d.at(s3d.cylinder("shaft", 5.03, 22.3), z=4.64)
    s3d.join(body, shaft)
    return body
