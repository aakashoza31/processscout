import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=201.27, d=141.41, t=3.175, hole_d=19.81, spacing=101.6):
    small_d = 57.94
    mid = -20.87
    left_x = mid - spacing / 2
    right_x = mid + spacing / 2
    outline = s3d.wrap(s3d.at(s3d.circle(small_d), x=left_x), s3d.at(s3d.circle(d), x=right_x))
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, hole_d, on=[(left_x, 0), (right_x, 0)])
    return plate
