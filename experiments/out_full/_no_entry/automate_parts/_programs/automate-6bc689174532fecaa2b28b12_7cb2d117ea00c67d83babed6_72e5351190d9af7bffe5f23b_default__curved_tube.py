import math

import sand3d as s3d


def curved_tube_alone():
    b0 = curved_tube_body()
    return s3d.assembly("curved_tube_alone", b0)


def curved_tube_body():
    return s3d.group(
        "curved_tube_body",
        s3d.transform(curved_tube("curved_tube"), x=0, y=0, z=351.08, rx=0, ry=0, rz=0),
    )


def curved_tube(name, width=254, depth=517.47, height=702.17, bore=211.84):
    radius = height / 2
    upper = quarter_elbow(name, radius, width, bore)
    upper = s3d.transform(upper, rx=90)
    upper = s3d.transform(upper, rz=90, y=-depth / 2, z=height / 2)
    lower = s3d.transform(s3d.copy(upper), mirror="z")
    return s3d.join(upper, lower)


def quarter_elbow(name, radius, diameter, bore):
    outside = s3d.at(s3d.torus(name, radius * 2, diameter), z=-diameter / 2)
    inside = s3d.at(s3d.torus("inside", radius * 2, bore), z=-bore / 2)
    elbow = s3d.cut(outside, inside)
    extent = radius + diameter / 2
    quadrant = s3d.at(
        s3d.extrude("quadrant", s3d.rect(extent, extent), diameter * 2, both=True),
        x=extent / 2,
        y=-extent / 2,
    )
    return s3d.intersect(elbow, quadrant)
