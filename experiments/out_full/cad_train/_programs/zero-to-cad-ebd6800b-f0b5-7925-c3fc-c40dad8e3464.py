import sand3d as s3d
import math
OUTER_DIAMETER = 60.0
WALL_THICKNESS = 6.0
HEIGHT = 50.0
DRAFT_OFFSET = 2.0
INNER_TAPER_ANGLE_DEG = 5.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_ANGLE = 45.0
HOLE_DEPTH = 15.0
NOTCH_WIDTH = 4.0
NOTCH_DEPTH = 8.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
inner_top_radius = inner_radius - math.tan(math.radians(INNER_TAPER_ANGLE_DEG)) * HEIGHT
body = s3d.revolve("body", [(inner_radius, 0), (outer_radius, 0), (outer_radius + DRAFT_OFFSET, HEIGHT), (inner_top_radius, HEIGHT), (inner_top_radius, NOTCH_DEPTH), (inner_top_radius + NOTCH_WIDTH, NOTCH_DEPTH), (inner_top_radius + NOTCH_WIDTH, 0)])
hole_center_radius = outer_radius + DRAFT_OFFSET / 2
cutter_extra_depth = WALL_THICKNESS + DRAFT_OFFSET
cutter_height = HOLE_DEPTH + cutter_extra_depth
cutters = s3d.at(s3d.cylinder("hole_tool", HOLE_DIAMETER, cutter_height), on=s3d.ring(2, hole_center_radius, start=-HOLE_SPACING_ANGLE/2, angle=HOLE_SPACING_ANGLE))
s3d.cut(body, cutters)