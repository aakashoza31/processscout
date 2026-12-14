import math

import sand3d as s3d


def camera_mount_plate_alone():
    b0 = camera_mount_plate_body()
    return s3d.assembly("camera_mount_plate_alone", b0)


def camera_mount_plate_body():
    return s3d.group(
        "camera_mount_plate_body",
        s3d.transform(camera_mount_plate("camera_mount_plate"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def camera_mount_plate(
    name,
    diameter=220,
    thickness=5,
    outer_bore=214,
    outer_shaft=210,
    inner_bore=198,
    inner_shaft=194,
    groove_depth=3,
    hole_d=8,
    countersink_d=18,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    outer_groove = s3d.cut(
        s3d.cylinder("outer groove", outer_bore, groove_depth),
        s3d.cylinder("outer core", outer_shaft, groove_depth),
    )
    inner_groove = s3d.cut(
        s3d.cylinder("inner groove", inner_bore, groove_depth),
        s3d.cylinder("inner core", inner_shaft, groove_depth),
    )
    outer_groove = s3d.at(outer_groove, z=1)
    inner_groove = s3d.at(inner_groove, z=1)
    s3d.cut(plate, outer_groove, inner_groove)
    s3d.hole(plate, hole_d, csk=(countersink_d, 90))
    return plate
