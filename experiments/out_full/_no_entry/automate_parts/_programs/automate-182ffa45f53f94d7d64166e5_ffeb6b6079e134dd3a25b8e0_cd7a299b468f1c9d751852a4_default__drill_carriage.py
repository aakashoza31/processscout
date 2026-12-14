import math

import sand3d as s3d


def drill_carriage_alone():
    b0 = drill_carriage_body()
    return s3d.assembly("drill_carriage_alone", b0)


def drill_carriage_body():
    return s3d.group(
        "drill_carriage_body",
        s3d.transform(drill_carriage("drill_carriage"), x=0, y=0, z=50, rx=0, ry=0, rz=0),
    )


def drill_carriage(name, width=100, depth=100, height=100, bore_d=80):
    body = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    s3d.hole(body, bore_d)
    return body
