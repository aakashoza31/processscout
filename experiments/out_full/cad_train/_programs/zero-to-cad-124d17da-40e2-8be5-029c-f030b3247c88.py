import sand3d as s3d
import math

CAP_HEIGHT = 30.0
CAP_OUTER_DIAMETER = 70.0
WALL_THICKNESS = 5.0
DRAFT_ANGLE_DEG = 5.0
TOP_THICKNESS = 3.0
HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_ANGLE = 90.0
HOLE_PATTERN_RADIUS = 20.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 0.5
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_COUNT = 6

outer_radius_base = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius_base - WALL_THICKNESS
draft_offset = math.tan(math.radians(DRAFT_ANGLE_DEG)) * CAP_HEIGHT
outer_radius_top = outer_radius_base + 2 * draft_offset
draft_slope = draft_offset / CAP_HEIGHT
chamfer_vertical = CHAMFER_DISTANCE / math.sqrt(1 + draft_slope * draft_slope)
chamfer_radial = chamfer_vertical * draft_slope
outer_lower = outer_radius_base + draft_offset
outer_shoulder = outer_radius_top - chamfer_radial
outer_top = outer_shoulder - CHAMFER_DISTANCE * math.sqrt(1 + draft_slope * draft_slope)
chamfer_z = CAP_HEIGHT - chamfer_vertical

body = s3d.revolve("Cap", [(0, 5), (outer_lower, 5), (outer_shoulder, 5 + chamfer_z), (outer_top, 5 + CAP_HEIGHT), (inner_radius, 5 + CAP_HEIGHT), (inner_radius, 7), (0, 7)])
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(3, HOLE_PATTERN_RADIUS).move(z=7))
ribs = s3d.at(s3d.cylinder("Rib", RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, inner_radius - 2).move(z=0))
s3d.join(body, ribs)