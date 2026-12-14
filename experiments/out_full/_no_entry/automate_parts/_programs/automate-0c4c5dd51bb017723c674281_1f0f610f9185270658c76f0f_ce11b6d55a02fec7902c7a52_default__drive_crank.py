import math

import sand3d as s3d


def drive_crank_alone():
    b0 = drive_crank_body()
    return s3d.assembly("drive_crank_alone", b0)


def drive_crank_body():
    return s3d.group(
        "drive_crank_body",
        s3d.transform(drive_crank("drive_crank"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def drive_crank(name, w=240, d=160, t=25, bore_d=100):
    radius = d / 2
    bore_x = -40
    right_x = w / 2
    span = right_x - bore_x
    disk = s3d.at(s3d.extrude("end", s3d.circle(d), t, both=True), x=bore_x)
    body = s3d.at(
        s3d.extrude("extension", s3d.rect(span, d), t, both=True), x=(bore_x + right_x) / 2
    )
    plate = s3d.join(disk, body)
    s3d.hole(plate, bore_d, on=s3d.grid(1, 1).move(x=bore_x))
    return plate
