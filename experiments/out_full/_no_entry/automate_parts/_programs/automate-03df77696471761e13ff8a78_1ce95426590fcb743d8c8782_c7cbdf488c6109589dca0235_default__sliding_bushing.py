import math

import sand3d as s3d


def sliding_bushing_alone():
    b0 = sliding_bushing_body()
    return s3d.assembly("sliding_bushing_alone", b0)


def sliding_bushing_body():
    return s3d.group(
        "sliding_bushing_body",
        s3d.transform(sliding_bushing("sliding_bushing"), x=0, y=0, z=1.35, rx=0, ry=0, rz=0),
    )


def sliding_bushing(name, outer_d=2.5, bore_d=1.27, length=0.91, edge_r=0.3):
    full_length = length + 2 * edge_r
    sleeve = s3d.extrude(name, s3d.circle(outer_d), full_length, both=True)
    s3d.hole(sleeve, bore_d)
    s3d.fillet(sleeve, edge_r, edges="all")
    return s3d.at(sleeve, rx=90)
