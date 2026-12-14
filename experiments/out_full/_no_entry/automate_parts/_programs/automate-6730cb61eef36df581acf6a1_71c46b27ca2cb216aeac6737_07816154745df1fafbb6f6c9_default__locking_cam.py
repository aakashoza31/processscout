import math

import sand3d as s3d


def locking_cam_alone():
    b0 = locking_cam_body()
    return s3d.assembly("locking_cam_alone", b0)


def locking_cam_body():
    return s3d.group(
        "locking_cam_body",
        s3d.transform(locking_cam("locking_cam"), x=0, y=0, z=8.2, rx=0, ry=0, rz=0),
    )


def locking_cam(
    name,
    length=29.57,
    cam_d=11.6,
    thickness=4,
    cam_length=6.17,
    bore_d=2.85,
    pitch=15,
    row_pitch=6,
    relief_d=6.5,
    relief_depth=7.6,
    hole_x=0.14,
    hole_y=-0.11,
):
    radius = cam_d / 2
    body = s3d.at(
        s3d.extrude(name, s3d.rect(length, cam_d), thickness, both=True), z=radius - thickness / 2
    )
    cam = s3d.at(
        s3d.extrude("cam", s3d.circle(cam_d), cam_length, both=True),
        ry=90,
        x=-(length - cam_length) / 2,
    )
    body = s3d.join(body, cam)
    drill_plate(body, bore_d, pitch, row_pitch, radius, hole_x, hole_y)
    clear_cam(
        body, relief_d, relief_depth, hole_x - pitch / 2, hole_y, row_pitch, radius - thickness
    )
    drill_end(body, bore_d, length, radius)
    return s3d.transform(body, rx=45)


def drill_plate(ob, diameter, pitch, row_pitch, radius, x, y):
    s3d.hole(ob, diameter, on=s3d.grid(2, 2, pitch, row_pitch, on=s3d.Frame((x, y, radius))))


def clear_cam(ob, diameter, depth, x, y, pitch, top):
    s3d.hole(ob, diameter, depth=depth, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((x, y, top))))


def drill_end(ob, diameter, length, radius):
    s3d.hole(
        ob,
        diameter,
        on=s3d.grid(2, 1, radius, 0, on=s3d.Frame((-length / 2, 0, 0), normal=(-1, 0, 0))),
    )
