import sand3d as s3d

HALF_WIDTH = 101.6
HALF_HEIGHT = 63.5
NOTCH_X = 38.1
BASE_HEIGHT = 25.4
OVERALL_HEIGHT = 127.0
CHAMFER_WIDTH = 5.08

base = s3d.extrude("Base", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), BASE_HEIGHT)
upper = s3d.at(s3d.extrude("Upper", s3d.poly([(0, 0), (0, HALF_HEIGHT), (HALF_WIDTH, HALF_HEIGHT), (HALF_WIDTH, -HALF_HEIGHT), (-NOTCH_X, -HALF_HEIGHT), (-NOTCH_X, 0)]), OVERALL_HEIGHT - BASE_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, upper)
s3d.chamfer(base, CHAMFER_WIDTH, angle=30)