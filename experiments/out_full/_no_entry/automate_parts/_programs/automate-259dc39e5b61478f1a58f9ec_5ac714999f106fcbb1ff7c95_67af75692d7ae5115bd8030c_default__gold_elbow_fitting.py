import math

import sand3d as s3d


def gold_elbow_fitting_alone():
    b0 = gold_elbow_fitting_body()
    return s3d.assembly("gold_elbow_fitting_alone", b0)


def gold_elbow_fitting_body():
    return s3d.group(
        "gold_elbow_fitting_body",
        s3d.transform(
            gold_elbow_fitting("gold_elbow_fitting"), x=0, y=0, z=18.07, rx=0, ry=0, rz=0
        ),
    )


def gold_elbow_fitting(name, width=36.15, depth=12.3, leg=20, bend_radius=10, bore=8.3, bevel=3):
    centre = leg - width / 2
    upright = straight_leg(name, depth, leg, bore, bevel)
    upright = s3d.at(upright, x=centre + bend_radius, z=-centre)
    horizontal = straight_leg("horizontal", depth, leg, bore, bevel)
    horizontal = s3d.at(horizontal, ry=90, x=-width / 2, z=-centre - bend_radius)
    elbow = bent_leg("bend", depth, bend_radius, bore, bevel)
    elbow = s3d.at(elbow, rx=-90, x=centre, z=-centre)
    return s3d.join(upright, horizontal, elbow)


def straight_leg(name, depth, length, bore, bevel):
    solid = s3d.extrude(name, s3d.rect(depth, depth, chamfer=bevel), length)
    return s3d.hole(solid, bore)


def bent_leg(name, depth, radius, bore, bevel):
    half = depth / 2
    profile = s3d.poly(
        [
            (radius - half, -half + bevel),
            (radius - half + bevel, -half),
            (radius + half - bevel, -half),
            (radius + half, -half + bevel),
            (radius + half, half - bevel),
            (radius + half - bevel, half),
            (radius - half + bevel, half),
            (radius - half, half - bevel),
        ]
    )
    solid = s3d.revolve(name, profile, angle=90)
    passage = s3d.poly([s3d.arc(center=(radius, 0), r=bore / 2, start=0, end=360)])
    tool = s3d.revolve("curved passage", passage, angle=90)
    return s3d.cut(solid, tool)
