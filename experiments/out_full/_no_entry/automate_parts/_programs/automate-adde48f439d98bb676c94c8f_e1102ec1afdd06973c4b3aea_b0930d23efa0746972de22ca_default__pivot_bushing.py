import math

import sand3d as s3d


def pivot_bushing_alone():
    b0 = pivot_bushing_body()
    return s3d.assembly("pivot_bushing_alone", b0)


def pivot_bushing_body():
    return s3d.group(
        "pivot_bushing_body",
        s3d.transform(pivot_bushing("pivot_bushing"), x=0, y=0, z=13.56, rx=0, ry=0, rz=0),
    )


def pivot_bushing(name, thickness=4.5, diameter=25.07, bore_d=4):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), ry=90)
    body = s3d.fillet(body, 2, edges="top bottom")
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+X"))
    return body
