import math

import sand3d as s3d


def indexer_housing_alone():
    b0 = indexer_housing_body()
    return s3d.assembly("indexer_housing_alone", b0)


def indexer_housing_body():
    return s3d.group(
        "indexer_housing_body",
        s3d.transform(indexer_housing("indexer_housing"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def indexer_housing(
    name,
    *,
    diameter=129.19,
    height=25,
    square=120,
    corner=8,
    wall=2,
    floor=5,
    mounting_radius=71.9,
    hole_d=2.8,
    outer_radius=52.65,
    inner_radius=42.32,
):
    housing = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    corners = s3d.extrude("corners", s3d.rect(square, square, chamfer=corner), height, both=True)
    s3d.join(housing, corners)
    housing = housing_pocket(housing, diameter - 2 * wall, height - floor, height / 2)
    housing = mounting_holes(housing, hole_d, mounting_radius)
    housing = floor_holes(housing, hole_d, outer_radius, inner_radius)
    return housing


def housing_pocket(ob, diameter, depth, top):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.local(ob, 0, 0, top))


def mounting_holes(ob, diameter, radius):
    return s3d.hole(ob, diameter, on=s3d.ring(4, radius, start=45))


def floor_holes(ob, diameter, outer_radius, inner_radius):
    s3d.hole(ob, diameter, on=s3d.ring(9, outer_radius, start=-5))
    return s3d.hole(ob, diameter, on=s3d.ring(9, inner_radius, start=-5))
