import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 6.0
FILLET_RADIUS = 6.0
HOLE_CLEARANCE_DIAMETER = 5.5
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 4.0
HOLE_GRID_X = 30.0
HOLE_GRID_Y = 15.0
HOLE_ROWS = 2
HOLE_COLS = 3
RIB_THICKNESS = 3.0
RIB_WIDTH = 8.0
RIB_LENGTH = BRACKET_LENGTH - 20.0

base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS), z=BRACKET_THICKNESS)
s3d.join(base, rib)
pocket_corner_radius = min(FILLET_RADIUS, POCKET_WIDTH / 2, POCKET_LENGTH / 2)
pocket_bottom = BRACKET_THICKNESS + RIB_THICKNESS - POCKET_DEPTH
pocket = s3d.at(s3d.extrude("PocketCutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH, r=pocket_corner_radius), BRACKET_THICKNESS + RIB_THICKNESS + POCKET_DEPTH), z=pocket_bottom)
s3d.cut(base, pocket)
all_holes = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_GRID_X, HOLE_GRID_Y)
s3d.hole(base, HOLE_CLEARANCE_DIAMETER, on=all_holes)
outer_holes = s3d.grid(2, HOLE_ROWS, HOLE_GRID_X, HOLE_GRID_Y).move(x=-HOLE_GRID_X)
centre_holes = s3d.grid(1, HOLE_ROWS, HOLE_GRID_X, HOLE_GRID_Y).move(z=pocket_bottom)
s3d.hole(base, CBORE_DIAMETER, depth=CBORE_DEPTH, on=outer_holes, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.hole(base, CBORE_DIAMETER, depth=CBORE_DEPTH, on=centre_holes, cbore=(CBORE_DIAMETER, CBORE_DEPTH))