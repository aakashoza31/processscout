import math

import sand3d as s3d


def sliding_bushing_alone():
    b0 = sliding_bushing_body()
    return s3d.assembly("sliding_bushing_alone", b0)


def sliding_bushing_body():
    return s3d.group(
        "sliding_bushing_body",
        s3d.transform(sliding_bushing("sliding_bushing"), x=0, y=0, z=7.7, rx=0, ry=0, rz=0),
    )


def sliding_bushing(name, length=30.48, diameter=14.22, bore_d=9.14):
    body = s3d.extrude("sleeve", s3d.circle(diameter), length, both=True)
    s3d.fillet(body, 1.78, edges="top bottom")
    bore_length = length - 2.54
    bore = s3d.extrude("bore", s3d.circle(bore_d), bore_length)
    bore = s3d.at(bore, z=-length / 2)
    body = s3d.cut(body, bore)
    return s3d.at(body, ry=90)
