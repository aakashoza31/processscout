import math

import sand3d as s3d


def knurled_cap_alone():
    b0 = knurled_cap_body()
    return s3d.assembly("knurled_cap_alone", b0)


def knurled_cap_body():
    return s3d.group(
        "knurled_cap_body",
        s3d.transform(knurled_cap("knurled_cap"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def knurled_cap(name, d=20, h=8, flute_d=0.5, flute_r=10, bevel=0.06):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.chamfer(body, bevel, edges="top bottom", angle=45)
    s3d.hole(body, flute_d, depth=5.04, on=s3d.ring(18, flute_r, start=-70, angle=140))
    s3d.hole(body, flute_d, depth=5.04, on=s3d.ring(12, flute_r, start=0, angle=130))
    return body
