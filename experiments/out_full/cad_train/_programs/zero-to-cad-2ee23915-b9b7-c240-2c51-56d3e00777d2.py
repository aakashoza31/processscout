import sand3d as s3d

BASE_RADIUS = 25.0
BASE_HEIGHT = 10.0
LOFT_HEIGHT = 30.0
FINAL_RADIUS = 30.0
STEPS = 5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_ROWS = 3
HOLE_COLUMNS = 4
CHAMFER_DISTANCE = 1.0

body = s3d.loft("ParametricBody",
    s3d.at(s3d.polygon(6, BASE_RADIUS), z=0),
    s3d.at(s3d.polygon(6, BASE_RADIUS), z=BASE_HEIGHT),
    s3d.at(s3d.polygon(12, 2 * (BASE_RADIUS / 2 + (FINAL_RADIUS / 2 - BASE_RADIUS / 2) / 4)), z=BASE_HEIGHT + LOFT_HEIGHT / STEPS),
    s3d.at(s3d.polygon(24, 2 * (BASE_RADIUS / 2 + 2 * (FINAL_RADIUS / 2 - BASE_RADIUS / 2) / 4)), z=BASE_HEIGHT + 2 * LOFT_HEIGHT / STEPS),
    s3d.at(s3d.polygon(36, 2 * (BASE_RADIUS / 2 + 3 * (FINAL_RADIUS / 2 - BASE_RADIUS / 2) / 4)), z=BASE_HEIGHT + 3 * LOFT_HEIGHT / STEPS),
    s3d.at(s3d.polygon(60, FINAL_RADIUS), z=BASE_HEIGHT + 4 * LOFT_HEIGHT / STEPS))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))