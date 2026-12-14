import math

import sand3d as s3d


def pivot_link_plate_alone():
    b0 = pivot_link_plate_body()
    return s3d.assembly("pivot_link_plate_alone", b0)


def pivot_link_plate_body():
    return s3d.group(
        "pivot_link_plate_body",
        s3d.transform(pivot_link_plate("pivot_link_plate"), x=0, y=0, z=3.75, rx=0, ry=0, rz=0),
    )


def pivot_link_plate(name, length=20, thickness=1, height=7.5, bore_d=3.5, spacing=12.5):
    plate = s3d.transform(s3d.extrude(name, s3d.rect(length, height), thickness, both=True), rx=90)
    frames = [
        s3d.Frame((-spacing / 2, 0, 0), normal=(0, 1, 0)),
        s3d.Frame((spacing / 2, 0, 0), normal=(0, 1, 0)),
    ]
    s3d.hole(plate, bore_d, on=frames)
    return plate
