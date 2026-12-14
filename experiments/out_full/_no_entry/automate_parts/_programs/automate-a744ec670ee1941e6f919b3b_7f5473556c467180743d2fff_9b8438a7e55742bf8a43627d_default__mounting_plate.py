import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def mounting_plate(name, w=120.01, d=85.01, t=1.5, shaft_d=5, bore_d=3.5, shaft_l=10, pitch=50):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=5), t), z=-t)
    add_knuckles(plate, d, shaft_d, bore_d, shaft_l, pitch, t)
    return plate


def add_knuckles(plate, d, shaft_d, bore_d, shaft_l, pitch, t):
    for x in (-pitch / 2, pitch / 2):
        barrel = s3d.at(s3d.cylinder("barrel", shaft_d, shaft_l), x=x, y=d / 2 - 2.5, z=0, rx=90)
        bore = s3d.at(s3d.cylinder("bore", bore_d, shaft_l + 2), x=x, y=d / 2 - 2.5, z=0, rx=90)
        s3d.join(plate, s3d.cut(barrel, bore))
