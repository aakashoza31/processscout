import math

import sand3d as s3d


def mounting_foot_alone():
    b0 = mounting_foot_body()
    return s3d.assembly("mounting_foot_alone", b0)


def mounting_foot_body():
    return s3d.group(
        "mounting_foot_body",
        s3d.transform(mounting_foot("mounting_foot"), x=0, y=0, z=47.5, rx=0, ry=0, rz=0),
    )


def mounting_foot(name, w=440, t=18, h=95):
    plate = s3d.at(s3d.extrude("plate", s3d.rect(w, h), t, both=True), rx=90)
    face = s3d.bbox(plate, "+Y")
    s3d.hole(plate, 40, on=[face.move(x=170, z=12.5), face.move(x=-170, z=12.5)])
    for x in [-165, -65, 65, 165]:
        notch = s3d.at(
            s3d.extrude("notch", s3d.rect(60, 18), t + 2, both=True), x=x, z=-38.5, rx=90
        )
        s3d.cut(plate, notch)
    return plate
