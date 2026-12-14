import math

import sand3d as s3d


def roller_bearing_alone():
    b0 = roller_bearing_body()
    return s3d.assembly("roller_bearing_alone", b0)


def roller_bearing_body():
    return s3d.group(
        "roller_bearing_body",
        s3d.transform(roller_bearing("roller_bearing"), x=0, y=0, z=57.15, rx=0, ry=0, rz=0),
    )


def roller_bearing(
    name, outer_d=50.8, bore_d=31.75, height=114.3, shaft_length=91.44, bore_depth=76.2
):
    body = s3d.extrude(name, s3d.circle(outer_d), height, both=True)
    body = round_end(body, height - shaft_length)
    body = blind_bore(body, bore_d, bore_depth)
    return body


def round_end(body, radius):
    return s3d.fillet(body, radius, edges="bottom")


def blind_bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("top"))
