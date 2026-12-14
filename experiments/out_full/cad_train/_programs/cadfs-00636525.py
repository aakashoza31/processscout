import sand3d as s3d

OUTER_HALF_WIDTH = 65.0
OUTER_HALF_DEPTH = 90.0
PLATE_THICKNESS = 3.0
THICK_DEPTH = 35.0
THICK_REGION_DEPTH = OUTER_HALF_DEPTH
HOLE_RADIUS = 2.5
HOLE_X = 51.5
HOLE_Y = 80.5
EDGE_CHAMFER = 1.0

plate = s3d.box("ParametricPlate", 2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_DEPTH, PLATE_THICKNESS)
thick_body = s3d.at(s3d.box("DeepRegion", 2 * OUTER_HALF_WIDTH, THICK_REGION_DEPTH, THICK_DEPTH), y=-OUTER_HALF_DEPTH + THICK_REGION_DEPTH / 2)
s3d.join(plate, thick_body)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-HOLE_X, HOLE_Y), (HOLE_X, HOLE_Y), (HOLE_X, -HOLE_Y), (-HOLE_X, -HOLE_Y)])
s3d.chamfer(plate, EDGE_CHAMFER, edges="all", angle=30)