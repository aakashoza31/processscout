import math

import sand3d as s3d


def perforated_plate_alone():
    b0 = perforated_plate_body()
    return s3d.assembly("perforated_plate_alone", b0)


def perforated_plate_body():
    return s3d.group(
        "perforated_plate_body",
        s3d.transform(perforated_plate("perforated_plate"), x=0, y=0, z=63.5, rx=0, ry=0, rz=0),
    )


def perforated_plate(name, w=101.6, t=6.35, h=127, hole_d=3.17):
    plate = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    frames = [
        s3d.Frame((0, -t / 2, z), normal=(0, -1, 0), up=(0, 0, 1))
        for z in (19.4, 49.88, -11.08, -41.56)
    ]
    s3d.hole(plate, hole_d, on=frames)
    return plate
