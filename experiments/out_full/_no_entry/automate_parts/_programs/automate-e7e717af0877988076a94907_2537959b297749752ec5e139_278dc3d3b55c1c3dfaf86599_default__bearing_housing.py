import math

import sand3d as s3d


def bearing_housing_alone():
    b0 = bearing_housing_body()
    return s3d.assembly("bearing_housing_alone", b0)


def bearing_housing_body():
    return s3d.group(
        "bearing_housing_body",
        s3d.transform(bearing_housing("bearing_housing"), x=0, y=0, z=25, rx=0, ry=0, rz=0),
    )


def bearing_housing(name, w=70, d=70, h=50, bore_d=50):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(body, bore_d)
    return body
