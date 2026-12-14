import math

import sand3d as s3d


def side_rail_alone():
    b0 = side_rail_body()
    return s3d.assembly("side_rail_alone", b0)


def side_rail_body():
    return s3d.group(
        "side_rail_body",
        s3d.transform(side_rail("side_rail"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def side_rail(name, length=104.03, depth=7.62, height=12.7):
    radius = height / 2
    end_center = length / 2 - radius
    profile = s3d.poly(
        [
            (-length / 2, -radius),
            (end_center, -radius),
            s3d.arc(center=(end_center, 0), r=radius, start=270, end=450),
            (end_center, radius),
            (-length / 2, radius),
        ]
    )
    rail = s3d.at(s3d.extrude(name, profile, depth, both=True), rx=90)
    s3d.hole(rail, 1.27, on=[(-25.98, 0), (-2.49, 0), (21.01, 0)])
    s3d.hole(rail, 2.54, on=(44.5, 0))
    return rail
