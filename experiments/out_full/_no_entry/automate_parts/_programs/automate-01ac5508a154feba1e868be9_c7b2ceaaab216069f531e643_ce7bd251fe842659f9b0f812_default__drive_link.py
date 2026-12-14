import math

import sand3d as s3d


def drive_link_alone():
    b0 = drive_link_body()
    return s3d.assembly("drive_link_alone", b0)


def drive_link_body():
    return s3d.group(
        "drive_link_body",
        s3d.transform(drive_link("drive_link"), x=0, y=0, z=85.77, rx=0, ry=0, rz=0),
    )


def drive_link(name, width=34.54, thick=4, length=171.54, hole_d=3.1, end_d=13):
    dx = width - end_d
    dz = length - end_d
    pitch = math.hypot(dx, dz)
    plate = s3d.extrude(name, s3d.slot(pitch + end_d, end_d), thick, both=True)
    drill_eyes(plate, hole_d, pitch)
    return s3d.at(plate, rx=90, ry=math.degrees(math.atan2(dz, dx)))


def drill_eyes(plate, diameter, pitch):
    return s3d.hole(plate, diameter, on=s3d.grid(2, 1, pitch))
