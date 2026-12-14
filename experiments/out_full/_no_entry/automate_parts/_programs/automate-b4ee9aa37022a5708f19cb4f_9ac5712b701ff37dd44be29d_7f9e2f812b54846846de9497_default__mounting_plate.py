import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=45, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=80, t=5, h=90):
    r = w / 2
    lower_h = h - r
    lower = s3d.extrude(name + "_lower", s3d.rect(w, t), lower_h, both=True)
    lower = s3d.at(lower, z=-h / 2 + lower_h / 2)
    crown = s3d.cylinder(name + "_crown", w, t)
    crown = s3d.at(crown, rx=90, y=t / 2, z=h / 2 - r)
    plate = s3d.join(lower, crown)
    bore_frame = s3d.Frame((-2.22, 0, 5), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(plate, 35, on=bore_frame, depth=t)
    return plate
