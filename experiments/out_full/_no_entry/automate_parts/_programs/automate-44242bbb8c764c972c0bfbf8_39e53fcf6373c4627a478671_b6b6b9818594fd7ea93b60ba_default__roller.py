import math

import sand3d as s3d


def roller_alone():
    b0 = roller_body()
    return s3d.assembly("roller_alone", b0)


def roller_body():
    return s3d.group(
        "roller_body",
        s3d.transform(roller("roller"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def roller(name, diameter=14.8, height=4, bore=2, inner=6.4, counter=8, cone_angle=25):
    radius_top = diameter / 2
    radius_bottom = radius_top - height * math.tan(math.radians(cone_angle))
    body = s3d.revolve(
        name,
        [(0, -height / 2), (radius_bottom, -height / 2), (radius_top, height / 2), (0, height / 2)],
    )
    stepped_bore(body, inner, counter, height)
    cross_bore(body, bore)
    return body


def stepped_bore(body, inner, counter, height):
    s3d.hole(body, counter, depth=height - height / 4, on=s3d.bbox(body, "+Z"))
    s3d.hole(body, inner, on=s3d.bbox(body, "+Z"))


def cross_bore(body, diameter):
    s3d.hole(body, diameter, on=s3d.bbox(body, "+X"))
