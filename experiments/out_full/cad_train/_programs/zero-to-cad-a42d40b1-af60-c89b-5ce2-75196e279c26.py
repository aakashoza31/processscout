import sand3d as s3d
import math

OVERALL_RADIUS = 30.0
BODY_LENGTH = 50.0
FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 10.0
INNER_CUT_RADIUS = 15.0
INNER_CUT_LENGTH = 20.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = FLANGE_THICKNESS + 5.0
CHAMFER_DISTANCE = 2.0
HOLE_SETBACK = 5.0

hole_center_radius = FLANGE_RADIUS - HOLE_SETBACK
radial_change = FLANGE_RADIUS - OVERALL_RADIUS
profile_length = math.sqrt(radial_change ** 2 + FLANGE_THICKNESS ** 2)
chamfer_side_radius = FLANGE_RADIUS - CHAMFER_DISTANCE * radial_change / profile_length
chamfer_side_z = BODY_LENGTH + FLANGE_THICKNESS - CHAMFER_DISTANCE * FLANGE_THICKNESS / profile_length
chamfer_top_radius = FLANGE_RADIUS - CHAMFER_DISTANCE
top_z = BODY_LENGTH + FLANGE_THICKNESS
body = s3d.revolve("Body", [(0.0, BODY_LENGTH), (OVERALL_RADIUS, BODY_LENGTH), (chamfer_side_radius, chamfer_side_z), (chamfer_top_radius, top_z), (0.0, top_z)])
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(3, hole_center_radius, on=body.face("top")))