import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 10.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
CHAMFER_DIST = 0.5

inner_length = BRACKET_LENGTH - 2 * WALL_THICKNESS
inner_width = BRACKET_WIDTH - 2 * WALL_THICKNESS
base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
opening = s3d.at(s3d.box("Opening cutter", inner_length, inner_width, BRACKET_THICKNESS + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(base, opening)
rib = s3d.box("Underside rib", RIB_THICKNESS, inner_width, RIB_HEIGHT)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DIST, edges="side")