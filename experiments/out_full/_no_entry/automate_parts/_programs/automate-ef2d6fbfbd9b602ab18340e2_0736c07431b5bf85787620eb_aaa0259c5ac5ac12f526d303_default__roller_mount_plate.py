import math

import sand3d as s3d


def roller_mount_plate_alone():
    b0 = roller_mount_plate_body()
    return s3d.assembly("roller_mount_plate_alone", b0)


def roller_mount_plate_body():
    return s3d.group(
        "roller_mount_plate_body",
        s3d.transform(roller_mount_plate("roller_mount_plate"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def roller_mount_plate(name, w=100, d=120, t=10, hole_d=8, pitch_r=54.08, bore_d=20.5, cb_d=25):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.ring(4, pitch_r, start=45))
    s3d.hole(plate, bore_d, on=[(0, -15), (0, 15)])
    s3d.hole(plate, bore_d, cbore=(cb_d, 1.5), on=[(0, -15), (0, 15)])
    return plate
