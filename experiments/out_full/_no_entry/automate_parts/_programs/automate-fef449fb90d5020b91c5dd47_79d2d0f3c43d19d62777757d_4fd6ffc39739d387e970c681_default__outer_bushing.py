import math

import sand3d as s3d


def outer_bushing_alone():
    b0 = outer_bushing_body()
    return s3d.assembly("outer_bushing_alone", b0)


def outer_bushing_body():
    return s3d.group(
        "outer_bushing_body",
        s3d.transform(outer_bushing("outer_bushing"), x=0, y=0, z=25.43, rx=0, ry=0, rz=0),
    )


def outer_bushing(name, length=14, outer_d=47, bore_d=41):
    sleeve = s3d.at(s3d.tube(name, outer_d, bore_d, length), x=-length / 2, ry=90)
    s3d.fillet(sleeve, 1, edges="top bottom")
    return sleeve
