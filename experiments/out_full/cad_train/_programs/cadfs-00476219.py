import sand3d as s3d

HALF_WIDTH = 85
BASE_HEIGHT = 40
STEP_X = -70
UPPER_STEP_Y = 58
LOWER_STEP_Y = -55
RAISED_HEIGHT = 17
HOLE_DIAMETER = 3.7973
DETAIL_DEPTH = 2
# Measured side-detail sketch rectangles (x-min, x-max, z-min, z-max), in mm; rounded to 0.01.
DETAIL_RECTANGLES = [
    (-79.72, -63.71, 4.45, 30.33),
    (-55.80, -15.39, 4.45, 17.29),
    (-4.76, 19.47, 4.45, 30.54),
    (45.62, 65.47, 4.45, 36.76),
]
body = s3d.at(s3d.box("Part", 2 * HALF_WIDTH, 2 * HALF_WIDTH, BASE_HEIGHT), y=-1)
raised = s3d.at(s3d.box("Raised step", HALF_WIDTH - STEP_X, UPPER_STEP_Y - LOWER_STEP_Y, RAISED_HEIGHT), x=(HALF_WIDTH + STEP_X) / 2, y=(UPPER_STEP_Y + LOWER_STEP_Y) / 2 - 1, z=BASE_HEIGHT)
s3d.join(body, raised)
s3d.hole(body, HOLE_DIAMETER, depth=BASE_HEIGHT + RAISED_HEIGHT + 2, on=[(-78.65, -75.84), (-78.65, 80.04), (78.83, 80.04), (78.83, -75.84)])
for x_min, x_max, z_min, z_max in DETAIL_RECTANGLES:
    detail = s3d.at(s3d.box("Side detail", x_max - x_min, DETAIL_DEPTH, z_max - z_min), x=(x_min + x_max) / 2, y=HALF_WIDTH + DETAIL_DEPTH / 2 - 1, z=(z_min + z_max) / 2)
    s3d.join(body, detail)