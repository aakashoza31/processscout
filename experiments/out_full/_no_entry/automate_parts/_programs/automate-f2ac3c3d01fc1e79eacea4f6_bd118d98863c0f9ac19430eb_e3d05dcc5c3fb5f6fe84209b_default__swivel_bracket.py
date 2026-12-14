import math

import sand3d as s3d


def swivel_bracket_alone():
    b0 = swivel_bracket_body()
    return s3d.assembly("swivel_bracket_alone", b0)


def swivel_bracket_body():
    return s3d.group(
        "swivel_bracket_body",
        s3d.transform(swivel_bracket("swivel_bracket"), x=0, y=0, z=80.39, rx=0, ry=0, rz=0),
    )


def swivel_bracket(name, w=106.82, d=101.6, h=160.78, shaft_d=31.75, shaft_l=71.44):
    xlo = -w / 2
    xweb = -28.01
    xinner = -23.82
    zedge = h / 2
    flange = 4.19
    profile = s3d.poly(
        [
            (xlo, -zedge),
            (xinner, -zedge),
            (xinner, zedge),
            (xlo, zedge),
            (xlo, zedge - flange),
            (xweb, zedge - flange),
            (xweb, -zedge + flange),
            (xlo, -zedge + flange),
        ]
    )
    plate = s3d.at(s3d.extrude("plate", profile, d, both=True), rx=90)
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), x=14.28, rx=0, ry=90
    )
    s3d.join(plate, shaft)
    return plate
