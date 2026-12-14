import math

import sand3d as s3d


def tabletop_alone():
    b0 = tabletop_body()
    return s3d.assembly("tabletop_alone", b0)


def tabletop_body():
    return s3d.group(
        "tabletop_body",
        s3d.transform(tabletop("tabletop"), x=0, y=0, z=123.66, rx=0, ry=0, rz=0),
    )


def tabletop(name, w=1201.15, d=609.6, h=247.31):
    t = 19.05
    angle = 11.6
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    plate = s3d.at(plate, ry=-angle)
    bore = s3d.cylinder("bore", 152.4, t)
    bore = s3d.at(bore, x=374.24, z=71.44, ry=-11)
    s3d.cut(plate, bore)
    return plate
