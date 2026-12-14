import sand3d as s3d
import math

COVER_MAX_DIAMETER = 90.0
COVER_MIN_DIAMETER = 30.0
COVER_HEIGHT = 40.0
LOFT_STEPS = 8
WALL_THICKNESS = 4.0
RIM_CHAMFER = 2.0
VENT_DIAMETER = 15.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 6
HOLE_OFFSET_FROM_EDGE = 5.0

outer_radius_start = COVER_MAX_DIAMETER / 2
outer_radius_end = COVER_MIN_DIAMETER / 2
slope = (outer_radius_start - outer_radius_end) / COVER_HEIGHT
radial_wall_offset = WALL_THICKNESS * math.sqrt(1 + slope * slope)
inner_bottom_z = WALL_THICKNESS
inner_top_z = COVER_HEIGHT - WALL_THICKNESS
inner_bottom_radius = outer_radius_start - slope * inner_bottom_z - radial_wall_offset
inner_top_radius = outer_radius_start - slope * inner_top_z - radial_wall_offset
hole_radius = outer_radius_start - WALL_THICKNESS - HOLE_OFFSET_FROM_EDGE

cover = s3d.revolve("Cover", [(0, 0), (outer_radius_start, 0), (outer_radius_end, COVER_HEIGHT)])
cavity = s3d.revolve("Cavity", [(0, inner_bottom_z), (inner_bottom_radius, inner_bottom_z), (inner_top_radius, inner_top_z), (0, inner_top_z)])
s3d.cut(cover, cavity)
s3d.hole(cover, VENT_DIAMETER, on=(0, 0, COVER_HEIGHT), depth=WALL_THICKNESS * 2)
s3d.hole(cover, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, hole_radius).move(z=WALL_THICKNESS), depth=WALL_THICKNESS)
s3d.chamfer(cover, RIM_CHAMFER, edges="bottom", angle=45)