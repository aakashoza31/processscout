import sand3d as s3d

TUBE_WIDTH = 40.0
TUBE_HEIGHT = 30.0
TUBE_LENGTH = 60.0
WALL_THICKNESS = 3.0
COVER_WIDTH = 55.0
COVER_HEIGHT = 45.0
COVER_THICKNESS = 8.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 12.0
HOLE_ROWS = 3
HOLE_COLS = 4
STEPS = 4

outer = s3d.loft("tube", s3d.at(s3d.superellipse(TUBE_WIDTH, TUBE_HEIGHT, n=8), z=0), s3d.at(s3d.superellipse(43.75, 33.75, n=6.5), z=15), s3d.at(s3d.superellipse(47.5, 37.5, n=5), z=45), s3d.at(s3d.superellipse(51.25, 41.25, n=3.5), z=90), s3d.at(s3d.superellipse(COVER_WIDTH, COVER_HEIGHT, n=2), z=150))
inner = s3d.loft("inner", s3d.at(s3d.superellipse(TUBE_WIDTH - 2 * WALL_THICKNESS, TUBE_HEIGHT - 2 * WALL_THICKNESS, n=8), z=0), s3d.at(s3d.superellipse(37.75, 27.75, n=6.5), z=15), s3d.at(s3d.superellipse(41.5, 31.5, n=5), z=45), s3d.at(s3d.superellipse(45.25, 35.25, n=3.5), z=90), s3d.at(s3d.superellipse(49, 39, n=2), z=150))
s3d.cut(outer, inner)
cover = s3d.at(s3d.box("cover", COVER_WIDTH, COVER_HEIGHT, COVER_THICKNESS), z=150)
s3d.join(outer, cover)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)