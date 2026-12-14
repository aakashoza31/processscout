import math

import sand3d as s3d


def inner_sleeve_alone():
    b0 = inner_sleeve_body()
    return s3d.assembly("inner_sleeve_alone", b0)


def inner_sleeve_body():
    return s3d.group(
        "inner_sleeve_body",
        s3d.transform(inner_sleeve("inner_sleeve"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def inner_sleeve(name, width=76.2):
    bore = width / 3
    body = s3d.extrude(name, s3d.rect(width, width), width, both=True)
    s3d.pocket(body, s3d.rect(bore, bore), depth=width, on=body.face("top"))
    return body
