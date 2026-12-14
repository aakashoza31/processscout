import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, width=127, thickness=5.08, height=76.2, bore_d=25.4):
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    return mounting_bores(plate, bore_d, height / 2, height / 6, thickness)


def mounting_bores(plate, diameter, x_offset, z_offset, thickness):
    face = s3d.Frame((0, -thickness / 2, 0), normal=(0, -1, 0))
    radius = math.hypot(x_offset, z_offset)
    angle = math.degrees(math.atan2(z_offset, -x_offset))
    return s3d.hole(plate, diameter, on=s3d.ring(2, radius, start=angle, on=face))
