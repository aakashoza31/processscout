import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_INNER_DIAMETER = 70.0
CAP_HEIGHT = 12.0
FLANGE_WIDTH = 15.0
FLANGE_HEIGHT = 8.0
DRAFT_ANGLE_DEGREES = 45.0
HOLE_DIAMETER = 10.0
HOLE_OFFSET_RADIUS = 30.0
HOLE_COUNT = 4
CHAMFER_SIZE = 1.0

cap_outer_radius = CAP_OUTER_DIAMETER / 2
cap_inner_radius = CAP_INNER_DIAMETER / 2
flange_outer_radius = cap_outer_radius + FLANGE_WIDTH
flange_top_radius = flange_outer_radius - FLANGE_HEIGHT
TOTAL_HEIGHT = CAP_HEIGHT + FLANGE_HEIGHT

cap = s3d.cylinder("Cap", CAP_OUTER_DIAMETER, CAP_HEIGHT)
flange = s3d.extrude("Flange", s3d.circle(flange_outer_radius * 2), FLANGE_HEIGHT, taper=DRAFT_ANGLE_DEGREES)
flange = s3d.at(flange, z=0)
s3d.join(cap, flange)
s3d.hole(cap, CAP_INNER_DIAMETER, depth=TOTAL_HEIGHT)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_OFFSET_RADIUS), depth=TOTAL_HEIGHT)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top")