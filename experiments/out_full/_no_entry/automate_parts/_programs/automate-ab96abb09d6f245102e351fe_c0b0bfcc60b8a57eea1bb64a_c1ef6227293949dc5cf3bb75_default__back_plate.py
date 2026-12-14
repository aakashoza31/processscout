import math

import sand3d as s3d


def back_plate_alone():
    b0 = back_plate_body()
    return s3d.assembly("back_plate_alone", b0)


def back_plate_body():
    return s3d.group(
        "back_plate_body",
        s3d.transform(back_plate("back_plate"), x=0, y=0, z=108.58, rx=0, ry=0, rz=0),
    )


def back_plate(name, w=182.56, t=6.35, h=217.17):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90)
    slot_tool = s3d.extrude("slot_cut", s3d.slot(25, 7), t + 2, both=True)
    frames = [
        s3d.Frame((x, 0, z), normal=(0, -1, 0), up=(0, 0, 1))
        for x, z in [(-20, 80), (12, 86), (-12, 38), (20, 44)]
    ]
    s3d.cut(plate, s3d.at(slot_tool, on=frames))
    s3d.hole(
        plate,
        6,
        on=[
            s3d.Frame((x, -3.175, z), normal=(0, -1, 0), up=(0, 0, 1))
            for x, z in [(-60, -90), (35, -95), (35, 0), (35, 45)]
        ],
    )
    return plate
