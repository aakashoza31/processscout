import sand3d as s3d

TOP_WIDTH = 42.0
TOP_DEPTH = 42.0
TOP_THICKNESS = 5.0
WEB_WIDTH = TOP_WIDTH
WEB_THICKNESS = 5.0
WEB_HEIGHT = 20.0
LOWER_WIDTH = 42.0
LOWER_DEPTH = 30.0
LOWER_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
CENTER_HOLE_DIAMETER = 25.0
TOP_HOLE_OFFSET = 15.5
LOWER_HOLE_X = 16.57
LOWER_HOLE_Y_FRONT = -45.49
LOWER_HOLE_Y_BACK = -31.18

part = s3d.at(s3d.box("top flange", TOP_WIDTH, TOP_DEPTH, TOP_THICKNESS), y=15, z=25)
web = s3d.at(s3d.box("vertical web", WEB_WIDTH, WEB_THICKNESS, WEB_HEIGHT), y=TOP_DEPTH / 2 - WEB_THICKNESS / 2 + 15, z=5)
lower = s3d.at(s3d.box("lower flange", LOWER_WIDTH, LOWER_DEPTH, LOWER_THICKNESS), y=-(21.0 + 51.0) / 2 + 15, z=0)
s3d.join(part, web, lower)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * TOP_HOLE_OFFSET, 2 * TOP_HOLE_OFFSET).move(y=15))
s3d.hole(part, CENTER_HOLE_DIAMETER, on=[s3d.Frame((0, 15, 0))])
s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame((x, y + 15, 0)) for x in (-LOWER_HOLE_X, LOWER_HOLE_X) for y in (LOWER_HOLE_Y_FRONT, LOWER_HOLE_Y_BACK)])