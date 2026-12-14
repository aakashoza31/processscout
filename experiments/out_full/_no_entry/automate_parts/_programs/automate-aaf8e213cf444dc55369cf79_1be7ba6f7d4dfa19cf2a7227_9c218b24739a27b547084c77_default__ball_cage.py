import math

import sand3d as s3d


def ball_cage_alone():
    b0 = ball_cage_body()
    return s3d.assembly("ball_cage_alone", b0)


def ball_cage_body():
    return s3d.group(
        "ball_cage_body",
        s3d.transform(ball_cage("ball_cage"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def ball_cage(name, d=24, thickness=5, bore=10, hole_d=4, pitch_radius=8, count=10):
    plate = s3d.extrude(name, s3d.circle(d), thickness, both=True)
    cage_bores(plate, bore, hole_d, pitch_radius, count)
    return s3d.at(plate, rx=90)


def cage_bores(plate, bore, hole_d, pitch_radius, count):
    face = plate.face("top")
    s3d.hole(plate, bore, on=face)
    s3d.hole(plate, hole_d, on=s3d.ring(count, pitch_radius, start=90, on=face))
