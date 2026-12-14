import sand3d as s3d
import math

LENGTH = 40.0
OUTER_START_RADIUS = 30.0
WALL_THICKNESS = 2.0
TAPER_ANGLE_DEG = 30.0
BUMP_HEIGHT = 5.0
BUMP_START_Z = LENGTH * 0.4
BUMP_END_Z = LENGTH * 0.5
CHAMFER_SIZE = 0.5
CLEARANCE_HOLE_DIAMETER = 5.5

outer_end_radius = OUTER_START_RADIUS - LENGTH * math.tan(math.radians(TAPER_ANGLE_DEG))
inner_start_radius = OUTER_START_RADIUS - WALL_THICKNESS
inner_end_radius = outer_end_radius - WALL_THICKNESS
profile = [(inner_start_radius, 0), (OUTER_START_RADIUS, 0), (OUTER_START_RADIUS, BUMP_START_Z), (OUTER_START_RADIUS + BUMP_HEIGHT, BUMP_START_Z), (OUTER_START_RADIUS + BUMP_HEIGHT, BUMP_END_Z), (OUTER_START_RADIUS, BUMP_END_Z), (outer_end_radius - CHAMFER_SIZE, LENGTH), (outer_end_radius - CHAMFER_SIZE * math.cos(math.radians(TAPER_ANGLE_DEG)), LENGTH - CHAMFER_SIZE * math.sin(math.radians(TAPER_ANGLE_DEG))), (inner_end_radius + CHAMFER_SIZE * math.cos(math.radians(TAPER_ANGLE_DEG)), LENGTH - CHAMFER_SIZE * math.sin(math.radians(TAPER_ANGLE_DEG))), (inner_end_radius + CHAMFER_SIZE, LENGTH)]
body = s3d.revolve("Body", profile)
s3d.hole(body, CLEARANCE_HOLE_DIAMETER, depth=LENGTH + WALL_THICKNESS * 2, on=[(inner_end_radius * 0.55, 0), (-inner_end_radius * 0.55, 0)])