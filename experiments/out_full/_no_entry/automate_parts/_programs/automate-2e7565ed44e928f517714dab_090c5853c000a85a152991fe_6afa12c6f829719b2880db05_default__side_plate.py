import math

import sand3d as s3d


def side_plate_alone():
    b0 = side_plate_body()
    return s3d.assembly("side_plate_alone", b0)


def side_plate_body():
    return s3d.group(
        "side_plate_body",
        s3d.transform(side_plate("side_plate"), x=0, y=0, z=46.42, rx=0, ry=0, rz=0),
    )


def side_plate(name, w=127, t=6.35, h=92.85):
    x0 = -w / 2
    z0 = -h / 2
    profile = s3d.poly([(x0, z0), (x0 + w, z0), (x0, z0 + h)])
    plate = s3d.extrude(name, profile, t, both=True)
    s3d.hole(plate, 6.35, on=[(-47.63, 10.52), (-47.63, -19.31), (10.54, -19.31)])
    s3d.hole(plate, 6.95, on=(-39.71, 26.81))
    return s3d.at(plate, rx=90)
