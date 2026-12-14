import math

import sand3d as s3d


def bearing_alone():
    b0 = bearing_body()
    return s3d.assembly("bearing_alone", b0)


def bearing_body():
    return s3d.group(
        "bearing_body",
        s3d.transform(bearing("bearing"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def bearing(name, length=4.75, outside=12.7, bore=6.35):
    body = s3d.extrude(name, s3d.circle(outside), length, both=True)
    body = s3d.hole(body, bore, depth=length)
    body = s3d.hole(body, 11.94, depth=0.38, on=[s3d.bbox(body, "+Z"), s3d.bbox(body, "-Z")])
    return s3d.at(body, ry=90)
