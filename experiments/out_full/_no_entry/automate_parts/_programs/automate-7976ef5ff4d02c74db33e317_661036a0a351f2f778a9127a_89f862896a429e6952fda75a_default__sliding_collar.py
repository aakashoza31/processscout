import math

import sand3d as s3d


def sliding_collar_alone():
    b0 = sliding_collar_body()
    return s3d.assembly("sliding_collar_alone", b0)


def sliding_collar_body():
    return s3d.group(
        "sliding_collar_body",
        s3d.transform(sliding_collar("sliding_collar"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def sliding_collar(
    name, diameter=12.7, length=19.05, bore_d=2.92, recess_d=6.35, recess_depth=6.35
):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    body = s3d.at(body, rx=90, z=0)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Y"))
    s3d.hole(body, recess_d, depth=recess_depth, on=s3d.bbox(body, "-Y"))
    return body
