import math

import sand3d as s3d


def lift_sleeve_alone():
    b0 = lift_sleeve_body()
    return s3d.assembly("lift_sleeve_alone", b0)


def lift_sleeve_body():
    return s3d.group(
        "lift_sleeve_body",
        s3d.transform(lift_sleeve("lift_sleeve"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0),
    )


def lift_sleeve(name, d=24.7, h=45, bore_d=19.5, bore_l=20):
    sleeve = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(sleeve, bore_d, depth=bore_l, on=s3d.Frame((0, 0, h / 2)))
    return sleeve
