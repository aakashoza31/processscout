import math

import sand3d as s3d


def shaft_alone():
    b0 = shaft_body()
    return s3d.assembly("shaft_alone", b0)


def shaft_body():
    return s3d.group(
        "shaft_body",
        s3d.transform(shaft("shaft"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def shaft(name, d=12.7, length=174.41, step_d=11.18, step_len=1.3):
    main = s3d.at(s3d.extrude("main", s3d.circle(d), length, both=True), rx=90)
    neck = s3d.at(s3d.extrude("neck", s3d.circle(step_d), step_len, both=True), rx=90, y=21.4)
    return s3d.join(main, neck)
