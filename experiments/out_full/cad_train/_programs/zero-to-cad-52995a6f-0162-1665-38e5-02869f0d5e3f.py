import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HINGE_PIN_DIAMETER = 10.0
SIDE_CUTOUT_WIDTH = 20.0
SIDE_CUTOUT_DEPTH = 15.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 5.0

bracket = s3d.extrude("Bracket", s3d.poly([(-40, -15.5), (40, -15.5), (40, 24.5), (30, 24.5), (30, 14.5), (-40, 14.5)]), BRACKET_THICKNESS)
s3d.fillet(bracket, FILLET_RADIUS, edges="top")
s3d.hole(bracket, HINGE_PIN_DIAMETER, on=s3d.Frame((-40, -0.5, 3), normal=(1, 0, 0)), depth=BRACKET_LENGTH)
side_cutter = s3d.at(s3d.box("SideCutout", SIDE_CUTOUT_WIDTH, 12, SIDE_CUTOUT_DEPTH), x=35, y=21.5, z=-SIDE_CUTOUT_DEPTH / 2 + BRACKET_THICKNESS / 2)
s3d.cut(bracket, side_cutter)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=-0.5))