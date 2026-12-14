import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=66.08, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, diameter=132.16, thickness=25, hole_d=8.82, pitch_radius=54.16):
    plate = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90)
    face_frame = s3d.Frame(normal=(0, 1, 0))
    diagonals = s3d.ring(2, pitch_radius, start=30, angle=120, on=face_frame) + s3d.ring(
        2, pitch_radius, start=210, angle=120, on=face_frame
    )
    s3d.hole(plate, hole_d, on=diagonals)
    ends = [
        s3d.Frame((0, 0, -pitch_radius), normal=(0, 1, 0)),
        s3d.Frame((0, 0, pitch_radius), normal=(0, 1, 0)),
    ]
    s3d.hole(plate, hole_d, on=ends)
    return plate
