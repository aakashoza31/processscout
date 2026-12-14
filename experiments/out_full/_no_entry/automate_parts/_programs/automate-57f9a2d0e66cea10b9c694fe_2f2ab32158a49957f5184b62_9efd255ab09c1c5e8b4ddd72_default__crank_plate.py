import math

import sand3d as s3d


def crank_plate_alone():
    b0 = crank_plate_body()
    return s3d.assembly("crank_plate_alone", b0)


def crank_plate_body():
    return s3d.group(
        "crank_plate_body",
        s3d.transform(crank_plate("crank_plate"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0),
    )


def crank_plate(name, d=127.92, t=3.18, hole_d=19.05, offset_x=25.54, offset_y=43.91):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(plate, hole_d, on=[(0, 0), (offset_x, offset_y)])
    return plate
