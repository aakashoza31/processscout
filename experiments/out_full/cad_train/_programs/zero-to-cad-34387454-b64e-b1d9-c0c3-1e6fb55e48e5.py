import sand3d as s3d
import math

TOTAL_HEIGHT = 80.0
BASE_RADIUS = 40.0
TOP_RADIUS = 15.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
VENT_HOLE_DIAMETER = 5.0
VENT_HOLE_COUNT = 8

outer_bottom_radius = TOTAL_HEIGHT
outer_top_radius = BASE_RADIUS
cone_height = TOP_RADIUS
radial_offset = WALL_THICKNESS * math.sqrt(1 + ((outer_bottom_radius - outer_top_radius) / cone_height) ** 2)
inner_bottom_z = WALL_THICKNESS
inner_top_z = cone_height - WALL_THICKNESS
inner_height = inner_top_z - inner_bottom_z
inner_bottom_radius = outer_bottom_radius - (outer_bottom_radius - outer_top_radius) * inner_bottom_z / cone_height - radial_offset
inner_top_radius = outer_bottom_radius - (outer_bottom_radius - outer_top_radius) * inner_top_z / cone_height - radial_offset
mid_radius = (BASE_RADIUS + TOP_RADIUS) / 2

vent = s3d.cone("Vent", outer_bottom_radius * 2, cone_height, d2=outer_top_radius * 2)
cavity = s3d.at(s3d.cone("Cavity", inner_bottom_radius * 2, inner_height, d2=inner_top_radius * 2), z=inner_bottom_z)
s3d.cut(vent, cavity)
s3d.hole(vent, VENT_HOLE_DIAMETER, on=s3d.ring(VENT_HOLE_COUNT, mid_radius).move(z=cone_height / 2))