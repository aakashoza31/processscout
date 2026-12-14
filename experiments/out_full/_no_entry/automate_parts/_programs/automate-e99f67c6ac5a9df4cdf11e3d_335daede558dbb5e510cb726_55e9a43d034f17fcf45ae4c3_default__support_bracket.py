import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=42.11, rx=0, ry=0, rz=0),
    )


def support_bracket(name, t=6.35, h=84.22, w=127.11):
    outline = s3d.poly([(h / 2, -w / 2), (-h / 2, -w / 2), (h / 2, w / 2)])
    plate = s3d.at(s3d.extrude(name, outline, t, both=True), ry=90)
    s3d.hole(plate, 8.85, on=s3d.Frame((0, -5.28, -22.32), normal=(1, 0, 0)))
    s3d.hole(plate, 9.09, on=s3d.Frame((0, -56.08, -15.77), normal=(1, 0, 0)))
    s3d.hole(plate, 9.92, on=s3d.Frame((0, -56.18, 9.63), normal=(1, 0, 0)))
    s3d.hole(plate, 9.23, on=s3d.Frame((0, -55.61, 29.97), normal=(1, 0, 0)))
    return plate
