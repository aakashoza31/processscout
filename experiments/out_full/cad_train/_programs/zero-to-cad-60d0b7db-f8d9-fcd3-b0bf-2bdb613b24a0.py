import sand3d as s3d

BRACKET_LENGTH = 70.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
FLANGE_LENGTH = 30.0
FLANGE_WIDTH = 60.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
CHAMFER_SIZE = 1.0

flange_center_x = -(BRACKET_LENGTH / 2) + FLANGE_LENGTH / 2
body = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
flange = s3d.at(s3d.box("Flange", FLANGE_LENGTH, FLANGE_WIDTH, BRACKET_THICKNESS), x=flange_center_x)
s3d.join(body, flange)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, BRACKET_WIDTH, RIB_HEIGHT), z=BRACKET_THICKNESS)
s3d.join(body, rib)
holes = s3d.grid(2, 2, FLANGE_LENGTH - HOLE_SPACING_X, FLANGE_WIDTH - HOLE_SPACING_Y).move(x=flange_center_x)
s3d.hole(body, HOLE_DIAMETER, on=holes)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")