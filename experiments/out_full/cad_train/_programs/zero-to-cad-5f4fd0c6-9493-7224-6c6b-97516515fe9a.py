import sand3d as s3d

WIDTH = 70.0
DEPTH = 20.0
HEIGHT = 5.0
LIP_HEIGHT = 3.0
LIP_INSET = 2.0
RIB_THICKNESS = 1.0
RIB_HEIGHT = 2.0
CHAMFER = 0.5
LIP_CHAMFER = 0.3
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 3.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 10.0

lip_width = WIDTH - 2 * LIP_INSET
lip_depth = DEPTH - 2 * LIP_INSET
base = s3d.box("base", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(base, CHAMFER, edges="all", angle=30)
lip = s3d.at(s3d.box("lip", lip_width, lip_depth, LIP_HEIGHT), z=HEIGHT)
s3d.chamfer(lip, LIP_CHAMFER, edges="top")
s3d.join(base, lip)
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-WIDTH / 2 + LIP_INSET + HOLE_SPACING_X * HOLE_COLS / 2, y=-DEPTH / 2 + LIP_INSET + HOLE_SPACING_Y * HOLE_ROWS / 2)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames.offset(HEIGHT + LIP_HEIGHT))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, DEPTH, RIB_HEIGHT), on=s3d.grid(2, 1, WIDTH - RIB_THICKNESS))
ribs = s3d.at(ribs, z=HEIGHT)
s3d.join(base, ribs)