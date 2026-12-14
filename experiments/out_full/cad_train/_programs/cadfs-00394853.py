import sand3d as s3d

OVERALL_WIDTH = 8
OVERALL_DEPTH = 8
STEP_WIDTH = 4
STEP_DEPTH = 4
BASE_HEIGHT = 5
UPPER_HEIGHT = 7

base = s3d.extrude("base", s3d.poly([(-OVERALL_WIDTH, -OVERALL_DEPTH), (0, -OVERALL_DEPTH), (0, -STEP_DEPTH), (-STEP_WIDTH, -STEP_DEPTH), (-STEP_WIDTH, 0), (-OVERALL_WIDTH, 0)]), BASE_HEIGHT)
upper = s3d.at(s3d.box("upper", STEP_WIDTH, STEP_DEPTH, UPPER_HEIGHT), x=-STEP_WIDTH / 2, y=-STEP_DEPTH / 2, z=BASE_HEIGHT)
result = s3d.join(base, upper)
s3d.transform(result, x=OVERALL_WIDTH / 2, y=OVERALL_DEPTH / 2)