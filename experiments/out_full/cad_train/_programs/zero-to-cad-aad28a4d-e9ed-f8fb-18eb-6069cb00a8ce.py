import sand3d as s3d

BLOCK_WIDTH = 70.0
BLOCK_DEPTH = 20.0
BLOCK_HEIGHT = 30.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 6.0
FLANGE_HEIGHT = 10.0
FLANGE_FILLET_RADIUS = 5.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 15.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0

base = s3d.extrude("base", s3d.poly([(-35, -8), (-33, -10), (33, -10), (35, -8), (35, 10), (-35, 10)]), BLOCK_HEIGHT)
flange_profile = s3d.poly([(-15, -3), (10, -3), s3d.arc(center=(10, 0), r=5, start=-90, end=90), (-15, 3)])
flange = s3d.extrude("flange", flange_profile, FLANGE_HEIGHT)
flange = s3d.at(flange, z=BLOCK_HEIGHT)
s3d.join(base, flange)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=BLOCK_HEIGHT + FLANGE_HEIGHT))