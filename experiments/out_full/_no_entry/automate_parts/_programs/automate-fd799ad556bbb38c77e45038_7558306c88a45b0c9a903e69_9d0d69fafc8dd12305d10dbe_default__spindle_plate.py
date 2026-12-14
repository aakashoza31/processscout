import math

import sand3d as s3d


def spindle_plate_alone():
    b0 = spindle_plate_body()
    return s3d.assembly("spindle_plate_alone", b0)


def spindle_plate_body():
    return s3d.group(
        "spindle_plate_body",
        s3d.transform(spindle_plate("spindle_plate"), x=0, y=0, z=35, rx=0, ry=0, rz=0),
    )


def spindle_plate(
    name, w=100, d=120, plate_t=10, shoulder_d=20, shoulder_h=10, spindle_d=15, spindle_h=50
):
    plate = s3d.extrude("plate", s3d.rect(w, d), plate_t)
    shoulder = s3d.at(s3d.extrude("shoulder", s3d.circle(shoulder_d), shoulder_h), z=plate_t)
    spindle = s3d.at(
        s3d.extrude("spindle", s3d.circle(spindle_d), spindle_h), z=plate_t + shoulder_h
    )
    s3d.join(plate, shoulder, spindle)
    return s3d.transform(plate, z=-35)
