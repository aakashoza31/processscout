import sand3d as s3d

TROUGH_LENGTH = 100.0
TROUGH_WIDTH = 40.0
TROUGH_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIDGE_WIDTH = 12.0
RIDGE_HEIGHT = 6.0
RIDGE_LENGTH = TROUGH_LENGTH - 2 * WALL_THICKNESS
MOUTH_CHAMFER = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = TROUGH_LENGTH - 2 * WALL_THICKNESS

trough = s3d.box("trough", TROUGH_LENGTH, TROUGH_WIDTH, TROUGH_HEIGHT)
interior = s3d.box("interior", RIDGE_LENGTH, TROUGH_WIDTH - 2 * WALL_THICKNESS, TROUGH_HEIGHT - WALL_THICKNESS)
trough = s3d.cut(trough, interior)
ridge = s3d.box("ridge", RIDGE_LENGTH, RIDGE_WIDTH, RIDGE_HEIGHT)
ridge = s3d.at(ridge, z=RIDGE_HEIGHT / 2)
trough = s3d.join(trough, ridge)
s3d.hole(trough, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(z=TROUGH_HEIGHT / 2).turn(rx=90), depth=TROUGH_WIDTH)
s3d.chamfer(trough, MOUTH_CHAMFER, edges="top")