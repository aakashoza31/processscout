import math

import sand3d as s3d


def threaded_stud_alone():
    b0 = threaded_stud_body()
    return s3d.assembly("threaded_stud_alone", b0)


def threaded_stud_body():
    return s3d.group(
        "threaded_stud_body",
        s3d.transform(threaded_stud("threaded_stud"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def threaded_stud(name, body_d=5.01, body_l=36.01, tip_d=4, tip_l=9.19):
    body = s3d.at(s3d.extrude("body", s3d.circle(body_d), body_l, both=True), rx=90, y=-4.5)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), tip_l, both=True), rx=90, y=18.1)
    return s3d.join(body, tip)
