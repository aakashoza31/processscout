import math

import sand3d as s3d


def perforated_turntable_alone():
    b0 = perforated_turntable_body()
    return s3d.assembly("perforated_turntable_alone", b0)


def perforated_turntable_body():
    return s3d.group(
        "perforated_turntable_body",
        s3d.transform(
            perforated_turntable("perforated_turntable"), x=0, y=0, z=2, rx=0, ry=0, rz=0
        ),
    )


def perforated_turntable(name, d=125, t=4, hole_d=15, center_d=7.5, radius=40):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(plate, center_d)
    s3d.hole(plate, hole_d, on=s3d.ring(12, radius))
    return plate
