import math

import sand3d as s3d


def eccentric_cam_alone():
    b0 = eccentric_cam_body()
    return s3d.assembly("eccentric_cam_alone", b0)


def eccentric_cam_body():
    return s3d.group(
        "eccentric_cam_body",
        s3d.transform(eccentric_cam("eccentric_cam"), x=0, y=0, z=31.88, rx=0, ry=0, rz=0),
    )


def eccentric_cam(
    name, w=50.28, t=15, h=63.76, shaft_d=10, shaft_l=7, shaft_x=-7.42, shaft_z=-9.32
):
    plate_t = t - shaft_l
    outline = cam_outline(w * 0.90, h * 0.94)
    plate = s3d.at(s3d.extrude(name, outline, plate_t, both=True), rx=90, y=-shaft_l / 2)
    shaft = s3d.at(
        s3d.cylinder(name + "_shaft", shaft_d, shaft_l), rx=90, x=shaft_x, y=t / 2, z=shaft_z
    )
    return s3d.join(plate, shaft)


def cam_outline(w, h):
    return s3d.spline(
        [
            (-w * 0.06, -h * 0.50),
            (-w * 0.38, -h * 0.39),
            (-w * 0.50, -h * 0.08),
            (-w * 0.42, h * 0.28),
            (-w * 0.20, h * 0.49),
            (w * 0.10, h * 0.43),
            (w * 0.39, h * 0.15),
            (w * 0.49, -h * 0.15),
            (w * 0.27, -h * 0.42),
        ],
        closed=True,
    )
