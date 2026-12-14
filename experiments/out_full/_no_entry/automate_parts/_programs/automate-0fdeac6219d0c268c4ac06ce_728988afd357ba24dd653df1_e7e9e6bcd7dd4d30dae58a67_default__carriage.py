import math

import sand3d as s3d


def carriage_alone():
    b0 = carriage_body()
    return s3d.assembly("carriage_alone", b0)


def carriage_body():
    return s3d.group(
        "carriage_body",
        s3d.transform(carriage("carriage"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def carriage(name, w=45.4, d=27, h=10, bore=2.5, shaft_d=0.7, shaft_l=32.4):
    plate = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    channel = s3d.at(s3d.box("channel", w, 12.2, h / 2 + 0.1), z=-h / 2)
    s3d.cut(plate, channel)
    s3d.hole(plate, bore, depth=3, on=s3d.ring(4, 14.14, start=45).move(z=3))
    s3d.chamfer(plate, 0.5, edges="top bottom")
    shaft_a = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), x=-shaft_l / 2, y=-6.1, z=-3, ry=90)
    shaft_b = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_l), x=-shaft_l / 2, y=6.1, z=-3, ry=90)
    s3d.join(plate, shaft_a, shaft_b)
    return plate
