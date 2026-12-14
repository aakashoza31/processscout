import math

import sand3d as s3d


def flanged_sleeve_alone():
    b0 = flanged_sleeve_body()
    return s3d.assembly("flanged_sleeve_alone", b0)


def flanged_sleeve_body():
    return s3d.group(
        "flanged_sleeve_body",
        s3d.transform(flanged_sleeve("flanged_sleeve"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def flanged_sleeve(name, width=120, height=60, bore_d=94, shaft_d=100):
    flange_t = height / 5
    sleeve_h = height - flange_t
    flange = s3d.extrude("flange", s3d.rect(width, width), flange_t, taper=10)
    sleeve = s3d.at(s3d.cylinder("sleeve", shaft_d, sleeve_h), z=flange_t)
    part = s3d.join(flange, sleeve)
    s3d.hole(part, bore_d)
    return s3d.transform(part, z=-height / 2)
