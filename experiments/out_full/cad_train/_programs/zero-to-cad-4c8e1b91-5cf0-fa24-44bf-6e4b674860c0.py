import sand3d as s3d

FLANGE_LENGTH = 80
FLANGE_WIDTH = 50
BASE_THICKNESS = 5
LOFT_HEIGHT = 15
INNER_LENGTH = 70
INNER_WIDTH = 40
RIB_LENGTH = 30
RIB_WIDTH = 10
RIB_THICKNESS = 8
RIB_FILLET = 1
HOLE_DIAMETER = 8.5
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 25
HOLE_SPACING_Y = 20

flange_height = BASE_THICKNESS + LOFT_HEIGHT
flange = s3d.extrude("flange", s3d.rect(FLANGE_LENGTH, FLANGE_WIDTH), flange_height, taper=14.04)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, r=RIB_FILLET), RIB_THICKNESS), z=flange_height)
flange = s3d.join(flange, rib)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))