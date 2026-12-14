import sand3d as s3d

OUTER_DIAMETER = 80
CAP_HEIGHT = 30
WALL_THICKNESS = 5
CHAMFER_DISTANCE = 2
EMBOSS_HEIGHT = 3
EMBOSS_DIAMETER = 40
MOUNTING_HOLE_DIA = 5
MOUNTING_HOLE_SPACING = 50
RIDGE_HEIGHT = 2
RIDGE_WIDTH = 10
OVERLAP = 0.5

cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
emboss = s3d.at(s3d.cylinder("emboss", EMBOSS_DIAMETER, EMBOSS_HEIGHT), z=CAP_HEIGHT - OVERLAP)
s3d.join(cap, emboss)
half_ridge = RIDGE_WIDTH / 2
ridge = s3d.extrude("ridge", s3d.poly([(-half_ridge + CHAMFER_DISTANCE, -half_ridge), (half_ridge - CHAMFER_DISTANCE, -half_ridge), (half_ridge, -half_ridge + CHAMFER_DISTANCE), (half_ridge, half_ridge - CHAMFER_DISTANCE), (half_ridge - CHAMFER_DISTANCE, half_ridge), (-half_ridge + CHAMFER_DISTANCE, half_ridge), (-half_ridge, half_ridge - CHAMFER_DISTANCE), (-half_ridge, -half_ridge + CHAMFER_DISTANCE)]), RIDGE_HEIGHT)
ridge = s3d.at(ridge, z=CAP_HEIGHT - OVERLAP + EMBOSS_HEIGHT - OVERLAP)
s3d.join(cap, ridge)
s3d.hole(cap, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))