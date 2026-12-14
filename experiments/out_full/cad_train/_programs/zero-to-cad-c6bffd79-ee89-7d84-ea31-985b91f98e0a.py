import sand3d as s3d

BRACKET_LENGTH = 80
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 5
RIB_HEIGHT = 8
RIB_WIDTH = 6
RIB_SPACING = 15
EDGE_MARGIN = 10
HOLE_DIAMETER = 5.5
HOLE_ROWS = 2
HOLE_COLS = 2
HOLE_SPACING_X = 30
HOLE_SPACING_Y = 20
CORNER_FILLET = 2

bracket = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
rib = s3d.box("Rib", RIB_WIDTH, BRACKET_WIDTH, RIB_HEIGHT)
rib_frames = [s3d.Frame((-30, 0, 5)), s3d.Frame((-15, 0, 5)), s3d.Frame((0, 0, 5)), s3d.Frame((15, 0, 5)), s3d.Frame((30, 0, 5))]
ribs = s3d.at(rib, on=rib_frames)
s3d.join(bracket, ribs)
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.fillet(bracket, CORNER_FILLET, edges="Bracket.side")