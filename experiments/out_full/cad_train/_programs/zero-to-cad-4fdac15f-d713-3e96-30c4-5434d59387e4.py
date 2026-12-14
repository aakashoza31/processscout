import sand3d as s3d

GEAR_RADIUS = 35.0
GEAR_HEIGHT = 15.0
CHAMFER_SIZE = 0.8
RIDGE_WIDTH = 14.0
RIDGE_LENGTH = 30.0
RIDGE_HEIGHT = 2.5

body = s3d.cylinder("Gear and ridge", 2 * GEAR_RADIUS, GEAR_HEIGHT)
ridge = s3d.at(s3d.box("ridge", RIDGE_WIDTH, RIDGE_LENGTH, RIDGE_HEIGHT), z=GEAR_HEIGHT)
s3d.join(body, ridge)
s3d.chamfer(body, CHAMFER_SIZE, angle=1.0)