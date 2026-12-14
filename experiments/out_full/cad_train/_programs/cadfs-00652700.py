import sand3d as s3d

OVERALL_LENGTH = 86.0
OVERALL_WIDTH = 3.0
BASE_DEPTH = 8.0
RIDGE_LENGTH = 85.0
RIDGE_WIDTH = 1.5
RIDGE_DEPTH = 0.5

bar = s3d.box("stepped_bar", OVERALL_LENGTH, OVERALL_WIDTH, BASE_DEPTH)
ridge = s3d.at(s3d.box("ridge", RIDGE_LENGTH, RIDGE_WIDTH, RIDGE_DEPTH), z=BASE_DEPTH)
s3d.join(bar, ridge)
