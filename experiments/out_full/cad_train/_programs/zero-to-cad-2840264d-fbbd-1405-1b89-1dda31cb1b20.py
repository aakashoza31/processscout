import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
WALL_THICKNESS = 2.0
FRAME_HEIGHT = 15.0
FRAME_WIDTH = 30.0
FRAME_DEPTH = 10.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 8.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 1.5
INNER_LENGTH = BASE_LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = BASE_WIDTH - 2 * WALL_THICKNESS

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS + FRAME_DEPTH)
s3d.at(base, z=(BASE_THICKNESS + FRAME_DEPTH) / 2)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
s3d.pocket(base, s3d.rect(INNER_LENGTH, INNER_WIDTH, chamfer=CHAMFER_SIZE), depth=BASE_THICKNESS + 2 * CHAMFER_SIZE, on=base.face("bottom"))
vertical_bar = s3d.box("Vertical bar", FRAME_WIDTH, FRAME_DEPTH, FRAME_HEIGHT)
s3d.fillet(vertical_bar, FILLET_RADIUS, edges="all")
s3d.at(vertical_bar, z=BASE_THICKNESS + FRAME_HEIGHT / 2 + (BASE_THICKNESS + FRAME_DEPTH) / 2)
horizontal_bar = s3d.box("Horizontal bar", INNER_LENGTH, FRAME_DEPTH, FRAME_HEIGHT)
s3d.fillet(horizontal_bar, FILLET_RADIUS, edges="all")
s3d.at(horizontal_bar, z=BASE_THICKNESS + FRAME_HEIGHT + FRAME_HEIGHT / 2 + (BASE_THICKNESS + FRAME_DEPTH) / 2)
s3d.join(vertical_bar, horizontal_bar)
s3d.join(base, vertical_bar)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-25, 0), (25, 0), (0, -25), (0, 25), (-10, 10), (10, -10)])