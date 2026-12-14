import sand3d as s3d

BACK_WIDTH = 80.0
BACK_HEIGHT = 60.0
DEPTH = 15.0
FRONT_HEIGHT = 30.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 6.0
CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Z = 20.0
COLS = 3
ROWS = 2
EDGE_CLEARANCE = 5.0

back_frame = s3d.Frame((0, DEPTH / 2, BACK_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
front_frame = s3d.Frame((0, -DEPTH / 2, BACK_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
back = s3d.at(s3d.rect(BACK_WIDTH, BACK_HEIGHT), on=back_frame)
front = s3d.at(s3d.rect(BACK_WIDTH, FRONT_HEIGHT), on=front_frame)
bracket = s3d.loft("WallBracket", back, front)
s3d.chamfer(bracket, CHAMFER, edges="start end")
hole_frame = s3d.Frame((-BACK_WIDTH / 2 + EDGE_CLEARANCE, -DEPTH / 2, EDGE_CLEARANCE), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(COLS, ROWS, HOLE_SPACING_X, HOLE_SPACING_Z, on=hole_frame))