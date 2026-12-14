import math

import sand3d as s3d


def notched_rotor_plate_alone():
    b0 = notched_rotor_plate_body()
    return s3d.assembly("notched_rotor_plate_alone", b0)


def notched_rotor_plate_body():
    return s3d.group(
        "notched_rotor_plate_body",
        s3d.transform(notched_rotor_plate("notched_rotor_plate"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def notched_rotor_plate(name, w=100, d=60, t=6):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    notch = s3d.at(
        s3d.extrude("notch", s3d.rect(3, 3), t + 2, both=True), x=w / 2 - 1.5, y=-d / 2 + 3 / 2
    )
    s3d.cut(plate, notch)
    return plate
