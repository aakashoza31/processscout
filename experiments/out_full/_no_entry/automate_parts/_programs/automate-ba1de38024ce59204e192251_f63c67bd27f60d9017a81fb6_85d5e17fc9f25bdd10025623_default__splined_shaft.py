import math

import sand3d as s3d


def splined_shaft_alone():
    b0 = splined_shaft_body()
    return s3d.assembly("splined_shaft_alone", b0)


def splined_shaft_body():
    return s3d.group(
        "splined_shaft_body",
        s3d.transform(splined_shaft("splined_shaft"), x=0, y=0, z=3.52, rx=0, ry=0, rz=0),
    )


def splined_shaft(name, length=7.05, diameter=4.65, tooth_width=0.16, bore_d=1.5):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    ribs = s3d.at(
        s3d.extrude("spline_rib", s3d.rect(tooth_width, 0.28), length, both=True),
        on=s3d.ring(32, diameter / 2),
    )
    s3d.join(body, ribs)
    s3d.hole(body, bore_d)
    return body
