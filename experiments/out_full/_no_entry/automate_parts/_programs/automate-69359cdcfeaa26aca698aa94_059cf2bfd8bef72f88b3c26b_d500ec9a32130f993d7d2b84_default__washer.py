import math

import sand3d as s3d


def washer_alone():
    b0 = washer_body()
    return s3d.assembly("washer_alone", b0)


def washer_body():
    return s3d.group(
        "washer_body",
        s3d.transform(washer("washer"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def washer(name, diameter=24, bore=5, counterbore=14, thickness=5):
    body = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    return stepped_bore(body, bore, counterbore, thickness / 2)


def stepped_bore(body, bore, counterbore, depth):
    s3d.hole(body, bore, on=body.face("top"), depth=depth)
    s3d.hole(body, counterbore, on=body.face("bottom"), depth=depth)
    return body
