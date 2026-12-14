import math

import sand3d as s3d


def work_plate_alone():
    b0 = work_plate_body()
    return s3d.assembly("work_plate_alone", b0)


def work_plate_body():
    return s3d.group(
        "work_plate_body",
        s3d.transform(work_plate("work_plate"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def work_plate(name, w=120, d=120, t=12):
    inset = t / math.sqrt(3)
    section = s3d.poly(
        [(-w / 2, -t / 2), (w / 2, -t / 2), (w / 2 - inset, t / 2), (-w / 2 + inset, t / 2)]
    )
    plate = s3d.at(s3d.extrude(name, section, d, both=True), rx=90)
    return plate
