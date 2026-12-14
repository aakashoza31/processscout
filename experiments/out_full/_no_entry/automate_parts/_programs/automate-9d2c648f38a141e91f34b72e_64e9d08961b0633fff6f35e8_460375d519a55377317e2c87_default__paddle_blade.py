import math

import sand3d as s3d


def paddle_blade_alone():
    b0 = paddle_blade_body()
    return s3d.assembly("paddle_blade_alone", b0)


def paddle_blade_body():
    return s3d.group(
        "paddle_blade_body",
        s3d.transform(paddle_blade("paddle_blade"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def paddle_blade(name):
    plate = s3d.extrude("plate", s3d.rect(50, 100), 10, both=True)
    plate = s3d.transform(plate, x=9.43, z=-0.39)
    sleeve = s3d.extrude("sleeve", s3d.circle(20), 100, both=True)
    sleeve = s3d.transform(sleeve, x=-24.43, z=-0.39, rx=90)
    bore = s3d.extrude("bore", s3d.circle(18), 100, both=True)
    bore = s3d.transform(bore, x=-24.43, z=-0.39, rx=90)
    s3d.cut(sleeve, bore)
    s3d.join(plate, sleeve)
    return plate
