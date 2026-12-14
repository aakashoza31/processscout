import math

import sand3d as s3d


def spinner_plate_alone():
    b0 = spinner_plate_body()
    return s3d.assembly("spinner_plate_alone", b0)


def spinner_plate_body():
    return s3d.group(
        "spinner_plate_body",
        s3d.transform(spinner_plate("spinner_plate"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def spinner_plate(name, diameter=80, t=8, bore=22, pitch=26.97, cx=-0.37, cy=-0.65):
    plate = s3d.extrude(name, s3d.circle(diameter), t, both=True)
    cut_notches(plate, diameter, t)
    s3d.hole(plate, bore, on=s3d.ring(3, pitch, start=90))
    s3d.hole(plate, bore)
    return s3d.at(plate, x=cx, y=cy)


def cut_notches(plate, diameter, t):
    r = diameter / 2
    profile = s3d.poly(
        [
            (13.5, 38),
            (14, 11),
            s3d.arc(through=(16, 3), to=(24, 0)),
            s3d.arc(through=(33, 3), to=(38.6, 10.4)),
            (diameter, 10.4),
            (diameter, diameter),
            (13.5, diameter),
        ]
    )
    tool = s3d.extrude("notch", profile, t * 2, both=True)
    s3d.cut(plate, s3d.at(tool, on=s3d.ring(3, 0)))
