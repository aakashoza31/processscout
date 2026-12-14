import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 40.0
BASE_THICKNESS = 4.0
RIDGE_WIDTH = 3.0
RIDGE_HEIGHT = 2.0
OVERLAP = 0.5
PILOT_HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.5

plate = s3d.extrude("plate", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_THICKNESS)
ridge_outer = s3d.extrude("ridge outer", s3d.rect(BASE_WIDTH + 2 * RIDGE_WIDTH, BASE_LENGTH + 2 * RIDGE_WIDTH), RIDGE_HEIGHT)
ridge_inner = s3d.extrude("ridge inner", s3d.rect(BASE_WIDTH, BASE_LENGTH), RIDGE_HEIGHT)
ridge = s3d.cut(ridge_outer, ridge_inner)
ridge = s3d.at(ridge, z=BASE_THICKNESS - OVERLAP)
plate = s3d.join(plate, ridge)
s3d.hole(plate, PILOT_HOLE_DIAMETER)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")