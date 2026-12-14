import math
import sand3d as s3d


def rotary_indexer():
    fixed_housing = fixed_housing_body()
    rotating_wheel = indexer(fixed_housing, "rotating_wheel", x=-0.03, y=0.02, z=17.96)
    return s3d.assembly("rotary_indexer", fixed_housing, rotating_wheel, rotating_wheel=rotating_wheel)


def indexer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_wheel = s3d.at(rotating_wheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_wheel, frame, kind="continuous")
    return rotating_wheel


def fixed_housing_body():
    indexer_housing_piece = indexer_housing("indexer_housing_piece")
    s3d.transform(indexer_housing_piece, x=-0.03, y=0.02, z=12.46)
    return s3d.group("fixed_housing", indexer_housing_piece)


def rotating_wheel_body(name):
    indexing_wheel_piece = indexing_wheel(f"{name}_piece")
    s3d.transform(indexing_wheel_piece, x=0, y=0, z=-6.5, rz=15.58)
    return s3d.group(name, indexing_wheel_piece)


def indexing_wheel(name):
    plate = s3d.at(s3d.cylinder("plate", 123, 3.04), z=-6.5)
    s3d.hole(plate, 29.8, depth=2.54, on=s3d.ring(8, 45).move(z=-3.46))
    s3d.hole(plate, 28.8, depth=0.5, on=s3d.ring(8, 45).move(z=-6))
    hub = s3d.at(s3d.cylinder("hub", 18.7, 9.96), z=-3.46)
    s3d.join(plate, hub)
    return plate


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
