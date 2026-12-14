import math

import sand3d as s3d


def mounting_fastener_alone():
    b0 = mounting_fastener_body()
    return s3d.assembly("mounting_fastener_alone", b0)


def mounting_fastener_body():
    return s3d.group(
        "mounting_fastener_body",
        s3d.transform(mounting_fastener("mounting_fastener"), x=0, y=0, z=2.13, rx=0, ry=0, rz=0),
    )


def mounting_fastener(name, shaft_d=2.08, shaft_l=12.9, head_d=4.27, head_l=1.32):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), y=-0.66, rx=90)
    head = s3d.at(s3d.cone("head", shaft_d, head_l, d2=head_d), y=5.79, rx=-90)
    return s3d.join(shaft, head)
