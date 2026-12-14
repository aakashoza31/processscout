import math

import sand3d as s3d


def roller_alone():
    b0 = roller_body()
    return s3d.assembly("roller_alone", b0)


def roller_body():
    return s3d.group(
        "roller_body",
        s3d.transform(roller("roller"), x=0, y=0, z=35.35, rx=0, ry=0, rz=0),
    )


def roller(name, diameter=70.71, length=39.62, bore_d=4.63, bore_length=25.4):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    body = s3d.at(body, rx=90)
    s3d.hole(body, bore_d, depth=bore_length, on=s3d.bbox(body, "-Y").move(x=-22.49))
    return body
