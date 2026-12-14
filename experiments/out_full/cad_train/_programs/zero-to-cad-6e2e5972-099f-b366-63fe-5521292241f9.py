import sand3d as s3d

CAP_OUTER_RADIUS = 35.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 2.0
FLANGE_OUTER_RADIUS = 45.0
FLANGE_THICKNESS = 5.0
CHAMFER_DISTANCE = 0.5

cap = s3d.tube("result", CAP_OUTER_RADIUS * 2, (CAP_OUTER_RADIUS - WALL_THICKNESS) * 2, CAP_HEIGHT)
flange = s3d.cylinder("flange", FLANGE_OUTER_RADIUS * 2, FLANGE_THICKNESS)
cap = s3d.join(cap, s3d.at(flange, z=0))
s3d.chamfer(cap, CHAMFER_DISTANCE, edges="all", angle=1.0)